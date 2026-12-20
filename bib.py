"""French (Darby 1885) and Spanish (Reina-Valera 1909) verse lookup by KJV reference."""
import json, re
_B = {k: {b['name']: b for b in json.load(open(f'/tmp/bib/{f}.json'))['books']} for k, f in (('fr', 'FreJND'), ('es', 'SpaRV'))}
def _map(lang, book, c, v):
    if lang == 'fr' and book == 'Leviticus' and c == 6 and v <= 7: return 5, v + 19   # Darby numbers KJV Lev 6:1-7 as 5:20-26
    if lang == 'fr' and book == 'Leviticus' and c == 6: return 6, v - 7
    if lang == 'fr' and book == 'Numbers' and c == 16 and v >= 36: return 17, v - 35   # Hebrew numbering
    if lang == 'fr' and book == 'Numbers' and c == 17: return 17, v + 15
    if book == 'Numbers' and c == 29 and v == 40: return 30, 1
    if book == 'Numbers' and c == 30: return 30, v + 1
    if lang == 'fr' and book == 'Deuteronomy' and c == 12 and v == 32: return 13, 1
    if lang == 'fr' and book == 'Deuteronomy' and c == 13: return 13, v + 1
    if lang == 'fr' and book == 'Deuteronomy' and c == 22 and v == 30: return 23, 1   # Darby follows the Hebrew numbering
    if lang == 'fr' and book == 'Deuteronomy' and c == 23: return 23, v + 1
    if lang == 'fr' and book == 'Deuteronomy' and c == 29 and v == 1: return 28, 69
    if lang == 'fr' and book == 'Deuteronomy' and c == 29: return 29, v - 1
    return c, v
def verse(lang, ref):
    m = re.match(r'(.+?) (\d+):(\d+)(?:-(\d+))?$', ref); book, c, a, b = m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4) or m.group(3))
    out = []
    for v in range(a, b + 1):
        cc, vv = _map(lang, book, c, v)
        ch = next(x for x in _B[lang][book]['chapters'] if x['chapter'] == cc)
        out.append(next(x['text'] for x in ch['verses'] if x['verse'] == vv))
    t = ' '.join(out)
    t = re.sub(r'[{}\[\]]', '', t).replace('’', "'").replace('«', '').replace('»', '')
    t = re.sub(r'[*✶]', '', t).replace("l' ", "l'").replace("L' ", "L'")
    if lang == 'es':
        t = re.sub(r'\bá\b', 'a', t); t = re.sub(r'(?<!\w)ó(?!\w)', 'o', t); t = re.sub(r'(?<!\w)é(?!\w)', 'e', t); t = re.sub(r'\bÁ\b', 'A', t)
        t = re.sub(r'^([A-ZÁÉÍÓÚÑ]{2,})', lambda m: m.group(1).capitalize(), t)
    t = re.sub(r'\s+', ' ', t).strip().lstrip('–- ').strip()
    return t[0].upper() + t[1:]
