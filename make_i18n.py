"""Wisdom Reels in es/fr/sw for the Community Covenant app: text JSON + one mp3 per reel (edge-tts voice in that language)."""
import json, re, subprocess, sys, os, time
LANG = sys.argv[1]
V = {'es': 'es-MX-DaliaNeural', 'fr': 'fr-FR-DeniseNeural', 'sw': 'sw-KE-ZuriNeural'}[LANG]
VER = {'es': 'RV 1909', 'fr': 'Synodale 1921', 'sw': 'tafsiri ya mashine ya KJV'}[LANG]
SPOKEN = {'es': '%s, capítulo %d, versículo %d', 'fr': '%s, chapitre %d, verset %d', 'sw': '%s, sura ya %d, mstari wa %d'}[LANG]
THINK = {'es': 'Piensa en esto', 'fr': 'Méditez ceci', 'sw': 'Tafakari hili'}[LANG]
BOOKS = ['Genesis','Exodus','Leviticus','Numbers','Deuteronomy','Joshua','Judges','Ruth','1 Samuel','2 Samuel','1 Kings','2 Kings','1 Chronicles','2 Chronicles','Ezra','Nehemiah','Esther','Job','Psalms','Proverbs','Ecclesiastes','Song of Solomon','Isaiah','Jeremiah','Lamentations','Ezekiel','Daniel','Hosea','Joel','Amos','Obadiah','Jonah','Micah','Nahum','Habakkuk','Zephaniah','Haggai','Zechariah','Malachi','Matthew','Mark','Luke','John','Acts','Romans','1 Corinthians','2 Corinthians','Galatians','Ephesians','Philippians','Colossians','1 Thessalonians','2 Thessalonians','1 Timothy','2 Timothy','Titus','Philemon','Hebrews','James','1 Peter','2 Peter','1 John','2 John','3 John','Jude','Revelation']
NAMES = json.load(open('books.json'))[LANG]
H = json.load(open('hand_%s.json' % LANG)); TR = json.load(open('tr_all.json'))
BIB = json.load(open({'es': 'bib/SpaRV.json', 'fr': 'bib/FreSynodale1921.json'}[LANG]))['books'] if LANG != 'sw' else None
DARBY = json.load(open('bib/FreJND.json'))['books'] if LANG == 'fr' else None
RVC = json.load(open('bib/SpaRV.json'))['books'] if LANG == 'fr' else None
def parse(ref):
    m = re.match(r'^(.+?) (\d+)(?::(\d+)(?:-(\d+))?)?$', ref.strip()); b = 'Psalms' if m.group(1) == 'Psalm' else m.group(1)
    return BOOKS.index(b), int(m.group(2)), m.group(3) and int(m.group(3)), m.group(4) and int(m.group(4))
def verse(r):
    if LANG == 'sw': return TR['sw:verse:%d' % r['i']], VER
    bi, c, v1, v2 = parse(r['ref']); src, ver = BIB, VER
    if DARBY and 18 != bi < 39:
        src, ver = DARBY, 'Darby 1885'
        if len(DARBY[bi]['chapters'][c-1]['verses']) != len(RVC[bi]['chapters'][c-1]['verses']): src, ver = BIB, VER  # Dec 15 2026: verse numbering differs in Darby here, use Synodale instead of skipping
    vs = src[bi]['chapters'][c-1]['verses']
    if v1 is None: v1, v2 = 1, min(6, len(vs))
    t = ' '.join(x['text'].strip() for x in vs if v1 <= x['verse'] <= (v2 or v1))
    if bi == 18 and v1 == 1:
        m = re.match(r'^((Salmo|Al Músico|Masquil|Mictam|Cántico|Oración|Psaume|Au chef|Cantique|Prière|Maskil|Hymne|Méditation)[^.;]*[.;])\s+(.+)$', t)
        if m: t = m.group(3)
    if LANG == 'fr': t = re.sub(r"([’'])\s+", r'\1', t)
    t = t.strip()
    if not t and LANG == 'fr' and src is BIB and 18 != bi < 39:  # Dec 15 2026: Synodale OT has gaps; fall back to Darby, with its verse numbering where it differs from the KJV
        c2, w1 = {(28, 3, 10): (4, 10), (26, 6, 10): (6, 11), (26, 6, 4): (6, 5)}.get((bi, c, v1), (c, v1)); w2 = v2 and v2 + (w1 - v1)
        t = ' '.join(x['text'].strip() for x in DARBY[bi]['chapters'][c2-1]['verses'] if w1 <= x['verse'] <= (w2 or w1)); ver = 'Darby 1885'
        t = re.sub(r"([’'])\s+", r'\1', t)
    if not t: raise KeyError('empty')
    return t, ver
R = json.load(open('share_data.json'))['reels']; out = {}
os.makedirs('out/reels-' + LANG, exist_ok=True)
for r in R:
    i = r['i']
    if '%s:hook:%d' % (LANG, i) not in H: continue
    try: vt, ver = verse(r)
    except Exception as e: print('skip', i, e); continue
    bi, c, v1, _ = parse(r['ref']); ref = NAMES[bi] + ' ' + r['ref'].split(' ')[-1]
    said = SPOKEN % (NAMES[bi], c, v1) if v1 else NAMES[bi] + ' ' + str(c)
    g = lambda f: H.get('%s:%s:%d' % (LANG, f, i), '')
    d = dict(h=g('hook'), t=g('thought'), v=vt, r=ref, ver=ver, k=g('think'), tp=H.get('%s:topic:%s' % (LANG, r.get('topic') or ''), ''))
    out[str(i)] = d
    say = '%s ... %s ... %s ... %s. ... %s. %s' % (d['h'], d['t'], d['v'], said, THINK, d['k'])
    mp3 = 'out/reels-%s/%d.mp3' % (LANG, i)
    for k in range(4):
        try:
            subprocess.run(['edge-tts', '--voice', V, '--rate=-6%', '--text', say, '--write-media', mp3], check=True)
            if os.path.getsize(mp3) > 2000: break
        except Exception: time.sleep(3)
json.dump(out, open('out/reels-%s.json' % LANG, 'w'), ensure_ascii=False)
print(LANG, len(out))
