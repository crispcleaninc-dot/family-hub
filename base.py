import json, os, subprocess, sys, datetime as dt, textwrap
from PIL import ImageFilter, Image, ImageDraw, ImageFont
LANG = sys.argv[1]; DAY = dt.date.fromisoformat(sys.argv[2]); CC = sys.argv[3]; FH = 'https://raw.githubusercontent.com/crispcleaninc-dot/family-hub/'
W, H, FPS = 1280, 720, 30; WD = 'work'; os.makedirs(WD, exist_ok=True)
FONT = 'fonts/'
PL, CR, GD, INK = (61, 43, 86), (245, 239, 228), (184, 147, 74), (40, 32, 48)
_FC = {}
def F(n, s, wt=None):
    k = (n, s, wt)
    if k in _FC: return _FC[k]
    f = ImageFont.truetype(FONT + n, s)
    try: f.set_variation_by_axes([wt or (600 if 'sans' in n else 600)])
    except Exception: pass
    _FC[k] = f; return f
def run(c): subprocess.run(c, check=True)
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode())
VENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24', '-maxrate', '3M', '-bufsize', '6M', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-g', str(FPS * 2)]
AENC = ['-c:a', 'aac', '-b:a', '128k', '-ar', '48000', '-ac', '2']
def wrap(d, t, f, w):
    out, line = [], ''
    for word in t.split():
        test = (line + ' ' + word).strip()
        if d.textlength(test, font=f) <= w: line = test
        else: out.append(line); line = word
    if line: out.append(line)
    return out
def block(d, y, t, f, fill, w=1080, x=None, gap=8):
    for ln in wrap(d, t, f, w):
        tw = d.textlength(ln, font=f); d.text(((W - tw) / 2 if x is None else x, y), ln, font=f, fill=fill); y += f.size + gap
    return y
import glob, hashlib
PSETS = json.load(open('photosets.json')); RSETS = json.load(open('reel_sets.json'))
ALLP = sorted(set(p for v in PSETS.values() for p in v))
def photo_path(pid):
    p = os.path.join('photos', pid + '.jpg'); return p if os.path.exists(p) and os.path.getsize(p) > 5000 else None
def bgpic(key, reel=None):
    p = None
    if reel is not None:
        st = PSETS.get(RSETS[reel] if reel < len(RSETS) else 'creation') or PSETS['creation']
        for k in range(len(st)):
            p = photo_path(st[(reel + k) % len(st)])
            if p: break
    if not p:
        ok = [q for q in (photo_path(x) for x in ALLP) if q]
        if ok: p = ok[int(hashlib.md5(str(key).encode()).hexdigest(), 16) % len(ok)]
    if not p: return Image.new('RGB', (W, H), PL)
    im = Image.open(p).convert('RGB'); iw, ih = im.size; sc = max(W / iw, H / ih)
    im = im.resize((int(iw * sc) + 1, int(ih * sc) + 1)); x = (im.width - W) // 2; y = (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))
GRAD = Image.new('RGBA', (W, H), (0, 0, 0, 0)); _g = ImageDraw.Draw(GRAD)
for _x in range(W): _g.line([(_x, 0), (_x, H)], fill=(20, 12, 36, int(225 * max(0.0, 1 - _x / (W * 0.8)) ** 1.1)))
_b = Image.new('RGBA', (W, H), (0, 0, 0, 0)); _bd = ImageDraw.Draw(_b)
for _y in range(H - 200, H): _bd.line([(0, _y), (W, _y)], fill=(20, 12, 36, int(150 * (_y - H + 200) / 200)))
GRAD = Image.alpha_composite(GRAD, _b)
def stext(d, xy, t, f, fill):
    x, y = xy
    for dx, dy in ((2, 2), (1, 1)): d.text((x + dx, y + dy), t, font=f, fill=(0, 0, 0))
    d.text((x, y), t, font=f, fill=fill)
def sblock(d, y, t, f, fill, w=1080, gap=8):
    for ln in wrap(d, t, f, w):
        tw = d.textlength(ln, font=f); stext(d, ((W - tw) / 2, y), ln, f, fill); y += f.size + gap
    return y
def title_card(path, top, big, sub=''):
    im = Image.new('RGB', (W, H), PL); d = ImageDraw.Draw(im)
    y = block(d, 210, top.upper(), F('sans.ttf', 30), GD); y = block(d, y + 20, big, F('serif.ttf', 74), CR, 1100)
    if sub: block(d, y + 24, sub, F('sans.ttf', 30), CR, 1050)
    im.save(path)
def still(png, secs, out, audio=None, delay=0.8):
    a = ['-i', audio] if audio else ['-f', 'lavfi', '-t', str(secs), '-i', 'anullsrc=r=48000:cl=stereo']
    af = ['-af', 'adelay=%d|%d,apad,aresample=48000' % (delay * 1000, delay * 1000)] if audio else []
    run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-t', str(secs), '-i', png, *a, *af, '-t', str(secs), '-tune', 'stillimage', *VENC, *AENC, '-shortest', out])
def norm(src, out):
    fc = ("[0:v]split[a][b];[a]scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,boxblur=24:2,eq=brightness=-0.08[bg];"
          "[b]scale=%d:%d:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,fps=%d,format=yuv420p[v];"
          "[0:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a2]" % (W, H, W, H, W, H, FPS))
    run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-filter_complex', fc, '-map', '[v]', '-map', '[a2]', *VENC, *AENC, out])
def fetch(ref):
    br, p = ref.split(':', 1); out = os.path.join(WD, 'src_' + p.replace('/', '_'))
    if not os.path.exists(out): run(['curl', '-sfL', '-o', out, FH + br + '/' + p])
    return out
def concat(parts, out):
    lst = out + '.txt'; open(lst, 'w').write(''.join("file '%s'\n" % os.path.abspath(p) for p in parts))
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out])
# ---- Wisdom Reels blocks
