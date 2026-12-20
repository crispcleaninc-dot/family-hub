"""Contact sheet for checking an episode: for every shot, the picture and frames at 25/60/95% of its motion clip. usage: python3 motsheet.py ep out.jpg"""
import sys, os, subprocess
from PIL import Image, ImageDraw
ep, out = sys.argv[1], sys.argv[2]; B = f'/tmp/uwo/{ep}'
shots = sorted(f[:-5] for f in os.listdir(f'{B}/img') if f.endswith('.webp'))
th = 220; rows = []
for s in shots:
    ims = [Image.open(f'{B}/img/{s}.webp').convert('RGB')]
    m = f'{B}/mot/{s}.mp4'
    if os.path.exists(m) and os.path.getsize(m) > 50000:
        d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', m]))
        for f in (0.25, 0.6, 0.95):
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{d * f:.2f}', '-i', m, '-frames:v', '1', '/tmp/_ms.png']); ims.append(Image.open('/tmp/_ms.png').convert('RGB'))
    for im in ims: im.thumbnail((th * 2, th))
    rows.append((s, ims))
W = max(sum(i.width + 6 for i in r[1]) for r in rows) + 90; S = Image.new('RGB', (W, len(rows) * (th + 6)), 'white'); d = ImageDraw.Draw(S)
for k, (s, ims) in enumerate(rows):
    d.text((4, k * (th + 6) + 4), s, fill=(0, 0, 0)); x = 90
    for im in ims: S.paste(im, (x, k * (th + 6))); x += im.width + 6
S.save(out, quality=80); print(out, len(rows))
