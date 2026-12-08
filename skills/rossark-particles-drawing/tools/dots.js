/*
 * rossark-particles-drawing: turns any image into a drawing made of white dots.
 *
 * The method (learned on lou's face, 08/12/2026):
 * 1. Tone: the image's light and dark, stretched over the subject, drives how
 *    many dots show there. Light = dense, dark = sparse. No colour, ever.
 * 2. Subject: a soft mask keeps the dots on the subject (alpha, a plain
 *    background, a background remover for photos, depth, or a person
 *    segmenter). The edges fade, never cut.
 * 3. Depth: a relief under the dots (a depth model for photos, a "pillow"
 *    inflated from the silhouette for flat art) so the drawing can turn.
 * 4. Even spread: dots are thrown evenly as seen from the front, so nothing
 *    bunches into bright rims; turning thins out the dots it squeezes.
 * 5. Stipple: each dot has its own threshold and shows when the light where
 *    it sits passes it, with a soft edge, so tone reads as density.
 *
 * Runs in the browser. Images never leave the machine: only the models are
 * downloaded (from public CDNs), never the image.
 */

export const LOOK = {
  bg: "#1b1b1b",
  ink: [0.96, 0.96, 0.95],
  dot: 1.2, // css px
  tone: [0.18, 0.82], // the curve from tone to light
  soft: 0.07, // how soft each dot's threshold is
  light: norm([-0.32, -0.4, 0.86]), // from the front, a little up left
  height: 0.72, // of the canvas height
  camera: 4.5, // distance to the eye, in drawing heights
  turn: [0.32, 0.16], // how far it turns toward the pointer (yaw, pitch)
  rest: 1800, // ms of a still pointer before it looks back at you
  maxStep: 18, // css px a dot may travel per frame (no teleporting)
};

/**
 * How a new drawing takes over (DotView.show). Distances in drawing heights
 * (near), dot spacings (keep) or css px (stroke); times in ms.
 */
export const LIVE = {
  near: 0.05, // a dot this close to a new place slides there
  keep: 0.7, // closer than this many spacings, it stays exactly where it is
  perDot: 0.12, // pen time per new dot, between min and max
  min: 260,
  max: 900,
  angle: 0.5, // new dots come in along this direction (radians, down right), give or take 0.5
  stroke: [2, 6], // from this far back
  fade: [0.28, 0.42], // and fade in over this long, s
};

export const PUSH = { radius: 0.06, strength: 0.035, swirl: 0.35, out: 12, back: 2.5 };

const smooth = (a, b, x) => {
  const t = Math.min(1, Math.max(0, (x - a) / (b - a)));
  return t * t * (3 - 2 * t);
};
function norm(v) {
  const l = Math.hypot(v[0], v[1], v[2]) || 1;
  return [v[0] / l, v[1] / l, v[2] / l];
}
const gauss = () => Math.sqrt(-2 * Math.log(1 - Math.random())) * Math.cos(2 * Math.PI * Math.random());

export async function loadImage(src) {
  // In a worker there is no Image: fetch it and decode it to a bitmap.
  if (typeof document === "undefined") {
    const res = await fetch(src);
    if (!res.ok) throw new Error(`couldn't load ${src} (${res.status})`);
    return await createImageBitmap(await res.blob());
  }
  const img = new Image();
  img.crossOrigin = "anonymous";
  img.src = src;
  await img.decode();
  return img;
}

/** Separable box blur, r pixels, in place-safe (returns a new array). */
function blur(a, w, h, r, passes = 2) {
  let src = a;
  for (let p = 0; p < passes; p++) {
    const tmp = new Float32Array(w * h), out = new Float32Array(w * h);
    for (let y = 0; y < h; y++) {
      let s = 0, n = 0;
      for (let x = -r; x <= r; x++) if (x >= 0 && x < w) { s += src[y * w + x]; n++; }
      for (let x = 0; x < w; x++) {
        tmp[y * w + x] = s / n;
        const xo = x - r, xi = x + r + 1;
        if (xo >= 0) { s -= src[y * w + xo]; n--; }
        if (xi < w) { s += src[y * w + xi]; n++; }
      }
    }
    for (let x = 0; x < w; x++) {
      let s = 0, n = 0;
      for (let y = -r; y <= r; y++) if (y >= 0 && y < h) { s += tmp[y * w + x]; n++; }
      for (let y = 0; y < h; y++) {
        out[y * w + x] = s / n;
        const yo = y - r, yi = y + r + 1;
        if (yo >= 0) { s -= tmp[yo * w + x]; n--; }
        if (yi < h) { s += tmp[yi * w + x]; n++; }
      }
    }
    src = out;
  }
  return src;
}

function percentile(values, p) {
  if (!values.length) return 0;
  const s = Float32Array.from(values).sort();
  return s[Math.min(s.length - 1, Math.floor(s.length * p))];
}

/** Otsu's threshold over values in 0..1. */
function otsu(values) {
  const hist = new Float64Array(256);
  for (const v of values) hist[Math.min(255, Math.max(0, Math.round(v * 255)))]++;
  const total = values.length;
  let sum = 0;
  for (let i = 0; i < 256; i++) sum += i * hist[i];
  let sumB = 0, wB = 0, best = 0, thr = 128;
  for (let i = 0; i < 256; i++) {
    wB += hist[i];
    if (!wB) continue;
    const wF = total - wB;
    if (!wF) break;
    sumB += i * hist[i];
    const mB = sumB / wB, mF = (sum - sumB) / wF;
    const between = wB * wF * (mB - mF) ** 2;
    if (between > best) { best = between; thr = i; }
  }
  return thr / 255;
}

/** The image at working size: grey, alpha and colour. */
function pixels(img, max) {
  let W = img.naturalWidth || img.width, H = img.naturalHeight || img.height;
  if (!W || !H) { W = 1024; H = 1024; } // an svg with no size
  const s = Math.min(1, max / Math.max(W, H)) || 1;
  const w = Math.max(8, Math.round(W * s)), h = Math.max(8, Math.round(H * s));
  const cv = typeof document === "undefined" ? new OffscreenCanvas(w, h) : document.createElement("canvas");
  cv.width = w; cv.height = h;
  const g = cv.getContext("2d", { willReadFrequently: true });
  g.drawImage(img, 0, 0, w, h);
  const d = g.getImageData(0, 0, w, h).data;
  const grey = new Float32Array(w * h), alpha = new Float32Array(w * h), rgb = new Float32Array(w * h * 3);
  for (let k = 0; k < w * h; k++) {
    const a = d[k * 4 + 3] / 255;
    alpha[k] = a;
    for (let c = 0; c < 3; c++) rgb[k * 3 + c] = d[k * 4 + c] / 255;
    grey[k] = (0.299 * d[k * 4] + 0.587 * d[k * 4 + 1] + 0.114 * d[k * 4 + 2]) / 255;
  }
  return { w, h, grey, alpha, rgb, rgba: d, canvas: cv };
}

/** Background = what touches the border and looks like it. null if the border is busy. */
function plainBackground(P) {
  const { w, h, rgb } = P;
  const border = [];
  for (let x = 0; x < w; x++) border.push(x, (h - 1) * w + x);
  for (let y = 0; y < h; y++) border.push(y * w, y * w + w - 1);
  // The border's most common colour (coarse bins): the background, if it is
  // flat and covers enough of the border (the subject may cover the rest).
  const bins = new Map();
  for (const k of border) {
    const b = [0, 1, 2].map((c) => Math.min(7, Math.floor(rgb[k * 3 + c] * 8))).join();
    (bins.get(b) ?? bins.set(b, []).get(b)).push(k);
  }
  // A real background is smooth: next to each other along the border, its
  // pixels barely change (fur, leaves and skin do).
  const rough = new Map();
  border.forEach((k, i) => {
    const q = border[i + 2] ?? border[i - 2];
    rough.set(k, Math.abs(rgb[k * 3] - rgb[q * 3]) + Math.abs(rgb[k * 3 + 1] - rgb[q * 3 + 1]) + Math.abs(rgb[k * 3 + 2] - rgb[q * 3 + 2]));
  });
  const smoothBin = (ks) => ks.reduce((s, k) => s + rough.get(k), 0) / ks.length < 0.04;
  const top = [...bins.values()].filter((ks) => ks.length / border.length >= 0.15 && smoothBin(ks)).sort((a, b) => b.length - a.length)[0];
  if (!top) return null;
  const med = [0, 1, 2].map((c) => percentile(top.map((k) => rgb[k * 3 + c]), 0.5));
  const dist = (k) => Math.hypot(rgb[k * 3] - med[0], rgb[k * 3 + 1] - med[1], rgb[k * 3 + 2] - med[2]);
  const bg = new Uint8Array(w * h), stack = [];
  for (const k of border) if (dist(k) < 0.12 && !bg[k]) { bg[k] = 1; stack.push(k); }
  while (stack.length) {
    const k = stack.pop(), x = k % w, y = (k - x) / w;
    for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const xx = x + dx, yy = y + dy;
      if (xx < 0 || yy < 0 || xx >= w || yy >= h) continue;
      const q = yy * w + xx;
      if (!bg[q] && dist(q) < 0.12) { bg[q] = 1; stack.push(q); }
    }
  }
  const mask = new Float32Array(w * h);
  let n = 0;
  for (let k = 0; k < w * h; k++) { mask[k] = bg[k] ? 0 : 1; n += mask[k]; }
  const f = n / (w * h);
  return f > 0.02 && f < 0.97 ? mask : null;
}

const TRANSFORMERS = "https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.7.1";
let transformers = null;
async function tf() {
  if (!transformers) {
    transformers = await import(/* @vite-ignore */ TRANSFORMERS);
    transformers.env.allowLocalModels = false;
  }
  return transformers;
}

// Models run on the GPU when the browser has WebGPU (much faster), else on the CPU.
let gpuInfo = null;
async function gpu() {
  if (!gpuInfo) {
    try {
      const a = globalThis.navigator?.gpu && (await navigator.gpu.requestAdapter());
      gpuInfo = { ok: !!a, f16: !!a?.features?.has("shader-f16") };
    } catch { gpuInfo = { ok: false, f16: false }; }
  }
  return gpuInfo;
}
const models = {};
/** Loads a model once and runs it; if it fails on the GPU (loading or running), it moves to the CPU for good. */
async function runModel(key, useGpu, load, call) {
  const m = (models[key] ??= { gpu: useGpu && (await gpu()).ok, inst: null });
  for (;;) {
    try {
      m.inst ??= await load(m.gpu ? { device: "webgpu", dtype: (await gpu()).f16 ? "fp16" : "fp32" } : { device: "wasm", dtype: "q8" });
      return await call(m.inst);
    } catch (e) {
      if (!m.gpu) throw e;
      console.warn(`${key} model failed on the GPU, using the CPU:`, e?.message ?? e);
      m.gpu = false;
      m.inst = null;
    }
  }
}

/** Relative depth from a model (Depth Anything v2 small), 0..1, 1 = near. */
async function modelDepth(P) {
  const T = await tf();
  const raw = new T.RawImage(new Uint8ClampedArray(P.rgba), P.w, P.h, 4);
  const res = await runModel("depth", true, (o) => T.pipeline("depth-estimation", "onnx-community/depth-anything-v2-small", o), (pipe) => pipe(raw));
  const D = res.depth; // a grey RawImage at the input's size
  const out = new Float32Array(P.w * P.h);
  const ch = D.channels || 1;
  for (let y = 0; y < P.h; y++)
    for (let x = 0; x < P.w; x++) {
      const sx = Math.min(D.width - 1, Math.floor((x / P.w) * D.width));
      const sy = Math.min(D.height - 1, Math.floor((y / P.h) * D.height));
      out[y * P.w + x] = D.data[(sy * D.width + sx) * ch] / 255;
    }
  return out;
}

/**
 * The main subject of a photo, 0..1, via a background remover (ormbg,
 * Apache-2.0). Its input is fixed at 1024 px, and it runs on the CPU: the
 * GPU runtime can't run its pooling layers yet.
 */
const CUT = 1024;
async function subjectMask(P) {
  const T = await tf();
  const cv = typeof document === "undefined" ? new OffscreenCanvas(CUT, CUT) : Object.assign(document.createElement("canvas"), { width: CUT, height: CUT });
  const g = cv.getContext("2d", { willReadFrequently: true });
  g.drawImage(P.canvas, 0, 0, CUT, CUT);
  const px = g.getImageData(0, 0, CUT, CUT).data, n = CUT * CUT;
  const input = new Float32Array(3 * n);
  for (let k = 0; k < n; k++) for (let c = 0; c < 3; c++) input[c * n + k] = px[k * 4 + c] / 255;
  const res = await runModel("subject", false, (o) => T.AutoModel.from_pretrained("onnx-community/ormbg-ONNX", o), (m) => m({ pixel_values: new T.Tensor("float32", input, [1, 3, CUT, CUT]) }));
  const O = (res.output ?? Object.values(res)[0]).data;
  const out = new Float32Array(P.w * P.h);
  for (let y = 0; y < P.h; y++)
    for (let x = 0; x < P.w; x++) {
      const v = O[Math.min(CUT - 1, Math.floor((y / P.h) * CUT)) * CUT + Math.min(CUT - 1, Math.floor((x / P.w) * CUT))];
      out[y * P.w + x] = Math.min(1, Math.max(0, v));
    }
  return out;
}

/** How far each subject pixel is from the subject's edge (or the image's), px. */
function insideDistance(mask, w, h) {
  const INF = 1e9, d = new Float32Array(w * h);
  for (let k = 0; k < w * h; k++) d[k] = mask[k] > 0.5 ? INF : 0;
  const D2 = Math.SQRT2;
  for (let y = 0; y < h; y++)
    for (let x = 0; x < w; x++) {
      const k = y * w + x;
      if (!d[k]) continue;
      if (x > 0) d[k] = Math.min(d[k], d[k - 1] + 1);
      if (y > 0) d[k] = Math.min(d[k], d[k - w] + 1);
      if (x > 0 && y > 0) d[k] = Math.min(d[k], d[k - w - 1] + D2);
      if (x < w - 1 && y > 0) d[k] = Math.min(d[k], d[k - w + 1] + D2);
      if (x === 0 || y === 0 || x === w - 1 || y === h - 1) d[k] = Math.min(d[k], 1);
    }
  for (let y = h - 1; y >= 0; y--)
    for (let x = w - 1; x >= 0; x--) {
      const k = y * w + x;
      if (!d[k]) continue;
      if (x < w - 1) d[k] = Math.min(d[k], d[k + 1] + 1);
      if (y < h - 1) d[k] = Math.min(d[k], d[k + w] + 1);
      if (x < w - 1 && y < h - 1) d[k] = Math.min(d[k], d[k + w + 1] + D2);
      if (x > 0 && y < h - 1) d[k] = Math.min(d[k], d[k + w - 1] + D2);
    }
  return d;
}

/** A soft dome inflated from the silhouette: round flat art up like a pillow. */
function pillowDepth(mask, w, h) {
  const d = insideDistance(mask, w, h);
  let m = 1;
  for (let k = 0; k < w * h; k++) m = Math.max(m, d[k]);
  const out = new Float32Array(w * h);
  for (let k = 0; k < w * h; k++) {
    const t = Math.min(1, d[k] / m);
    out[k] = Math.sqrt(1 - (1 - t) ** 2);
  }
  return blur(out, w, h, 2);
}

let segmenter = null;
/** Everything that is a person (hair, skin, clothes), via MediaPipe. */
async function personMask(P) {
  const V = await import(/* @vite-ignore */ "https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.14/vision_bundle.mjs");
  if (!segmenter) {
    const files = await V.FilesetResolver.forVisionTasks("https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.14/wasm");
    segmenter = await V.ImageSegmenter.createFromOptions(files, {
      baseOptions: { modelAssetPath: "https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_multiclass_256x256/float32/latest/selfie_multiclass_256x256.tflite" },
      runningMode: "IMAGE", outputCategoryMask: true, outputConfidenceMasks: false,
    });
  }
  const m = segmenter.segment(P.canvas).categoryMask;
  const c = m.getAsUint8Array();
  const out = new Float32Array(P.w * P.h);
  for (let y = 0; y < P.h; y++)
    for (let x = 0; x < P.w; x++) {
      const mx = Math.min(m.width - 1, Math.floor((x / P.w) * m.width)), my = Math.min(m.height - 1, Math.floor((y / P.h) * m.height));
      out[y * P.w + x] = c[my * m.width + mx] === 0 ? 0 : 1;
    }
  return out;
}

/**
 * Learns an image: its tone, where the subject is, and its relief.
 * The slow half (see: the models) and the fast half (shade: tone and light)
 * are also exported, so one look at a photo can be shaded many ways.
 * opts.mask: "auto" | "alpha" | "plain" | "subject" | "depth" | "person" | "none"
 * opts.depth: "auto" | "model" | "pillow" | "flat"
 * opts.invert: dark ink becomes light dots (line art, logos on white)
 * opts.rim: how bright the rim light along the subject's edge is (0 = none)
 * opts.floor: the least light anywhere on the subject (0 = none)
 * opts.equalize: 0-1, how much tones spread evenly over the subject (photos; 0 keeps a drawing's own greys)
 */
export async function learn(src, opts = {}) {
  return shade(await see(src, opts), opts);
}

/** The slow half of learn: the photo's grey, its subject and its depth. */
export async function see(src, opts = {}) {
  const { mask: maskMode = "auto", depth: depthMode = "auto", size = 640 } = opts;
  const img = typeof src === "string" ? await loadImage(src) : src;
  const P = pixels(img, size);
  const { w, h } = P;
  const used = { mask: "none", depth: "flat" };

  const hasAlpha = P.alpha.some((a) => a < 0.5);
  let depth = null, triedDepth = false;
  const getDepth = async () => {
    if (!triedDepth && depthMode !== "flat" && depthMode !== "pillow") {
      triedDepth = true;
      try { depth = await modelDepth(P); used.depth = "model"; } catch (e) { console.warn("depth model failed, using pillow", e); }
    }
    return depth;
  };
  const share = (mk) => mk.reduce((s, v) => s + v, 0) / mk.length;

  let mask = null;
  const tryMask = async (m) => {
    if (m === "alpha" && hasAlpha) return P.alpha.slice();
    if (m === "plain") return plainBackground(P);
    if (m === "person") return await personMask(P);
    if (m === "subject") {
      const mk = await subjectMask(P);
      const f = share(mk);
      return f > 0.03 && f < 0.92 ? mk : null; // nothing found, or the whole frame
    }
    if (m === "depth" && (await getDepth())) {
      const t = otsu(depth);
      const mk = depth.map((d) => smooth(t - 0.04, t + 0.04, d));
      const f = share(mk);
      return f > 0.05 && f < 0.9 ? mk : null;
    }
    return null;
  };
  const attempt = async (m) => {
    try { return await tryMask(m); } catch (e) { console.warn(`mask ${m} failed`, e); return null; }
  };
  if (maskMode === "auto") {
    if (hasAlpha) { mask = P.alpha.slice(); used.mask = "alpha"; }
    else {
      // A plain background and the background remover usually agree (flat
      // art, studio shots): keep the plain one. When the "plain" one takes in
      // much more (a grey street read as a backdrop), trust the remover.
      const plain = await attempt("plain"), subject = await attempt("subject");
      if (plain && (!subject || share(plain) <= 1.4 * share(subject))) { mask = plain; used.mask = "plain"; }
      else if (subject) { mask = subject; used.mask = "subject"; }
      else if ((mask = await attempt("depth"))) used.mask = "depth";
    }
  } else if ((mask = await attempt(maskMode))) used.mask = maskMode;
  // Photos get the depth model's relief; flat art and cut-outs a pillow.
  if (depthMode === "model" || (depthMode === "auto" && !["alpha", "plain"].includes(used.mask))) await getDepth();
  if (!mask) {
    // The whole image, fading out toward its edges (never a hard box).
    mask = new Float32Array(w * h);
    const e = 0.07 * Math.min(w, h);
    for (let y = 0; y < h; y++)
      for (let x = 0; x < w; x++) mask[y * w + x] = smooth(0, e, Math.min(x, y, w - 1 - x, h - 1 - y));
  }
  mask = blur(mask, w, h, Math.max(1, Math.round(w / 320)));
  // Where the subject runs off the image, fade it out: never a straight cut.
  const edgeFade = 0.06 * Math.min(w, h);
  for (let y = 0; y < h; y++)
    for (let x = 0; x < w; x++) mask[y * w + x] *= smooth(0, edgeFade, Math.min(x, y, w - 1 - x, h - 1 - y));

  if (!depth && depthMode !== "flat") { depth = pillowDepth(mask, w, h); used.depth = "pillow"; }
  return { w, h, grey: P.grey, mask, depth, used, source: typeof src === "string" ? src.split("/").pop() : "image" };
}

/** The fast half of learn: tone, rim light and relief from what see() found. */
export function shade(S, opts = {}) {
  const { invert = false, relief = 0.3, rim = 0.75, rimWidth = 0.024, floor = 0, equalize = 0.6 } = opts;
  const { w, h, mask, depth, used } = S;

  // Tone: grey stretched over the subject (1st to 99th percentile).
  const g = invert ? S.grey.map((v) => 1 - v) : S.grey;
  const seen = [];
  for (let k = 0; k < w * h; k += 3) if (mask[k] > 0.5) seen.push(g[k]);
  const lo = percentile(seen, 0.01), hi = percentile(seen, 0.99);
  const tone = new Float32Array(w * h);
  const flatTone = hi - lo < 0.08; // one flat colour: show it evenly
  const st = (v) => Math.min(1, Math.max(0, (v - lo) / (hi - lo)));
  // Balance: the subject's middle tone lands mid-curve, so a dark subject
  // still shows its texture instead of a few lonely dots.
  const mid = Math.min(0.95, Math.max(0.05, percentile(seen.map(st), 0.5)));
  const gamma = Math.min(1.5, Math.max(0.7, Math.log(0.55) / Math.log(mid)));
  // Equalize: each tone also goes by its rank among the subject's tones, so
  // features spread over the whole range of dots whatever the lighting or
  // skin tone (one bright shirt no longer leaves a face in the dark).
  const ranks = seen.map(st).sort((a, b) => a - b);
  const rank = (v) => {
    let a = 0, b = ranks.length;
    while (a < b) { const m = (a + b) >> 1; if (ranks[m] < v) a = m + 1; else b = m; }
    return ranks.length ? a / ranks.length : v;
  };
  const eq = flatTone ? 0 : Math.min(1, Math.max(0, equalize));
  for (let k = 0; k < w * h; k++) {
    if (flatTone) { tone[k] = mask[k] * 0.85; continue; }
    const v = st(g[k]);
    tone[k] = mask[k] * ((1 - eq) * v ** gamma + (eq ? eq * rank(v) : 0));
  }
  // Rim light: the subject's silhouette always catches some light, like a
  // backlit object. Thin parts (a bike's frame, a lamp's cord) lie wholly in
  // the band and show; a big dark part keeps its dark inside but gets an edge.
  // The feathered mask is only about half on a part a few pixels thin, so the
  // rim goes by whether a pixel is subject at all (cover), not by the mask.
  // A faint mask (the sea a lighthouse stands in) stays unlit.
  if ((rim > 0 || floor > 0) && used.mask !== "none") {
    const cover = mask.map((m) => smooth(0.15, 0.4, m));
    const inside = insideDistance(cover.map((c) => (c > 0.5 ? 1 : 0)), w, h), rw = Math.max(2, rimWidth * Math.min(w, h));
    for (let k = 0; k < w * h; k++) {
      if (!cover[k]) continue;
      const edge = inside[k] > 0 ? 1 - smooth(0.3 * rw, rw, inside[k]) : 1;
      tone[k] = Math.max(tone[k], cover[k] * Math.max(floor, rim * edge));
    }
  }

  // Relief in drawing heights, centred on the subject.
  const z = new Float32Array(w * h);
  if (depth) {
    const sd = [];
    for (let k = 0; k < w * h; k += 3) if (mask[k] > 0.5) sd.push(depth[k]);
    const d0 = percentile(sd, 0.02), d1 = percentile(sd, 0.98);
    const sm = blur(depth, w, h, Math.max(1, Math.round(w / 200)));
    for (let k = 0; k < w * h; k++) z[k] = relief * (Math.min(1.2, Math.max(-0.2, (sm[k] - d0) / (d1 - d0 || 1))) - 0.5);
  }
  return { w, h, tone, mask, z, used, source: S.source };
}

/** Keeps candidates no closer than d to each other (2D): evenly spread. */
function spreadOut(cands, d) {
  for (let i = cands.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [cands[i], cands[j]] = [cands[j], cands[i]];
  }
  const grid = new Map(), out = [], d2 = d * d;
  const key = (x, y) => (x + 4096) * 8192 + (y + 4096);
  next: for (const c of cands) {
    const gx = Math.floor(c[0] / d), gy = Math.floor(c[1] / d);
    for (let i = -1; i <= 1; i++)
      for (let j = -1; j <= 1; j++) {
        const list = grid.get(key(gx + i, gy + j));
        if (list) for (const q of list) if ((q[0] - c[0]) ** 2 + (q[1] - c[1]) ** 2 < d2) continue next;
      }
    const k = key(gx, gy);
    (grid.get(k) ?? grid.set(k, []).get(k)).push(c);
    out.push(c);
  }
  return out;
}

/**
 * Places the dots. Frame: the drawing is 1 tall, centred, y down, z toward you.
 * Each dot: x, y, z, nx, ny, nz (facing), tone, threshold.
 */
export function place(L, { dots = 16000 } = {}) {
  const { w, h, tone, mask, z } = L;
  const aspect = w / h;
  const sample = (a, x, y) => {
    const fx = Math.min(w - 1.001, Math.max(0, x * h + w / 2 - 0.5)), fy = Math.min(h - 1.001, Math.max(0, y * h + h / 2 - 0.5));
    const i = Math.floor(fx), j = Math.floor(fy), u = fx - i, v = fy - j, k = j * w + i;
    return (a[k] * (1 - u) + a[k + 1] * u) * (1 - v) + (a[k + w] * (1 - u) + a[k + w + 1] * u) * v;
  };
  let area = 0;
  for (let k = 0; k < w * h; k++) if (tone[k] > 0.02) area++;
  area /= h * h;
  const d = Math.sqrt((0.69 * Math.max(area, 0.01)) / dots);
  const cands = [];
  const tries = Math.ceil((aspect / (d * d)) * 3);
  for (let k = 0; k < tries; k++) {
    const x = (Math.random() - 0.5) * aspect, y = Math.random() - 0.5;
    if (sample(tone, x, y) > 0.02 && sample(mask, x, y) > 0.02) cands.push([x, y]);
  }
  const kept = spreadOut(cands, d);
  const n = kept.length, data = new Float32Array(n * 8);
  const e = 2 / h;
  kept.forEach(([x, y], i) => {
    const zz = sample(z, x, y);
    const zx = (sample(z, x + e, y) - sample(z, x - e, y)) / (2 * e);
    const zy = (sample(z, x, y + e) - sample(z, x, y - e)) / (2 * e);
    const nn = norm([-zx, -zy, 1]);
    data.set([x, y, zz, nn[0], nn[1], nn[2], sample(tone, x, y), 0.03 + 0.97 * Math.random()], i * 8);
  });
  return { aspect, spacing: d, n, data, used: L.used, source: L.source };
}

/** A dot set as JSON for other engines (base64 Float32, 8 per dot). */
export function pack(set) {
  const u8 = new Uint8Array(set.data.buffer, set.data.byteOffset, set.data.byteLength);
  let s = "";
  for (let k = 0; k < u8.length; k += 0x8000) s += String.fromCharCode(...u8.subarray(k, k + 0x8000));
  return {
    kind: "dots", version: 1, source: set.source, aspect: set.aspect, spacing: set.spacing, n: set.n, used: set.used,
    layout: ["x", "y", "z", "nx", "ny", "nz", "tone", "threshold"], data: btoa(s),
  };
}

export function unpack(json) {
  const b = Uint8Array.from(atob(json.data), (c) => c.charCodeAt(0));
  return { ...json, data: new Float32Array(b.buffer) };
}

/**
 * Draws dot sets with WebGL: they float in, turn toward your pointer, look
 * back at you when it rests, part under it, and reorganize into the next set.
 */
export class DotView {
  constructor(canvas, look = {}) {
    this.L = { ...LOOK, ...look };
    this.canvas = canvas;
    const gl = canvas.getContext("webgl2", { antialias: false, premultipliedAlpha: true });
    if (!gl) throw new Error("This browser has no WebGL2.");
    this.gl = gl;
    const vs = `#version 300 es
      in vec3 aP; uniform vec2 uRes; uniform float uSize; out float vA;
      void main() { vec2 p = aP.xy / uRes * 2.0 - 1.0; gl_Position = vec4(p.x, -p.y, 0.0, 1.0); gl_PointSize = uSize; vA = aP.z; }`;
    const fs = `#version 300 es
      precision mediump float; in float vA; uniform vec3 uInk; uniform highp float uSize; out vec4 o;
      void main() { vec2 c = gl_PointCoord - 0.5; if (uSize >= 3.0 && dot(c, c) > 0.25) discard; o = vec4(uInk * vA, vA); }`;
    const prog = gl.createProgram();
    for (const [t, s] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]]) {
      const sh = gl.createShader(t);
      gl.shaderSource(sh, s); gl.compileShader(sh);
      if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(sh));
      gl.attachShader(prog, sh);
    }
    gl.linkProgram(prog);
    if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(prog));
    gl.useProgram(prog);
    this.buf = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, this.buf);
    const aP = gl.getAttribLocation(prog, "aP");
    gl.enableVertexAttribArray(aP);
    gl.vertexAttribPointer(aP, 3, gl.FLOAT, false, 12, 0);
    this.uRes = gl.getUniformLocation(prog, "uRes");
    this.uSize = gl.getUniformLocation(prog, "uSize");
    gl.uniform3fv(gl.getUniformLocation(prog, "uInk"), this.L.ink);
    gl.enable(gl.BLEND);
    gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);

    this.n = 0; // dots in the pool
    this.nextId = 0; // each dot keeps an id across shows (for a per-frame audit)
    this.ids = new Int32Array(0);
    this.set = null;
    this.yaw = 0; this.pitch = 0; this.want = [0, 0];
    this.pointer = null; this.lastMove = 0;
    this.t0 = performance.now(); this.last = this.t0;
    canvas.addEventListener("pointermove", (e) => {
      const r = canvas.getBoundingClientRect();
      this.pointer = [(e.clientX - r.left) * this.dpr, (e.clientY - r.top) * this.dpr];
      this.want = [Math.max(-1, Math.min(1, ((e.clientX - r.left) / r.width - 0.5) * 2)), Math.max(-1, Math.min(1, ((e.clientY - r.top) / r.height - 0.5) * 2))];
      this.lastMove = performance.now();
    });
    canvas.addEventListener("pointerleave", () => { this.pointer = null; this.want = [0, 0]; });
    const frame = (now) => { this.frame(now); requestAnimationFrame(frame); };
    requestAnimationFrame(frame);
  }

  /** Turns toward a point (-1..1 across the canvas), like a resting pointer. For tests. */
  lookAt(tx, ty) { this.want = [tx, ty]; this.lastMove = performance.now() + 1e9; }

  /**
   * Shows a dot set, like a pen adding to a drawing (see LIVE). Dots already
   * in place stay exactly there and only take the new light; dots close by
   * slide over; spare dots fly to the new parts; the rest are drawn in where
   * they land, in a sweep from the top left. Dots with no place drift and fade.
   * So a drawing shown again with one more part only grows by that part.
   */
  show(set) {
    const now = performance.now();
    const [cx, cy, S] = this.frameSize();
    const old = this.set ? this.set.data : null;
    // The dots still on show or still fading out.
    const keep = [];
    for (let i = 0; i < this.n; i++) if (this.slot[i] >= 0 || this.alpha[i] > 0.01) keep.push(i);
    const D = set.data.slice(); // a dot already in place moves its target onto itself
    const owner = new Int32Array(set.n).fill(-1); // target -> index in keep
    const kind = new Uint8Array(keep.length); // 0 loose, 1 still, 2 slide, 3 travel
    if (old) {
      const cell = LIVE.near, still = (set.spacing * LIVE.keep) ** 2;
      const key = (gx, gy) => (gx + 4096) * 8192 + gy + 4096;
      const grid = new Map();
      keep.forEach((i, k) => {
        const j = this.slot[i];
        if (j < 0) return;
        const g = key(Math.floor(old[j * 8] / cell), Math.floor(old[j * 8 + 1] / cell));
        let c = grid.get(g);
        if (!c) grid.set(g, (c = []));
        c.push(k);
      });
      const order = Array.from({ length: set.n }, (_, j) => j);
      for (let a = order.length - 1; a > 0; a--) { const b = Math.floor(Math.random() * (a + 1)); [order[a], order[b]] = [order[b], order[a]]; }
      for (const j of order) {
        const x = D[j * 8], y = D[j * 8 + 1], gx = Math.floor(x / cell), gy = Math.floor(y / cell);
        let best = -1, bd = cell * cell;
        for (let dx = -1; dx <= 1; dx++)
          for (let dy = -1; dy <= 1; dy++)
            for (const k of grid.get(key(gx + dx, gy + dy)) ?? []) {
              if (kind[k]) continue;
              const o = this.slot[keep[k]] * 8, d = (old[o] - x) ** 2 + (old[o + 1] - y) ** 2;
              if (d < bd) { bd = d; best = k; }
            }
        if (best < 0) continue;
        owner[j] = best;
        if (bd < still) {
          kind[best] = 1;
          const o = this.slot[keep[best]] * 8;
          D[j * 8] = old[o]; D[j * 8 + 1] = old[o + 1]; D[j * 8 + 2] = old[o + 2];
        } else kind[best] = 2;
      }
    }
    // The targets left over, in pen order: a sweep from the top left.
    const left = [];
    for (let j = 0; j < set.n; j++) if (owner[j] < 0) left.push(j);
    const sweep = new Float32Array(set.n);
    let lo = Infinity, hi = -Infinity;
    for (const j of left) { const v = D[j * 8] * 0.55 + D[j * 8 + 1] + Math.random() * 0.03; sweep[j] = v; lo = Math.min(lo, v); hi = Math.max(hi, v); }
    for (const j of left) sweep[j] = hi > lo ? (sweep[j] - lo) / (hi - lo) : 0;
    const draw = Math.min(LIVE.max, Math.max(LIVE.min, left.length * LIVE.perDot));
    // Spare dots on show fly to the same place in what is left: each goes to the
    // free spot at the same relative place (top left to top left, middle to
    // middle), so the old shape stretches smoothly into the new one.
    const spare = [];
    keep.forEach((i, k) => { if (!kind[k] && this.slot[i] >= 0) spare.push(k); });
    if (spare.length && left.length) {
      const box = (xs, ys) => {
        let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
        for (let a = 0; a < xs.length; a++) { x0 = Math.min(x0, xs[a]); x1 = Math.max(x1, xs[a]); y0 = Math.min(y0, ys[a]); y1 = Math.max(y1, ys[a]); }
        return (x, y) => [(x - x0) / (x1 - x0 || 1), (y - y0) / (y1 - y0 || 1)];
      };
      const sx = spare.map((k) => old[this.slot[keep[k]] * 8]), sy = spare.map((k) => old[this.slot[keep[k]] * 8 + 1]);
      const lx = left.map((j) => D[j * 8]), ly = left.map((j) => D[j * 8 + 1]);
      const from = box(sx, sy), to = box(lx, ly);
      const g = Math.max(4, Math.round(Math.sqrt(left.length / 4)));
      const cells = new Map();
      left.forEach((j, a) => {
        const [u, v] = to(lx[a], ly[a]);
        const c = Math.min(g - 1, Math.floor(u * g)) * g + Math.min(g - 1, Math.floor(v * g));
        let l = cells.get(c);
        if (!l) cells.set(c, (l = []));
        l.push(a);
      });
      const used = new Uint8Array(left.length), rest = [];
      const order = spare.map((_, a) => a);
      for (let a = order.length - 1; a > 0; a--) { const b2 = Math.floor(Math.random() * (a + 1)); [order[a], order[b2]] = [order[b2], order[a]]; }
      for (const a of order) {
        const [u, v] = from(sx[a], sy[a]);
        const cu = Math.min(g - 1, Math.floor(u * g)), cv = Math.min(g - 1, Math.floor(v * g));
        let best = -1, bd = Infinity;
        for (let r = 0; r <= 3 && best < 0; r++)
          for (let du = -r; du <= r; du++)
            for (let dv = -r; dv <= r; dv++) {
              if (Math.max(Math.abs(du), Math.abs(dv)) !== r) continue;
              for (const t of cells.get((cu + du) * g + cv + dv) ?? []) {
                if (used[t]) continue;
                const [tu, tv] = to(lx[t], ly[t]), d = (tu - u) ** 2 + (tv - v) ** 2;
                if (d < bd) { bd = d; best = t; }
              }
            }
        if (best < 0) { rest.push(a); continue; }
        used[best] = 1; owner[left[best]] = spare[a]; kind[spare[a]] = 3;
      }
      // Rare: no free spot near; take any free one.
      let t = 0;
      for (const a of rest) {
        while (t < left.length && used[t]) t++;
        if (t >= left.length) break;
        used[t] = 1; owner[left[t]] = spare[a]; kind[spare[a]] = 3;
      }
    }
    const fresh = left.filter((j) => owner[j] < 0);

    // The new pool: the dots kept, then the new ones.
    const n = keep.length + fresh.length;
    const pos = new Float32Array(n * 2), off = new Float32Array(n * 2), alpha = new Float32Array(n), drift = new Float32Array(n * 2);
    const delay = new Float32Array(n), kick = new Float32Array(n), fade = new Float32Array(n), slot = new Int32Array(n).fill(-1), ids = new Int32Array(n);
    keep.forEach((i, k) => {
      pos[k * 2] = this.pos[i * 2]; pos[k * 2 + 1] = this.pos[i * 2 + 1];
      off[k * 2] = this.off[i * 2]; off[k * 2 + 1] = this.off[i * 2 + 1];
      alpha[k] = this.alpha[i]; ids[k] = this.ids[i];
      drift[k * 2] = gauss() * 0.4; drift[k * 2 + 1] = gauss() * 0.4;
      delay[k] = now;
    });
    for (let j = 0; j < set.n; j++) {
      const k = owner[j];
      if (k < 0) continue;
      slot[k] = j;
      if (kind[k] === 1) kick[k] = 3; // snap: it is already there
      else if (kind[k] === 2) { kick[k] = 1; delay[k] = now + Math.random() * 120; }
      else { delay[k] = now + (sweep[j] * 0.5 + Math.random() * 0.2) * draw; kick[k] = 0.5; }
    }
    fresh.forEach((j, f) => {
      const k = keep.length + f, ang = LIVE.angle + (Math.random() - 0.5), r = (LIVE.stroke[0] + Math.random() * (LIVE.stroke[1] - LIVE.stroke[0])) * this.dpr;
      pos[k * 2] = cx + D[j * 8] * S - Math.cos(ang) * r;
      pos[k * 2 + 1] = cy + D[j * 8 + 1] * S - Math.sin(ang) * r;
      slot[k] = j; ids[k] = ++this.nextId;
      delay[k] = now + sweep[j] * draw; kick[k] = 1.3;
      fade[k] = LIVE.fade[0] + Math.random() * (LIVE.fade[1] - LIVE.fade[0]);
    });
    Object.assign(this, { pos, off, alpha, drift, delay, kick, fade, slot, ids, n, set: { ...set, data: D }, shownAt: now });
    this.data = new Float32Array(n * 3);
  }

  frameSize() {
    const dpr = (this.dpr = Math.min(2, window.devicePixelRatio || 1));
    const c = this.canvas;
    const W = Math.round(c.clientWidth * dpr), H = Math.round(c.clientHeight * dpr);
    if (c.width !== W || c.height !== H) { c.width = W; c.height = H; }
    return [W / 2, H / 2, H * this.L.height];
  }

  frame(now) {
    const dt = Math.min(0.05, (now - this.last) / 1000);
    this.last = now;
    const gl = this.gl, L = this.L;
    const [cx, cy, S] = this.frameSize();
    gl.viewport(0, 0, this.canvas.width, this.canvas.height);
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
    if (!this.set) return;
    const t = (now - this.t0) / 1000;

    // Pose: toward the pointer; when it rests, back to you.
    const resting = this.pointer && now - this.lastMove > L.rest && now - this.lastMove < 1e8;
    const tx = resting ? 0 : this.want[0], ty = resting ? 0 : this.want[1];
    const k = 1 - Math.exp(-dt / 0.7 * 3);
    this.yaw += (tx * L.turn[0] + 0.04 * Math.sin(t * 0.42) - this.yaw) * k;
    this.pitch += (-ty * L.turn[1] + 0.015 * Math.sin(t * 0.31 + 2) - this.pitch) * k;
    const cyw = Math.cos(this.yaw), syw = Math.sin(this.yaw), cp = Math.cos(this.pitch), sp = Math.sin(this.pitch);
    // Turn around y (yaw), then around x (pitch).
    const rot = (x, y, z) => {
      const x1 = cyw * x + syw * z, z1 = -syw * x + cyw * z; // yaw
      return [x1, cp * y - sp * z1, sp * y + cp * z1]; // pitch
    };
    const [Lx, Ly, Lz] = L.light;
    const breathe = 1 + 0.006 * Math.sin(t * 1.25);
    const P = this.pointer, PR = PUSH.radius * S, PS = PUSH.strength * S;
    const set = this.set, D = set.data, out = this.data, maxStep = L.maxStep * this.dpr;

    for (let i = 0; i < this.n; i++) {
      const j = this.slot[i];
      let gx, gy, a;
      if (j >= 0) {
        const b = j * 8;
        const [rx, ry, rz] = rot(D[b], D[b + 1], D[b + 2]);
        const kk = L.camera / (L.camera - rz);
        gx = cx + rx * kk * S * breathe; gy = cy + ry * kk * S * breathe;
        const [mx, my, mz] = rot(D[b + 3], D[b + 4], D[b + 5]);
        const nz = D[b + 5];
        const now_ = Math.max(0, mx * Lx + my * Ly + mz * Lz), was = Math.max(0, D[b + 3] * Lx + D[b + 4] * Ly + nz * Lz);
        const light = smooth(L.tone[0], L.tone[1], D[b + 6]) * Math.min(1.4, Math.max(0.3, 1 + 1.2 * (now_ - was)));
        const th = D[b + 7];
        const squeeze = nz > 0.05 ? Math.min(1, Math.max(0, mz / nz)) : smooth(-0.3, 0.05, mz);
        a = smooth(th - L.soft, th + L.soft, light) * squeeze;
      } else {
        // Loose: drifts where it is and fades.
        gx = this.pos[i * 2] + this.drift[i * 2]; gy = this.pos[i * 2 + 1] + this.drift[i * 2 + 1];
        a = 0;
      }
      // Fly there, never faster than maxStep, then hold on tight.
      const since = (now - this.delay[i]) / 1000;
      if (since > 0) {
        const pull = 1 - Math.exp(-dt * (2.2 + 30 * smooth(0.4, 2.2, since + this.kick[i])));
        let dx = (gx - this.pos[i * 2]) * pull, dy = (gy - this.pos[i * 2 + 1]) * pull;
        const m = Math.hypot(dx, dy);
        if (m > maxStep) { dx *= maxStep / m; dy *= maxStep / m; }
        this.pos[i * 2] += dx; this.pos[i * 2 + 1] += dy;
      }
      // Alpha eases too: nothing pops in or out.
      // A dot already on show stays lit; a new one fades in as the pen reaches it.
      const arrived = this.fade[i] <= 0 ? 1 : since > 0 ? smooth(0, this.fade[i], since) : 0;
      const ta = j >= 0 ? a * arrived : 0;
      this.alpha[i] += (ta - this.alpha[i]) * (1 - Math.exp(-dt * 6));
      // Your pointer parts the dots; they drift back.
      let ox = 0, oy = 0;
      if (P) {
        const dx = this.pos[i * 2] - P[0], dy = this.pos[i * 2 + 1] - P[1], r = Math.hypot(dx, dy);
        if (r < PR && r > 0.001) {
          const f = (1 - r / PR) ** 2 * PS;
          ox = (dx / r) * f - (dy / r) * f * PUSH.swirl; oy = (dy / r) * f + (dx / r) * f * PUSH.swirl;
        }
      }
      const ease = (cur, tgt) => cur + (tgt - cur) * (1 - Math.exp(-dt * (Math.abs(tgt) > Math.abs(cur) ? PUSH.out : PUSH.back)));
      this.off[i * 2] = ease(this.off[i * 2], ox); this.off[i * 2 + 1] = ease(this.off[i * 2 + 1], oy);
      out[i * 3] = this.pos[i * 2] + this.off[i * 2];
      out[i * 3 + 1] = this.pos[i * 2 + 1] + this.off[i * 2 + 1];
      out[i * 3 + 2] = this.alpha[i];
    }
    gl.bindBuffer(gl.ARRAY_BUFFER, this.buf);
    gl.bufferData(gl.ARRAY_BUFFER, out, gl.DYNAMIC_DRAW);
    gl.uniform2f(this.uRes, this.canvas.width, this.canvas.height);
    gl.uniform1f(this.uSize, Math.max(1, Math.round(L.dot * this.dpr)));
    gl.drawArrays(gl.POINTS, 0, this.n);
  }
}
