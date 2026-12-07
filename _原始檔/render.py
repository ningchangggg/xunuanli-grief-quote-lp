"""逐格錄製動圖區塊 → GIF（600 寬）＋ MP4（1080 寬）。
s05 全 50 張輪播（每張 0.7 秒）、s06 正反面 8 張、s09 四種對象輪流、s07 NFC 動態（F07，12.4 秒）、
s05a／s07b／s08 實拍（gif/clips）。用法：python3 render.py s05 s06 s07 s09 s05a s07b s08"""
import asyncio, os, sys, shutil, subprocess, json
from playwright.async_api import async_playwright
from keys import KEY, MOOD, brk, brk5
D = os.path.dirname(os.path.abspath(__file__))
FLIP = [28, 4, 41, 30, 16, 25]   # 6 張，每張 1 中文→2 英文→翻面→3 卡背→4 圓角，各 0.8 秒（12/07 阿寧：四個步驟秒數要一樣長）
SET = r'''async ([k,a])=>{const L=async(e,u)=>{e.src=u;await e.decode()},p=n=>String(n).padStart(2,'0');const s=document.getElementById(k);
 if(k==='s05'){const[n,key]=a;await L(s.querySelector('.mn'),`img/front/${p(n)}.png`);await L(s.querySelector('.pv'),`img/front/${p((n+48)%50+1)}.png`);await L(s.querySelector('.nx'),`img/front/${p(n%50+1)}.png`);
  s.querySelector('.cnt b').textContent=p(n);const kl=s.querySelector('.kl');kl.innerHTML=key;s.querySelector('.pb i').style.width=(n/50*100)+'%'}
 if(k==='s06'){const[n,key,side,sx,hl]=a;const im=s.querySelector('.pim2');await L(im,`img/${side}/${p(n)}.png`);im.style.transform=`scaleX(${sx})`;s.querySelector('.cap small').textContent='NO.'+p(n);s.querySelector('.cap span').textContent=key;
  const t=s.querySelector('.side');t.textContent=side==='front'?'正面｜中英雙語語錄':'背面｜一整幅攝影';t.className='side'+(side==='back'?' bk':'');
  s.querySelectorAll('.lg div').forEach(d=>{d.className=d.dataset.k===hl?'':'off'})}
 if(k==='s09'){const ms=s.querySelectorAll('.md');for(let i=0;i<4;i++){await L(ms[i].querySelector('img'),`img/front/${p(a[i][0])}.png`);ms[i].querySelector('.kk').innerHTML='<span>'+a[i][1]+'</span>';ms[i].querySelector('.dt').textContent='NO.'+p(a[i][0])}}
 await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))}'''


def states(k):
    if k == 's05': return [((n, brk5(n)), 7) for n in range(1, 51)]                 # 每張 0.7 秒，35 秒一輪
    if k == 's06':
        o = []
        for n in FLIP:
            o += [((n, KEY[n], 'front', 1, '1'), 8), ((n, KEY[n], 'front', 1, '2'), 7), ((n, KEY[n], 'front', .45, '2'), 1),
                  ((n, KEY[n], 'back', .45, '3'), 1), ((n, KEY[n], 'back', 1, '3'), 7), ((n, KEY[n], 'back', 1, '4'), 8)]
        return o
    g = [m[2] for m in MOOD]; cur = [x[0] for x in g]; o = []                       # 四格錯開換：每 0.4 秒換一格，每張停 1.6 秒
    for step in range(4):
        for c in range(4):
            cur[c] = g[c][(step + 1) % 4]
            o.append((tuple((n, brk(n)) for n in cur), 4))
    return o

def enc(k, fps, col=200, gif_fps=None, dn=''):
    src = ['-framerate', str(fps), '-i', f'{D}/gif/secframes/{k}/%04d.png']; os.makedirs(f'{D}/gif/enc', exist_ok=True)
    vf = f'crop=iw:ih-4:0:0,{"fps=%d," % gif_fps if gif_fps else ""}scale=600:-1:flags=lanczos,{dn}split[a][b];[a]palettegen=max_colors={col}:stats_mode=full[p];[b][p]paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *src, '-vf', vf, f'{D}/gif/enc/{k}.gif'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *src, '-vf', 'crop=iw:ih-4:0:0,scale=1080:-2:flags=lanczos,format=yuv420p', '-c:v', 'libx264', '-crf', '20', '-movflags', '+faststart', f'{D}/gif/enc/{k}.mp4'], check=True)
    print(k, os.path.getsize(f'{D}/gif/enc/{k}.gif') // 1024, 'KB gif', os.path.getsize(f'{D}/gif/enc/{k}.mp4') // 1024, 'KB mp4', flush=True)

async def main():
    sel = sys.argv[1:] or ['s05', 's06', 's07', 's09', 's05a', 's08']
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome'); pg = await b.new_page(viewport={'width': 432, 'height': 900}, device_scale_factor=2.5)
        await pg.add_init_script('window.__REC=1')
        await pg.goto('file://' + D + '/page.html'); await pg.wait_for_timeout(900); await pg.evaluate('document.fonts.ready')
        for k in sel:
            od = f'{D}/gif/secframes/{k}'; shutil.rmtree(od, ignore_errors=True); os.makedirs(od); i = 0; loc = pg.locator('#' + k)
            if k in ('s05', 's06', 's09'):
                for a, rep in states(k):
                    await pg.evaluate(SET, [k, a]); i += 1; f0 = f'{od}/{i:04d}.png'; await loc.screenshot(path=f0)
                    for _ in range(rep - 1): i += 1; os.link(f0, f'{od}/{i:04d}.png')
                enc(k, 10, 200)
            elif k == 's07':
                # 1–3 步實拍（q_nfc，各約 3 秒），第 4 步「看更多指引」淡入模擬手機畫面 3 秒，最後 0.4 秒淡回第一格接循環
                cd = f'{D}/gif/clips/q_nfc'; fs = sorted(x for x in os.listdir(cd) if x.endswith('.jpg')); sg = json.load(open(f'{cd}/segs.json'))
                PL = {1: '手機碰一下收藏盒', 2: '跳出通知，點一下', 3: '今天的語錄＋延伸解讀', 4: '看更多指引：感情、事業⋯'}
                RL = '''async([u,op,n,txt,ft])=>{const R=document.getElementById('nfc'),l=R.querySelector('.rl');if(u){const im=new Image();im.src=u;await im.decode();l.style.backgroundImage=`url(${u})`}
                  l.style.opacity=op;window.__PILL=[n,txt];F07(ft);await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))}'''
                for j, f in enumerate(fs):
                    stp = 1 if j < sg[0] else 2 if j < sg[2] else 3
                    await pg.evaluate(RL, [f'gif/clips/q_nfc/{f}', 1, stp, PL[stp], 7.7]); i += 1; await loc.screenshot(path=f'{od}/{i:04d}.png')
                def ft(u):  # 第 4 步本地秒數 → F07 時間
                    if u < .35: return 7.7
                    if u < .8: return 7.75 + (u - .35)
                    if u < 1.2: return 8.2 + (u - .8)
                    return 8.7 + (u - 1.2) * 2.5 / 1.8
                for j in range(45):
                    u = j / 15; await pg.evaluate(RL, [None, max(0, 1 - u / .35), 4, PL[4], ft(u)]); i += 1; await loc.screenshot(path=f'{od}/{i:04d}.png')
                for j in range(6):
                    await pg.evaluate(RL, [f'gif/clips/q_nfc/{fs[0]}', (j + 1) / 6, 4 if j < 5 else 1, PL[4] if j < 5 else PL[1], 11.2]); i += 1; await loc.screenshot(path=f'{od}/{i:04d}.png')
                enc(k, 15, 200, 10, 'hqdn3d=3:2:8:6,')
            else:
                c = await pg.evaluate('s=>document.querySelector(`#${s} [data-clip]`).dataset.clip', k); fs = sorted(x for x in os.listdir(f'{D}/gif/clips/{c}') if x.endswith('.jpg'))
                for f in fs:
                    await pg.evaluate('''async([s,u])=>{const im=new Image();im.src=u;await im.decode();document.querySelector(`#${s} [data-clip]`).style.backgroundImage=`url(${u})`;await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))}''', [k, f'gif/clips/{c}/{f}'])
                    i += 1; await loc.screenshot(path=f'{od}/{i:04d}.png')
                enc(k, 15, 256, 10, 'hqdn3d=3:2:8:6,')
            print(k, '畫格', i, flush=True)
        await b.close()
asyncio.run(main())
