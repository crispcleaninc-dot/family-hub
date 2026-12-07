"""Builds one morning's 3-hour live program (5-8 AM ET) for StreamYard pre-recorded streaming.
5-6 Wisdom Reels (app reels, app voices, Live-mode settling music) | 6-7 recap of aired videos | 7-8 day's snippet + more Wisdom Reels."""
import json, os, subprocess, sys, datetime as dt, textwrap
from PIL import Image, ImageDraw, ImageFont
import catalog
DAY = dt.date.fromisoformat(sys.argv[1]); CC = sys.argv[2]; FH = 'https://raw.githubusercontent.com/crispcleaninc-dot/family-hub/'
W, H, FPS = 1280, 720, 30; WD = 'work'; os.makedirs(WD, exist_ok=True)
ST = json.load(open('state.json')); FONT = 'fonts/'
PL, CR, GD, INK = (61, 43, 86), (245, 239, 228), (184, 147, 74), (40, 32, 48)
def F(n, s): return ImageFont.truetype(FONT + n, s)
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
def reel_card(r, path):
    im = Image.new('RGB', (W, H), CR); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 64], fill=PL); t = 'COMMUNITY COVENANT  ·  WISDOM REELS  ·  LIVE'
    d.text(((W - d.textlength(t, font=F('sans.ttf', 22))) / 2, 19), t, font=F('sans.ttf', 22), fill=GD)
    y = block(d, 92, (r.get('topic') or '').upper(), F('sans.ttf', 22), GD)
    y = block(d, y + 6, r['hook'], F('serif.ttf', 58), PL, 1100, gap=4)
    y = block(d, y + 10, r.get('thought', ''), F('sans.ttf', 28), INK, 1000)
    vf = F('serif.ttf', 32); lines = wrap(d, r['verse'], vf, 1000); bh = len(lines) * 40 + 76
    top = max(y + 18, H - 70 - bh); d.rounded_rectangle([110, top, W - 110, top + bh], radius=22, fill=PL)
    yy = top + 20
    for ln in lines: d.text(((W - d.textlength(ln, font=vf)) / 2, yy), ln, font=vf, fill=CR); yy += 40
    rf = F('sans.ttf', 24); rt = r['ref'] + ' · KJV'; d.text(((W - d.textlength(rt, font=rf)) / 2, yy + 6), rt, font=rf, fill=GD)
    ft = 'covenant.crispusmundo.com  ·  Read the Word every day with us'; f2 = F('sans.ttf', 20)
    d.text(((W - d.textlength(ft, font=f2)) / 2, H - 38), ft, font=f2, fill=PL); im.save(path)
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
R = [r for r in json.load(open(CC + '/tools/share_data.json'))['reels']
     if os.path.exists('%s/assets/reels%s/%d.mp3' % (CC, '-founder' if r.get('founder') else '', r['i'])) or os.path.exists('%s/assets/reels/%d.mp3' % (CC, r['i']))]
mus = json.load(open(CC + '/assets/streamsafe/streamsafe.json'))['tracks']
def reels_block(name, target):
    parts, t, k = [], 0.0, ST['reel']
    while t < target:
        r = R[k % len(R)]; k += 1
        v = '%s/assets/reels-founder/%d.mp3' % (CC, r['i'])
        if not (r.get('founder') and os.path.exists(v)): v = '%s/assets/reels/%d.mp3' % (CC, r['i'])
        png = os.path.join(WD, 'r%d.png' % r['i']); reel_card(r, png); secs = round(dur(v) + 3.2, 2)
        o = os.path.join(WD, '%s_%03d.mp4' % (name, len(parts))); still(png, secs, o, v); parts.append(o); t += secs
    ST['reel'] = k % len(R); raw = os.path.join(WD, name + '_raw.mp4'); concat(parts, raw)
    # settling music bed under the voices
    bl = os.path.join(WD, name + '_bed.txt'); n = 0; tt = 0.0; lines = []
    while tt < t + 5:
        m = mus[(ST['mus'] + n) % len(mus)]; p = '%s/assets/streamsafe/%s' % (CC, m['file']); lines.append("file '%s'\n" % os.path.abspath(p)); tt += dur(p); n += 1
    ST['mus'] = (ST['mus'] + n) % len(mus); open(bl, 'w').write(''.join(lines)); bed = os.path.join(WD, name + '_bed.wav')
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', bl, '-t', str(t), '-ar', '48000', '-ac', '2', bed])
    out = os.path.join(WD, name + '.mp4')
    run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-i', bed, '-filter_complex',
         '[1:a]volume=0.14,afade=t=in:d=3,afade=t=out:st=%.2f:d=4[b];[0:a][b]amix=inputs=2:duration=first:normalize=0[a]' % (t - 4),
         '-map', '0:v', '-map', '[a]', '-c:v', 'copy', *AENC, out])
    return out, t
prog = []; segs = []
def seg(path, label):
    prog.append(dict(at=round(sum(s[1] for s in segs), 1), what=label)); segs.append((path, dur(path)))
intro = os.path.join(WD, "intro.mp4"); norm(fetch("stream-intro:Community_Covenant_Intro.mp4"), intro)
ID = dur(intro)
seg(intro, 'Welcome · Community Covenant')
A, ta = reels_block('reelsA', 3600 - ID - 6)
seg(A, 'Wisdom Reels')
# ---- recap hour
title_card(os.path.join(WD, 'rc.png'), 'Recap', 'Catch up on what you missed', 'Faith and Findings · Community Covenant')
still(os.path.join(WD, 'rc.png'), 5, os.path.join(WD, 'rc.mp4')); seg(os.path.join(WD, 'rc.mp4'), 'Recap')
aired = [c for c in catalog.C if c['air'] < str(DAY)]
yday = [c for c in aired if c['air'] == str(DAY - dt.timedelta(1))]
queue = [c for c in aired if c not in yday]
pick, rt, budget, qi = [], 0.0, 3600 - 5 - ID - 4, ST['recap']
for c in yday + queue[qi:] + queue[:qi]:
    if len(pick) and c in pick: continue
    try: src = fetch(c['ref'])
    except Exception: continue
    d = dur(src) + 4
    if rt + d > budget + 120:
        if rt > budget - 300: break
        continue
    pick.append(c); rt += d
    if c in queue: ST['recap'] = queue.index(c) + 1
    if rt >= budget: break
for i, c in enumerate(pick):
    png = os.path.join(WD, 'ct%d.png' % i); title_card(png, c['series'], c['title'], 'First aired ' + dt.date.fromisoformat(c['air']).strftime('%B %-d'))
    tc = os.path.join(WD, 'ct%d.mp4' % i); still(png, 4, tc); seg(tc, 'Recap: %s · %s' % (c['series'], c['title']))
    nv = os.path.join(WD, 'rv%d.mp4' % i); norm(fetch(c['ref']), nv); segs.append((nv, dur(nv)))
seg(intro, 'Community Covenant · how to join')
# ---- 7-8: today's snippet + more reels
sn = catalog.snippets(DAY); used = 0.0
if sn:
    title_card(os.path.join(WD, 'td.png'), DAY.strftime('%A, %B %-d'), "Today's reading", 'Full reading tonight at 7 PM · Faith and Findings + YouTube')
    still(os.path.join(WD, 'td.png'), 5, os.path.join(WD, 'td.mp4')); seg(os.path.join(WD, 'td.mp4'), "Today's snippet")
    for i, s in enumerate(sn):
        nv = os.path.join(WD, 'sn%d.mp4' % i); norm(fetch(s['ref']), nv); segs.append((nv, dur(nv)))
used = sum(s[1] for s in segs)
B, tb = reels_block('reelsB', max(600, 3 * 3600 - used - 40))
seg(B, 'Wisdom Reels')
title_card(os.path.join(WD, 'end.png'), 'Thank you for reading with us', 'Community Covenant', 'covenant.crispusmundo.com · Subscribe @CommunityCovenantApp · Faith and Findings Forum on Facebook · Live again tomorrow 5 AM ET')
still(os.path.join(WD, 'end.png'), 30, os.path.join(WD, 'end.mp4')); seg(os.path.join(WD, 'end.mp4'), 'Closing')
concat([s[0] for s in segs], 'program.mp4')
T = dur('program.mp4'); ST['last'] = str(DAY)
json.dump(ST, open('state.json', 'w')); json.dump(dict(date=str(DAY), seconds=T, chapters=prog, recap=pick, snippets=sn), open('program.json', 'w'), indent=1)
print('program', T / 3600, 'h', len(pick), 'recap items')
