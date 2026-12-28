"""One long Community Covenant program (2-3 h) built around that day's Cover to Cover reading, in her order:
1 Welcome + where we are | 2 the reading, read aloud in full, words on screen | 3 What just happened (recap)
4 Wisdom Reels matched to the reading, each introduced by one line | 5 the modern-day take | 6 questions, prayer, invitation
7 gospel music under the day's key verses. A title card for each part and a short bridge in her voice copy between parts.
usage: python3 long8/long8.py YYYY-MM-DD angle   (needs cc/ = community-covenant checkout, vo/ = her voice lines)"""
import json, os, subprocess, sys, hashlib, textwrap, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plan import plan, key, J, sentences
DATE, ANG = sys.argv[1], sys.argv[2]; CC = 'cc'; FH = 'https://raw.githubusercontent.com/crispcleaninc-dot/family-hub/'
X, A, P = plan(DATE, ANG)
W, H, FPS = 1280, 720, 30; WD = 'work'; os.makedirs(WD, exist_ok=True); FONT = 'fonts/'
PL, CR, GD, GOLD2, LAV = (61, 43, 86), (245, 239, 228), (184, 147, 74), (241, 217, 153), (226, 216, 240)
VENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24', '-maxrate', '3M', '-bufsize', '6M', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-g', str(FPS * 2)]
AENC = ['-c:a', 'aac', '-b:a', '128k', '-ar', '48000', '-ac', '2']
def run(c): subprocess.run(c, check=True)
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode())
_FC = {}
def F(n, s):
    k = (n, s)
    if k not in _FC:
        f = ImageFont.truetype(FONT + n, s)
        try: f.set_variation_by_axes([600])
        except Exception: pass
        _FC[k] = f
    return _FC[k]
def wrap(d, t, f, w):
    out, line = [], ''
    for word in t.split():
        test = (line + ' ' + word).strip()
        if d.textlength(test, font=f) <= w: line = test
        else: out.append(line); line = word
    if line: out.append(line)
    return out
def stext(d, xy, t, f, fill):
    x, y = xy
    for dx, dy in ((2, 2), (1, 1)): d.text((x + dx, y + dy), t, font=f, fill=(0, 0, 0))
    d.text((x, y), t, font=f, fill=fill)
def cblock(d, y, t, f, fill, w=1080, gap=10):
    for ln in wrap(d, t, f, w):
        tw = d.textlength(ln, font=f); stext(d, ((W - tw) / 2, y), ln, f, fill); y += f.size + gap
    return y
def fetch(ref):
    br, p = ref.split(':', 1); out = os.path.join(WD, 'src_' + br + '_' + p.replace('/', '_'))
    if not os.path.exists(out): run(['curl', '-sfL', '--retry', '4', '-o', out, FH + br + '/' + p])
    return out
# ---- backgrounds: blurred stills from the day's reading (period pictures, no modern objects)
READ = fetch(X['reading']); RD = dur(READ); BG = []
for i in range(14):
    p = os.path.join(WD, 'bg%02d.jpg' % i)
    run(['ffmpeg', '-y', '-v', 'error', '-ss', '%.1f' % (40 + (RD - 80) * i / 13), '-i', READ, '-frames:v', '1', '-vf', 'scale=%d:%d' % (W, H), p])
    if os.path.exists(p): BG.append(p)
def bg(k, blur=14, dark=0.45):
    im = Image.open(BG[int(hashlib.md5(str(k).encode()).hexdigest(), 16) % len(BG)]).convert('RGB')
    im = im.crop((0, 40, W, H - 150)).resize((W, H)).filter(ImageFilter.GaussianBlur(blur))  # crop off the burned-in captions first
    return Image.blend(im, Image.new('RGB', (W, H), (18, 10, 30)), dark)
def card(path, k, top, big, body=None, small=None):
    im = bg(k); d = ImageDraw.Draw(im)
    y = 150 if body else 230
    y = cblock(d, y, top.upper(), F('sans.ttf', 28), GOLD2)
    y = cblock(d, y + 16, big, F('serif.ttf', 66 if len(big) < 40 else 54), CR, 1120)
    if body:
        y += 20; bf = F('sans.ttf', 34 if len(body) < 220 else 28)
        y = cblock(d, y, body, bf, LAV, 1040, 8)
    if small: cblock(d, H - 70, small, F('sans.ttf', 22), (215, 205, 232))
    im.save(path)
def still(png, secs, out, audio=None, delay=0.6):
    a = ['-i', audio] if audio else ['-f', 'lavfi', '-t', str(secs), '-i', 'anullsrc=r=48000:cl=stereo']
    af = ['-af', 'adelay=%d|%d,apad,aresample=48000' % (delay * 1000, delay * 1000)] if audio else []
    run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-t', '%.2f' % secs, '-i', png, *a, *af, '-t', '%.2f' % secs, '-tune', 'stillimage', *VENC, *AENC, '-shortest', out])
def norm(src, out, delogo=False):
    pre = 'delogo=x=12:y=10:w=500:h=36,' if delogo else ''
    fc = ("[0:v]%ssplit[a][b];[a]scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,boxblur=24:2,eq=brightness=-0.08[bg];"
          "[b]scale=%d:%d:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,fps=%d,format=yuv420p[v];"
          "[0:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a2]" % (pre, W, H, W, H, W, H, FPS))
    run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-filter_complex', fc, '-map', '[v]', '-map', '[a2]', *VENC, *AENC, out])
def concat(parts, out):
    lst = out + '.txt'; open(lst, 'w').write(''.join("file '%s'\n" % os.path.abspath(p) for p in parts))
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out])
# ---- her voice copy (F5, made in the step before); edge voice only if a line failed there
FALLBACK = []
FALLBACK = []
def voice(t):
    """Her voice copy when every sentence of the line was made in the F5 step; otherwise the second narrator."""
    k = key(t); o = os.path.join(WD, k + '.m4a')
    if os.path.exists(o): return o
    ws = [os.path.join('vo', key(s) + '.wav') for s in sentences(t)]
    if ws and all(os.path.exists(w) and os.path.getsize(w) > 20000 for w in ws):
        lst = os.path.join(WD, k + '.txt'); gap = os.path.join(WD, 'gap.wav')
        if not os.path.exists(gap): run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', '0.3', gap])
        parts = []
        for w in ws:
            c = os.path.join(WD, os.path.basename(w)[:-4] + '_c.wav')
            if not os.path.exists(c): run(['ffmpeg', '-y', '-v', 'error', '-i', w, '-ar', '24000', '-ac', '1', c])
            parts += [c, gap]
        open(lst, 'w').write(''.join("file '%s'\n" % os.path.abspath(p) for p in parts[:-1]))
        run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-af', 'highpass=f=70,loudnorm=I=-16:TP=-1.5,aresample=48000', '-ac', '2', '-c:a', 'aac', o])
        HER.append(t[:40]); return o
    e = os.path.join(WD, k + '_e.mp3')
    if not os.path.exists(e):
        FALLBACK.append(t[:60])
        for i in range(4):
            try: run(['edge-tts', '--voice', 'en-US-AvaMultilingualNeural', '--rate=-6%', '--text', t, '--write-media', e]); break
            except Exception: import time; time.sleep(5)
    run(['ffmpeg', '-y', '-v', 'error', '-i', e, '-af', 'loudnorm=I=-16:TP=-1.5,aresample=48000', '-ac', '2', '-c:a', 'aac', o]); return o
HER = []
# ---- music: her three approved songs under reels and voices (turned down under speech)
CALM = [n for n in ['settling-mix.mp3', 'flute-drum-birds-wind.mp3', 'hand-drum-birds-wind.mp3'] if os.path.exists('%s/assets/streamsafe/%s' % (CC, n))]  # only tracks still in the repo (Kevin MacLeod files deleted Dec 27)
_ck = [abs(hash(DATE + ANG)) % len(CALM)]
def track_wav(n, lufs):
    p = os.path.join(WD, 'm_%s_%d.wav' % (n[:-4], -lufs))
    if not os.path.exists(p):
        run(['ffmpeg', '-y', '-v', 'error', '-i', '%s/assets/streamsafe/%s' % (CC, n), '-af', 'loudnorm=I=%d:TP=-2:LRA=9,aresample=48000' % lufs, '-ac', '2', p])
    return p
def bed_audio(names, t, lufs, xf=5):
    fs, L = [], 0.0
    i = 0
    while L < t + 6:
        p = track_wav(names[i % len(names)], lufs); i += 1; fs.append(p); L += dur(p) - (xf if len(fs) > 1 else 0)
    return fs
def calm_bed(v, out):
    t = dur(v); fs = []; L = 0.0
    while L < t + 6:
        n = CALM[_ck[0] % len(CALM)]; _ck[0] += 1; p = track_wav(n, -24); fs.append(p); L += dur(p) - (5 if len(fs) > 1 else 0)
    a = ['ffmpeg', '-y', '-v', 'error', '-i', v]
    for p in fs: a += ['-i', p]
    g, cur = '', '[1:a]'
    for i in range(2, len(fs) + 1): g += '%s[%d:a]acrossfade=d=5:c1=qsin:c2=qsin[x%d];' % (cur, i, i); cur = '[x%d]' % i
    g += '%satrim=0:%.2f,afade=t=in:d=2,afade=t=out:st=%.2f:d=3[b];' % (cur, t, max(0.1, t - 3))
    g += '[0:a]asplit[s][k];[b][k]sidechaincompress=threshold=0.02:ratio=3:attack=60:release=700:knee=4[bd];[s][bd]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.85:level=0[a]'
    run(a + ['-filter_complex', g, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', *AENC, out]); return out
# ---- program assembly
segs, chapters = [], []
def T(): return sum(s[1] for s in segs)
def add(path, label=None):
    if label: chapters.append(dict(at=round(T(), 1), what=label))
    segs.append((path, dur(path)))
N = [0]
def nm(s): N[0] += 1; return os.path.join(WD, '%04d_%s' % (N[0], s))
def spoken(png, t, pad=1.4):
    a = voice(t); o = nm('sp.mp4'); still(png, dur(a) + pad, o, a, 0.5); return o
def part_card(i, p):
    png = nm('pc.png'); card(png, 'pc%d' % i, 'Part %d of 7 · %s' % (i, A['name']), p['title'], small='Community Covenant · Cover to Cover Day %d' % X['day'])
    o = nm('pc.mp4'); still(png, 4, o); return o
def voiced_block(pieces, label):
    raw = nm('blk_raw.mp4'); concat(pieces, raw); out = calm_bed(raw, nm('blk.mp4')); add(out, label)
# opening: her approved song alone under the program title
png = nm('open.png'); card(png, 'open', 'Community Covenant · ' + A['name'], X['book'], 'Cover to Cover · Day %d of 365 · King James Version' % X['day'], 'covenant.crispusmundo.com')
op = nm('open.mp4'); still(png, 20, op); mus = track_wav(CALM[0], -18); o2 = nm('open_m.mp4')
run(['ffmpeg', '-y', '-v', 'error', '-i', op, '-i', mus, '-filter_complex', '[1:a]atrim=0:20,afade=t=in:d=1.5,afade=t=out:st=16:d=4[a]', '-map', '0:v', '-map', '[a]', '-c:v', 'copy', *AENC, '-t', '20', o2])
add(o2, 'Opening')
# 1 Welcome
p = P[0]; png = nm('w.png'); card(png, 'w', 'Where we are today', X['book'], X['where'].replace('Today we\'re in ', '').replace('Tonight we\'re in ', ''))
voiced_block([part_card(1, p), spoken(png, p['lines'][0])], 'Part 1 · Welcome · where we are in the Bible')
# 2 Reading
p = P[1]; png = nm('r.png'); card(png, 'r', 'Read along', X['book'] + ' (KJV)', 'Every word read exactly as written · read along in the Community Covenant app')
voiced_block([part_card(2, p), spoken(png, p['lines'][0])], None)
chapters.append(dict(at=round(T() - dur(segs[-1][0]), 1), what="Part 2 · Today's Reading · %s (KJV)" % X['book']))
rv = nm('read.mp4'); norm(READ, rv, delogo=True); add(rv)
# 3 Recap
p = P[2]; pieces = [part_card(3, p)]
png = nm('rc0.png'); card(png, 'rc0', 'What just happened', X['book']); pieces.append(spoken(png, p['lines'][0]))
for j, t in enumerate(p['lines'][1:3] if os.environ.get('QUICK') else p['lines'][1:], 1):
    png = nm('rc.png'); card(png, 'rc%d' % j, 'What just happened · %d of %d' % (j, len(p['lines']) - 1), X['book'], t); pieces.append(spoken(png, t, 1.0))
voiced_block(pieces, 'Part 3 · What just happened')
# 4 Wisdom Reels matched to the reading (no reel repeated within the day: each angle takes its own slice)
R = [r for r in json.load(open(CC + '/tools/share_data.json'))['reels'] if os.path.exists('%s/assets/reels/%d.mp3' % (CC, r['i']))]
TOP = X['topics'] + [t for t in A['topics_extra'] if t not in X['topics']]
ORDER = X.get('build') or list(J['angles'])
def pool_for(angle):
    a = J['angles'][angle]; top = a['topics_extra'] + [t for t in X['topics'] if t not in a['topics_extra']]
    return top
used = set()
for other in ORDER:  # earlier angles of the same day claim their reels first, deterministically
    top = pool_for(other); n = J['angles'][other]['reels']; pick = []
    cand = [r for t in top for r in R if r.get('topic') == t and r['i'] not in used]
    seen = set(); cand = [r for r in cand if not (r['i'] in seen or seen.add(r['i']))]
    # spread across topics: round-robin by topic
    by = {}
    for r in cand: by.setdefault(r['topic'], []).append(r)
    while len(pick) < n and any(by.values()):
        for t in top:
            if by.get(t) and len(pick) < n: pick.append(by[t].pop(0))
    if len(pick) < n:  # top up from any unused reel
        pick += [r for r in R if r['i'] not in used and r not in pick][:n - len(pick)]
    for r in pick: used.add(r['i'])
    if other == ANG: REELS = pick; break
if os.environ.get('QUICK'): REELS = REELS[:3]
TIES = X['tie']; tie_n = {}
def tie_for(topic):
    v = TIES.get(topic)
    if not v: return None
    k = tie_n.get(topic, 0); tie_n[topic] = k + 1; return v[k % len(v)]
PSETS = json.load(open('long8/photosets.json')); RSETS = json.load(open('long8/reel_sets.json'))
def photo(reel):
    st = PSETS.get(RSETS[reel] if reel < len(RSETS) else 'creation') or PSETS.get('creation') or []
    for k2 in range(len(st)):
        q = os.path.join('photos', st[(reel + k2) % len(st)] + '.jpg')
        if os.path.exists(q) and os.path.getsize(q) > 5000: return q
    return None
GRAD = Image.new('RGBA', (W, H), (0, 0, 0, 0)); _g = ImageDraw.Draw(GRAD)
for _x in range(W): _g.line([(_x, 0), (_x, H)], fill=(20, 12, 36, int(225 * max(0.0, 1 - _x / (W * 0.8)) ** 1.1)))
def reel_card(r, path):
    q = photo(r['i'])
    if q:
        im = Image.open(q).convert('RGB'); iw, ih = im.size; sc = max(W / iw, H / ih); im = im.resize((int(iw * sc) + 1, int(ih * sc) + 1))
        x0, y0 = (im.width - W) // 2, (im.height - H) // 2; im = im.crop((x0, y0, x0 + W, y0 + H))
    else: im = bg('reel%d' % r['i'], 8, 0.2)
    im = Image.alpha_composite(im.convert('RGBA'), GRAD).convert('RGB'); d = ImageDraw.Draw(im); x0, wd = 80, 700
    stext(d, (x0, 52), 'WISDOM REELS  ·  ' + r.get('topic', '').upper(), F('sans.ttf', 20), GOLD2); y = 100
    for ln in wrap(d, r['hook'], F('serif.ttf', 54), wd)[:2]: stext(d, (x0, y), ln, F('serif.ttf', 54), CR); y += 62
    y += 14
    for ln in wrap(d, r.get('thought', ''), F('sans.ttf', 22), wd)[:4]: stext(d, (x0, y), ln, F('sans.ttf', 22), LAV); y += 31
    y += 12; vs = 28
    verse = r['verse'].replace('LORD', 'Lord')
    while True:
        vl = wrap(d, '\u201c' + verse + '\u201d', F('serif_i.ttf', vs), wd - 20)
        if len(vl) <= 6 or vs <= 18: break
        vs -= 2
    vy = y
    for ln in vl: stext(d, (x0 + 20, y), ln, F('serif_i.ttf', vs), CR); y += int(vs * 1.3)
    stext(d, (x0 + 20, y + 4), r['ref'] + ' (KJV)', F('sans.ttf', 20), GOLD2); y += 40
    d.line([(x0 + 4, vy + 4), (x0 + 4, y - 40)], fill=GOLD2, width=3)
    if r.get('think'):
        for ln in wrap(d, 'THINK ON THIS  ·  ' + r['think'], F('sans.ttf', 20), wd)[:2]: stext(d, (x0, y), ln, F('sans.ttf', 20), GOLD2); y += 28
    stext(d, (x0, H - 62), 'Community Covenant  ·  covenant.crispusmundo.com', F('sans.ttf', 18), (215, 205, 232))
    im.save(path)
p = P[3]; pieces = [part_card(4, p)]
png = nm('rl.png'); card(png, 'rl', "Wisdom Reels for Today's Reading", X['book'], 'Each one chosen for what we just read'); pieces.append(spoken(png, p['lines'][0]))
REEL_LOG = []
for r in REELS:
    t = tie_for(r.get('topic'))
    if t:
        png = nm('tie.png'); card(png, 'tie%d' % r['i'], 'From today\'s reading · ' + X['book'], r.get('topic', ''), t); pieces.append(spoken(png, t, 0.6))
    v = '%s/assets/reels/%d.mp3' % (CC, r['i']); png = nm('reel.png'); reel_card(r, png); o = nm('reel.mp4'); still(png, dur(v) + 3.0, o, v, 0.5); pieces.append(o)
    REEL_LOG.append(dict(i=r['i'], topic=r.get('topic'), ref=r['ref']))
voiced_block(pieces, "Part 4 · Wisdom Reels for today's reading")
# 5 Modern-day take
p = P[4]; pieces = [part_card(5, p)]
png = nm('md.png'); card(png, 'md', 'The modern-day take', X['book'], 'Today\'s reading, in a story from our time'); pieces.append(spoken(png, p['lines'][0]))
voiced_block(pieces, 'Part 5 · The modern-day take')
for m, t in zip(A['modern'], p['lines'][1:]):
    ref, title, _ = X['modern'][m]
    try: src = fetch(ref)
    except Exception: continue  # episode not built: leave it out, keep the flow
    png = nm('ml.png'); card(png, 'ml' + m, 'The modern-day take', title.split(' · ')[0], ' · '.join(title.split(' · ')[1:]))
    raw = nm('ml_raw.mp4'); concat([spoken(png, t, 0.8)], raw); add(calm_bed(raw, nm('ml.mp4')), title)
    ev = nm('ep.mp4'); norm(src, ev); add(ev)
# 6 Reflect, pray, respond
p = P[5]; pieces = [part_card(6, p)]
png = nm('q.png'); card(png, 'q', 'Reflection questions', X['book'], '   '.join('%d. %s' % (i + 1, q) for i, q in enumerate(p['questions'])))
pieces.append(spoken(png, p['lines'][0], 6.0))
for j, t in enumerate(p['prayer']):
    png = nm('pr.png'); card(png, 'pr%d' % j, "Let's pray", 'Prayer for Day %d' % X['day'], t); pieces.append(spoken(png, t, 1.2))
png = nm('inv.png'); card(png, 'inv', 'Comment "Received"', 'Join Faith and Findings Forum', 'facebook.com/groups/faithandfindingsforum  ·  Free Community Covenant app: covenant.crispusmundo.com  ·  Subscribe @CommunityCovenantApp')
pieces.append(spoken(png, P[5]['lines'][-1], 3.0))
voiced_block(pieces, 'Part 6 · Reflect, pray and respond')
# 7 Key verses under gospel music, to fill the program
p = P[6]; png = nm('mu.png'); card(png, 'mu', 'Part 7 of 7 · ' + A['name'], "Today's Key Verses", 'Gospel music · read slowly and let the Word sink in')
raw = nm('mu_raw.mp4'); concat([spoken(png, p['lines'][0], 2.0)], raw); add(calm_bed(raw, nm('mu_b.mp4')), "Part 7 · Today's key verses with gospel music")
GOSPEL = ['settling-mix.mp3', 'kumasi-groove.mp3', 'canon-in-d-for-two-harps.mp3', 'flute-drum-birds-wind.mp3', 'bittersweet.mp3', 'savannah-sketch.mp3',
          'almost-new.mp3', 'hand-drum-birds-wind.mp3', 'fresh-air.mp3', 'deuces.mp3', 'string-impromptu-number-1.mp3', 'cipher.mp3', 'mana-two-part-1.mp3', 'slow-jam.mp3']
GOSPEL = [g for g in GOSPEL if os.path.exists('%s/assets/streamsafe/%s' % (CC, g))] or CALM
k0 = list(J['angles']).index(ANG) * 2 % len(GOSPEL); GOSPEL = GOSPEL[k0:] + GOSPEL[:k0]
END = 25.0; left = max(600.0, A['target'] - T() - END)
if os.environ.get('QUICK'): left = 70.0
VS = X['verses']; imgs = []
for j in range(len(VS) * 2):
    ref, txt = VS[j % len(VS)]; png = os.path.join(WD, 'vs%02d.png' % j)
    im = bg('vs%d' % j, 10, 0.5); d = ImageDraw.Draw(im)
    y = cblock(d, 130, 'Key verses · ' + X['book'], F('sans.ttf', 26), GOLD2)
    sz = 50 if len(txt) < 140 else 42 if len(txt) < 230 else 36
    y = cblock(d, y + 30, '\u201c' + txt + '\u201d', F('serif_i.ttf', sz), CR, 1060, 10)
    cblock(d, y + 24, ref + ' (KJV)', F('sans.ttf', 28), GOLD2); cblock(d, H - 64, 'Community Covenant · covenant.crispusmundo.com', F('sans.ttf', 20), (215, 205, 232))
    im.save(png); imgs.append(png)
per = 30.0; n = int(left // per) + 1; lst = os.path.join(WD, 'vs.txt')
with open(lst, 'w') as f:
    for j in range(n): f.write("file '%s'\nduration %.2f\n" % (os.path.abspath(imgs[j % len(imgs)]), per))
    f.write("file '%s'\n" % os.path.abspath(imgs[(n - 1) % len(imgs)]))
fs = bed_audio(GOSPEL, n * per, -18, 4); ma = ['ffmpeg', '-y', '-v', 'error']
for q in fs: ma += ['-i', q]
g, cur = '', '[0:a]'
for i in range(1, len(fs)): g += '%s[%d:a]acrossfade=d=4:c1=qsin:c2=qsin[x%d];' % (cur, i, i); cur = '[x%d]' % i
g += '%satrim=0:%.2f,afade=t=in:d=3,afade=t=out:st=%.2f:d=6[a]' % (cur, n * per, n * per - 6)
mwav = os.path.join(WD, 'gospel.wav'); run(ma + ['-filter_complex', g, '-map', '[a]', mwav])
sv = nm('slides.mp4')
run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', mwav, '-vf', 'fps=%d,format=yuv420p' % FPS, '-tune', 'stillimage', *VENC, *AENC, '-t', '%.2f' % (n * per), sv])
add(sv)
png = nm('end.png'); card(png, 'end', 'Thank you for reading with us', 'Community Covenant', 'Comment "Received" · Join Faith and Findings Forum on Facebook · Subscribe @CommunityCovenantApp · New programs all day, every day', 'covenant.crispusmundo.com')
eo = nm('end.mp4'); still(png, END, eo); e2 = nm('end_m.mp4'); mus = track_wav(CALM[-1], -18)
run(['ffmpeg', '-y', '-v', 'error', '-i', eo, '-i', mus, '-filter_complex', '[1:a]atrim=0:%.1f,afade=t=in:d=2,afade=t=out:st=%.1f:d=5[a]' % (END, END - 5), '-map', '0:v', '-map', '[a]', '-c:v', 'copy', *AENC, '-t', '%.1f' % END, e2])
add(e2, 'Closing')
concat([s[0] for s in segs], 'program.mp4')
TT = dur('program.mp4')
json.dump(dict(date=DATE, angle=ANG, name=A['name'], book=X['book'], day=X['day'], seconds=TT, chapters=chapters, reels=REEL_LOG,
               modern=[X['modern'][m][1] for m in A['modern']], music=GOSPEL, her_voice=HER, voice_fallback=FALLBACK), open('program.json', 'w'), indent=1)
print('program', DATE, ANG, round(TT / 3600, 2), 'h', len(REELS), 'reels', 'fallback lines:', len(FALLBACK))
