"""Render an Unseen War episode (16:9, 1920x1080) from family-hub uw-s1 outputs.
usage: python3 render_war.py uw1 [--nomot w1_a,w1_b] [--force]"""
import sys, os, re, json, shutil, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, '/home/claude/war')
from war_eps import E
from war_eps2 import E as E2
from war_eps3 import E as E3, VREF as VREF3
from war_eps4 import E as E4, VREF as VREF4
from war_eps5 import E as E5, VREF as VREF5
from war_eps6 import E as E6, VREF as VREF6
from war_eps7 import E as E7, VREF as VREF7
E = {**E, **E2, **E3, **E4, **E5, **E6, **E7}
from kv import v as K
ep = sys.argv[1]; S = E[ep]; LG = os.environ.get('LG', 'en')
W6 = int(ep[2:]) >= 36  # week 6+: animated intro, big 1-3 word center captions, one color grade, angel flashes
FONTS = '/home/claude/war/fonts'
REPO = '/tmp/b4'; B = f'/tmp/uwo/{ep}'; W = f'/tmp/uwr/{ep}_' + os.environ.get('LG', 'en')
for d in ('img', 'mot', 'voice'): os.makedirs(f'{B}/{d}', exist_ok=True)
os.makedirs(W, exist_ok=True)
SW, SH = 1920, 1080; SR = 48000; FPS = 30

# ---- pull outputs
heads = [] if '--nopull' in sys.argv else subprocess.run(['git', '-C', REPO, 'ls-remote', 'origin', f'refs/heads/b2-{ep}-*'], capture_output=True, text=True).stdout.split()
for h in [x.replace('refs/heads/', '') for x in heads if x.startswith('refs/')]:
    kind = 'img' if '-img-' in h else 'mot' if '-mot-' in h else 'voice'
    if subprocess.run(['git', '-C', REPO, 'fetch', '-q', '--depth', '1', 'origin', f'+{h}:refs/tmp/{h}']).returncode: continue
    for f in subprocess.run(['git', '-C', REPO, 'ls-tree', '-r', '--name-only', f'refs/tmp/{h}', 'out/'], capture_output=True, text=True).stdout.split():
        open(f'{B}/{kind}/{os.path.basename(f)}', 'wb').write(subprocess.run(['git', '-C', REPO, 'show', f'refs/tmp/{h}:{f}'], capture_output=True).stdout)
SKIP = set(sys.argv[sys.argv.index('--nomot') + 1].split(',')) if '--nomot' in sys.argv else set()
missing = []
for sid in S['shots']:
    if not (os.path.exists(f'{B}/img/{sid}.webp') and os.path.getsize(f'{B}/img/{sid}.webp') > 1000): missing.append('img ' + sid)
for r in S['L']:
    if len(r) == 3 and not (os.path.exists(f'{B}/voice/{LG}_{r[0]}.wav') and os.path.getsize(f'{B}/voice/{LG}_{r[0]}.wav') > 5000): missing.append('narr ' + r[0])
print(ep, 'missing', missing)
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
ANGELS = {s for s, p in S['shots'].items() if 'angel' in p and 'armor' in p}
GRADE = 'eq=contrast=1.05:saturation=0.92:gamma=1.12:brightness=0.015,colorbalance=rs=0.03:bs=-0.025:rh=0.035:bh=-0.03'  # one warm cinematic grade for every shot
REFS = {}
for r in S['L']:
    if len(r) == 3:
        for ref in re.findall(r'K\(\'([^\']+)\'\)', ''): pass
# match KJV lines back to their reference
CAND = ['Exodus 32:1', 'Exodus 33:14-15', 'Exodus 35:21', 'Exodus 36:5', 'Exodus 39:30', 'Exodus 40:9', 'Exodus 40:34',
        'Leviticus 5:5', 'Leviticus 6:5', 'Leviticus 9:24', 'Leviticus 10:1', 'Leviticus 13:46', 'Leviticus 14:3', 'Leviticus 16:22',
        'Leviticus 19:16', 'Leviticus 19:17', 'Leviticus 20:26', 'Leviticus 23:3', 'Leviticus 25:10'] + sorted(set(VREF3.values()) | set(VREF4.values()) | set(VREF5.values()) | set(VREF6.values()))
for r in S['L']:
    if len(r) == 3:
        for c in CAND:
            if r[2] == K(c): REFS[r[0]] = c
        if r[2].startswith("Who is on the Lord's side"): REFS[r[0]] = 'Exodus 32:26'

# ---- timeline
t = 0.6; voice = []; caps = []; segs = []; cur = None; s0 = 0.0
for r in S['L']:
    if len(r) == 1:
        if cur is not None: segs.append((cur, s0, t))
        segs.append(('TITLE', t, t + 3.2)); t += 3.2; cur = None; s0 = t; continue
    lid, shot, text = r
    if shot != cur:
        if cur is not None: t += 0.35; segs.append((cur, s0, t))
        cur = shot; s0 = t
    a = load(f'{B}/voice/{LG}_{lid}.wav', lid); d = len(a) / SR
    voice.append((t, a))
    words = text.split(); n = max(1, round(len(words) / ((5 if lid in REFS else 2.4) if W6 else 9))); per = len(words) / n
    ch = chunks3(words) if (W6 and lid not in REFS) else [' '.join(words[round(k * per):round((k + 1) * per)]) for k in range(n)]
    acc = t; tot = sum(len(c) for c in ch)
    for c in ch:
        cd = d * len(c) / tot; caps.append((acc, acc + cd, c, 'K' if lid in REFS else 'N', REFS.get(lid))); acc += cd
    t += d + (0.9 if lid in REFS else 0.55)
segs.append((cur, s0, t + 0.4)); t += 0.4
END0 = t; TOT = t + 4.0
segs[0] = (segs[0][0], 0.0, segs[0][2])

# ---- audio
v = np.zeros(int((TOT + 1) * SR), np.float32)
for st_, a in voice:
    j = int(st_ * SR); v[j:j + len(a)] += a[:len(v) - j]
sf.write(f'{W}/voice.wav', v, SR)
order = {'uw1': (1, 2, 3, 4), 'uw2': (2, 3, 4, 5), 'uw3': (3, 4, 5, 6), 'uw4': (4, 5, 6, 1), 'uw5': (5, 6, 1, 2), 'uw6': (6, 1, 2, 3), 'uw7': (1, 3, 5, 6)}.get(ep, tuple(((S['n'] + k) % 6) + 1 for k in range(4)))
ins = sum([['-i', f'/tmp/mmus/cs{k}.wav'] for k in order], [])
fc = ''.join(f'[{k}:a]aresample={SR},aformat=channel_layouts=mono[c{k}];' for k in range(4))
fc += '[c0][c1]acrossfade=d=4[x1];[x1][c2]acrossfade=d=4[x2];[x2][c3]acrossfade=d=4[mus]'
subprocess.run(['ffmpeg', '-y', '-v', 'error', *ins, '-filter_complex', fc, '-map', '[mus]', f'{W}/mus1.wav'], check=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-stream_loop', '-1', '-i', f'{W}/mus1.wav', '-t', f'{TOT:.2f}',
                '-af', f'afade=t=in:d=2,afade=t=out:st={TOT - 3:.2f}:d=3', f'{W}/mus.wav'], check=True)
# our own dark ambience (drone, wind, heartbeat, deep hits) under the music — approved Dec 19 (amb_unseen v1/v2)
AMB = os.environ.get('AMB', '1' if int(ep[2:]) >= 15 else '')
if AMB:
    amb = AMB if AMB.endswith('.wav') else '/home/claude/war/snd/amb_unseen.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{W}/mus.wav', '-stream_loop', '-1', '-ss', f'{(90 - TOT % 90) % 90:.2f}', '-i', amb, '-t', f'{TOT:.2f}', '-filter_complex',
                    f'[0:a]volume=0.75[m];[1:a]aresample={SR},aformat=channel_layouts=mono,volume=0.9[b];[m][b]amix=inputs=2:normalize=0[o]',
                    '-map', '[o]', f'{W}/mus_amb.wav'], check=True)
    os.replace(f'{W}/mus_amb.wav', f'{W}/mus.wav')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{W}/mus.wav', '-i', f'{W}/voice.wav', '-filter_complex',
                '[0:a]volume=0.32[m];[1:a]asplit[v1][v2];[m][v1]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=500[md];'
                '[md][v2]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11[a]',
                '-map', '[a]', '-ar', '48000', '-ac', '2', '-t', f'{TOT:.2f}', f'{W}/audio.wav'], check=True)

# ---- cards
def cover(src, size):
    im = Image.open(src).convert('RGB'); r = max(size[0] / im.width, size[1] / im.height)
    im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
    x = (im.width - size[0]) // 2; y = (im.height - size[1]) // 2; return im.crop((x, y, x + size[0], y + size[1]))
def ctext(d, y, txt, f, col):
    w = d.textlength(txt, font=f); d.text(((SW - w) / 2, y), txt, font=f, fill=col, stroke_width=4, stroke_fill=(0, 0, 0))
unseen_first = next(s for s in S['shots'] if s in UNSEEN) if UNSEEN else list(S['shots'])[0]
tc = cover(f'{B}/img/{unseen_first}.webp', (SW, SH)).filter(ImageFilter.GaussianBlur(5))
tc = Image.blend(tc, Image.new('RGB', tc.size, (6, 6, 12)), 0.5); d = ImageDraw.Draw(tc)
ctext(d, 330, 'THE UNSEEN WAR' + next((f' · SEASON {k}' for k in (6, 5, 4, 3, 2) if f'SEASON {k}' in S['title'][1]), ''), ImageFont.truetype(POP, 44), (200, 200, 210))
title = S['title'][0]; fs = 120 if len(title) < 20 else 96
ctext(d, 410, title, ImageFont.truetype(SERIF, fs), (245, 214, 140))
ctext(d, 600, f'EPISODE {S["n"]}', ImageFont.truetype(POP, 48), (255, 255, 255))
ctext(d, 680, 'Cover to Cover', ImageFont.truetype(POPR, 38), (220, 220, 220))
if LG != 'en': ctext(d, 750, {'fr': 'EN FRANÇAIS', 'es': 'EN ESPAÑOL'}[LG], ImageFont.truetype(POP, 40), (245, 214, 140))
tc.save(f'{W}/TITLE.png')
ec = Image.new('RGB', (SW, SH), (14, 12, 22)); d = ImageDraw.Draw(ec)
ctext(d, 330, 'Community Covenant', ImageFont.truetype(POP, 80), (245, 200, 90))
ctext(d, 470, 'Read the Bible with us every day, free:', ImageFont.truetype(POPR, 48), (230, 230, 230))
ctext(d, 545, 'covenant.crispusmundo.com', ImageFont.truetype(POP, 56), (255, 255, 255))
fb = ImageFont.truetype(POP, 52); bw = d.textlength('SUBSCRIBE', font=fb) + 90
d.rounded_rectangle((SW / 2 - bw / 2, 690, SW / 2 + bw / 2, 800), radius=26, fill=(204, 0, 0))
ctext(d, 712, 'SUBSCRIBE', fb, (255, 255, 255))
ec.save(f'{W}/END.png')

# ---- video
lst = []
for k, (sid, a, b) in enumerate(segs):
    dd = max(0.5, b - a); out = f'{W}/seg{k:02d}.mp4'
    grade = 'eq=contrast=1.08:saturation=0.85:brightness=-0.02,colorbalance=bs=0.06:bm=0.03' if sid in UNSEEN else 'eq=contrast=1.05:saturation=0.95'
    if W6: grade = GRADE + (',fade=t=in:d=0.6:color=white' if sid in ANGELS else '')
    mv = f'{B}/mot/{sid}.mp4'
    if sid == 'TITLE' and W6:
        subprocess.run(['python3', '/home/claude/war/intro.py', ep, out, LG], env={**os.environ, 'DUR': f'{dd:.3f}'}, check=True)
    elif sid == 'TITLE':
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-i', f'{W}/TITLE.png', '-t', f'{dd:.3f}', '-vf',
                        f'fps={FPS},format=yuv420p,fade=t=in:d=0.5,fade=t=out:st={dd - 0.4:.2f}:d=0.4', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', out], check=True)
    elif sid not in SKIP and os.path.exists(mv) and os.path.getsize(mv) > 50000 and subprocess.run(['ffprobe', '-v', 'error', mv], capture_output=True).returncode == 0:
        md = dur(mv)
        if dd <= md * 1.6: pre = f"[0:v]setpts={dd / md:.4f}*PTS[v]"
        else:
            n = int(dd / (2 * md * 1.3)) + 1
            pre = f"[0:v]setpts=1.3*PTS,split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1[pp];[pp]loop=loop={n}:size=999:start=0[v]"
        fc2 = pre + f";[v]scale={SW}:{SH}:force_original_aspect_ratio=increase:flags=lanczos,crop={SW}:{SH},fps={FPS},{grade},vignette=PI/5,setsar=1,format=yuv420p,fade=t=in:d=0.3[o]"
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', mv, '-filter_complex', fc2, '-map', '[o]', '-t', f'{dd:.3f}', '-an',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', out], check=True)
    else:
        cover(f'{B}/img/{sid}.webp', (int(SW * 1.2), int(SH * 1.2))).save(f'{W}/i{k}.png')
        z = "min(1+0.0005*on,1.15)" if k % 2 == 0 else "max(1.15-0.0005*on,1)"
        xx = 'iw/2-(iw/zoom/2)' if not W6 else ('(iw-iw/zoom)*on/(%d)' % max(1, int(dd * FPS)) if k % 2 else '(iw-iw/zoom)*(1-on/(%d))' % max(1, int(dd * FPS)))
        if W6: z = "min(1+0.0010*on,1.2)" if k % 2 == 0 else "max(1.2-0.0010*on,1.05)"
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-i', f'{W}/i{k}.png', '-vf',
                        f"zoompan=z='{z}':x='{xx}':y='ih/2-(ih/zoom/2)':d=1:s={SW}x{SH}:fps={FPS},{grade},vignette=PI/5,setsar=1,format=yuv420p,fade=t=in:d=0.35",
                        '-t', f'{dd:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', out], check=True)
    lst.append(out)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-i', f'{W}/END.png', '-t', f'{TOT - segs[-1][2]:.3f}', '-vf',
                f'fps={FPS},format=yuv420p,fade=t=in:d=0.5', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', f'{W}/end.mp4'], check=True)
lst.append(f'{W}/end.mp4')
open(f'{W}/list.txt', 'w').write(''.join(f"file '{x}'\n" for x in lst))

# ---- captions: narration white, Scripture gold with its reference; "THE UNSEEN" tag on unseen shots
head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {SW}
PlayResY: {SH}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Poppins,58,&H00FFFFFF,&H00FFFFFF,&H70101010,&H70101010,1,0,0,0,100,100,0,0,3,12,0,2,160,160,70,1
Style: Big,Bebas Neue,120,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,2,0,1,8,4,5,80,80,0,1
Style: Kjv,DejaVu Serif,56,&H0080D8F5,&H00FFFFFF,&H70101010,&H70101010,1,1,0,0,100,100,0,0,3,12,0,2,160,160,70,1
Style: Ref,Poppins,44,&H0080D8F5,&H00FFFFFF,&H00000000,&H90101010,1,0,0,0,100,100,1,0,3,8,0,9,40,50,40,1
Style: Uns,Poppins,40,&H00E6E6FF,&H00FFFFFF,&H00000000,&H90101010,1,0,0,0,100,100,3,0,3,8,0,7,50,40,40,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev = []
for a, b, c, kind, ref in caps:
    ev.append(f'Dialogue: 0,{at(a)},{at(b)},{"Kjv" if kind == "K" else ("Big" if W6 else "Cap")},,0,0,0,,{c.upper() if (W6 and kind != "K") else c}')
refspan = {}
for a, b, c, kind, ref in caps:
    if ref: refspan[ref] = (min(a, refspan.get(ref, (a, b))[0]), max(b, refspan.get(ref, (a, b))[1]))
for ref, (a, b) in refspan.items(): ev.append(f'Dialogue: 1,{at(a)},{at(b)},Ref,,0,0,0,,{ref} · KJV')
for sid, a, b in segs:
    if sid in UNSEEN: ev.append(f'Dialogue: 1,{at(a + 0.2)},{at(b)},Uns,,0,0,0,,IN THE UNSEEN')
open(f'{W}/cap.ass', 'w', encoding='utf-8').write(head + '\n'.join(ev) + '\n')
def srt(x): return f'{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{int(x % 60):02d},{int((x % 1) * 1000):03d}'
OUT = f'/home/claude/war/out_{ep}.mp4' if LG == 'en' else f'/home/claude/war/out_{ep}_{LG}.mp4'
open(OUT.replace('.mp4', '.srt'), 'w', encoding='utf-8').write(''.join(f'{i + 1}\n{srt(a)} --> {srt(b)}\n{c}\n\n' for i, (a, b, c, k_, r_) in enumerate(caps)))
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{W}/list.txt', '-i', f'{W}/audio.wav',
                '-vf', f'ass={W}/cap.ass:fontsdir={FONTS}', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21',
                '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', OUT], check=True)
print('rendered', OUT, round(dur(OUT), 1))
