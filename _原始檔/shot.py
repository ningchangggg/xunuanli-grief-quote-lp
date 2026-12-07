"""各 section 截圖（2.5 倍＝1080 寬）。s07 NFC 動畫用 --t 指定秒數（預設 6）。"""
import asyncio, os, sys
from playwright.async_api import async_playwright
D = os.path.dirname(os.path.abspath(__file__))
async def main():
    ts = [float(a[4:]) for a in sys.argv[1:] if a.startswith('--t=')] or [6.0]
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome')
        pg = await b.new_page(viewport={'width': 432, 'height': 900}, device_scale_factor=2.5)
        await pg.add_init_script('window.__REC=1')
        await pg.goto('file://' + D + '/page.html'); await pg.wait_for_timeout(900); await pg.evaluate('document.fonts.ready')
        os.makedirs(D + '/sec', exist_ok=True)
        ids = await pg.eval_on_selector_all('section', 'e=>e.map(x=>x.id)')
        for i in ids:
            if i == 's07':
                for t in ts:
                    await pg.evaluate(f'F07({t})'); await pg.locator('#s07').screenshot(path=f'{D}/sec/s07_{t:04.1f}.png')
                await pg.evaluate('F07(6)')
            await pg.locator('#' + i).screenshot(path=f'{D}/sec/{i}.png')
        print(ids, await pg.evaluate('document.body.scrollHeight'))
        await b.close()
asyncio.run(main())
