"""Render a post file into 9:16 slides: one HTML template per slide kind, shot with headless Chrome.

Usage:
  .venv/bin/python <skill>/scripts/render.py posts/<name>.json            # all slides
  .venv/bin/python <skill>/scripts/render.py posts/<name>.json --only 5,14 # just these
  .venv/bin/python <skill>/scripts/render.py posts/<name>.json -o slides/test

The post file names its format. Formats are looked up in ./formats/<id>/ first (formats you made
in this project), then in the skill's own formats/ folder. See references/formats.md.

Output: <out>/01.jpg ... NN.jpg at the format's canvas size (1080x1920 unless it says otherwise),
plus <out>/_html/ with the page behind each slide, for debugging a layout in a browser.
"""
import argparse
import html
import json
import sys
from pathlib import Path

from jinja2 import ChoiceLoader, Environment, FileSystemLoader, StrictUndefined
from markupsafe import Markup

SKILL = Path(__file__).resolve().parent.parent


def find_format(fid: str) -> Path:
    for base in (Path.cwd() / "formats", SKILL / "formats"):
        if (base / fid / "format.json").exists():
            return base / fid
    sys.exit(f"Format '{fid}' not found in ./formats/ or {SKILL / 'formats'}/")


def uri(path) -> str:
    """file:// URI for a path, resolved against the project folder (where you run this)."""
    if not path:
        return ""
    s = str(path)
    if s.startswith(("http://", "https://", "data:", "file:")):
        return s
    p = Path(s).expanduser()
    p = p if p.is_absolute() else Path.cwd() / p
    if not p.exists():
        sys.exit(f"Missing file: {s}")
    return p.resolve().as_uri()


def load_app(post: dict) -> dict:
    """The app kit from app_kit.py, with its file paths turned into URIs. Falls back to a name only."""
    folder = post.get("app", "app")
    f = Path(folder) / "app.json"
    if f.exists():
        app = json.loads(f.read_text())
        for k in ("icon", "icon_rounded", "store_header", "store_page"):
            if app.get(k):
                app[k] = uri(app[k])
        app["screenshots"] = [uri(s) for s in app.get("screenshots", [])]
    else:
        name = post.get("app_name", "Your App")
        app = {"name": name, "short_name": name, "subtitle": "", "icon": "", "icon_rounded": "",
               "store_header": "", "store_page": "", "screenshots": [], "accent": "",
               "accent_on_light": "", "accent_on_dark": "", "text_on_accent": "#ffffff"}
    if post.get("app_name"):  # let a post override what's shown on slides
        app["short_name"] = post["app_name"]
    return app


def lines_filter(text) -> Markup:
    """'line one|line two' -> escaped text with <br> where the | was."""
    return Markup("<br>".join(html.escape(str(t)) for t in str(text).split("|")))


def build_env(fmt_dir: Path, post: dict) -> Environment:
    env = Environment(
        loader=ChoiceLoader([FileSystemLoader(str(fmt_dir)), FileSystemLoader(str(SKILL / "templates")),
                             FileSystemLoader(str(SKILL / "templates" / "kinds"))]),
        undefined=StrictUndefined, autoescape=True, trim_blocks=True, lstrip_blocks=True)
    images = post.get("images", {})
    env.filters["lines"] = lines_filter
    env.globals["img"] = lambda key: uri(images.get(key, key))
    env.globals["asset"] = lambda rel: uri(fmt_dir / rel)
    return env


def template_for(env: Environment, fmt: dict, kind: str):
    name = fmt.get("kinds", {}).get(kind, f"{kind}.html")
    try:
        return env.get_template(name)
    except Exception as e:
        if type(e).__name__ == "TemplateNotFound":
            sys.exit(f"No template for slide kind '{kind}' (looked for {name} in the format and in templates/kinds/)")
        raise


def launch(p):
    try:
        return p.chromium.launch(channel="chrome")
    except Exception:
        try:
            return p.chromium.launch()
        except Exception:
            sys.exit("No browser for rendering. Install Google Chrome, or run: .venv/bin/playwright install chromium")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("post", help="post file, e.g. posts/dbz.json")
    ap.add_argument("-o", "--out", help="output folder (default slides/<post name>)")
    ap.add_argument("--only", help="comma-separated slide numbers to render, e.g. 1,5,14")
    a = ap.parse_args()

    post = json.loads(Path(a.post).read_text())
    fmt_dir = find_format(post["format"])
    fmt = json.loads((fmt_dir / "format.json").read_text())
    canvas = {"width": 1080, "height": 1920, "scale": 1, "background": "#000000", **fmt.get("canvas", {})}
    out = Path(a.out or f"slides/{post['name']}")
    (out / "_html").mkdir(parents=True, exist_ok=True)

    slides = post["slides"]
    only = {int(n) for n in a.only.split(",")} if a.only else None
    if only is None:  # a full render replaces the folder's slides, so no stale extras stay behind
        for old in out.glob("[0-9][0-9].jpg"):
            old.unlink()

    env = build_env(fmt_dir, post)
    app = load_app(post)
    pages = []
    for n, slide in enumerate(slides, 1):
        if only and n not in only:
            continue
        slide = {"kind": slide[0], "args": slide[1:]} if isinstance(slide, list) else slide
        tpl = template_for(env, fmt, slide["kind"])
        page = tpl.render(slide=slide, n=n, total=len(slides), post=post, data=post.get("data", {}),
                          app=app, canvas=canvas, format=fmt, theme={**fmt.get("theme", {}), **post.get("theme", {})})
        path = out / "_html" / f"{n:02d}.html"
        path.write_text(page)
        pages.append((n, path))

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = launch(p)
        page = browser.new_page(viewport={"width": canvas["width"], "height": canvas["height"]},
                                device_scale_factor=canvas["scale"])
        for n, path in pages:
            page.goto(path.resolve().as_uri())
            try:
                page.wait_for_function("document.body.dataset.ready === '1'", timeout=20000)
            except Exception:
                print(f"slide {n:02d}: page never signalled ready (missing image or font?); shot as is", file=sys.stderr)
            page.screenshot(path=str(out / f"{n:02d}.jpg"), type="jpeg", quality=92)
            print(f"{out}/{n:02d}.jpg  {slides[n - 1]['kind'] if isinstance(slides[n - 1], dict) else slides[n - 1][0]}")
        browser.close()
    w, h = canvas["width"] * canvas["scale"], canvas["height"] * canvas["scale"]
    print(f"{len(pages)} slide(s) -> {out} ({w}x{h})")


if __name__ == "__main__":
    main()
