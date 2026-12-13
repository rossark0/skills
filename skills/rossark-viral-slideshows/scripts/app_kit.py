"""Turn an App Store link into an app kit for slides: icon, mobile store screenshots, details.

Usage:
  .venv/bin/python <skill>/scripts/app_kit.py "https://apps.apple.com/us/app/name/id123456789" -o app

Writes to the output folder:
  app.json          name, short_name, subtitle, developer, rating, price, genre, colors, file paths
  icon.png          the app icon, 1024x1024, square (as Apple serves it)
  icon_rounded.png  the same icon with iOS-style rounded corners and a transparent background
  store_header.png  the top card of the App Store page in mobile view (icon, name, subtitle)
  store_page.png    the first screen of the App Store page in mobile view
  screenshots/      the app's own iPhone screenshots from its listing

The store page is always captured as a phone (393x852 at 3x). An Android user agent is used
because an iPhone one makes Apple redirect into the App Store app, which a headless browser can't open.
"""
import argparse
import colorsys
import io
import json
import re
import sys
from pathlib import Path

import requests
from PIL import Image, ImageDraw

UA = ("Mozilla/5.0 (Linux; Android 14; Pixel 7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36")


def parse_link(link: str):
    m = re.search(r"id(\d{6,})", link) or re.fullmatch(r"(\d{6,})", link.strip())
    if not m:
        sys.exit(f"No App Store id found in: {link}  (expected a link like https://apps.apple.com/us/app/name/id123456789)")
    cc = re.search(r"apps\.apple\.com/([a-z]{2})/", link)
    return m.group(1), (cc.group(1) if cc else "us")


def lookup(app_id: str, country: str) -> dict:
    r = requests.get("https://itunes.apple.com/lookup", params={"id": app_id, "country": country}, timeout=30)
    r.raise_for_status()
    res = r.json().get("results", [])
    if not res:
        sys.exit(f"App {app_id} not found in the {country.upper()} App Store. Check the link or the country in it.")
    return res[0]


def sized(url: str, size: str, ext: str) -> str:
    """mzstatic image URLs end in /<w>x<h>bb.<ext>; ask for another size and format."""
    return re.sub(r"/[^/]+$", f"/{size}.{ext}", url)


def get_image(url: str) -> Image.Image:
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    return Image.open(io.BytesIO(r.content))


def rounded(icon: Image.Image) -> Image.Image:
    """iOS-like rounded corners (radius 22.37% of the side), antialiased by drawing the mask at 4x."""
    s = icon.width
    big = Image.new("L", (s * 4, s * 4), 0)
    ImageDraw.Draw(big).rounded_rectangle((0, 0, s * 4 - 1, s * 4 - 1), radius=int(s * 4 * 0.2237), fill=255)
    out = icon.convert("RGBA")
    out.putalpha(big.resize((s, s), Image.LANCZOS))
    return out


def luminance(rgb):
    def ch(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def hexc(rgb):
    return "#%02x%02x%02x" % tuple(int(c) for c in rgb)


def colors(icon: Image.Image) -> dict:
    """The icon's main brand color, plus versions of it that read on light and dark slides."""
    small = icon.convert("RGB").resize((96, 96))
    pal = small.quantize(colors=8, method=Image.Quantize.MEDIANCUT)
    p = pal.getpalette()
    best, best_score = (255, 74, 120), -1
    for count, idx in pal.getcolors():
        rgb = tuple(p[idx * 3: idx * 3 + 3])
        h, l, s = colorsys.rgb_to_hls(*(c / 255 for c in rgb))
        if l < 0.12 or l > 0.92:  # near black or white: not a brand color
            continue
        score = count * (0.25 + s)
        if score > best_score:
            best, best_score = rgb, score

    def shift(rgb, toward, bg, need):
        cur = rgb
        for _ in range(20):
            if contrast(cur, bg) >= need:
                break
            cur = tuple(c + (t - c) * 0.15 for c, t in zip(cur, toward))
        return cur

    return {
        "accent": hexc(best),
        "accent_on_light": hexc(shift(best, (0, 0, 0), (232, 240, 255), 3.0)),
        "accent_on_dark": hexc(shift(best, (255, 255, 255), (0, 0, 0), 3.0)),
        "text_on_accent": "#000000" if contrast(best, (0, 0, 0)) >= contrast(best, (255, 255, 255)) else "#ffffff",
    }


def trim_top(path: Path):
    """Drop plain rows above the header card (the sticky nav bar can overlap the clip)."""
    im = Image.open(path).convert("RGB")
    w, h = im.size
    top = 0
    while top < h // 3:
        row = im.crop((0, top, w, top + 1)).getcolors(w)
        if not row or max(row)[0] < w * 0.98:  # this row has content
            break
        top += 1
    if top:
        im.crop((0, top, w, h)).save(path)


def short_name(name: str) -> str:
    """'Duolingo: Learn Languages' -> 'Duolingo'. The name people say, for titles on slides."""
    return re.split(r"\s*[:\-–—|]\s+", name, maxsplit=1)[0].strip() or name


def capture_store(url: str, out: Path) -> dict:
    from playwright.sync_api import sync_playwright

    info = {}
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(channel="chrome")
        except Exception:
            browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 393, "height": 852}, device_scale_factor=3,
                                  is_mobile=True, has_touch=True, locale="en-US", user_agent=UA)
        page = ctx.new_page()
        page.goto(url, wait_until="load", timeout=60000)
        page.wait_for_selector("h1", timeout=30000)
        page.wait_for_timeout(1500)  # let the icon and fonts settle
        page.screenshot(path=str(out / "store_page.png"))
        box = page.evaluate("""() => {
            const h = [...document.querySelectorAll('h1')].find(e => e.getBoundingClientRect().width > 0);
            const full = document.documentElement.clientWidth * 0.95;
            let el = h;
            // climb to the first full-width block: the header card with icon, name and subtitle
            while (el.parentElement && el.getBoundingClientRect().width < full) el = el.parentElement;
            const r = el.getBoundingClientRect();
            const lines = el.innerText.split('\\n').map(s => s.trim()).filter(Boolean);
            return {x: r.left, y: r.top + window.scrollY, width: r.width, height: r.height, lines};
        }""")
        if box["height"] > 60:
            page.screenshot(path=str(out / "store_header.png"),
                            clip={"x": box["x"], "y": box["y"], "width": box["width"], "height": box["height"]})
            info["header_lines"] = box["lines"]
        browser.close()
    if (out / "store_header.png").exists():
        trim_top(out / "store_header.png")
    return info


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("link", help="App Store link (or the numeric app id)")
    ap.add_argument("-o", "--out", default="app", help="output folder (default: app)")
    ap.add_argument("--max-screenshots", type=int, default=6)
    ap.add_argument("--no-page", action="store_true", help="skip the store page screenshots (no browser needed)")
    a = ap.parse_args()

    app_id, country = parse_link(a.link)
    d = lookup(app_id, country)
    out = Path(a.out)
    (out / "screenshots").mkdir(parents=True, exist_ok=True)

    icon = get_image(sized(d["artworkUrl512"], "1024x1024bb", "png")).convert("RGB")
    icon.save(out / "icon.png")
    rounded(icon).save(out / "icon_rounded.png")

    shots = []
    for i, u in enumerate(d.get("screenshotUrls", [])[: a.max_screenshots], 1):
        try:
            # The lookup serves thumbnails (about 220x480); ask for the largest the store has.
            try:
                im = get_image(sized(u, "2000x0w", "jpg"))
            except Exception:
                im = get_image(u)
            path = out / "screenshots" / f"{i:02d}.{'png' if im.format == 'PNG' else 'jpg'}"
            im.convert("RGB").save(path, quality=95)
            shots.append(str(path))
        except Exception as e:  # one bad screenshot shouldn't stop the kit
            print(f"skipped screenshot {i}: {e}", file=sys.stderr)

    page_info = {}
    if not a.no_page:
        try:
            page_info = capture_store(d["trackViewUrl"].split("?")[0], out)
        except Exception as e:
            print(f"store page capture failed ({e}); icon, details and screenshots are still saved", file=sys.stderr)

    name = d["trackName"]
    lines = page_info.get("header_lines", [])
    subtitle = ""
    if len(lines) > 1:  # the header reads: name (maybe wrapped), subtitle, price line, button
        rest = [l for l in lines if l not in name and not l.lower().startswith(("free", "share", "get", "$", "in-app"))]
        subtitle = rest[0] if rest else ""

    kit = {
        "id": d["trackId"],
        "country": country,
        "name": name,
        "short_name": short_name(name),
        "subtitle": subtitle,
        "developer": d.get("sellerName") or d.get("artistName"),
        "rating": round(d.get("averageUserRating", 0), 1),
        "rating_count": d.get("userRatingCount", 0),
        "price": d.get("formattedPrice", ""),
        "genre": d.get("primaryGenreName", ""),
        "bundle_id": d.get("bundleId", ""),
        "url": d["trackViewUrl"].split("?")[0],
        "description": d.get("description", "")[:600],
        **colors(icon),
        "icon": str(out / "icon.png"),
        "icon_rounded": str(out / "icon_rounded.png"),
        "store_header": str(out / "store_header.png") if (out / "store_header.png").exists() else None,
        "store_page": str(out / "store_page.png") if (out / "store_page.png").exists() else None,
        "screenshots": shots,
    }
    (out / "app.json").write_text(json.dumps(kit, indent=2, ensure_ascii=False))
    print(f"{kit['name']} ({kit['developer']}) -> {out}/")
    print(f"  icon.png, icon_rounded.png, {len(shots)} screenshots"
          + (", store_header.png, store_page.png" if kit["store_page"] else ", no store page capture"))
    print(f"  accent {kit['accent']}  subtitle: {kit['subtitle'] or '(none found)'}")


if __name__ == "__main__":
    main()
