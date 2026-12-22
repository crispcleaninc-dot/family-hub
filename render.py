"""Wait, What Does That Mean? Ep 1: A Jealous God — vertical 1080x1920 episode from family-hub b2-wwm101-* outputs.
Her voice (F5 copy) narrates and reads the KJV; the devil lines are d1/d2. No AI text on screen, no music under voices."""
import os, subprocess, json, textwrap, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
D = '/home/claude/jg'; T = D + '/tmp'; os.makedirs(T, exist_ok=True)
POP = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
POPI = '/usr/share/fonts/truetype/google-fonts/Poppins-LightItalic.ttf'
SER = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
TXT = {r[0]: r[1] for r in json.load(open('/tmp/wwm/ep/wwm101/lines.json'))['en0']}
DUB = json.load(open('/tmp/wwm/ep/wwm101/edge_en.json'))
for k, v in DUB.items(): TXT[k] = v[3]
REF = {'v1': 'Exodus 34:14', 'v2': 'Jeremiah 3:14', 'v3': '2 Corinthians 11:2', 'v4': 'Proverbs 6:34',
       'v5': '1 Corinthians 13:4', 'v6': 'Deuteronomy 4:24'}
SEQ = [('n0', 'w1_l'), ('v1', 'w1_c'), ('d1', 'w1_a'), ('n1', 'w1_d'), ('n2', 'w1_e'), ('v2', 'w1_e'), ('n3', 'w1_i'),
       ('v3', 'w1_f'), ('n4', 'w1_g'), ('v4', 'w1_h'), ('n5', 'w1_h'), ('v5', 'w1_i'), ('n6', 'w1_d'), ('d2', 'w1_j'),
       ('n7', 'w1_i'), ('v6', 'w1_l'), ('n8', 'w1_k')]
NOMOT = {'w1_a', 'w1_j', 'w1_f', 'w1_i'}   # moving versions made the devil grin / walk out of frame: use the still
TOP = {'w1_c', 'w1_l'}     # Moses: frame from the top so his feet (sandals) stay out of the shot
def run(c): subprocess.run(c, check=True)
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))
def wrap(d, t, f, w):
    out, line = [], ''
    for word in t.split():
        s = (line + ' ' + word).strip()
        if d.textlength(s, font=f) <= w: line = s
        else: out.append(line); line = word
    if line: out.append(line)
    return out
def chunks(t, maxw=22):
    """split a long line into caption pieces at sentence/clause ends (about maxw words each)"""
    parts = re.split(r'(?<=[.?!:;])\s+', t); out = []
    for p in parts:
        ws = p.split()
        while len(ws) > maxw: out.append(' '.join(ws[:maxw])); ws = ws[maxw:]
        if ws:
            if out and len(out[-1].split()) + len(ws) <= 12: out[-1] += ' ' + ' '.join(ws)
            else: out.append(' '.join(ws))
    return out
def caption(key, text, png, title=False):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    verse = key.startswith('v'); devil = key.startswith('d')
    f = ImageFont.truetype(SER if verse else POP, 50 if verse else 54)
    lines = wrap(d, text, f, 940); lh = int(f.size * 1.32)
    y0 = H - 330 - lh * len(lines) - (60 if verse else 0)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    sd.rounded_rectangle([40, y0 - 40, W - 40, y0 + lh * len(lines) + (80 if verse else 30)], 36, fill=(10, 6, 18, 150))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(im)
    col = (245, 224, 160) if verse else (255, 150, 140) if devil else (255, 255, 255)
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=f); x = (W - tw) / 2; y = y0 + i * lh
        for dx, dy in ((3, 3), (0, 3)): d.text((x + dx, y + dy), ln, font=f, fill=(0, 0, 0, 220))
        d.text((x, y), ln, font=f, fill=col)
    if verse:
        rf = ImageFont.truetype(POP, 38); r = REF[key] + ' (KJV)'; tw = d.textlength(r, font=rf)
        d.text(((W - tw) / 2, y0 + lh * len(lines) + 16), r, font=rf, fill=(241, 200, 110))
    if title:
        tf = ImageFont.truetype(POP, 92); sf2 = ImageFont.truetype(POP, 58)
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov); od.rectangle([0, 860, W, 1350], fill=(12, 6, 24, 170))
        im = Image.alpha_composite(im, ov); d = ImageDraw.Draw(im)
        for i, t in enumerate(['WAIT, WHAT', 'DOES THAT MEAN?']):
            tw = d.textlength(t, font=tf); d.text(((W - tw) / 2 + 4, 924 + i * 118 + 4), t, font=tf, fill=(0, 0, 0)); d.text(((W - tw) / 2, 924 + i * 118), t, font=tf, fill=(255, 255, 255))
        t = 'Episode 1 · A Jealous God'; tw = d.textlength(t, font=sf2); d.text(((W - tw) / 2, 1190), t, font=sf2, fill=(241, 200, 110))
    im.save(png)
segs = []; prev = None
for n, (key, sid) in enumerate(SEQ):
    a = f'{D}/voice/en_{key}.wav'; av = f'{T}/a{n}.wav'
    pad = 0.35 if n else 0.6
    run(['ffmpeg', '-y', '-v', 'error', '-i', a, '-af', f'adelay={int(pad*1000)}|{int(pad*1000)},apad=pad_dur=0.45,loudnorm=I=-16:TP=-1.5,aresample=48000', '-ac', '2', av])
    L = dur(av)
    pieces = chunks(TXT[key]); words = [len(p.split()) for p in pieces]; tot = sum(words)
    # picture: motion clip first (only the first time a shot is used), then a slow push-in on the still
    mot = f'{D}/mot/{sid}.mp4'; vid = f'{T}/v{n}.mp4'
    use_mot = sid not in NOMOT and sid != prev and os.path.exists(mot) and os.path.getsize(mot) > 50000
    ml = min(dur(mot), L) if use_mot else 0
    still = f'{T}/s{n}.mp4'; sl = L - ml
    if sl > 0.05:
        frames = int(sl * FPS) + 2; z0 = 1.08 if use_mot else 1.0
        run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-i', f'{D}/img/{sid}.webp', '-vf',
             f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},zoompan=z='{z0 + (0.22 if sid in TOP else 0)}+{0.10}*on/{frames}':x='iw/2-(iw/zoom/2)':y='{'0' if sid in TOP else 'ih/2-(ih/zoom/2)'}':d={frames}:s={W}x{H}:fps={FPS},format=yuv420p",
             '-t', f'{sl:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', still])
    parts = []
    if use_mot:
        mv = f'{T}/m{n}.mp4'
        run(['ffmpeg', '-y', '-v', 'error', '-i', mot, '-t', f'{ml:.3f}', '-vf', (f'scale=-2:{int(H*1.24)}:flags=lanczos,crop={W}:{H}:(iw-{W})/2:0,fps' if sid in TOP else f'scale=-2:{H}:flags=lanczos,crop={W}:{H},fps')+f'={FPS},format=yuv420p,setsar=1',
             '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', mv]); parts.append(mv)
    if sl > 0.05: parts.append(still)
    lst = f'{T}/l{n}.txt'; open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', f'{T}/pic{n}.mp4'])
    # captions timed by word count
    ins = ['-i', f'{T}/pic{n}.mp4']; fc = []; last = '[0:v]'; t = pad
    for i, (p, w) in enumerate(zip(pieces, words)):
        png = f'{T}/c{n}_{i}.png'; caption(key, p, png, title=(n == 0)); ins += ['-i', png]
        t1 = t + (L - pad - 0.45) * w / tot if i < len(pieces) - 1 else L + 1
        fc.append(f"{last}[{i+1}:v]overlay=0:0:enable='between(t,{t if i else 0:.2f},{t1:.2f})'[o{i}]"); last = f'[o{i}]'; t = t1
    run(['ffmpeg', '-y', '-v', 'error', *ins, '-i', av, '-filter_complex', ';'.join(fc), '-map', last, '-map', f'{len(pieces)+1}:a',
         '-t', f'{L:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '160k', vid])
    segs.append(vid); prev = sid
# end card: app + subscribe (no AI text)
end = Image.new('RGB', (W, H), (22, 14, 38)); d = ImageDraw.Draw(end)
for y, t, f, c in [(700, 'Next episode', ImageFont.truetype(POP, 56), (241, 200, 110)), (790, 'Other Lovers', ImageFont.truetype(POP, 96), (255, 255, 255)),
                   (1010, 'Community Covenant', ImageFont.truetype(POP, 54), (226, 216, 240)), (1090, 'covenant.crispusmundo.com', ImageFont.truetype(POP, 44), (226, 216, 240)),
                   (1170, 'Subscribe @CommunityCovenantApp', ImageFont.truetype(POP, 44), (241, 200, 110))]:
    tw = d.textlength(t, font=f); d.text(((W - tw) / 2, y), t, font=f, fill=c)
end.save(f'{T}/end.png')
run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-t', '4', '-i', f'{T}/end.png', '-f', 'lavfi', '-t', '4', '-i', 'anullsrc=r=48000:cl=stereo',
     '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-shortest', f'{T}/end.mp4'])
segs.append(f'{T}/end.mp4')
open(f'{T}/all.txt', 'w').write(''.join(f"file '{p}'\n" for p in segs))
run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{T}/all.txt', '-c', 'copy', '-movflags', '+faststart', f'{D}/A_Jealous_God_Ep1.mp4'])
print('done', dur(f'{D}/A_Jealous_God_Ep1.mp4'))
