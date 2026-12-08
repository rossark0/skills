/*
 * rossark-particles-drawing: an agent draws live, one svg element per line,
 * and the drawing grows in dots while it is still writing.
 *
 *   import { DotView } from "./dots.js";
 *   import { liveDrawing } from "./live.js";
 *   const view = new DotView(canvas);
 *   const pen = liveDrawing(view);
 *   for await (const line of agentLines) pen.line(line); // each <ellipse .../> etc.
 *
 * Every line is checked, then the whole drawing so far is drawn on a 100 by
 * 100 box and turned into dots again (about 50 to 100 ms at 512 px). A line
 * that arrives while that runs waits and goes with the next one, so a fast
 * writer never queues work. The box always spans the same frame, so the parts
 * already there keep their place and DotView.show only adds the new part.
 */

import { learn, place } from "./dots.js";

/**
 * Light shading the agent can use without writing it out (fill="url(#round)"):
 * fewer words to write, so drawings come faster. Light from the top left.
 * White is a full dot, dark grey almost none.
 */
export const SHADES = `<defs>
<radialGradient id="round" cx="0.36" cy="0.32" r="0.75"><stop offset="0" stop-color="#fff"/><stop offset="0.55" stop-color="#c8c8c8"/><stop offset="1" stop-color="#555"/></radialGradient>
<linearGradient id="tube"><stop offset="0" stop-color="#8a8a8a"/><stop offset="0.3" stop-color="#fff"/><stop offset="0.6" stop-color="#e2e2e2"/><stop offset="1" stop-color="#5a5a5a"/></linearGradient>
<linearGradient id="top" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#6a6a6a"/></linearGradient>
<linearGradient id="side"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#5a5a5a"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<radialGradient id="shadow"><stop offset="0" stop-color="#444" stop-opacity="0.9"/><stop offset="1" stop-color="#444" stop-opacity="0"/></radialGradient>
</defs>`;

const valid = new Map();

/** Whether one line of svg is one complete element that can be drawn. */
export function svgLineOk(line) {
  let ok = valid.get(line);
  if (ok === undefined) {
    const doc = new DOMParser().parseFromString(`<svg xmlns="http://www.w3.org/2000/svg">${line}</svg>`, "image/svg+xml");
    ok = !doc.querySelector("parsererror") && doc.documentElement.childElementCount > 0;
    valid.set(line, ok);
  }
  return ok;
}

/**
 * Svg elements on a 100 by 100 box (see SHADES) as a dot set. The subject is
 * the drawing's own alpha; the relief a soft dome from its outline; tones are
 * kept as drawn (equalize 0), so the agent's greys mean what it meant.
 */
export async function bakeSvg(lines, { dots = 18000, size = 512, relief = 0.3 } = {}) {
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="${size}" height="${size}">${SHADES}${lines.join("")}</svg>`;
  const url = URL.createObjectURL(new Blob([svg], { type: "image/svg+xml" }));
  try {
    const img = new Image();
    img.src = url;
    await img.decode();
    return place(await learn(img, { size, mask: "alpha", depth: "pillow", equalize: 0, relief }), { dots });
  } finally {
    URL.revokeObjectURL(url);
  }
}

/**
 * A drawing that grows line by line on a DotView. line() takes one line of the
 * agent's reply and returns whether it was a drawable element; done resolves
 * when everything written so far is on show.
 */
export function liveDrawing(view, opts = {}) {
  const lines = [];
  let running = null, dirty = false;
  const pump = async () => {
    do {
      dirty = false;
      const set = await bakeSvg(lines.slice(), opts).catch(() => null);
      if (set && set.n) view.show(set);
    } while (dirty);
    running = null;
  };
  return {
    line(raw) {
      const l = raw.trim();
      if (!l.startsWith("<") || !svgLineOk(l)) return false;
      lines.push(l);
      if (running) dirty = true;
      else running = pump();
      return true;
    },
    get lines() { return lines.slice(); },
    get done() { return running ?? Promise.resolve(); },
  };
}
