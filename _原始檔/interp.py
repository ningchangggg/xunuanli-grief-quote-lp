import asyncio, sys, json
from playwright.async_api import async_playwright
UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1'
async def main(out):
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome')
        ctx = await b.new_context(user_agent=UA, viewport={'width': 393, 'height': 852}, device_scale_factor=3, is_mobile=True, has_touch=True)
        pg = await ctx.new_page(); await pg.goto('https://app.daily-quotes-calendar.com/exclusive/quotes-card', wait_until='networkidle'); await pg.wait_for_timeout(2000)
        d = await pg.evaluate('''()=>{const o={};document.querySelectorAll('img[src*="card-front"]').forEach(i=>{const n=+i.src.match(/card-front-(\\d+)/)[1];let e=i.parentElement;const t=[...e.querySelectorAll('p,div')].map(x=>x.childElementCount===0?x.textContent.trim():'').filter(x=>x.length>40);if(!o[n]&&t.length)o[n]=t[0]});return o}''')
        json.dump(d, open(f'{out}/interp_2026.json','w'), ensure_ascii=False, indent=1); print('interp', len(d))
        # 點「看更多指引」看會開什麼
        btn = pg.get_by_text('看更多指引').first
        try:
            await btn.click(timeout=4000); await pg.wait_for_timeout(1500)
            await pg.screenshot(path=f'{out}/excl_more.png'); print('url after', pg.url)
            print((await pg.evaluate('document.body.innerText'))[:600])
        except Exception as e: print('click fail', e)
        await b.close()
asyncio.run(main(sys.argv[1]))
