"""Builds one morning's 3-hour live program (5-8 AM ET) for StreamYard pre-recorded streaming.
5-6 Wisdom Reels (app reels, app voices, Live-mode settling music) | 6-7 recap of aired videos | 7-8 day's snippet + more Wisdom Reels."""
import json, os, subprocess, sys, datetime as dt, textwrap
from PIL import ImageFilter, Image, ImageDraw, ImageFont
import catalog
DAY = dt.date.fromisoformat(sys.argv[1]); CC = sys.argv[2]; FH = 'https://raw.githubusercontent.com/crispcleaninc-dot/family-hub/'
W, H, FPS = 1280, 720, 30; WD = 'work'; os.makedirs(WD, exist_ok=True)
ST = json.load(open('state.json')); FONT = 'fonts/'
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
def FI(sz):
    try: return F('serif_i.ttf', sz, 600)
    except Exception: return F('serif.ttf', sz)
GOLD2, LAV = (241, 217, 153), (226, 216, 240)
def reel_card(r, path):
    """Laid out like the app's Wisdom Reels: the reel's own photo, dark gradient on the left, words on the left."""
    im = Image.alpha_composite(bgpic(r['i'], r['i']).convert('RGBA'), GRAD); d = ImageDraw.Draw(im)
    x0, wd = 80, 700; items = []
    items.append((x0, 52, 'WISDOM REELS' + ('  ·  ' + r['topic'].upper() if r.get('topic') else ''), F('sans.ttf', 20), GOLD2))
    y = 100
    for ln in wrap(d, r['hook'], F('serif.ttf', 54), wd)[:2]: items.append((x0, y, ln, F('serif.ttf', 54), CR)); y += 62
    y += 16
    ts = 22
    while ts > 16 and len(wrap(d, r.get('thought', ''), F('sans.ttf', ts), wd)) > 4: ts -= 1
    for ln in wrap(d, r.get('thought', ''), F('sans.ttf', ts), wd): items.append((x0, y, ln, F('sans.ttf', ts), LAV)); y += int(ts * 1.4)
    y += 14; vs = 28
    while True:
        vl = wrap(d, '\u201c' + r['verse'] + '\u201d', FI(vs), wd - 20)
        if len(vl) <= 6 or vs <= 18: break
        vs -= 2
    vy0 = y
    for ln in vl: items.append((x0 + 20, y, ln, FI(vs), CR)); y += int(vs * 1.3)
    items.append((x0 + 20, y + 4, r['ref'] + ' (KJV)', F('sans.ttf', 20), GOLD2)); y += 44
    th = r.get('think')
    if th:
        for ln in wrap(d, 'THINK ON THIS  \u00b7  ' + th, F('sans.ttf', 20), wd)[:2]: items.append((x0, y, ln, F('sans.ttf', 20), GOLD2)); y += 28
    if r.get('founder'): items.append((x0, H - 92, 'Read by the founder', F('sans.ttf', 18), GOLD2))
    items.append((x0, H - 62, 'Community Covenant  \u00b7  covenant.crispusmundo.com', F('sans.ttf', 18), (215, 205, 232)))
    items.append((W - 370, H - 34, 'Photos: Unsplash', F('sans.ttf', 14), (200, 190, 220)))
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    for x, yy, t, f, c in items: sd.text((x, yy), t, font=f, fill=(0, 0, 0, 210))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(4))); d = ImageDraw.Draw(im)
    d.line([(x0 + 4, vy0 + 4), (x0 + 4, y - 50)], fill=GOLD2, width=3)
    for x, yy, t, f, c in items: d.text((x, yy), t, font=f, fill=c)
    im.convert('RGB').save(path)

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

ADS = [
 ("Like · Subscribe · Ring the bell", "If this Word is blessing you this morning, stop right now and tap Like. Then hit Subscribe. S, U, B, S, C, R, I, B, E. And tap the bell so you never miss the morning Word."),
 ("Why haven't you subscribed?", "Let me ask you something. Why are you still watching without subscribing? It's free. Tap Subscribe, ring that bell, and the Word will meet you here every morning at five."),
 ("Share it with one person", "Somebody you know needs this word today. Share this live with one person right now. Then like it, subscribe, and turn on the bell."),
 ("Read along in the app", "Want to read along? Open the Community Covenant app at covenant dot crispusmundo dot com. And while you're here, like, subscribe, and tap the bell."),
 ("Are you reading Community Covenant?", "Are you reading Community Covenant? If not, why not? Join us every morning. Like this live, subscribe to the channel, and hit the bell."),
 ("Faith comes by hearing", "Faith cometh by hearing, and hearing by the word of God. Keep hearing it every day. Subscribe on YouTube, join Faith and Findings on Facebook, and turn on the bell."),
 ("Don't watch alone", "Don't watch alone. Drop a comment and tell us where you're watching from. Then like, subscribe, and ring the bell so we can keep growing together."),
]
def ad_card(title, path, key):
    im = Image.alpha_composite(bgpic('ad' + str(key)).convert('RGBA'), GRAD); ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rounded_rectangle([140, 150, W - 140, 560], radius=30, fill=PL + (225,)); im = Image.alpha_composite(im, ov).convert('RGB'); d = ImageDraw.Draw(im)
    y = sblock(d, 180, title, F('serif.ttf', 56), CR, 960)
    bf = F('sans.ttf', 34); bx = [('👍  LIKE', (60, 60, 60)), ('SUBSCRIBE', (204, 0, 0)), ('🔔  BELL', (60, 60, 60))]
    labels = [('LIKE', (70, 70, 70)), ('SUBSCRIBE', (204, 0, 0)), ('TURN ON THE BELL', (70, 70, 70))]
    ws = [d.textlength(l, font=bf) + 60 for l, _ in labels]; x = (W - sum(ws) - 40) / 2; yb = max(y + 30, 380)
    for (l, c), w in zip(labels, ws):
        d.rounded_rectangle([x, yb, x + w, yb + 70], radius=35, fill=c); d.text((x + 30, yb + 14), l, font=bf, fill=(255, 255, 255)); x += w + 20
    sp = F('sans.ttf', 26); t = 'S · U · B · S · C · R · I · B · E'; d.text(((W - d.textlength(t, font=sp)) / 2, yb + 100), t, font=sp, fill=GD)
    ft = 'youtube.com/@CommunityCovenantApp  ·  Faith and Findings Forum on Facebook'; f2 = F('sans.ttf', 22)
    stext(d, ((W - d.textlength(ft, font=f2)) / 2, H - 60), ft, f2, CR); im.save(path)
AD_N = [0]
def make_ad():
    k = ((DAY - dt.date(2026, 12, 8)).days * 3 + AD_N[0]) % len(ADS); AD_N[0] += 1
    title, line = ADS[k]; png = os.path.join(WD, 'ad%d.png' % AD_N[0]); mp3 = os.path.join(WD, 'ad%d.mp3' % AD_N[0])
    ad_card(title, png, k); run(['edge-tts', '--voice', 'en-US-AvaMultilingualNeural', '--rate=-4%', '--text', line, '--write-media', mp3])
    o = os.path.join(WD, 'ad%d.mp4' % AD_N[0]); still(png, round(dur(mp3) + 2.0, 2), o, mp3, 0.6); return o
NEXT_AD = [2700.0]
prog = []; segs = []
def ad_check():
    t = sum(x[1] for x in segs)
    if t >= NEXT_AD[0]:
        a = make_ad(); prog.append(dict(at=round(t, 1), what='Subscribe break')); segs.append((a, dur(a))); NEXT_AD[0] += 2700
def seg(path, label):
    ad_check()
    prog.append(dict(at=round(sum(s[1] for s in segs), 1), what=label)); segs.append((path, dur(path)))
# Dec 16 2026: her drum at the start of every program, and one of our own songs under the closing card.
OUR_SONGS = ['flute-drum-birds-wind.mp3', 'settling-mix.mp3', 'hand-drum-birds-wind.mp3']
def drum_under(v, vol=0.45):
    d = fetch('stream-intro:Wisdom_Reels_Drum.mp3'); o = v[:-4] + '_drum.mp4'; t = dur(v)
    run(['ffmpeg', '-y', '-v', 'error', '-i', v, '-i', d, '-filter_complex',
         '[1:a]volume=%.2f,afade=t=out:st=%.2f:d=1.5[b];[0:a][b]amix=inputs=2:duration=first:normalize=0[a]' % (vol, max(0.1, t - 1.5)),
         '-map', '0:v', '-map', '[a]', '-c:v', 'copy', *AENC, o])
    return o
def with_song(v):
    p = '%s/assets/streamsafe/%s' % (CC, OUR_SONGS[DAY.toordinal() % len(OUR_SONGS)]); o = v[:-4] + '_song.mp4'; t = dur(v)
    run(['ffmpeg', '-y', '-v', 'error', '-i', v, '-stream_loop', '-1', '-i', p, '-filter_complex',
         '[1:a]atrim=0:%.2f,asetpts=N/SR/TB,loudnorm=I=-18:TP=-2,aresample=48000,afade=t=in:d=1.5,afade=t=out:st=%.2f:d=4[b];[0:a][b]amix=inputs=2:duration=first:normalize=0[a]' % (t, max(0.1, t - 4)),
         '-map', '0:v', '-map', '[a]', '-c:v', 'copy', *AENC, o])
    return o
_ir = fetch("stream-intro:Community_Covenant_Intro_drum.mp4"); _ic = os.path.join(WD, "intro_clean.mp4")  # Dec 16 2026: her drum intro replaces Clean Soul
run(["ffmpeg", "-y", "-v", "error", "-i", _ir, "-vf", "delogo=x=1150:y=1018:w=340:h=44", "-c:a", "copy", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", _ic])  # no on-screen AI text (her Dec 13 rule)
intro = os.path.join(WD, "intro.mp4"); norm(_ic, intro)
ID = dur(intro)
seg(intro, 'Welcome · Community Covenant')
tgt = 3600 - ID - 6; k = 0
while tgt > 30:
    now = sum(x[1] for x in segs); chunk = min(tgt, max(60, NEXT_AD[0] - now))
    A, ta = reels_block('reelsA%d' % k, chunk); seg(A, 'Wisdom Reels'); tgt -= ta; k += 1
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
    if rt + d > budget + 120: break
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
    title_card(os.path.join(WD, 'td.png'), DAY.strftime('%A, %B %-d'), "Today's reading", 'Read along in the Community Covenant app · Faith and Findings + YouTube')
    still(os.path.join(WD, 'td.png'), 5, os.path.join(WD, 'td.mp4')); seg(os.path.join(WD, 'td.mp4'), "Today's snippet")
    for i, s in enumerate(sn):
        nv = os.path.join(WD, 'sn%d.mp4' % i); norm(fetch(s['ref']), nv); segs.append((nv, dur(nv)))
used = sum(s[1] for s in segs)
tgt = max(600, 3 * 3600 - used - 40); k = 0
while tgt > 30:
    now = sum(x[1] for x in segs); chunk = min(tgt, max(60, NEXT_AD[0] - now))
    B, tb = reels_block('reelsB%d' % k, chunk); seg(B, 'Wisdom Reels'); tgt -= tb; k += 1
title_card(os.path.join(WD, 'end.png'), 'Thank you for reading with us', 'Community Covenant', 'covenant.crispusmundo.com · Subscribe @CommunityCovenantApp · Faith and Findings Forum on Facebook · New programs all day, every day')
still(os.path.join(WD, 'end.png'), 30, os.path.join(WD, 'end.mp4')); seg(with_song(os.path.join(WD, 'end.mp4')), 'Closing')
concat([s[0] for s in segs], 'program.mp4')
T = dur('program.mp4'); ST['last'] = str(DAY)
json.dump(ST, open('state.json', 'w')); json.dump(dict(date=str(DAY), seconds=T, chapters=prog, recap=pick, snippets=sn), open('program.json', 'w'), indent=1)
print('program', T / 3600, 'h', len(pick), 'recap items')
