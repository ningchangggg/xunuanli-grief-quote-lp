"""v6：每張說明圖左右各加 36px（432 寬版面的 CSS px）信紙邊框＋牛皮紙雙線框，讓整體不要太細長（桌機 760 寬、手機內容約 86%）。
邊框延伸用原圖最左／最右一欄像素（純信紙底含橫線），第一張 s03 頂端、最後一張 s12 底端收邊。
用法：python3 widen.py [sid ...]   靜態 → sec_w/，動圖畫格 → gif/secframes_w/ 再編 gif/enc_w/"""
import os, sys, subprocess
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__)); S = 2.5; M = round(36 * S)
PAPER = (246, 241, 232); K = (176, 132, 88)
LC = tuple(round(p + (k - p) * .72) for p, k in zip(PAPER, K))        # 牛皮紙線，72% 疊在信紙上
A, B = round(13 * S), round(17.5 * S)                                 # 外線、內線離外緣距離
TOP, BOT = {'s03'}, {'s12'}

def widen(im, top=False, bot=False):
    im = im.convert('RGB'); W, H = im.size; NW = W + 2 * M
    o = Image.new('RGB', (NW, H)); o.paste(im, (M, 0))
    o.paste(im.crop((1, 0, 2, H)).resize((M, H)), (0, 0)); o.paste(im.crop((W - 2, 0, W - 1, H)).resize((M, H)), (M + W, 0))
    d = ImageDraw.Draw(o)
    for off, wd in ((A, 3), (B, 2)):
        y0 = off if top else 0; y1 = H - 1 - off if bot else H - 1
        d.rectangle([off, y0, off + wd - 1, y1], fill=LC); d.rectangle([NW - off - wd, y0, NW - off - 1, y1], fill=LC)
        if top: d.rectangle([off, off, NW - off - 1, off + wd - 1], fill=LC)
        if bot: d.rectangle([off, H - off - wd, NW - off - 1, H - off - 1], fill=LC)
    return o

def frames(sid):
    src = f'{D}/gif/secframes/{sid}'; dst = f'{D}/gif/secframes_w/{sid}'; os.makedirs(dst, exist_ok=True)
    seen = {}
    for f in sorted(x for x in os.listdir(src) if x.endswith('.png')):
        ino = os.stat(f'{src}/{f}').st_ino; out = f'{dst}/{f}'
        if os.path.exists(out): os.remove(out)
        if ino in seen: os.link(seen[ino], out); continue
        widen(Image.open(f'{src}/{f}'), sid in TOP, sid in BOT).save(out, compress_level=1); seen[ino] = out

GIF = {'s05': (10, None, '', 200, 'full', 3), 's06': (10, None, '', 200, 'full', 3), 's09': (10, None, '', 200, 'full', 3),
       's07': (15, 7, 'hqdn3d=5:4:12:10,', 160, 'diff', 5), 's05a': (15, 7, 'hqdn3d=5:4:12:10,', 160, 'diff', 5), 's08': (15, 7, 'hqdn3d=5:4:12:10,', 160, 'diff', 5)}
def enc(sid):
    fps, gf, dn, col, sm, bs = GIF[sid]; os.makedirs(f'{D}/gif/enc_w', exist_ok=True)
    src = ['-framerate', str(fps), '-i', f'{D}/gif/secframes_w/{sid}/%04d.png']
    gw = round(600 * (1080 + 2 * M) / 1080)
    vf = f'crop=iw:ih-4:0:0,{"fps=%d," % gf if gf else ""}scale={gw}:-1:flags=lanczos,{dn}split[a][b];[a]palettegen=max_colors={col}:stats_mode={sm}[p];[b][p]paletteuse=dither=bayer:bayer_scale={bs}:diff_mode=rectangle'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *src, '-vf', vf, f'{D}/gif/enc_w/{sid}.gif'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *src, '-vf', 'crop=iw:trunc((ih-4)/2)*2:0:0,format=yuv420p', '-c:v', 'libx264', '-crf', '20', '-movflags', '+faststart', f'{D}/gif/enc_w/{sid}.mp4'], check=True)
    print(sid, os.path.getsize(f'{D}/gif/enc_w/{sid}.gif') // 1024, 'KB gif', gw, 'w', flush=True)

if __name__ == '__main__':
    sel = sys.argv[1:] or ['s03', 's04', 's10', 's11', 's12', 's05', 's05a', 's06', 's07', 's08', 's09']
    os.makedirs(f'{D}/sec_w', exist_ok=True)
    for sid in sel:
        if sid in GIF: frames(sid); enc(sid)
        else: widen(Image.open(f'{D}/sec/{sid}.png'), sid in TOP, sid in BOT).save(f'{D}/sec_w/{sid}.png'); print(sid, 'static ok', flush=True)
