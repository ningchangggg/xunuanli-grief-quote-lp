"""抓語錄卡專屬內容頁 2026 版（不帶參數，牛皮紙盒 NFC 開的頁）50 張卡面全文、正面原圖、背面原圖（若有）。"""
import asyncio, base64, json, pathlib, sys
from playwright.async_api import async_playwright
D = pathlib.Path(sys.argv[1])
URL = 'https://app.daily-quotes-calendar.com/exclusive/quotes-card'
UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1'
JS = '''async u=>{const r=await fetch(u);if(!r.ok||!(r.headers.get('content-type')||'').startsWith('image'))return null;const a=new Uint8Array(await r.arrayBuffer());let s='';for(let i=0;i<a.length;i+=8192)s+=String.fromCharCode(...a.subarray(i,i+8192));return btoa(s)}'''
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome')
        ctx = await b.new_context(user_agent=UA, viewport={'width': 430, 'height': 900})
        pg = await ctx.new_page(); await pg.goto(URL, wait_until='networkidle'); await pg.wait_for_timeout(2000)
        items = await pg.evaluate('''()=>{const s={},o=[];for(const i of document.querySelectorAll('img')){const u=i.getAttribute('src')||'';const m=u.match(/quotes-card\\/card-front-(\\d+)/);if(!m)continue;const n=+m[1];if(s[n])continue;s[n]=1;o.push([n,i.alt||'',u])}return o.sort((a,b)=>a[0]-b[0])}''')
        json.dump({str(n): a for n, a, _ in items}, open(D/'quotes_2026.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('front urls sample', items[0][2] if items else None, len(items))
        nf = nb = 0
        for n, _, u in items:
            r = await pg.evaluate(JS, f'/images/quotes-card/card-front-{n}.png')
            if r: (D/'front'/f'card_{n:02d}.png').write_bytes(base64.b64decode(r)); nf += 1
            r = await pg.evaluate(JS, f'/images/quotes-card/card-back-{n}.png')
            if r: (D/'back'/f'card_{n:02d}.png').write_bytes(base64.b64decode(r)); nb += 1
        print('front', nf, 'back', nb); await b.close()
asyncio.run(main())
