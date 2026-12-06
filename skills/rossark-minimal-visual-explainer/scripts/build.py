"""Embed Geist (400 + 500) into an explainer page and screenshot it for review.
Usage: python3 build.py page.src.html page.html
Needs: npm (to fetch the `geist` package) and playwright with chromium for screenshots."""
import base64, glob, os, subprocess, sys, tempfile

src, out = sys.argv[1], sys.argv[2]
tmp = tempfile.mkdtemp()
subprocess.run(["npm", "pack", "geist@latest"], cwd=tmp, check=True, capture_output=True)
subprocess.run("tar -xzf geist-*.tgz", cwd=tmp, shell=True, check=True)
fonts = os.path.join(tmp, "package/dist/fonts/geist-sans")
html = open(src).read()
for weight, name in [("400", "Geist-Regular"), ("500", "Geist-Medium")]:
    data = base64.b64encode(open(os.path.join(fonts, name + ".woff2"), "rb").read()).decode()
    html = html.replace("__GEIST_%s__" % weight, data)
assert "__GEIST" not in html, "font placeholder left"
open(out, "w").write(html)

try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w, name in [(1100, "desktop"), (390, "mobile")]:
            pg = b.new_page(viewport={"width": w, "height": 900})
            pg.goto("file://" + os.path.abspath(out)); pg.wait_for_timeout(400)
            pg.screenshot(path=out.replace(".html", "-%s.png" % name), full_page=True)
        b.close()
    print("built", out, "+ desktop/mobile screenshots")
except ImportError:
    print("built", out, "(install playwright to get review screenshots)")
