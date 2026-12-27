"""Render a vertical Short (1080x1920) for Auntie Bisi vs. the Devil / The Broken Hedge.
usage: LG=en|fr|es python3 render_ser.py com1 [--force]   Captions are always English."""
import sys, os, re, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, '/home/claude/war')
from ser_eps import E
import ser_eps2, ser_eps3, ser_eps4, ser_eps5, ser_eps6, ser_eps7, wwm_eps, cts_eps, prayer_eps
import kv
ep = sys.argv[1]; S = E[ep]; LG = os.environ.get('LG', 'en')
W6 = S['n'] >= 36 or S['series'] in ('wwm', 'mtx', 'cts')  # week 6+: animated intro, big 1-3 word center captions, one color grade, angel flashes
FONTS = '/home/claude/war/fonts'
REPO = '/tmp/b4'; B = f'/tmp/uwo/{ep}'; W = f'/tmp/uwr/{ep}_{LG}'
for d in ('img', 'mot', 'voice'): os.makedirs(f'{B}/{d}', exist_ok=True)
os.makedirs(W, exist_ok=True)
SW, SH = 1080, 1920; SR = 48000; FPS = 30
if '--nopull' not in sys.argv:
    heads = subprocess.run(['git', '-C', REPO, 'ls-remote', 'origin', f'refs/heads/b2-{ep}-*'], capture_output=True, text=True).stdout.split()
    for h in [x.replace('refs/heads/', '') for x in heads if x.startswith('refs/')]:
        kind = 'img' if '-img-' in h else 'mot' if '-mot-' in h else 'voice'
        if subprocess.run(['git', '-C', REPO, 'fetch', '-q', '--depth', '1', 'origin', f'+{h}:refs/tmp/{h}']).returncode: continue
        for f in subprocess.run(['git', '-C', REPO, 'ls-tree', '-r', '--name-only', f'refs/tmp/{h}', 'out/'], capture_output=True, text=True).stdout.split():
            if f.endswith(('.wav', '.webp', '.mp4')):
                open(f'{B}/{kind}/{os.path.basename(f)}', 'wb').write(subprocess.run(['git', '-C', REPO, 'show', f'refs/tmp/{h}:{f}'], capture_output=True).stdout)
rows = [r for r in S['L'] if len(r) == 4]
missing = [('img ' + s) for s in S['shots'] if not (os.path.exists(f'{B}/img/{s}.webp') and os.path.getsize(f'{B}/img/{s}.webp') > 1000)]
missing += [('voice ' + r[0]) for r in rows if not (os.path.exists(f'{B}/voice/{LG}_{r[0]}.wav') and os.path.getsize(f'{B}/voice/{LG}_{r[0]}.wav') > 3000)]
print(ep, LG, 'missing', missing)
if missing and '--force' not in sys.argv: sys.exit(1)

def chunks3(words, mx=3):
    """1-3 word caption chunks that never run across a sentence or clause end"""
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= mx or w[-1] in '.,?!;:':
            out.append(' '.join(cur)); cur = []
    if cur:
        if len(cur) == 1 and out and len(out[-1].split()) < mx and out[-1][-1] not in '.,?!;:': out[-1] += ' ' + cur[0]
        else: out.append(' '.join(cur))
    return out
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))
def at(x): return f'{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}'
def load(src, key):
    w = f'{W}/{key}.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-af',
                    'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,highpass=f=70',
                    '-ar', str(SR), '-ac', '1', w], check=True)
    a, _ = sf.read(w, dtype='float32'); a = a * (0.085 / np.sqrt(np.mean(a ** 2) + 1e-9)); return np.clip(a, -0.98, 0.98)
POP = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'; POPR = '/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf'
SERIF = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
UNSEEN = {s for s, p in S['shots'].items() if 'unseen spiritual realm' in p}
SKIP = set(sys.argv[sys.argv.index('--nomot') + 1].split(',')) if '--nomot' in sys.argv else set()  # shots whose motion clip drifted: use the still
ANGELS = {s for s, p in S['shots'].items() if 'angel' in p and 'armor' in p}
GRADE = 'eq=contrast=1.05:saturation=0.92:gamma=1.12:brightness=0.015,colorbalance=rs=0.03:bs=-0.025:rh=0.035:bh=-0.03'  # one warm cinematic grade for every shot
def en(r): return (kv.v(r[3][2:]).replace(' Amen.', '') if S['series'] == 'cts' else kv.v(r[3][2:])) if isinstance(r[3], str) else r[3][0]  # cts: she doesn't use 'amen'

# ---- timeline: n0 over the title card, n9 over the end card
t = 0.3; voice = []; caps = []; segs = []; cur = None; s0 = 0.0; last_shot = None
for r in rows:
    lid, shot, spk = r[0], r[1], r[2]; text = en(r); ref = r[3][2:] if isinstance(r[3], str) else None
    a = load(f'{B}/voice/{LG}_{lid}.wav', f'{lid}'); d = len(a) / SR
    seg_id = 'TITLE' if lid == 'n0' else 'END' if (lid == 'n9' and S['series'] not in ('wwm', 'mtx', 'cts')) else shot
    if seg_id != cur:
        if cur is not None: t += 0.3; segs.append((cur, s0, t))
        cur = seg_id; s0 = t
    voice.append((t, a))
    if lid != 'n0':
        words = text.split(); n = max(1, round(len(words) / ((2.4 if W6 else 3) if not ref else (5 if W6 else 6)))); per = len(words) / n
        ch = chunks3(words) if (W6 and not ref) else [' '.join(words[round(k * per):round((k + 1) * per)]) for k in range(n)]
        acc = t; tot = sum(len(c) for c in ch)
        for c in ch:
            cd = d * len(c) / tot; caps.append((acc, acc + cd, c, 'K' if ref else 'N', ref)); acc += cd
    t += d + (0.8 if ref else 0.35 if spk != 'N' else 0.5)
VEND = t
if S['series'] in ('wwm', 'mtx', 'cts'):  # last line plays over its own shot, then a clean end card
    segs.append((cur, s0, t + 0.3)); cur = 'END'; s0 = t + 0.3; t = t + 3.8
VREF = next((r[3][2:] for r in rows if isinstance(r[3], str)), None) if S['series'] not in ('wwm', 'mtx', 'cts') else None
if VREF and cur == 'END':
    # turn the first 3.5 s of the end card into a full-screen verse card
    e0 = s0; segs.append(('VERSE', e0, e0 + 3.5)); cur = 'END'; s0 = e0 + 3.5
TOT = max(t + 1.2, s0 + 2.0); segs.append((cur, s0, TOT))
segs[0] = (segs[0][0], 0.0, segs[0][2])

# ---- audio
v = np.zeros(int((TOT + 1) * SR), np.float32)
for st_, a in voice:
    j = int(st_ * SR); v[j:j + len(a)] += a[:len(v) - j]
sf.write(f'{W}/voice.wav', v, SR)
n = S['n']; order = [((n + k) % 6) + 1 for k in range(3)]
ins = sum([['-i', f'/tmp/mmus/cs{k}.wav'] for k in order], [])
fc = ''.join(f'[{k}:a]aresample={SR},aformat=channel_layouts=mono[c{k}];' for k in range(3)) + '[c0][c1]acrossfade=d=4[x1];[x1][c2]acrossfade=d=4[mus]'
subprocess.run(['ffmpeg', '-y', '-v', 'error', *ins, '-filter_complex', fc, '-map', '[mus]', f'{W}/mus1.wav'], check=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-stream_loop', '-1', '-i', f'{W}/mus1.wav', '-t', f'{TOT:.2f}',
                '-af', f'afade=t=in:d=1.5,afade=t=out:st={TOT - 2:.2f}:d=2', f'{W}/mus.wav'], check=True)
mv = 0.36 if S['series'] == 'com' else 0.32
VOL = f"volume='{mv}*gte(t,{VEND:.2f})':eval=frame" if S['series'] in ('wwm', 'mtx', 'cts') else f'volume={mv}'  # wwm: no music under the voices, only after the last line
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{W}/mus.wav', '-i', f'{W}/voice.wav', '-filter_complex',
                f'[0:a]{VOL}[m];[1:a]asplit[v1][v2];[m][v1]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=500[md];'
                '[md][v2]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]',
                '-map', '[a]', '-ar', '48000', '-ac', '2', '-t', f'{TOT:.2f}', f'{W}/audio.wav'], check=True)

# ---- cards
def cover(src, size):
    im = Image.open(src).convert('RGB'); r = max(size[0] / im.width, size[1] / im.height)
    im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
    x = (im.width - size[0]) // 2; y = (im.height - size[1]) // 2; return im.crop((x, y, x + size[0], y + size[1]))
def ctext(d, y, txt, f, col, sw=4):
    w = d.textlength(txt, font=f); d.text(((SW - w) / 2, y), txt, font=f, fill=col, stroke_width=sw, stroke_fill=(0, 0, 0))
def fit(d, txt, path, size, maxw=980):
    while size > 40 and d.textlength(txt, font=ImageFont.truetype(path, size)) > maxw: size -= 4
    return ImageFont.truetype(path, size)
first = list(S['shots'])[1 if S['series'] == 'com' else 0]
tc = cover(f'{B}/img/{first}.webp', (SW, SH)).filter(ImageFilter.GaussianBlur(6))
tc = Image.blend(tc, Image.new('RGB', tc.size, (8, 6, 14)), 0.5); d = ImageDraw.Draw(tc)
if S['series'] == 'com':
    ctext(d, 560, 'AUNTIE BISI', ImageFont.truetype(POP, 104), (255, 170, 60), 6)
    ctext(d, 690, 'vs.', ImageFont.truetype(POP, 70), (255, 255, 255), 5)
    ctext(d, 780, 'THE DEVIL', ImageFont.truetype(POP, 104), (230, 50, 50), 6)
    y0 = 980
elif S['series'] == 'cts':
    ctext(d, 640, 'CALLED TO SERVE', fit(d, 'CALLED TO SERVE', POP, 96), (245, 205, 120), 6)
    ctext(d, 770, 'What the church was called to be', ImageFont.truetype(POPR, 44), (230, 230, 230), 4)
    y0 = 900
else:
    ctext(d, 640, 'THE BROKEN HEDGE', fit(d, 'THE BROKEN HEDGE', POP, 96), (200, 230, 170), 6)
    ctext(d, 770, 'Cry out for mercy', ImageFont.truetype(POPR, 48), (230, 230, 230), 4)
    y0 = 900
title = S['title'][0]
ctext(d, y0, title, fit(d, title, SERIF, 84), (245, 214, 140), 5)
ctext(d, y0 + 130, (f'SEASON {(S["n"] - 1) // 7 + 1} · EPISODE {(S["n"] - 1) % 7 + 1}' if S['series'] == 'hed' and S['n'] > 7 else f'EPISODE {S["n"]}'), ImageFont.truetype(POP, 52), (255, 255, 255))
ctext(d, y0 + 210, 'Cover to Cover', ImageFont.truetype(POPR, 42), (220, 220, 220))
if LG != 'en': ctext(d, y0 + 280, {'fr': 'EN FRANÇAIS', 'es': 'EN ESPAÑOL'}[LG], ImageFont.truetype(POP, 44), (245, 214, 140))
tc.save(f'{W}/TITLE.png')
ec = Image.new('RGB', (SW, SH), (14, 12, 22)); d = ImageDraw.Draw(ec)
ctext(d, 640, 'Community Covenant', fit(d, 'Community Covenant', POP, 92), (245, 200, 90))
ctext(d, 790, 'Read the Bible with us', ImageFont.truetype(POPR, 50), (230, 230, 230))
ctext(d, 860, 'every day, free:', ImageFont.truetype(POPR, 50), (230, 230, 230))
ctext(d, 940, 'covenant.crispusmundo.com', fit(d, 'covenant.crispusmundo.com', POP, 60), (255, 255, 255))
fb = ImageFont.truetype(POP, 56); bw = d.textlength('SUBSCRIBE', font=fb) + 100
d.rounded_rectangle((SW / 2 - bw / 2, 1080, SW / 2 + bw / 2, 1200), radius=28, fill=(204, 0, 0))
ctext(d, 1104, 'SUBSCRIBE', fb, (255, 255, 255))
ec.save(f'{W}/END.png')
if VREF:
    vt = kv.v(VREF); vt = vt if len(vt.split()) <= 34 else ' '.join(vt.split()[:30]) + '...'
    vc = Image.new('RGB', (SW, SH), (10, 8, 16)); dv = ImageDraw.Draw(vc)
    for yy in range(SH):
        g = int(40 * max(0, 1 - abs(yy - SH * 0.42) / (SH * 0.45))); dv.line([(0, yy), (SW, yy)], fill=(10 + g, 8 + int(g * 0.8), 16))
    fv = ImageFont.truetype(SERIF, 64); lines = []; cur_l = ''
    for wd in ('\u201c' + vt + '\u201d').split():
        tst = (cur_l + ' ' + wd).strip()
        if dv.textlength(tst, font=fv) > 900: lines.append(cur_l); cur_l = wd
        else: cur_l = tst
    lines.append(cur_l); y = 900 - len(lines) * 42
    for ln in lines: ctext(dv, y, ln, fv, (245, 230, 200), 2); y += 84
    ctext(dv, y + 30, VREF + ' (KJV)', ImageFont.truetype(POP, 46), (230, 190, 100), 2)
    ctext(dv, y + 120, 'Comment RECEIVED', ImageFont.truetype(POP, 50), (255, 255, 255), 3)
    vc.save(f'{W}/VERSE.png')

# ---- video
lst = []
for k, (sid, a, b) in enumerate(segs):
    dd = max(0.5, b - a); out = f'{W}/seg{k:02d}.mp4'
    if sid == 'TITLE' and W6:
        subprocess.run(['python3', '/home/claude/war/intro.py', ep, out, LG], env={**os.environ, 'DUR': f'{dd:.3f}'}, check=True)
        lst.append(out); continue
    if sid in ('TITLE', 'END', 'VERSE'):
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-i', f'{W}/{sid}.png', '-t', f'{dd:.3f}', '-vf',
                        f'fps={FPS},format=yuv420p,fade=t=in:d=0.4', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', out], check=True)
        lst.append(out); continue
    grade = 'eq=contrast=1.08:saturation=0.85:brightness=-0.02,colorbalance=bs=0.06:bm=0.03' if sid in UNSEEN else 'eq=contrast=1.05:saturation=1.0'
    if W6: grade = GRADE + (',fade=t=in:d=0.6:color=white' if sid in ANGELS else '')
    mvf = f'{B}/mot/{sid}.mp4'
    if sid not in SKIP and os.path.exists(mvf) and os.path.getsize(mvf) > 50000:
        md = dur(mvf); pre = f"[0:v]setpts={dd / md:.4f}*PTS[v]" if dd <= md * 1.6 else \
            f"[0:v]setpts=1.3*PTS,split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1[pp];[pp]loop=loop={int(dd / (2 * md * 1.3)) + 1}:size=999:start=0[v]"
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', mvf, '-filter_complex', pre + f";[v]scale={SW}:{SH}:force_original_aspect_ratio=increase,crop={SW}:{SH},fps={FPS},{grade},setsar=1,format=yuv420p,fade=t=in:d=0.25[o]",
                        '-map', '[o]', '-t', f'{dd:.3f}', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', out], check=True)
    else:
        cover(f'{B}/img/{sid}.webp', (int(SW * 1.18), int(SH * 1.18))).save(f'{W}/i{k}.png')
        z = "min(1+0.0006*on,1.16)" if k % 2 == 0 else "max(1.16-0.0006*on,1)"
        xx = 'iw/2-(iw/zoom/2)' if not W6 else ('iw/2-(iw/zoom/2)+(iw/zoom/2)*0.12*sin(on/45)' if k % 3 == 0 else '(iw-iw/zoom)*on/(%d)' % max(1, int(dd * FPS)) if k % 3 == 1 else '(iw-iw/zoom)*(1-on/(%d))' % max(1, int(dd * FPS)))
        if W6: z = "min(1+0.0012*on,1.22)" if k % 2 == 0 else "max(1.22-0.0012*on,1.04)"
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-i', f'{W}/i{k}.png', '-vf',
                        f"zoompan=z='{z}':x='{xx}':y='ih/2-(ih/zoom/2)':d=1:s={SW}x{SH}:fps={FPS},{grade},vignette=PI/6,setsar=1,format=yuv420p,fade=t=in:d=0.25",
                        '-t', f'{dd:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', out], check=True)
    lst.append(out)
open(f'{W}/list.txt', 'w').write(''.join(f"file '{x}'\n" for x in lst))

head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {SW}
PlayResY: {SH}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Poppins,86,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,7,3,2,70,70,640,1
Style: Big,Bebas Neue,150,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,2,0,1,9,4,5,60,60,0,1
Style: Kjv,DejaVu Serif,62,&H0080D8F5,&H00FFFFFF,&H00000000,&H64000000,1,1,0,0,100,100,0,0,1,6,3,2,70,70,600,1
Style: Ref,Poppins,44,&H0080D8F5,&H00FFFFFF,&H00000000,&H90101010,1,0,0,0,100,100,1,0,3,8,0,8,40,40,170,1
Style: Uns,Poppins,40,&H00E6E6FF,&H00FFFFFF,&H00000000,&H90101010,1,0,0,0,100,100,3,0,3,8,0,8,40,40,110,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
_vw = [(a, b) for sid, a, b in segs if sid == 'VERSE']
caps = [c for c in caps if not any(c[0] < vb and c[1] > va for va, vb in _vw)]  # keep the verse card clean
ev = [f'Dialogue: 0,{at(a)},{at(b)},{"Kjv" if k_ == "K" else ("Big" if W6 else "Cap")},,0,0,0,,{c.upper() if (W6 and k_ != "K") else c}' for a, b, c, k_, r_ in caps]
span = {}
for a, b, c, k_, r_ in caps:
    if r_: span[r_] = (min(a, span.get(r_, (a, b))[0]), max(b, span.get(r_, (a, b))[1]))
ev += [f'Dialogue: 1,{at(a)},{at(b)},Ref,,0,0,0,,{r_} · KJV' for r_, (a, b) in span.items()]
ev += [f'Dialogue: 1,{at(a + 0.2)},{at(b)},Uns,,0,0,0,,IN THE UNSEEN' for sid, a, b in segs if sid in UNSEEN]
open(f'{W}/cap.ass', 'w', encoding='utf-8').write(head + '\n'.join(ev) + '\n')
OUT = f'/home/claude/war/out_{ep}_{LG}.mp4'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{W}/list.txt', '-i', f'{W}/audio.wav',
                '-vf', f'ass={W}/cap.ass:fontsdir={FONTS}', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21',
                '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', OUT], check=True)
print('rendered', OUT, round(dur(OUT), 1))
