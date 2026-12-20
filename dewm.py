"""Crop the pollinations watermark strip off fallback images and drop their motion clips (the clip carries the mark)."""
import sys, os, glob
from PIL import Image
OK = {(1344, 768), (768, 1344)}
for ep in sys.argv[1:]:
    for f in glob.glob(f'/tmp/uwo/{ep}/img/*.webp'):
        im = Image.open(f)
        if im.size in OK: continue
        w, h = im.size; im.convert('RGB').crop((0, 0, w, int(h * 0.92))).save(f.replace('.webp', '.tmp.webp'), quality=95)
        os.replace(f.replace('.webp', '.tmp.webp'), f)
        m = f.replace('/img/', '/mot/').replace('.webp', '.mp4')
        if os.path.exists(m): os.rename(m, m + '.wm')
        print('fixed', f, (w, h))
