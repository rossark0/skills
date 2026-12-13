"""Pack a folder of slides into one self-contained slideshow page (images embedded).

Usage:
  .venv/bin/python <skill>/scripts/slideshow.py slides/<post> -o slides/<post>_slideshow.html
"""
import argparse
import base64
import io
import json
from pathlib import Path

from PIL import Image

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<style>
  :root { color-scheme: light dark; }
  body { margin:0; min-height:100vh; display:flex; flex-direction:column; align-items:center; justify-content:center;
         gap:14px; font:14px/1.4 -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; background:Canvas; color:CanvasText; }
  .stage { display:flex; align-items:center; gap:14px; }
  .phone { position:relative; width:min(360px, 78vw); aspect-ratio:9/16; background:#000; border-radius:28px; overflow:hidden;
           border:8px solid #1b1b1b; touch-action:pan-y; user-select:none; }
  .phone img { position:absolute; inset:0; width:100%; height:100%; object-fit:contain; }
  .bars { position:absolute; top:10px; left:10px; right:10px; display:flex; gap:3px; z-index:2; }
  .bars span { flex:1; height:2px; border-radius:2px; background:rgba(255,255,255,.3); }
  .bars span.on { background:rgba(255,255,255,.95); }
  .count { position:absolute; bottom:12px; left:50%; transform:translateX(-50%); z-index:2; color:#fff; font-size:12px;
           background:rgba(0,0,0,.55); padding:3px 10px; border-radius:20px; }
  .zone { position:absolute; top:0; bottom:0; width:40%; z-index:1; cursor:pointer; }
  .zone.l { left:0 } .zone.r { right:0 }
  button { font:inherit; border:1px solid color-mix(in srgb, CanvasText 25%, transparent); background:transparent; color:inherit;
           border-radius:999px; width:40px; height:40px; cursor:pointer; font-size:18px; }
  button:hover { background:color-mix(in srgb, CanvasText 8%, transparent); }
  .row { display:flex; gap:10px; align-items:center; }
  .row button.wide { width:auto; padding:0 16px; font-size:13px; height:34px; }
  .thumbs { display:flex; gap:4px; flex-wrap:wrap; justify-content:center; max-width:760px; }
  .thumbs img { width:30px; height:53px; object-fit:cover; border-radius:4px; opacity:.45; cursor:pointer; background:#000; border:2px solid transparent; }
  .thumbs img.on { opacity:1; border-color:CanvasText; }
</style></head><body>
<div class="stage">
  <button id="prev" aria-label="Previous slide">&#8249;</button>
  <div class="phone" id="phone">
    <div class="bars" id="bars"></div>
    <img id="slide" alt="">
    <div class="zone l" id="zl"></div><div class="zone r" id="zr"></div>
    <div class="count" id="count"></div>
  </div>
  <button id="next" aria-label="Next slide">&#8250;</button>
</div>
<div class="row"><button class="wide" id="play">Play</button></div>
<div class="thumbs" id="thumbs"></div>
<script>
const S = __SLIDES__;
let i = 0, timer = null;
const img = document.getElementById('slide'), bars = document.getElementById('bars'),
      count = document.getElementById('count'), thumbs = document.getElementById('thumbs'), play = document.getElementById('play');
S.forEach((s, k) => {
  bars.appendChild(document.createElement('span'));
  const t = document.createElement('img'); t.src = s; t.alt = 'Slide ' + (k + 1); t.onclick = () => go(k); thumbs.appendChild(t);
});
function go(k) {
  i = (k + S.length) % S.length;
  img.src = S[i]; img.alt = 'Slide ' + (i + 1) + ' of ' + S.length;
  count.textContent = (i + 1) + ' / ' + S.length;
  [...bars.children].forEach((b, n) => b.classList.toggle('on', n <= i));
  [...thumbs.children].forEach((t, n) => t.classList.toggle('on', n === i));
}
function stop() { clearInterval(timer); timer = null; play.textContent = 'Play'; }
document.getElementById('prev').onclick = () => { stop(); go(i - 1); };
document.getElementById('next').onclick = () => { stop(); go(i + 1); };
document.getElementById('zl').onclick = () => { stop(); go(i - 1); };
document.getElementById('zr').onclick = () => { stop(); go(i + 1); };
play.onclick = () => {
  if (timer) return stop();
  play.textContent = 'Pause';
  timer = setInterval(() => { if (i === S.length - 1) stop(); else go(i + 1); }, 2200);
};
document.addEventListener('keydown', e => {
  if (e.key === 'ArrowRight') { stop(); go(i + 1); }
  if (e.key === 'ArrowLeft') { stop(); go(i - 1); }
  if (e.key === ' ') { e.preventDefault(); play.click(); }
});
let x0 = null; const ph = document.getElementById('phone');
ph.addEventListener('pointerdown', e => x0 = e.clientX);
ph.addEventListener('pointerup', e => { if (x0 === null) return; const dx = e.clientX - x0; x0 = null;
  if (Math.abs(dx) > 40) { stop(); go(i + (dx < 0 ? 1 : -1)); } });
go(0);
</script></body></html>"""


def encode(path: Path, width: int) -> str:
    im = Image.open(path).convert("RGB")
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=82, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("-o", "--out", default="slides/slideshow.html")
    ap.add_argument("--width", type=int, default=720, help="embedded image width (default 720)")
    ap.add_argument("--title", default="Slideshow preview")
    a = ap.parse_args()
    files = sorted(Path(a.folder).glob("*.jpg"))
    slides = [encode(f, a.width) for f in files]
    html = PAGE.replace("__TITLE__", a.title).replace("__SLIDES__", json.dumps(slides))
    Path(a.out).write_text(html)
    print(f"{len(files)} slides -> {a.out} ({len(html) // 1024} KB)")


if __name__ == "__main__":
    main()
