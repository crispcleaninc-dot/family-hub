"""Builds a 2-hour YouTube live program in one language (es / fr / sw):
translated Wisdom Reels (app photos, AI voice in that language, settling music), subscribe breaks every 45 min,
then a Cover to Cover recap (dubbed Shorts for Days 1-21 + two full readings: dubbed fr/es audio, or Swahili subtitles), then more reels."""
import json, os, re, sys, time
exec(open('base.py').read())
L = json.load(open('lang.json'))[LANG]
TARGET = 2 * 3600
BOOKS = ['Genesis','Exodus','Leviticus','Numbers','Deuteronomy','Joshua','Judges','Ruth','1 Samuel','2 Samuel','1 Kings','2 Kings','1 Chronicles','2 Chronicles','Ezra','Nehemiah','Esther','Job','Psalms','Proverbs','Ecclesiastes','Song of Solomon','Isaiah','Jeremiah','Lamentations','Ezekiel','Daniel','Hosea','Joel','Amos','Obadiah','Jonah','Micah','Nahum','Habakkuk','Zephaniah','Haggai','Zechariah','Malachi','Matthew','Mark','Luke','John','Acts','Romans','1 Corinthians','2 Corinthians','Galatians','Ephesians','Philippians','Colossians','1 Thessalonians','2 Thessalonians','1 Timothy','2 Timothy','Titus','Philemon','Hebrews','James','1 Peter','2 Peter','1 John','2 John','3 John','Jude','Revelation']
BIB = json.load(open(L['bible']))['books'] if L['bible'] else None
DARBY = json.load(open('bib/FreJND.json'))['books'] if LANG == 'fr' else None
RVC = json.load(open('bib/SpaRV.json'))['books'] if LANG == 'fr' else None   # KJV-numbered verse counts, to catch Darby's Hebrew numbering
# ---- translations: NLLB machine translation (tr_all.json) with hand translations layered on top (hand_<lang>.json)
TR = {}
for f in ('tr_all.json', 'hand_%s.json' % LANG):
    if os.path.exists(f):
        d = json.load(open(f)); TR.update({k[len(LANG) + 1:]: v for k, v in d.items() if k.startswith(LANG + ':')})
NAMES = json.load(open('books.json'))[LANG]
SPOKEN = {'es': '%s, capítulo %d, versículo %d', 'fr': '%s, chapitre %d, verset %d', 'sw': '%s, sura ya %d, mstari wa %d'}[LANG]
def parse_ref(ref):
    m = re.match(r'^(.+?) (\d+)(?::(\d+)(?:-(\d+))?)?$', ref.strip())
    b = m.group(1); b = 'Psalms' if b == 'Psalm' else b
    return BOOKS.index(b), int(m.group(2)), m.group(3) and int(m.group(3)), m.group(4) and int(m.group(4))
VER = [L['ver']]
def verse(r):
    """Scripture in the language: es Reina-Valera 1909, fr Synodale 1921 (public domain), sw machine translation of the KJV."""
    if BIB:
        bi, c, v1, v2 = parse_ref(r['ref'])
        src, VER[0] = BIB, L['ver']
        if DARBY and 18 != bi < 39:
            src, VER[0] = DARBY, 'Darby 1885'
            if len(DARBY[bi]['chapters'][c - 1]['verses']) != len(RVC[bi]['chapters'][c - 1]['verses']): raise KeyError('numbering')
        vs = src[bi]['chapters'][c - 1]['verses']
        if v1 is None: v1, v2 = 1, min(6, len(vs))
        txt = ' '.join(x['text'].strip() for x in vs if v1 <= x['verse'] <= (v2 or v1))
        if bi == 18 and v1 == 1:
            m = re.match(r'^((Salmo|Al Músico|Masquil|Mictam|Cántico|Oración|Psaume|Au chef|Cantique|Prière|Maskil|Hymne|Méditation)[^.;]*[.;])\s+(.+)$', txt)
            if m: txt = m.group(3)
        if LANG == 'fr': txt = re.sub(r"([\u2019'])\s+", r'\1', txt)
        if txt: return txt
        raise KeyError('verse')
    return TR['verse:%d' % r['i']]
def ref_names(ref):
    bi, c, v1, v2 = parse_ref(ref)
    shown = NAMES[bi] + ref[len(ref.split(' ')[-1]) * -1 - 1:]
    shown = NAMES[bi] + ' ' + ref.split(' ')[-1]
    said = SPOKEN % (NAMES[bi], c, v1) if v1 else NAMES[bi] + ' ' + str(c)
    return shown, said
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
    items.append((x0 + 20, y + 4, t['ref'] + ' (' + t.get('ver', L['ver']) + ')', F('sans.ttf', 20), GOLD2)); y += 44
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
HAND = json.load(open('hand_%s.json' % LANG))
R = [r for r in json.load(open(CC + '/tools/share_data.json'))['reels'] if '%s:hook:%d' % (LANG, r['i']) in HAND and (BIB or 'verse:%d' % r['i'] in TR)]
print('reels available in', LANG, len(R), flush=True)
mus = json.load(open(CC + '/assets/streamsafe/streamsafe.json'))['tracks']
POS = {'reel': ((DAY - dt.date(2026, 12, 9)).days * 100 + {'es': 0, 'fr': 117, 'sw': 61}[LANG]) % len(R), 'mus': 0}
def reel_t(r):
    """Every field must exist in the language; a reel without a translation is skipped (never shown in English)."""
    g = lambda f: TR['%s:%d' % (f, r['i'])] if r.get(f) else ''
    shown, said = ref_names(r['ref'])
    return dict(hook=g('hook'), thought=g('thought'), think=g('think'), topic=TR.get('topic:' + (r.get('topic') or ''), ''),
                verse=verse(r), ref=shown, said=said, ver=VER[0])
CALM = ['flute-drum-birds-wind.mp3', 'hand-drum-birds-wind.mp3']  # Dec 27 2026: she said get Kevin MacLeod's music out of her library (his songs got YouTube claims); settling-mix.mp3 contains two of his pieces, so it is out too
def calm_bed(v, out, t):
    """Voice video v -> out with a calm bed under it, ducked under speech. Tracks crossfade and carry on from block to block."""
    fs, L, k = [], 0.0, POS.get('calm', DAY.toordinal())
    while L < t + 6:
        n = CALM[k % len(CALM)]; k += 1; p = os.path.join(WD, 'calm_' + n[:-4] + '.wav')
        if not os.path.exists(p):
            run(['ffmpeg', '-y', '-v', 'error', '-i', '%s/assets/streamsafe/%s' % (CC, n), '-af', 'loudnorm=I=-24:TP=-3:LRA=9,aresample=48000', '-ac', '2', p])
        fs.append(p); L += dur(p) - (5 if len(fs) > 1 else 0)
    POS['calm'] = k % len(CALM); a = ['ffmpeg', '-y', '-v', 'error', '-i', v]
    for p in fs: a += ['-i', p]
    g, cur = '', '[1:a]'
    for i in range(2, len(fs) + 1): g += '%s[%d:a]acrossfade=d=5:c1=qsin:c2=qsin[x%d];' % (cur, i, i); cur = '[x%d]' % i
    g += '%satrim=0:%.2f,afade=t=in:d=2,afade=t=out:st=%.2f:d=4[b];' % (cur, t, max(0.1, t - 4))
    g += '[0:a]asplit[s][k];[b][k]sidechaincompress=threshold=0.02:ratio=3:attack=60:release=700:knee=4[bd];[s][bd]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.85:level=0[a]'
    run(a + ['-filter_complex', g, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', *AENC, out]); return out
def reels_block(name, target):
    parts, t = [], 0.0
    while t < target:
        r = R[POS['reel'] % len(R)]; POS['reel'] += 1
        try:
            x = reel_t(r)
            say = '. '.join(s for s in [x['hook'], x['thought'], x['verse'], x['said']] if s)
            mp3 = os.path.join(WD, '%s_%d.mp3' % (name, len(parts))); tts(say, mp3)
            png = os.path.join(WD, '%s_%d.png' % (name, len(parts))); reel_card(r, x, png)
        except Exception as e:
            print('skip reel', r['i'], e); continue
        secs = round(dur(mp3) + 3.0, 2); o = os.path.join(WD, '%s_%03d.mp4' % (name, len(parts)))
        still(png, secs, o, mp3); parts.append(o); t += secs
    raw = os.path.join(WD, name + '_raw.mp4'); concat(parts, raw)
    # Dec 23 2026, her rule: Wisdom Reels are never read without background music (calm, ducked under the voice).
    out = calm_bed(raw, os.path.join(WD, name + '.mp4'), t)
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
_ip = os.path.join(WD, 'intro_m.png'); title_card(_ip, 'Community Covenant', L['intro'][1] if len(L['intro']) > 1 else '', ''); seg(opening_music(_ip), 'Opening music (approved song)')
seg(card('intro', L['intro'], 8, L['intro_say']), 'Welcome')  # Dec 21 2026: no starting drum (gives her a headache)
# Dec 21 2026: her direction: lead with OUR SERIES (drama with comedy) to keep people watching, short Wisdom Reels
# breaks (no music) between episodes. Spanish/French have the series dubbed; Swahili keeps the reels.
SER = sorted([x for x in json.load(open('series.json')) if x['lang'] == LANG and x['air'] <= str(DAY)], key=lambda x: x['air'], reverse=True)
for i, c in enumerate(SER):
    if now() >= 2700: break
    try: nv = os.path.join(WD, 'se%d.mp4' % i); norm(fetch(c['ref']), nv)
    except Exception as e: print('series missing', c['ref'], e); continue
    seg(card('sc%d' % i, [c['series'], c['title'], ''], 4), c['title']); segs.append((nv, dur(nv)))
    reels_until(now() + 150, 'rS%d_' % i)
if not SER: reels_until(1500, 'rA')
# ---- 2) recap: dubbed Shorts, then two full readings
seg(card('rc', L['recap'], 5), 'Recap')
seg(card('sh', L['shorts'], 4), 'Cover to Cover Shorts')
for n in range(1, 22):
    ref = ('cc-redo:dub/Short_%s_Day%02d.mp4' % (LANG, n)) if n <= 14 else ('vids-b3:s/Short_%s_Day%d.mp4' % (LANG, n))
    try:
        nv = os.path.join(WD, 'sh%d.mp4' % n); norm(fetch(ref), nv); segs.append((nv, dur(nv)))
    except Exception as e:
        print('short missing', ref, e)
k0 = (DAY - dt.date(2026, 12, 9)).days * 4
for j in range(4):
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
seg(with_song(card('end', L['end'], 25)), 'Closing')
concat([s[0] for s in segs], 'program.mp4')
T = dur('program.mp4')
json.dump(dict(lang=LANG, date=str(DAY), seconds=T, chapters=prog), open('program.json', 'w'), indent=1, ensure_ascii=False)
print('program', LANG, T / 3600, 'h')
