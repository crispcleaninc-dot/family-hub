"""New animated intro (Week 6+ free upgrade). usage: python3 intro.py <ep> <out.mp4> [LG]
Background = episode still with slow push-in; logo slams in with glow + light sweep;
episode title rises in gold; season/episode chip pops; 4 s total, 30 fps, 1080x1920."""
import sys, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, '/home/claude/war')
from ser_eps import E as SE
import ser_eps2, ser_eps3, ser_eps4, ser_eps5, ser_eps6, ser_eps7, wwm_eps, cts_eps
import importlib
WE = {}
for m in ('war_eps', 'war_eps2', 'war_eps3', 'war_eps4', 'war_eps5', 'war_eps6', 'war_eps7'):
    try: WE.update(importlib.import_module(m).E)
    except Exception: pass
F = __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'fonts') + '/'
DECO = F + 'CinzelDecorative-Black.ttf'; CIN = F + 'Cinzel.ttf'; PLAY = F + 'Playfair.ttf'
BANG = F + 'Bangers-Regular.ttf'; BEBAS = F + 'BebasNeue-Regular.ttf'
POP = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
SW, SH, FPS, DUR = 1080, 1920, 30, float(__import__('os').environ.get('DUR', '4.0'))
ep = sys.argv[1]; out = sys.argv[2]; LG = sys.argv[3] if len(sys.argv) > 3 else 'en'
S = SE.get(ep) or WE[ep]; ser = S.get('series', 'uw' if ep.startswith('uw') else ep[:3])
g = int(''.join(c for c in ep if c.isdigit())); n = g; li = {'en': 0, 'fr': 1, 'es': 2}[LG]
if ser in ('wwm', 'mtx', 'cts'): g = n = S['n']
if ser == 'uw':
    title = S['title'][0] if LG == 'en' else S.get('fr_es_title', (S['title'][0],) * 2)[li - 1]
    title = ' '.join(w.capitalize() if w.isupper() else w for w in title.split())
else:
    title = S['title'][li]
if ser == 'uw': SW, SH = 1920, 1080
shots = list(S['shots']); bgshot = shots[1] if ser == 'com' and len(shots) > 1 else shots[0]

def font(p, s, w=None):
    f = ImageFont.truetype(p, s)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f

def text_layer(txt, f, grad, stroke=0, stroke_col=(0, 0, 0), maxw=1000, spacing=0):
    """RGBA layer of text filled with a vertical gradient (list of RGB stops)."""
    d0 = ImageDraw.Draw(Image.new('L', (1, 1)))
    while d0.textlength(txt, font=f) + spacing * len(txt) > maxw and f.size > 30:
        f = f.font_variant(size=f.size - 4)
    bb = d0.textbbox((0, 0), txt, font=f, stroke_width=stroke)
    w = int(sum(d0.textlength(c, font=f) for c in txt) + spacing * len(txt) + 2 * stroke + 80); h = bb[3] - bb[1] + 40
    m = Image.new('L', (w, h)); dm = ImageDraw.Draw(m)
    sm = Image.new('L', (w, h)); ds = ImageDraw.Draw(sm)
    x = 40 + stroke
    for ch in txt:
        dm.text((x, 20 - bb[1]), ch, font=f, fill=255)
        if stroke: ds.text((x, 20 - bb[1]), ch, font=f, fill=255, stroke_width=stroke)
        x += d0.textlength(ch, font=f) + spacing
    g = np.zeros((h, w, 3), np.float32); ys = np.linspace(0, 1, h)
    stops = np.linspace(0, 1, len(grad))
    for c in range(3): g[:, :, c] = np.interp(ys, stops, [s[c] for s in grad])[:, None]
    rgba = np.zeros((h, w, 4), np.uint8)
    if stroke:
        rgba[..., :3] = stroke_col; rgba[..., 3] = np.array(sm)
    a = np.array(m).astype(np.float32) / 255
    rgba[..., :3] = (rgba[..., :3] * (1 - a[..., None]) + g * a[..., None]).astype(np.uint8)
    rgba[..., 3] = np.maximum(rgba[..., 3], np.array(m))
    return Image.fromarray(rgba)

def glow(layer, col, rad=44, strength=1.0):
    pad = 90; big = Image.new('RGBA', (layer.width + 2 * pad, layer.height + 2 * pad)); big.alpha_composite(layer, (pad, pad)); layer = big
    a = layer.split()[3]; small = a.resize((a.width // 4, a.height // 4)).filter(ImageFilter.GaussianBlur(rad / 4))
    a2 = small.resize(a.size, Image.BILINEAR).point(lambda v: min(255, int(v * strength)))
    g = Image.new('RGBA', layer.size, col + (0,)); g.putalpha(a2); return g

# ---- series look
if ser == 'uw':
    logo = [('THE UNSEEN', font(DECO, 92), [(235, 240, 255), (150, 165, 190)], 0),
            ('WAR', font(DECO, 210), [(255, 255, 255), (170, 185, 215), (90, 105, 140)], 8)]
    gcol = (90, 150, 255); tag = 'Ephesians 6:12'; accent = (120, 175, 255); tint = (10, 16, 34)
elif ser == 'hed':
    logo = [('THE BROKEN', font(CIN, 96, 900), [(255, 236, 190), (214, 160, 80)], 6),
            ('HEDGE', font(CIN, 200, 900), [(255, 240, 200), (226, 170, 80), (150, 90, 30)], 10)]
    gcol = (255, 120, 30); tag = 'Cry out for mercy'; accent = (255, 190, 100); tint = (26, 12, 6)
elif ser == 'wwm':
    logo = [('WAIT, WHAT', font(CIN, 120, 900), [(255, 240, 200), (226, 180, 90)], 6),
            ('DOES THAT MEAN?', font(CIN, 104, 900), [(255, 236, 190), (214, 160, 80), (150, 100, 40)], 6)]
    gcol = (255, 170, 60); tag = 'Hard sayings of the Bible, explained'; accent = (245, 200, 110); tint = (20, 12, 6)
elif ser == 'mtx':
    logo = [('ALL THAT OPENETH', font(CIN, 100, 900), [(255, 240, 200), (226, 180, 90)], 6),
            ('THE MATRIX', font(CIN, 150, 900), [(255, 236, 190), (214, 160, 80), (150, 100, 40)], 8)]
    gcol = (200, 40, 40); tag = 'The firstborn belong to God'; accent = (235, 120, 90); tint = (22, 8, 6)
elif ser == 'cts':
    logo = [('CALLED', font(CIN, 150, 900), [(255, 240, 200), (226, 180, 90)], 8),
            ('TO SERVE', font(CIN, 130, 900), [(255, 236, 190), (214, 160, 80), (150, 100, 40)], 8)]
    gcol = (255, 190, 80); tag = 'What the church was called to be'; accent = (245, 205, 120); tint = (16, 12, 8)
else:
    logo = [('AUNTIE BISI', font(BANG, 190), [(255, 228, 90), (255, 140, 20)], 6),
            ('THE DEVIL', font(BANG, 170), [(255, 110, 90), (200, 20, 20)], 6)]
    gcol = (255, 80, 0); tag = None; accent = (255, 210, 80); tint = (20, 8, 4)

# ---- static layers
L = [(text_layer(t, f, g, stroke=6, stroke_col=(10, 8, 12), spacing=sp, maxw=940), sp) for t, f, g, sp in logo]
logo_w = max(l.width for l, _ in L); gap = -18
if ser == 'com':
    vs = Image.new('RGBA', (170, 170)); dv = ImageDraw.Draw(vs)
    dv.ellipse((6, 6, 164, 164), fill=(230, 30, 30), outline=(255, 230, 120), width=8)
    fvs = font(BANG, 96); w = dv.textlength('VS', font=fvs); dv.text(((170 - w) / 2, 28), 'VS', font=fvs, fill=(255, 255, 255))
    parts = [L[0][0], vs, L[1][0]]; gap = -10
else:
    parts = [l for l, _ in L]
logo_h = sum(p.height for p in parts) + gap * (len(parts) - 1)
LOGO = Image.new('RGBA', (max(p.width for p in parts), logo_h))
y = 0
for p in parts: LOGO.alpha_composite(p, ((LOGO.width - p.width) // 2, y)); y += p.height + gap
if SW > SH:  # landscape (The Unseen War): smaller logo so the whole card fits 1080 high
    LOGO = LOGO.resize((int(LOGO.width * 0.62), int(LOGO.height * 0.62)), Image.LANCZOS)
LOGOG = glow(LOGO, gcol)
TT = text_layer(title.upper() if ser == 'com' else title, font(PLAY if ser != 'com' else BANG, 92, 800),
                [(255, 246, 214), (240, 196, 110), (190, 130, 50)] if ser != 'com' else [(255, 255, 255), (255, 220, 120)],
                stroke=5, stroke_col=(12, 8, 4), maxw=960)
se = (g - 1) // 7 + 1; en_ = (g - 1) % 7 + 1
chip_txt = {'en': f'SEASON {se}  •  EPISODE {en_}', 'fr': f'SAISON {se}  •  ÉPISODE {en_}', 'es': f'TEMPORADA {se}  •  EPISODIO {en_}'}[LG]
if ser in ('com', 'wwm', 'mtx', 'cts'): chip_txt = {'en': f'EPISODE {n}', 'fr': f'ÉPISODE {n}', 'es': f'EPISODIO {n}'}[LG]
fc = font(BEBAS, 64); dd = ImageDraw.Draw(Image.new('L', (1, 1))); cw = int(dd.textlength(chip_txt, font=fc)) + 80
CHIP = Image.new('RGBA', (cw, 96)); dc = ImageDraw.Draw(CHIP)
dc.rounded_rectangle((2, 2, cw - 2, 94), radius=46, fill=(0, 0, 0, 170), outline=accent + (255,), width=4)
dc.text((40, 14), chip_txt, font=fc, fill=(255, 255, 255))
TAG = text_layer(tag, font(PLAY, 50, 500), [(235, 235, 235), (200, 200, 200)], stroke=3) if tag else None
LANG = None
if LG != 'en':
    LANG = text_layer({'fr': 'EN FRANÇAIS', 'es': 'EN ESPAÑOL'}[LG], font(BEBAS, 58), [accent, accent], stroke=3, spacing=4)

# background: cover-crop at 115% so we can push in
src = cv2.imread(f'/tmp/uwo/{ep}/img/{bgshot}.webp')
r = max(SW / src.shape[1], SH / src.shape[0]) * 1.15
src = cv2.resize(src, (int(src.shape[1] * r) + 2, int(src.shape[0] * r) + 2), interpolation=cv2.INTER_LANCZOS4)
yy, xx = np.mgrid[0:SH, 0:SW]
vig = (1 - 0.75 * np.clip(((xx - SW / 2) / (SW * 0.75)) ** 2 + ((yy - SH * 0.45) / (SH * 0.62)) ** 2, 0, 1)).astype(np.float32)
grad = np.clip((yy - SH * 0.25) / (SH * 0.5), 0, 1).astype(np.float32)  # darker toward the title block
shade = (vig * (1 - 0.78 * np.clip((yy - SH * 0.50) / (SH * 0.30), 0, 1) ** 1.3))[..., None]
tintarr = np.array(tint[::-1], np.float32)

def comp(base, layer, cx, cy, alpha=1.0, scale=1.0):
    if alpha <= 0: return
    if scale != 1.0: layer = layer.resize((max(1, int(layer.width * scale)), max(1, int(layer.height * scale))), Image.BILINEAR)
    a = np.asarray(layer).astype(np.float32); x0 = int(cx - layer.width / 2); y0 = int(cy - layer.height / 2)
    xa, ya = max(0, x0), max(0, y0); xb, yb = min(SW, x0 + layer.width), min(SH, y0 + layer.height)
    if xb <= xa or yb <= ya: return
    s = a[ya - y0:yb - y0, xa - x0:xb - x0]; al = s[..., 3:4] / 255 * alpha
    base[ya:yb, xa:xb] = base[ya:yb, xa:xb] * (1 - al) + s[..., 2::-1] * al

def ease(t): t = min(1, max(0, t)); return 1 - (1 - t) ** 3
LY = (1230 - LOGO.height // 2) if SH > SW else (60 + LOGO.height // 2); TY = LY + LOGO.height // 2 + (110 if TAG is not None else 60)
cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{SW}x{SH}', '-r', str(FPS), '-i', '-',
       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
NF = int(DUR * FPS)
for i in range(NF):
    t = i / FPS
    z = 1 + 0.06 * t / DUR  # slow push-in
    cw_, ch_ = int(SW * 1.15 / z), int(SH * 1.15 / z)
    cx0 = (src.shape[1] - cw_) // 2; cy0 = (src.shape[0] - ch_) // 2
    bg = cv2.resize(src[cy0:cy0 + ch_, cx0:cx0 + cw_], (SW, SH), interpolation=cv2.INTER_LINEAR).astype(np.float32)
    bg = bg * shade * 0.9 + tintarr * 0.25
    # logo slam: 0.25-0.6 s scale 1.6 -> 1.0, flash at impact
    k = ease((t - 0.25) / 0.35); sc = 1.6 - 0.6 * k
    if t > 0.25:
        comp(bg, LOGOG, SW / 2, LY, alpha=min(1, k) * 0.75 * (1.0 + 0.6 * max(0, 1 - abs(t - 0.62) / 0.2)), scale=sc)
        comp(bg, LOGO, SW / 2, LY, alpha=min(1, k * 1.4), scale=sc)
    if 0.58 < t < 0.8: bg += (255 - bg) * 0.35 * (1 - abs(t - 0.62) / 0.2) * 0.5
    # light sweep over the logo 0.9-1.7 s
    if 0.9 < t < 1.7:
        sx = -300 + (SW + 600) * (t - 0.9) / 0.8
        band = np.clip(1 - abs((xx - sx) - (yy - LY) * 0.35) / 70, 0, 1).astype(np.float32)
        lm = np.zeros((SH, SW), np.float32); la = np.asarray(LOGO)[..., 3].astype(np.float32) / 255
        y0 = LY - LOGO.height // 2; x0 = SW // 2 - LOGO.width // 2
        lm[max(0, y0):y0 + LOGO.height, max(0, x0):x0 + LOGO.width] = la[max(0, -y0):, max(0, -x0):][:SH - max(0, y0), :SW - max(0, x0)]
        bg += (255 - bg) * (band * lm * 0.75)[..., None]
    if TAG is not None: comp(bg, TAG, SW / 2, LY + LOGO.height // 2 + 30, alpha=ease((t - 1.0) / 0.4))
    # title rises 1.2-1.7 s
    kt = ease((t - 1.2) / 0.5); comp(bg, TT, SW / 2, TY + 40 + 60 * (1 - kt), alpha=kt)
    kc = ease((t - 1.7) / 0.3); comp(bg, CHIP, SW / 2, TY + 150, alpha=kc, scale=0.8 + 0.2 * kc)
    if LANG is not None: comp(bg, LANG, SW / 2, TY + 250, alpha=ease((t - 2.0) / 0.3))
    if t > DUR - 0.35: bg *= max(0, (DUR - t) / 0.35)  # dip to black into the story
    p.stdin.write(np.clip(bg, 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
print('ok', out)
