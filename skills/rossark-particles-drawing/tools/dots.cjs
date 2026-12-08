#!/usr/bin/env node
/*
 * Turns images into dot drawings (see ../SKILL.md).
 *
 *   node dots.cjs <image> [more images] [options]
 *
 *   --out DIR        where to write (default: ./dots-out)
 *   --dots N         how many dots (default 22000)
 *   --mask M         auto | alpha | plain | depth | person | none (default auto)
 *   --depth D        auto | model | pillow | flat (default auto)
 *   --relief R       how deep the relief is, in drawing heights (default 0.3)
 *   --invert         dark ink becomes light dots (line art, logos on white)
 *   --open           open it live in your browser instead (several images morph into each other)
 *
 * Writes <name>.dots.json (the dots, for any engine), <name>.dots.png (the drawing
 * at rest, full size) and <name>.dots-turn.png (at rest, turned left, right, up).
 * Runs on this machine only: images are served from 127.0.0.1 to a local
 * Chrome and never uploaded. Needs Chrome and puppeteer-core.
 */
const fs = require("fs");
const path = require("path");
const os = require("os");
const http = require("http");
const { execFileSync, spawnSync } = require("child_process");

const args = process.argv.slice(2);
const flag = (name, def) => {
  const i = args.indexOf(`--${name}`);
  if (i < 0) return def;
  const v = args[i + 1];
  args.splice(i, v === undefined || v.startsWith("--") ? 1 : 2);
  return v === undefined || v.startsWith("--") ? true : v;
};
const out = path.resolve(flag("out", "dots-out"));
const opts = { dots: flag("dots", null), mask: flag("mask", null), depth: flag("depth", null), relief: flag("relief", null) };
const invert = flag("invert", false), live = flag("open", false);
const files = args.filter((a) => !a.startsWith("--")).map((f) => path.resolve(f));
if (!files.length) {
  console.log(fs.readFileSync(__filename, "utf8").split("*/")[0]);
  process.exit(1);
}
for (const f of files) if (!fs.existsSync(f)) { console.error(`not found: ${f}`); process.exit(1); }

// Chrome can't read HEIC or TIFF: convert to PNG first (macOS sips).
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "dots-"));
const served = files.map((f, i) => {
  if (!/\.(heic|heif|tiff?)$/i.test(f)) return f;
  const png = path.join(tmp, `${i}-${path.basename(f).replace(/\.[^.]+$/, "")}.png`);
  execFileSync("sips", ["-s", "format", "png", f, "--out", png], { stdio: "ignore" });
  return png;
});

const TYPES = { ".html": "text/html", ".js": "text/javascript", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp", ".gif": "image/gif", ".svg": "image/svg+xml", ".avif": "image/avif" };
const server = http.createServer((req, res) => {
  const u = new URL(req.url, "http://x");
  let file = null;
  if (u.pathname === "/" || u.pathname === "/page.html") file = path.join(__dirname, "page.html");
  else if (u.pathname === "/dots.js") file = path.join(__dirname, "dots.js");
  else if (u.pathname.startsWith("/img/")) file = served[+u.pathname.split("/")[2]]; // only the images given
  if (!file || !fs.existsSync(file)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { "content-type": TYPES[path.extname(file).toLowerCase()] || "application/octet-stream", "cache-control": "no-store" });
  fs.createReadStream(file).pipe(res);
});

const query = (imgs) => {
  const q = new URLSearchParams({ img: imgs.join("|") });
  for (const [k, v] of Object.entries(opts)) if (v) q.set(k, v);
  if (invert) q.set("invert", "1");
  return q;
};

function findPuppeteer() {
  if (process.env.PUPPETEER) return process.env.PUPPETEER;
  try { return require.resolve("puppeteer-core"); } catch {}
  const npx = path.join(os.homedir(), ".npm/_npx");
  if (fs.existsSync(npx))
    for (const d of fs.readdirSync(npx)) {
      const p = path.join(npx, d, "node_modules/puppeteer-core");
      if (fs.existsSync(p)) return p;
    }
  return null;
}
function findChrome() {
  if (process.env.CHROME) return process.env.CHROME;
  for (const c of ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium", "/usr/bin/google-chrome", "/usr/bin/chromium"])
    if (fs.existsSync(c)) return c;
  return null;
}

server.listen(0, "127.0.0.1", async () => {
  const base = `http://127.0.0.1:${server.address().port}`;
  if (live) {
    const url = `${base}/?${query(served.map((_, i) => `/img/${i}`))}`;
    console.log(`live: ${url}\n(Ctrl+C to stop)`);
    spawnSync(process.platform === "darwin" ? "open" : "xdg-open", [url]);
    return;
  }
  const pp = findPuppeteer(), chrome = findChrome();
  if (!pp || !chrome) {
    console.error(!pp ? "puppeteer-core not found: run `npx -y puppeteer-core --version` once, or set PUPPETEER=/path/to/puppeteer-core" : "Chrome not found: set CHROME=/path/to/chrome");
    process.exit(1);
  }
  const puppeteer = require(pp);
  fs.mkdirSync(out, { recursive: true });
  const browser = await puppeteer.launch({
    executablePath: chrome,
    headless: "new",
    userDataDir: path.join(os.homedir(), ".cache/rossark-particles-drawing/chrome"), // keeps the depth model after the first run
    args: ["--use-angle=metal", "--enable-webgl"],
  });
  try {
    for (const [i, f] of files.entries()) {
      const name = path.basename(f).replace(/\.[^.]+$/, "");
      const page = await browser.newPage();
      await page.setViewport({ width: 700, height: 700, deviceScaleFactor: 2 });
      const errs = [];
      page.on("pageerror", (e) => errs.push(String(e)));
      const t0 = Date.now();
      await page.goto(`${base}/?${query([`/img/${i}`])}&bake=1`);
      await page.waitForFunction(() => window.__dots, { timeout: 600000 });
      const r = await page.evaluate(() => window.__dots);
      if (r.error) { console.log(`${name}: ${r.error}`); await page.close(); continue; }
      const set = r[0];
      fs.writeFileSync(path.join(out, `${name}.dots.json`), JSON.stringify(set));
      await new Promise((ok) => setTimeout(ok, 4500)); // it floats in
      const shots = [];
      for (const [tag, tx, ty] of [["rest", 0, 0], ["left", -1, 0], ["right", 1, 0], ["up", 0, -1]]) {
        await page.evaluate((tx, ty) => window.view.lookAt(tx, ty), tx, ty);
        await new Promise((ok) => setTimeout(ok, 1600));
        const p = path.join(tmp, `${name}-${tag}.png`);
        await page.screenshot({ path: p });
        shots.push(p);
      }
      // Full size at rest (judge it here: shrinking makes dots look grey), and
      // a strip of the four poses for the turn.
      const sheet = path.join(out, `${name}.dots.png`), strip = path.join(out, `${name}.dots-turn.png`);
      if ([sheet, strip].some((p) => files.includes(p))) throw new Error(`would overwrite an input: ${name}`);
      fs.copyFileSync(shots[0], sheet);
      spawnSync("ffmpeg", ["-loglevel", "error", "-y", ...shots.flatMap((s) => ["-i", s]), "-filter_complex", "hstack=4", strip]);
      console.log(`${name}: ${set.n} dots, mask ${set.used.mask}, depth ${set.used.depth}, ${((Date.now() - t0) / 1000).toFixed(1)} s${errs.length ? `, page errors: ${errs.join("; ")}` : ""}`);
      console.log(`  ${path.join(out, `${name}.dots.json`)}\n  ${sheet}\n  ${strip}`);
      await page.close();
    }
  } finally {
    await browser.close();
    server.close();
    fs.rmSync(tmp, { recursive: true, force: true });
  }
});
