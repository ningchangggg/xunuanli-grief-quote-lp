"""實拍三段重新壓 GIF：7fps、去噪加強、色數 160，讓單張 ≤ 約 6 MB（MP4 不動）。用法：python3 reenc.py s05a s07 s08"""
import subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__))
for k in sys.argv[1:]:
    src = ['-framerate', '15', '-i', f'{D}/gif/secframes/{k}/%04d.png']
    vf = ('crop=iw:ih-4:0:0,fps=7,scale=600:-1:flags=lanczos,hqdn3d=5:4:12:10,split[a][b];'
          '[a]palettegen=max_colors=160:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *src, '-vf', vf, f'{D}/gif/enc/{k}.gif'], check=True)
    print(k, os.path.getsize(f'{D}/gif/enc/{k}.gif') // 1024, 'KB')
