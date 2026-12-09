"""Builds a 2-hour YouTube live program in one language (es / fr / sw):
translated Wisdom Reels (app photos, AI voice in that language, settling music), subscribe breaks every 45 min,
then a Cover to Cover recap (dubbed Shorts for Days 1-21 + two full readings: dubbed fr/es audio, or Swahili subtitles), then more reels."""
import json, os, re, sys, time
exec(open('base.py').read())
L = json.load(open('lang.json'))[LANG]
TARGET = 2 * 3600
BOOKS = ['Genesis','Exodus','Leviticus','Numbers','Deuteronomy','Joshua','Judges','Ruth','1 Samuel','2 Samuel','1 Kings','2 Kings','1 Chronicles','2 Chronicles','Ezra','Nehemiah','Esther','Job','Psalms','Proverbs','Ecclesiastes','Song of Solomon','Isaiah','Jeremiah','Lamentations','Ezekiel','Daniel','Hosea','Joel','Amos','Obadiah','Jonah','Micah','Nahum','Habakkuk','Zephaniah','Haggai','Zechariah','Malachi','Matthew','Mark','Luke','John','Acts','Romans','1 Corinthians','2 Corinthians','Galatians','Ephesians','Philippians','Colossians','1 Thessalonians','2 Thessalonians','1 Timothy','2 Timothy','Titus','Philemon','Hebrews','James','1 Peter','2 Peter','1 John','2 John','3 John','Jude','Revelation']
BIB = json.load(open(L['bible']))['books'] if L['bible'] else None
# ---- translation (Google via deep-translator), cached per language
from deep_translator import GoogleTranslator
TRF = 'tr_%s.json' % LANG
TR = json.load(open(TRF)) if os.path.exists(TRF) else {}
GT = GoogleTranslator(source='en', target=LANG)
def tr(t):
    if not t: return t
    if t in TR: return TR[t]
    for k in range(5):
        try:
            v = GT.translate(t)
            if v: TR[t] = v; return v
        except Exception: time.sleep(2 + 3 * k)
    return t
def parse_ref(ref):
    m = re.match(r'^(.+?) (\d+)(?::(\d+)(?:-(\d+))?)?$', ref.strip())
    b = m.group(1); b = 'Psalms' if b == 'Psalm' else b
    return BOOKS.index(b), int(m.group(2)), m.group(3) and int(m.group(3)), m.group(4) and int(m.group(4))
def verse(r):
    """Scripture in the language: a public-domain Bible (es RV 1909, fr Synodale 1921) or machine translation (sw)."""
    try:
        bi, c, v1, v2 = parse_ref(r['ref'])
        if BIB:
            vs = BIB[bi]['chapters'][c - 1]['verses']
            if v1 is None: v1, v2 = 1, min(6, len(vs))
            txt = ' '.join(x['text'].strip() for x in vs if v1 <= x['verse'] <= (v2 or v1))
            if txt: return txt, None
    except Exception:
        pass
    return tr(r['verse']), None
def ref_name(ref):
    try:
        bi, c, v1, v2 = parse_ref(ref)
        nm = tr(BOOKS[bi] + ' ' + ref.split(' ')[-1]) if True else ref
        return nm
    except Exception:
        return ref
def tts(text, out, rate='-6%'):
    for k in range(4):
        try:
            run(['edge-tts', '--voice', L['voice'], '--rate=' + rate, '--text', text, '--write-media', out])
            if os.path.getsize(out) > 2000: return out
        except Exception: time.sleep(3)
    raise RuntimeError('tts failed')
# ---- reel cards
GOLD2, LAV = (241, 217, 153), (226, 216, 240)
def FI(sz):
    try: return F('serif_i.ttf', sz, 600)
    except Exception: return F('serif.ttf', sz)
def reel_card(r, t, path):
    im = Image.alpha_composite(bgpic(r['i'], r['i']).convert('RGBA'), GRAD); d = ImageDraw.Draw(im)
    x0, wd = 80, 700; items = []
    items.append((x0, 52, L['reels'] + ('  ·  ' + t['topic'].upper() if t.get('topic') else ''), F('sans.ttf', 20), GOLD2))
    y = 100; hs = 54
    while hs > 38 and len(wrap(d, t['hook'], F('serif.ttf', hs), wd)) > 2: hs -= 4
    for ln in wrap(d, t['hook'], F('serif.ttf', hs), wd)[:3]: items.append((x0, y, ln, F('serif.ttf', hs), CR)); y += int(hs * 1.15)
    y += 16; ts = 22
    while ts > 16 and len(wrap(d, t.get('thought', ''), F('sans.ttf', ts), wd)) > 4: ts -= 1
    for ln in wrap(d, t.get('thought', ''), F('sans.ttf', ts), wd): items.append((x0, y, ln, F('sans.ttf', ts), LAV)); y += int(ts * 1.4)
    y += 14; vs = 28
    while True:
        vl = wrap(d, '“' + t['verse'] + '”', FI(vs), wd - 20)
        if len(vl) <= 6 or vs <= 18: break
        vs -= 2
    vy0 = y
    for ln in vl[:8]: items.append((x0 + 20, y, ln, FI(vs), CR)); y += int(vs * 1.3)
    items.append((x0 + 20, y + 4, t['ref'] + ' (' + L['ver'] + ')', F('sans.ttf', 20), GOLD2)); y += 44
    if t.get('think'):
        for ln in wrap(d, L['think'] + '  ·  ' + t['think'], F('sans.ttf', 20), wd)[:2]: items.append((x0, y, ln, F('sans.ttf', 20), GOLD2)); y += 28
    items.append((x0, H - 62, L['foot'], F('sans.ttf', 18), (215, 205, 232)))
    cf = F('sans.ttf', 14); items.append((W - 30 - ImageDraw.Draw(im).textlength(L['credit'], font=cf), H - 34, L['credit'], cf, (200, 190, 220)))
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    for x, yy, tx, f, c in items: sd.text((x, yy), tx, font=f, fill=(0, 0, 0, 210))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(4))); d = ImageDraw.Draw(im)
    d.line([(x0 + 4, vy0 + 4), (x0 + 4, y - 50)], fill=GOLD2, width=3)
    for x, yy, tx, f, c in items: d.text((x, yy), tx, font=f, fill=c)
    im.convert('RGB').save(path)
R = json.load(open(CC + '/tools/share_data.json'))['reels']
mus = json.load(open(CC + '/assets/streamsafe/streamsafe.json'))['tracks']
POS = {'reel': ((DAY - dt.date(2026, 12, 9)).days * 230 + {'es': 0, 'fr': 117, 'sw': 61}[LANG]) % len(R), 'mus': 0}
def reel_t(r):
    vt, _ = verse(r)
    return dict(hook=tr(r['hook']), thought=tr(r.get('thought', '')), think=tr(r.get('think') or ''), topic=tr(r.get('topic') or ''),
                verse=vt, ref=ref_name(r['ref']))
def reels_block(name, target):
    parts, t = [], 0.0
    while t < target:
        r = R[POS['reel'] % len(R)]; POS['reel'] += 1
        try:
            x = reel_t(r)
            say = '. '.join(s for s in [x['hook'], x['thought'], x['verse'], x['ref']] if s)
            mp3 = os.path.join(WD, '%s_%d.mp3' % (name, len(parts))); tts(say, mp3)
            png = os.path.join(WD, '%s_%d.png' % (name, len(parts))); reel_card(r, x, png)
        except Exception as e:
            print('skip reel', r['i'], e); continue
        secs = round(dur(mp3) + 3.0, 2); o = os.path.join(WD, '%s_%03d.mp4' % (name, len(parts)))
        still(png, secs, o, mp3); parts.append(o); t += secs
    raw = os.path.join(WD, name + '_raw.mp4'); concat(parts, raw)
    bl = os.path.join(WD, name + '_bed.txt'); n = 0; tt = 0.0; lines = []
    while tt < t + 5:
        m = mus[(POS['mus'] + n) % len(mus)]; p = '%s/assets/streamsafe/%s' % (CC, m['file']); lines.append("file '%s'\n" % os.path.abspath(p)); tt += dur(p); n += 1
    POS['mus'] = (POS['mus'] + n) % len(mus); open(bl, 'w').write(''.join(lines)); bed = os.path.join(WD, name + '_bed.wav')
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', bl, '-t', str(t), '-ar', '48000', '-ac', '2', bed])
    out = os.path.join(WD, name + '.mp4')
    run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-i', bed, '-filter_complex',
         '[1:a]volume=0.14,afade=t=in:d=3,afade=t=out:st=%.2f:d=4[b];[0:a][b]amix=inputs=2:duration=first:normalize=0[a]' % (t - 4),
         '-map', '0:v', '-map', '[a]', '-c:v', 'copy', *AENC, out])
    json.dump(TR, open(TRF, 'w'), ensure_ascii=False)
    return out, t
# ---- subscribe breaks
def ad_card(title, path, key):
    im = Image.alpha_composite(bgpic('ad' + str(key)).convert('RGBA'), GRAD); ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rounded_rectangle([110, 150, W - 110, 560], radius=30, fill=PL + (225,)); im = Image.alpha_composite(im, ov).convert('RGB'); d = ImageDraw.Draw(im)
    y = sblock(d, 180, title, F('serif.ttf', 56), CR, 960)
    bf = F('sans.ttf', 30); labels = list(zip(L['buttons'], [(70, 70, 70), (204, 0, 0), (70, 70, 70)]))
    ws = [d.textlength(l, font=bf) + 56 for l, _ in labels]; x = (W - sum(ws) - 40) / 2; yb = max(y + 30, 380)
    for (l, c), w in zip(labels, ws):
        d.rounded_rectangle([x, yb, x + w, yb + 66], radius=33, fill=c); d.text((x + 28, yb + 14), l, font=bf, fill=(255, 255, 255)); x += w + 20
    sp = F('sans.ttf', 26); d.text(((W - d.textlength(L['spell'], font=sp)) / 2, yb + 96), L['spell'], font=sp, fill=GD)
    f2 = F('sans.ttf', 22); stext(d, ((W - d.textlength(L['adfoot'], font=f2)) / 2, H - 60), L['adfoot'], f2, CR); im.save(path)
AD_N = [0]
def make_ad():
    k = ((DAY - dt.date(2026, 12, 9)).days * 3 + AD_N[0]) % len(L['ads']); AD_N[0] += 1
    title, line = L['ads'][k]; png = os.path.join(WD, 'ad%d.png' % AD_N[0]); mp3 = os.path.join(WD, 'ad%d.mp3' % AD_N[0])
    ad_card(title, png, k); tts(line, mp3, '-2%')
    o = os.path.join(WD, 'ad%d.mp4' % AD_N[0]); still(png, round(dur(mp3) + 2.0, 2), o, mp3, 0.6); return o
NEXT_AD = [2700.0]; prog = []; segs = []
def now(): return sum(x[1] for x in segs)
def ad_check():
    if now() >= NEXT_AD[0]:
        a = make_ad(); prog.append(dict(at=round(now(), 1), what='Subscribe break')); segs.append((a, dur(a))); NEXT_AD[0] += 2700
def seg(path, label):
    ad_check(); prog.append(dict(at=round(now(), 1), what=label)); segs.append((path, dur(path)))
def card(name, txt, secs, say=None):
    png = os.path.join(WD, name + '.png'); title_card(png, *txt); o = os.path.join(WD, name + '.mp4')
    if say:
        mp3 = os.path.join(WD, name + '.mp3'); tts(say, mp3); secs = max(secs, dur(mp3) + 1.6)
        still(png, round(secs, 2), o, mp3, 0.6)
    else:
        still(png, secs, o)
    return o
def reels_until(t_end, tag):
    k = 0
    while t_end - now() > 30:
        chunk = min(t_end - now(), max(60, NEXT_AD[0] - now()))
        A, ta = reels_block('%s%d' % (tag, k), chunk); seg(A, 'Wisdom Reels'); k += 1
# ---- 1) welcome + reels (~45 min)
seg(card('intro', L['intro'], 8, L['intro_say']), 'Welcome')
reels_until(2700, 'rA')
# ---- 2) recap: dubbed Shorts, then two full readings
seg(card('rc', L['recap'], 5), 'Recap')
seg(card('sh', L['shorts'], 4), 'Cover to Cover Shorts')
for n in range(1, 22):
    ref = ('cc-redo:dub/Short_%s_Day%02d.mp4' % (LANG, n)) if n <= 14 else ('vids-b3:s/Short_%s_Day%d.mp4' % (LANG, n))
    try:
        nv = os.path.join(WD, 'sh%d.mp4' % n); norm(fetch(ref), nv); segs.append((nv, dur(nv)))
    except Exception as e:
        print('short missing', ref, e)
k0 = (DAY - dt.date(2026, 12, 9)).days * 2
for j in range(2):
    n = 15 + (k0 + j) % 7
    seg(card('rd%d' % j, [L['reading'][0] % n, L['reading'][1], L['reading'][2]], 5), 'Cover to Cover Day %d' % n)
    v = fetch('vids-b3:v/CtC_Day%d.mp4' % n); nv = os.path.join(WD, 'rv%d.mp4' % j)
    if LANG in ('es', 'fr'):
        a = fetch('aud-b3:CtC_Day%d_%s.m4a' % (n, LANG)); mix = os.path.join(WD, 'mx%d.mp4' % j)
        run(['ffmpeg', '-y', '-v', 'error', '-i', v, '-i', a, '-map', '0:v', '-map', '1:a', '-c', 'copy', '-shortest', mix]); norm(mix, nv)
    else:
        s = fetch('vids-b3:subs/Day%d_sw.srt' % n); tmp = os.path.join(WD, 'n%d.mp4' % j); norm(v, tmp)
        st = "FontName=Source Sans 3,FontSize=20,PrimaryColour=&H00FFFFFF,OutlineColour=&H00241430,BorderStyle=3,Outline=2,Shadow=0,Alignment=8,MarginV=26"
        run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-vf', "subtitles=%s:fontsdir=fonts:force_style='%s'" % (os.path.abspath(s), st), *VENC, '-c:a', 'copy', nv])
    segs.append((nv, dur(nv)))
# ---- 3) more reels to 2 hours, closing card
reels_until(TARGET - 30, 'rB')
seg(card('end', L['end'], 25), 'Closing')
concat([s[0] for s in segs], 'program.mp4')
T = dur('program.mp4'); json.dump(TR, open(TRF, 'w'), ensure_ascii=False)
json.dump(dict(lang=LANG, date=str(DAY), seconds=T, chapters=prog), open('program.json', 'w'), indent=1, ensure_ascii=False)
print('program', LANG, T / 3600, 'h')
