"""整理交付：說明圖（jpg＋GIF）、MP4、Shopify 英文檔名、單檔預覽 HTML（手機直接開）、整頁靜態、四欄總覽。用法：python3 deliver.py <輸出資料夾> <版名>"""
import os, sys, shutil, base64, io, subprocess
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); O = sys.argv[1]; VN = sys.argv[2]
# 第三個參數 w＝v6 起的加邊框版（widen.py 產出：sec_w、gif/enc_w、gif/secframes_w），預覽頁寬 760（桌機和 YouTube 同寬）
WV = len(sys.argv) > 3 and sys.argv[3] == 'w'; SEC_D = 'sec_w' if WV else 'sec'; ENC_D = 'gif/enc_w' if WV else 'gif/enc'; FR_D = 'gif/secframes_w' if WV else 'gif/secframes'; MAXW = 760 if WV else 432; DIRN = '說明圖_1260寬_加邊框' if WV else '說明圖_1080寬'
for s in (DIRN, '動圖_MP4備用', '_上傳Shopify_英文檔名'): os.makedirs(f'{O}/{s}', exist_ok=True)
SEC = [('s03', '03_誰適合', 'who', 0), ('s04', '04_數字列', 'numbers', 0), ('s05', '05_全50張輪播_GIF', 'all50', 1),
       ('s05a', '05a_掀開盒蓋抽一張_實拍_GIF', 'open', 1), ('s06', '06_正反面輪播_GIF', 'flip', 1),
       ('s07', '07_NFC實拍加延伸示範_GIF', 'nfc', 1), ('s08', '08_一張一張翻_實拍_GIF', 'share', 1),
       ('s09', '09_想說給誰聽_GIF', 'mood', 1), ('s10', '10_顧客回饋', 'reviews', 0), ('s11', '11_規格', 'specs', 0), ('s12', '12_收尾', 'end', 0)]
STILL = {'s05': '0001', 's05a': '0060', 's06': '0060', 's07': '0125', 's08': '0040', 's09': '0001'}
parts, ims = [], []
def vid(p):
    # 預覽嵌 GIF（＝上 Shopify 的同一張），不嵌 MP4：有些檢視器（App 檔案預覽、手機快速查看）不播 data: 影片會整段空白
    b = base64.b64encode(open(p, 'rb').read()).decode(); parts.append(f'<img src="data:image/gif;base64,{b}">')
def still(im):
    im = im.convert('RGB'); ims.append(im.resize((540, round(im.height * 540 / im.width)), Image.LANCZOS))
for sid, nm, en, k in SEC:
    no = nm.split('_')[0]
    if k == 1:
        g = f'{D}/{ENC_D}/{sid}'
        shutil.copy(g + '.gif', f'{O}/{DIRN}/{nm}.gif'); shutil.copy(g + '.mp4', f'{O}/動圖_MP4備用/{nm}.mp4')
        shutil.copy(g + '.gif', f'{O}/_上傳Shopify_英文檔名/grief-quote-lp-{VN}-{no}-{en}.gif')
        vid(g + '.gif'); still(Image.open(f'{D}/{FR_D}/{sid}/{STILL[sid]}.png'))
    else:
        im = Image.open(f'{D}/{SEC_D}/{sid}.png').convert('RGB'); im.save(f'{O}/{DIRN}/{nm}.jpg', quality=90)
        shutil.copy(f'{O}/{DIRN}/{nm}.jpg', f'{O}/_上傳Shopify_英文檔名/grief-quote-lp-{VN}-{no}-{en}.jpg')
        bio = io.BytesIO(); im.resize((864, round(im.height * 864 / im.width)), Image.LANCZOS).save(bio, 'JPEG', quality=85)
        parts.append(f'<img src="data:image/jpeg;base64,{base64.b64encode(bio.getvalue()).decode()}">'); still(im)
head = (f'<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>悲傷是愛的延續 落地頁 {VN}</title><style>body{{margin:0;background:#8a8580}}main{{max-width:{MAXW}px;margin:0 auto;background:#F6F1E8}}img,video{{display:block;width:100%}}</style><main>')
open(f'{O}/{VN}_整頁預覽_單檔整合.html', 'w', encoding='utf-8').write(head + ''.join(parts) + '</main>')
# index.html：直接引用說明圖資料夾（GitHub Pages 預覽用，不嵌 base64）
idx = [f'<img src="{DIRN}/{nm}.{"gif" if k == 1 else "jpg"}">' for sid, nm, en, k in SEC]
open(f'{O}/index.html', 'w', encoding='utf-8').write(head + '\n'.join(idx) + '</main>')
st = Image.new('RGB', (540, sum(i.height for i in ims))); y = 0
for i in ims: st.paste(i, (0, y)); y += i.height
st.save(f'{O}/{VN}_整頁預覽_靜態.jpg', quality=85)
h = -(-st.height // 4); ov = Image.new('RGB', (4 * 548, h), '#888')
for c in range(4): ov.paste(st.crop((0, c * h, 540, min(st.height, (c + 1) * h))), (c * 548, 0))
ov.save(f'{O}/_總覽四欄.jpg', quality=86)
print(st.size, {f: os.path.getsize(f'{O}/{f}') // 1024 for f in os.listdir(O) if os.path.isfile(f'{O}/{f}')})
for f in sorted(os.listdir(f'{O}/{DIRN}')): print(f, os.path.getsize(f'{O}/{DIRN}/{f}') // 1024, 'KB')
