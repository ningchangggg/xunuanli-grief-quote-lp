"""實拍動圖素材：阿寧 11/27 DJI 0157（2026 牛皮紙掀蓋盒＋2026 卡，NFC 開 2026 專屬頁）。裁 4:5、15fps、930 寬。
調色只動曝光（12/01 規則：不動色相飽和）。q_nfc 是四段硬切：靠近盒子跳通知 → 點通知 → 載入 → 卡片＋解讀。"""
import subprocess, os, shutil, sys, json
D = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1]
GR = "curves=all='0/0 0.6/0.71 1/1'"
# q_open：從盒蓋快打開（7.4）開始，拿卡出來那段放慢一點（12/07 阿寧）
# q_nfc：s07 實拍三步各 3 秒（45 格）：碰盒到跳通知／通知＋點下去／載入＋卡片與解讀，第四步「看更多指引」用模擬畫面
C = {'q_open': [(7.4, 9.6, 1.1, 1000), (9.6, 13.0, 0.9, 1000)],
     'q_flip': [(11.6, 22.8, 1.3, 820)],
     'q_nfc': [(48.0, 51.6, 1.2, 640), (51.6, 52.9, 1.0, 640), (61.1, 62.8, 1.0, 640), (64.2, 64.6, 1.0, 760), (66.9, 70.2, 1.269, 760)]}
for n in (sys.argv[2:] or C):
    od = f'{D}/gif/clips/{n}'; shutil.rmtree(od, ignore_errors=True); os.makedirs(od); tmp = f'{od}/_p'; os.makedirs(tmp)
    i = 0; segs = []
    for j, (t0, t1, sp, y) in enumerate(C[n]):
        subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t0), '-t', str(t1 - t0), '-i', SRC, '-vf',
                        f'setpts=PTS/{sp},fps=15,crop=1728:2146:0:{y},scale=930:1155:flags=lanczos,{GR},format=yuvj420p', '-q:v', '2', f'{tmp}/{j}_%03d.jpg'], check=True, stdin=subprocess.DEVNULL)
        for f in sorted(x for x in os.listdir(tmp) if x.startswith(f'{j}_')):
            i += 1; os.rename(f'{tmp}/{f}', f'{od}/{i:03d}.jpg')
        segs.append(i)
    json.dump(segs, open(f'{od}/segs.json', 'w')); shutil.rmtree(tmp); print(n, i, f'{i/15:.1f}s', segs)
