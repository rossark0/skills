"""Check the built page: python3 shot.py PAGE.html OUTDIR

Screenshots at 1100px and 390px (sliced into 1800px pages), every tab panel, and every SVG
figure. Prints elements that overflow the viewport outside a .scroll container. Look at all of them.
"""
import asyncio, os, sys
from urllib.parse import quote
from playwright.async_api import async_playwright


async def main(page, out):
    os.makedirs(out, exist_ok=True)
    url = 'file://' + quote(os.path.abspath(page))
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for w in (1100, 390):
            pg = await b.new_page(viewport={'width': w, 'height': 900})
            await pg.goto(url)
            await pg.wait_for_timeout(400)
            bad = await pg.evaluate("[...document.querySelectorAll('.wrap *')].filter(e=>e.getBoundingClientRect().right>document.documentElement.clientWidth+1&&!e.closest('.scroll')).slice(0,10).map(e=>e.tagName+'.'+e.className+': '+e.textContent.slice(0,40))")
            print(w, 'overflow:', bad or 'none')
            h = await pg.evaluate('document.body.scrollHeight')
            for i in range(0, h, 1800):
                await pg.screenshot(path=f'{out}/w{w}_{i//1800:02d}.png', full_page=True,
                                    clip={'x': 0, 'y': i, 'width': w, 'height': min(1800, h - i)})
            if w == 1100:
                for t in await pg.query_selector_all('button.tab'):
                    pid = await t.get_attribute('data-p')
                    await t.click()
                    el = await pg.query_selector(f'#{pid}')
                    await el.screenshot(path=f'{out}/tab_{pid}.png')
                for k, el in enumerate(await pg.query_selector_all('.fig svg, .chart svg')):
                    await el.screenshot(path=f'{out}/svg_{k}.png')
        await b.close()

asyncio.run(main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'shots'))
