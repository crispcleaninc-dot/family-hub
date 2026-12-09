"""Build fr / sw / es / en .srt files for a Cover to Cover day from the render timeline.
usage: python3 make_subs3.py DAY      (needs /tmp/dwork{DAY}/tl.json and /tmp/tr5/tr_*.json)
Verses: fr = J.N. Darby French 1885 (public domain), es = Reina-Valera 1909 (public domain),
sw = machine translation of the KJV (NLLB-200), labeled as such. Hooks: NLLB-200 from her English hooks."""
import json, sys, re, glob, os
DAY = int(sys.argv[1]); W = f'/tmp/dwork5_{DAY:02d}'
tl = json.load(open(f'{W}/tl.json'))['tl']
TR = {}
for f in glob.glob('/tmp/tr5/tr_*.json'): TR.update(json.load(open(f)))
BIB = {'fr': json.load(open('/home/claude/fnfd/bib/FreJND.json'))['books'],
       'es': json.load(open('/home/claude/fnfd/bib/SpaRV.json'))['books']}
BI = {'Genesis': 0, 'Exodus': 1, 'Leviticus': 2, 'Numbers': 3}
NOTE = {'fr': 'Sous-titres : versets Bible J.N. Darby (1885) · Lecture : King James (KJV)',
        'es': 'Subtítulos: versículos Reina-Valera 1909 · Lectura: King James (KJV)',
        'sw': 'Manukuu: tafsiri ya mashine ya KJV (si tafsiri rasmi ya Biblia)',
        'en': 'King James Version (KJV) · word for word'}

def verse(lang, ref):
    bk, cv = ref.rsplit(' ', 1); c, v = map(int, cv.split(':'))
    if lang == 'sw': return TR.get(f'sw:v:{bk}|{c}|{v}')
    if lang == 'en': return None
    if lang == 'fr' and bk == 'Exodus' and c == 8:  # Darby French follows Hebrew numbering here
        c, v = (7, v + 25) if v <= 4 else (8, v - 4)
    if lang == 'fr' and bk == 'Exodus' and c == 22:  # Darby: KJV 22:1 = 21:37, 22:n = 22:n-1
        c, v = (21, 37) if v == 1 else (22, v - 1)
    if lang == 'fr' and bk == 'Leviticus' and c == 6:  # Darby: KJV 6:1-7 = 5:20-26, 6:n = 6:n-7
        c, v = (5, v + 19) if v <= 7 else (6, v - 7)
    ch =BIB[lang][BI[bk]]['chapters'][c - 1]['verses']
    t = next((x['text'] for x in ch if x['verse'] == v), None)
    return re.sub(r'\s+', ' ', t).strip() if t else None

def hook(lang, sid, en):
    parts = []; j = 0
    while f'{lang}:h:{sid}|{j}' in TR: parts.append(TR[f'{lang}:h:{sid}|{j}']); j += 1
    out = ' '.join(parts) if parts else None
    if out:
        for a in ('couverture à couverture', 'Couverture à couverture', 'cubierta a cubierta', 'Cubierta a cubierta', 'Cover kwa Cover'):
            out = out.replace(a, 'Cover to Cover')
    return out

def ts(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f'{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}'.replace(',1000', ',999')

def split(text, n=84):
    w = text.split(); out = []; cur = ''
    for x in w:
        if len(cur) + len(x) + 1 > n and cur: out.append(cur); cur = x
        else: cur = (cur + ' ' + x).strip()
    out.append(cur)
    return ['\n'.join(out[i:i + 2]) for i in range(0, len(out), 2)]

# group consecutive timeline entries that share a verse ref
groups = []
for e in tl:
    if e['ref'] and groups and groups[-1]['ref'] == e['ref']:
        g = groups[-1]; g['end'] = e['st'] + e['d']; g['en'] += ' ' + e['text']
    else:
        groups.append(dict(ref=e['ref'], sid=e['sid'], st=e['st'], end=e['st'] + e['d'], en=e['text'], role=e['role']))

os.makedirs('/home/claude/fnfd/subs5', exist_ok=True)
for lang in ('fr', 'sw', 'es', 'en'):
    cues = [(0.2, 4.0, NOTE[lang])]; miss = 0
    for g in groups:
        if g['ref']: txt = verse(lang, g['ref']) if lang != 'en' else g['en']
        elif lang == 'en': txt = g['en']
        else: txt = hook(lang, g['sid'], g['en'])
        if not txt: miss += 1; continue
        if g['ref']: txt = f'{txt} ({g["ref"]})' if lang == 'en' else txt
        chunks = split(txt); L = sum(len(c) for c in chunks); x = g['st']
        for c in chunks:
            y = x + (g['end'] - g['st']) * len(c) / L
            cues.append((x, y + 0.2, c)); x = y
    cues.sort(key=lambda c: c[0])
    with open(f'/home/claude/fnfd/subs5/Day{DAY:02d}_{lang}.srt', 'w') as f:
        for i, (a, b, t) in enumerate(cues, 1):
            b = min(b, cues[i][0] - 0.02) if i < len(cues) else b
            f.write(f'{i}\n{ts(a)} --> {ts(max(b, a + 0.5))}\n{t}\n\n')
    print(lang, len(cues), 'missing', miss)
