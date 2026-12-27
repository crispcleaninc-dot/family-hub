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
    br, p = ref.split(':', 1); out = os.path.join(WD, 'src_' + br + '_' + p.replace('/', '_').replace('+', '_'))
    if not os.path.exists(out):
        if '+' in p:  # a file saved in split parts: download each part and join them in order
            with open(out + '.tmp', 'wb') as fo:
                for q in p.split('+'):
                    run(['curl', '-sfL', '-o', out + '.part', FH + br + '/' + q]); fo.write(open(out + '.part', 'rb').read()); os.remove(out + '.part')
            os.rename(out + '.tmp', out)
        else: run(['curl', '-sfL', '-o', out, FH + br + '/' + p])
    return out
def concat(parts, out):
    lst = out + '.txt'; open(lst, 'w').write(''.join("file '%s'\n" % os.path.abspath(p) for p in parts))
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out])
# ---- Wisdom Reels blocks
R = [r for r in json.load(open(CC + '/tools/share_data.json'))['reels']
     if os.path.exists('%s/assets/reels%s/%d.mp3' % (CC, '-founder' if r.get('founder') else '', r['i'])) or os.path.exists('%s/assets/reels/%d.mp3' % (CC, r['i']))]
mus = json.load(open(CC + '/assets/streamsafe/streamsafe.json'))['tracks']
CALM = ['flute-drum-birds-wind.mp3', 'hand-drum-birds-wind.mp3']  # Dec 27 2026: she said get Kevin MacLeod's music out of her library (his songs got YouTube claims); settling-mix.mp3 contains two of his pieces, so it is out too
def calm_bed(v, out, t):
    """Voice video v -> out with a calm bed under it, ducked under speech. Tracks crossfade and carry on from block to block."""
    fs, L, k = [], 0.0, ST.get('calm', 0)
    while L < t + 6:
        n = CALM[k % len(CALM)]; k += 1; p = os.path.join(WD, 'calm_' + n[:-4] + '.wav')
        if not os.path.exists(p):
            run(['ffmpeg', '-y', '-v', 'error', '-i', '%s/assets/streamsafe/%s' % (CC, n), '-af', 'loudnorm=I=-24:TP=-3:LRA=9,aresample=48000', '-ac', '2', p])
        fs.append(p); L += dur(p) - (5 if len(fs) > 1 else 0)
    ST['calm'] = k % len(CALM); a = ['ffmpeg', '-y', '-v', 'error', '-i', v]
    for p in fs: a += ['-i', p]
    g, cur = '', '[1:a]'
    for i in range(2, len(fs) + 1): g += '%s[%d:a]acrossfade=d=5:c1=qsin:c2=qsin[x%d];' % (cur, i, i); cur = '[x%d]' % i
    g += '%satrim=0:%.2f,afade=t=in:d=2,afade=t=out:st=%.2f:d=4[b];' % (cur, t, max(0.1, t - 4))
    g += '[0:a]asplit[s][k];[b][k]sidechaincompress=threshold=0.02:ratio=3:attack=60:release=700:knee=4[bd];[s][bd]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.85:level=0[a]'
    run(a + ['-filter_complex', g, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', *AENC, out]); return out
def reels_block(name, target):
    parts, t, k = [], 0.0, ST['reel']
    while t < target:
        r = R[k % len(R)]; k += 1
        v = '%s/assets/reels-founder/%d.mp3' % (CC, r['i'])
        if not (r.get('founder') and os.path.exists(v)): v = '%s/assets/reels/%d.mp3' % (CC, r['i'])
        png = os.path.join(WD, 'r%d.png' % r['i']); reel_card(r, png); secs = round(dur(v) + 3.2, 2)
        o = os.path.join(WD, '%s_%03d.mp4' % (name, len(parts))); still(png, secs, o, v); parts.append(o); t += secs
    ST['reel'] = k % len(R); raw = os.path.join(WD, name + '_raw.mp4'); concat(parts, raw)
    # Dec 23 2026, her rule: Wisdom Reels are never read without background music. Calm tracks only (no drums),
    # turned down automatically while the voice is speaking.
    out = calm_bed(raw, os.path.join(WD, name + '.mp4'), t); return out, t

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
OUR_SONGS = ['flute-drum-birds-wind.mp3', 'hand-drum-birds-wind.mp3']  # Dec 27 2026: no Kevin MacLeod music (settling-mix.mp3 removed)
try: MJ = json.load(open('music.json'))  # Dec 21 2026: her approved songs (Our Music Catalog)
except Exception: MJ = {'opening': OUR_SONGS, 'closing': OUR_SONGS}
OUR_SONGS = MJ.get('closing') or OUR_SONGS
def opening_music(png, secs=35):
    f = MJ.get('opening') or OUR_SONGS; p = '%s/assets/streamsafe/%s' % (CC, f[DAY.toordinal() % len(f)])
    a = os.path.join(WD, 'open_music.m4a'); o = os.path.join(WD, 'open_music.mp4')
    run(['ffmpeg', '-y', '-v', 'error', '-i', p, '-t', str(secs), '-af', 'loudnorm=I=-18:TP=-2,afade=t=in:d=1.5,afade=t=out:st=%d:d=4' % (secs - 4), '-ar', '48000', '-ac', '2', '-c:a', 'aac', a])
    still(png, secs, o, a, 0.0); return o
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
# Dec 21 2026: NO starting music (her rule: the starting drum gives her a headache). The program opens on a strong
# moment in HER voice (founder-voice Wisdom Reels, words on screen, no music under them), then a quiet welcome card.
title_card(os.path.join(WD, 'intro.png'), 'Community Covenant', 'You are not alone', 'Scripture read aloud · read along at covenant.crispusmundo.com')
intro = os.path.join(WD, "intro.mp4"); still(os.path.join(WD, 'intro.png'), 5, intro)
ID = dur(intro)
# Dec 22 2026: her order for the morning: Wisdom Reels first, then the complete series movies with our short stories
# and films, a little music at the end.
FR = [r for r in R if r.get('founder') and os.path.exists('%s/assets/reels-founder/%d.mp3' % (CC, r['i']))]
hk = ST.get('hook', 0); hook_parts = []
for j in range(2 if FR else 0):
    r = FR[(hk + j) % len(FR)]; v = '%s/assets/reels-founder/%d.mp3' % (CC, r['i'])
    png = os.path.join(WD, 'hook%d.png' % j); reel_card(r, png); o = os.path.join(WD, 'hook%d.mp4' % j)
    still(png, round(dur(v) + 2.5, 2), o, v, 0.3); hook_parts.append(o)
ST['hook'] = (hk + 2) % max(1, len(FR))
# Dec 23 2026, her rule: the music we created plays at the beginning and at the end.
seg(opening_music(os.path.join(WD, 'intro.png'), 30), 'Opening music')
if hook_parts:
    hook = os.path.join(WD, 'hook.mp4'); concat(hook_parts, hook); hook = calm_bed(hook, os.path.join(WD, 'hook_m.mp4'), dur(hook)); seg(hook, 'Opening Word')
seg(intro, 'Welcome · Community Covenant')
import movies
# 1) Wisdom Reels first (her voices, calm music under them), about 25 minutes after the opening Word.
B, tb = reels_block('reelsA', 25 * 60); seg(B, 'Wisdom Reels')
# 2) Complete series movies (every part back to back, part cards between, no breaks inside a movie), each followed by
#    one or two of our short stories/films. Newest aired series episodes (The Unseen War, Auntie Bisi, The Broken Hedge)
#    lead the films pool so the day's new episode still airs.
END_AT = 3 * 3600 - 160
MV = [m for m in movies.MOVIES if m['air'] < str(DAY)]
SER = [x for x in json.load(open('series.json')) if x['lang'] == 'en' and x['air'] <= str(DAY)]
SER.sort(key=lambda x: x['air'], reverse=True)
fresh = sorted([x for x in SER if x['air'] >= str(DAY - dt.timedelta(1))], key=lambda x: (x['air'], x['series']))  # oldest first, so Ep 3 plays before Ep 4
FL = list(movies.FILMS)
fi = ST.get('film', 0) % max(1, len(FL)); films = fresh + FL[fi:] + FL[:fi]
pick, used_refs, nm, nf = [], set(), 0, 0
def play_item(c, label_top, label_big, sub, ad_ok=True):
    try: src = fetch(c)
    except Exception: return False
    i = len(pick); png = os.path.join(WD, 'ct%d.png' % i); title_card(png, label_top, label_big, sub)
    tc = os.path.join(WD, 'ct%d.mp4' % i); still(png, 4, tc)
    if ad_ok: seg(tc, '%s · %s' % (label_top, label_big))
    else: prog.append(dict(at=round(sum(x[1] for x in segs), 1), what='%s · %s' % (label_top, label_big))); segs.append((tc, dur(tc)))
    nv = os.path.join(WD, 'rv%d.mp4' % i); norm(src, nv); segs.append((nv, dur(nv))); pick.append(dict(series=label_top, title=label_big, ref=c))
    return True
def left(): return END_AT - sum(x[1] for x in segs)
mi = ST.get('movie', 0) % max(1, len(MV))
order = MV[mi:] + MV[:mi]
for m in order:
    if left() < 15 * 60: break
    n = len(m['parts'])
    # series opening card (subscribe break may come before it, never inside the movie)
    png = os.path.join(WD, 'mv%d.png' % nm); title_card(png, 'The complete series', m['series'], 'All %d parts, back to back · Community Covenant' % n)
    mvc = os.path.join(WD, 'mv%d.mp4' % nm); still(png, 6, mvc); seg(mvc, 'Complete series · ' + m['series'])
    for k2, (pt, ref) in enumerate(m['parts'], 1):
        play_item(ref, m['series'], 'Part %d of %d · %s' % (k2, n, pt), 'Keep watching · Community Covenant', ad_ok=False)
    nm += 1; ST['movie'] = (MV.index(m) + 1) % len(MV)
    for _ in range(2):
        while films and (films[0]['ref'] in used_refs): films.pop(0)
        if not films or left() < 8 * 60: break
        c = films.pop(0); used_refs.add(c['ref'])
        if play_item(c['ref'], c['series'], c['title'], 'Keep watching · Community Covenant'): nf += 1
        if c in FL: ST['film'] = (FL.index(c) + 1) % len(FL)
# 3) fill what is left with more films, then Wisdom Reels
while films and left() > 8 * 60:
    c = films.pop(0)
    if c['ref'] in used_refs: continue
    used_refs.add(c['ref'])
    if play_item(c['ref'], c['series'], c['title'], 'Keep watching · Community Covenant') and c in FL: ST['film'] = (FL.index(c) + 1) % len(FL)
k = 0
while left() > 30:
    B, tb = reels_block('reelsB%d' % k, min(600, left())); seg(B, 'Wisdom Reels'); k += 1
sn = []
title_card(os.path.join(WD, 'end.png'), 'Thank you for reading with us', 'Community Covenant', 'covenant.crispusmundo.com · Subscribe @CommunityCovenantApp · Faith and Findings Forum on Facebook · New programs all day, every day')
# a little music at the end: our approved song under the closing card, about two and a half minutes
still(os.path.join(WD, 'end.png'), 150, os.path.join(WD, 'end.mp4')); seg(with_song(os.path.join(WD, 'end.mp4')), 'Closing music')
concat([s[0] for s in segs], 'program.mp4')
T = dur('program.mp4'); ST['last'] = str(DAY)
json.dump(ST, open('state.json', 'w')); json.dump(dict(date=str(DAY), seconds=T, chapters=prog, recap=pick, snippets=sn), open('program.json', 'w'), indent=1)
print('program', T / 3600, 'h', len(pick), 'recap items')
