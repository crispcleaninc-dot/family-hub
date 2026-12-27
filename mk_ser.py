"""Write family-hub ep/<ep>/ inputs + workflow for a branch. usage: python3 mk_ser.py BRANCH ep1,ep2 [--noimg] [--nof5]"""
import sys, os, json
sys.path.insert(0, '/home/claude/war')
import ser_eps as S, ser_eps2, ser_eps3, ser_eps4, ser_eps5, ser_eps6, ser_eps7, wwm_eps, cts_eps, prayer_eps, kv, bib, w6
R = '/tmp/b4'; BR = sys.argv[1]; EPS = sys.argv[2].split(',')
LANGI = {'en': 0, 'fr': 1, 'es': 2}
def text(r, lang):
    if isinstance(r[3], str): ref = r[3][2:]; return kv.v(ref) if lang == 'en' else bib.verse(lang, ref)
    return r[3][LANGI[lang]]
f5m, edm, imm = [], [], []
for e in EPS:
    d = S.E[e]; os.makedirs(f'{R}/ep/{e}', exist_ok=True)
    rows = [r for r in d['L'] if len(r) == 4]
    en0 = [[r[0], text(r, 'en'), 0] for r in rows if r[2] == 'N']
    json.dump({'en0': en0}, open(f'{R}/ep/{e}/lines.json', 'w'), indent=0, ensure_ascii=False)
    json.dump({s: [p, 768, 1344] + ([w6.refs_for(p, ser_eps6.CHARS)] if w6.is_w6(e) else []) for s, p in d['shots'].items()}, open(f'{R}/ep/{e}/shots.json', 'w'), indent=0, ensure_ascii=False)
    if w6.is_w6(e):  # week 6+: every shot moves
        UNS = 'the shadowy figure moves slowly, smoke curls and drifts, shafts of golden light sweep across, camera slowly pushes in'
        BIBM = 'robes and dust move in the wind, people move naturally, camera slowly pans across the scene'
        LIVE = 'natural expressive movement, the person gestures and reacts, hair and clothes stir, camera slowly pushes in'
        json.dump({s: ser_eps6.MOTION.get(s) or (BIBM if 'ancient Israel' in p else UNS if 'unseen spiritual realm' in p else LIVE) for s, p in d['shots'].items()},
                  open(f'{R}/ep/{e}/motion.json', 'w'), indent=0, ensure_ascii=False)
    for lang in (('en',) if e.startswith(('wwm', 'mtx', 'cts')) else ('en', 'fr', 'es')):
        V = S.VOICES[lang]
        J = {r[0]: [*V[r[2]], text(r, lang)] for r in rows if not (lang == 'en' and r[2] == 'N')}
        json.dump(J, open(f'{R}/ep/{e}/edge_{lang}.json', 'w'), indent=0, ensure_ascii=False)
        edm.append({'ep': e, 'l': lang})
    np_ = 2 if len(en0) > 6 else 1
    f5m += [{'ep': e, 'k': 'en0', 'p': p, 'np': np_} for p in range(np_)]
    imm += [{'ep': e, 's': s} for s in d['shots']]
J = lambda m: json.dumps({'include': m})
PUSH = lambda name: f'''      - if: always()
        run: |
          git config user.name "v2"; git config user.email "noreply@anthropic.com"
          git checkout --orphan {name} && git rm -rq --cached . && git add -f out && git commit -qm o && git push -f origin {name}'''
wf = f'''name: {BR}
on: {{ push: {{ branches: [{BR}] }} }}
permissions: {{ contents: write }}
jobs:
'''
if '--nof5' not in sys.argv and f5m:
    wf += f'''  f5:
    runs-on: ubuntu-latest
    timeout-minutes: 140
    strategy: {{ fail-fast: false, max-parallel: 20, matrix: {J(f5m)} }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {{ python-version: '3.11' }}
      - run: sudo apt-get update -q; sudo apt-get install -y -q --fix-missing ffmpeg; printf 'torch==2.4.1\\ntorchaudio==2.4.1\\n' > c.txt && pip install -q torch==2.4.1 torchaudio==2.4.1 --index-url https://download.pytorch.org/whl/cpu && pip install -q -c c.txt f5-tts
      - run: mkdir -p out; EP=${{{{ matrix.ep }}}} K=${{{{ matrix.k }}}} P=${{{{ matrix.p }}}} NP=${{{{ matrix.np }}}} python3 ep/f5.py > out/log_f5_${{{{ matrix.k }}}}p${{{{ matrix.p }}}}.txt 2>&1 || true
{PUSH("b2-${{ matrix.ep }}-f5-${{ matrix.k }}p${{ matrix.p }}")}
'''
wf += f'''  edge:
    runs-on: ubuntu-latest
    strategy: {{ fail-fast: false, max-parallel: 20, matrix: {J(edm)} }}
    steps:
      - uses: actions/checkout@v4
      - run: sudo apt-get install -y -q ffmpeg >/dev/null; pip install -q edge-tts; mkdir -p out; EP=${{{{ matrix.ep }}}} LANG2=${{{{ matrix.l }}}} python3 ep/edge.py > out/log_edge.txt 2>&1 || true
{PUSH("b2-${{ matrix.ep }}-dub-${{ matrix.l }}")}
'''
W6 = any(w6.is_w6(e) for e in EPS)
if W6 and '--noimg' not in sys.argv and imm:
    used = {k for e in EPS for p in S.E[e]['shots'].values() for k in w6.refs_for(p, ser_eps6.CHARS)}
    new = w6.stage(R, used, ser_eps6.CHARS); print('refs used', sorted(used), 'new', sorted(new))
    wf += w6.jobs(BR, J, PUSH, imm, new, 2626, mot='--nomot' not in sys.argv)
elif '--noimg' not in sys.argv and imm:
    wf += f'''  img:
    runs-on: ubuntu-latest
    strategy: {{ fail-fast: false, max-parallel: 12, matrix: {J(imm)} }}
    steps:
      - uses: actions/checkout@v4
      - run: pip install -q gradio_client pillow; SEED=2020 EP=${{{{ matrix.ep }}}} SID=${{{{ matrix.s }}}} python3 ep/img.py || true
{PUSH("b2-${{ matrix.ep }}-img-${{ matrix.s }}")}
'''
open(f'{R}/.github/workflows/b1.yml', 'w').write(wf)
print(len(f5m), 'f5', len(edm), 'edge', len(imm), 'img')
