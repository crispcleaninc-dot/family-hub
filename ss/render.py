import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R = '/home/claude/ss1'
W, H, FPS = 1080, 1920, 30
ENC = ['-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS)]
ANTON = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
MONT = [f for f in os.popen('fc-list : file | grep -i "montserrat/Montserrat\\[wght\\]"').read().split(':\n') if f][0].strip().rstrip(':')
GOLD, CORAL, TURQ, IVORY = (255, 196, 61), (255, 111, 89), (38, 205, 196), (255, 248, 235)
os.makedirs(f'{R}/build', exist_ok=True)


def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))


def font(path, size, wght=None):
    f = ImageFont.truetype(path, size)
    if wght:
        try: f.set_variation_by_axes([wght])
        except Exception: pass
    return f


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines


def shadow_text(img, xy, text, f, fill, anchor='ma', stroke=0):
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    ds.text((xy[0] + 3, xy[1] + 5), text, font=f, fill=(0, 0, 0, 230), anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0, 230))
    sh = sh.filter(ImageFilter.GaussianBlur(6)); img.alpha_composite(sh)
    ImageDraw.Draw(img).text(xy, text, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=(20, 12, 4))


def caption_png(path, text, tag=None, speaker=None, kjv=False):
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    f = font(MONT, 54, 800); lines = wrap(d, text, f, 920)
    lh = 70; y0 = 1480 - lh * len(lines) // 2
    band = Image.new('RGBA', (W, H), (0, 0, 0, 0)); db = ImageDraw.Draw(band)
    db.rounded_rectangle((50, y0 - 40 - (50 if speaker else 0), W - 50, y0 + lh * len(lines) + (70 if tag else 30)), 28, fill=(10, 8, 6, 120))
    img.alpha_composite(band.filter(ImageFilter.GaussianBlur(2)))
    if speaker:
        shadow_text(img, (W // 2, y0 - 50), speaker.upper(), font(MONT, 34, 700), CORAL + (255,))
    for i, l in enumerate(lines):
        shadow_text(img, (W // 2, y0 + i * lh), l, f, IVORY + (255,), stroke=2)
    if tag:
        shadow_text(img, (W // 2, y0 + lh * len(lines) + 12), tag, font(MONT, 34, 700), GOLD + (255,))
    if kjv:
        b = ImageDraw.Draw(img); b.rounded_rectangle((50, 150, 230, 230), 18, fill=GOLD + (235,))
        b.text((140, 190), 'KJV', font=font(ANTON, 52), fill=(40, 24, 0, 255), anchor='mm')
    img.save(path)


def card_png(path, big, small=None, kicker=None, top=760, bigcolor=GOLD, size=150):
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img); y = top
    if kicker:
        shadow_text(img, (W // 2, y), kicker, font(MONT, 46, 800), CORAL + (255,), stroke=2); y += 90
    f = font(ANTON, size)
    for line in big:
        shadow_text(img, (W // 2, y), line, f, bigcolor + (255,), stroke=3); y += int(size * 1.08)
    if small:
        y += 30
        for line in small:
            shadow_text(img, (W // 2, y), line, font(MONT, 48, 700), IVORY + (255,)); y += 70
    img.save(path)


def label_png(path):
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    shadow_text(img, (W - 50, 70), 'Dramatization · AI-made video and voices', font(MONT, 28, 600), (255, 255, 255, 210), anchor='ra')
    img.save(path)


def clip_src(sid):
    m = f'{R}/mot/{sid}.mp4'
    return (m, 'mov') if os.path.exists(m) else (f'{R}/img/{sid}.webp', 'img')


def visual(sid, d, out, dim=0.0, blur=False):
    off = 0.0
    if '@' in sid: sid, off = sid.split('@'); off = float(off)
    src, kind = clip_src(sid)
    pre = 'crop=iw:ih*0.9:0:ih*0.1,' if sid == 's06' else ''
    post = (f',eq=brightness={-dim}:saturation=1.0' if dim else '') + (',boxblur=12:2' if blur else '')
    if kind == 'mov':
        L = dur(src) - off; fac = min(2.0, max(1.0, d / L))
        fc = (f'[0:v]{pre}scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setpts={fac}*PTS,fps={FPS},'
              f'split[a][b];[b]reverse[r];[a][r]concat=n=2,loop=loop=-1:size=32767,trim=duration={d},setpts=PTS-STARTPTS{post}[v]')
        cmd = ['ffmpeg', '-y', '-v', 'error', '-ss', str(off), '-i', src, '-filter_complex', fc, '-map', '[v]']
    else:
        n = int(d * FPS)
        fc = (f'[0:v]{pre}scale={W*2}:{H*2}:flags=lanczos,zoompan=z=\'1+0.0007*on\':x=\'iw/2-(iw/zoom/2)\':y=\'ih/2-(ih/zoom/2)\':d={n}:s={W}x{H}:fps={FPS}{post}[v]')
        cmd = ['ffmpeg', '-y', '-v', 'error', '-i', src, '-filter_complex', fc, '-map', '[v]', '-frames:v', str(n)]
    subprocess.run(cmd + ENC + [out], check=True)


def main(plan_file, outname):
    P = json.load(open(plan_file))
    label = f'{R}/build/label.png'; label_png(label)
    t = 0.0; voice = []; scenes = []
    for i, sc in enumerate(P):
        items = sc.get('items', []); lead = sc.get('lead', 0.35); gap = 0.3
        tl = lead; caps = []
        for j, it in enumerate(items):
            a = it['audio']; L = dur(a)
            voice.append((a, t + tl, it.get('gain', 1.0)))
            if it.get('text'):
                cp = f'{R}/build/cap_{i}_{j}.png'
                caption_png(cp, it['text'], it.get('tag'), it.get('speaker'), it.get('kjv', False))
                caps.append((cp, tl, tl + L + 0.15))
            tl += L + gap
        d = max(sc.get('min', 2.5), tl + sc.get('tail', 0.4))
        if sc.get('card'):
            cp = f'{R}/build/card_{i}.png'; cc = dict(sc["card"]); cc["bigcolor"] = tuple(cc.get("bigcolor", GOLD)); card_png(cp, **cc); caps.append((cp, 0, d + 1))
        shots = sc['shots']; parts = []
        for k, sid in enumerate(shots):
            pd = d / len(shots); pf = f'{R}/build/v_{i}_{k}.mp4'
            visual(sid, round(pd, 3), pf, sc.get('dim', 0.0), sc.get('blur', False)); parts.append(pf)
        base = parts[0]
        if len(parts) > 1:
            lst = f'{R}/build/l_{i}.txt'; open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
            base = f'{R}/build/vj_{i}.mp4'
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', base], check=True)
        ins = ['-i', base]; fc = '[0:v]null[v0]'; n = 0
        for (cp, a, b) in caps:
            ins += ['-i', cp]; n += 1
            fc += f';[v{n-1}][{n}:v]overlay=0:0:enable=\'between(t,{a:.2f},{b:.2f})\'[v{n}]'
        ins += ['-i', label]; n += 1; fc += f';[v{n-1}][{n}:v]overlay=0:0[v{n}]'
        fo = max(0.0, d - 0.25)
        fc += f';[v{n}]fade=in:st=0:d=0.25,fade=out:st={fo:.2f}:d=0.25,trim=duration={d:.3f}[vo]'
        out = f'{R}/build/scene_{i:02d}.tmp.mp4'
        subprocess.run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', fc, '-map', '[vo]'] + ENC + [out], check=True)
        os.replace(out, out.replace('.tmp', '')); scenes.append(out.replace('.tmp', ''))
        print(f'scene {i} {sc["shots"]} {d:.2f}s', flush=True); t += d
    total = t
    lst = f'{R}/build/scenes.txt'; open(lst, 'w').write(''.join(f"file '{s}'\n" for s in scenes))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', f'{R}/build/video.mp4'], check=True)
    # voice track
    ins, fc = [], ''
    for k, (a, st, g) in enumerate(voice):
        ins += ['-i', a]; ms = int(st * 1000)
        fc += f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g},adelay={ms}|{ms}[a{k}];'
    fc += ''.join(f'[a{k}]' for k in range(len(voice))) + f'amix=inputs={len(voice)}:normalize=0,apad,atrim=duration={total:.3f}[vo]'
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', fc, '-map', '[vo]', f'{R}/build/voice.wav'], check=True)
    # music bed: chain cues with crossfades, duck under voice
    cues = json.load(open(f'{R}/music.json'))
    ins = sum([['-i', c] for c in cues], []); fc = ''; prev = '0:a'
    for k in range(1, len(cues)):
        fc += f'[{prev}][{k}:a]acrossfade=d=3[m{k}];'; prev = f'm{k}'
    fc += f'[{prev}]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=duration={total:.3f},afade=out:st={total-3:.2f}:d=3[mo]'
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', fc, '-map', '[mo]', f'{R}/build/music.wav'], check=True)
    fc = ('[1:a]volume=0.32[m];[m][0:a]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];'
          '[0:a][md]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{R}/build/voice.wav', '-i', f'{R}/build/music.wav', '-filter_complex', fc,
                    '-map', '[a]', '-ar', '48000', f'{R}/build/mix.wav'], check=True)
    tmp = f'{R}/{outname}.tmp.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{R}/build/video.mp4', '-i', f'{R}/build/mix.wav', '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, f'{R}/{outname}.mp4'); print('done', total)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
