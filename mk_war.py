"""Write family-hub ep/<ep>/ inputs + workflow for Unseen War episodes.
usage: python3 mk_war.py BRANCH uw15,uw16 [--noimg] [--nof5] [--nomot]
English narration = her F5 voice (lines.json en0). French/Spanish = edge voices (edge_fr/es.json). Pictures 1344x768 + i2v motion."""
import sys, os, json, importlib
sys.path.insert(0, '/home/claude/war')
import kv, bib
R = '/tmp/b4'; BR = sys.argv[1]; EPS = sys.argv[2].split(',')
MODS = ['war_eps3', 'war_eps4', 'war_eps5', 'war_eps6', 'war_eps7']
import w6, war_eps6
E, TR, VREF = {}, {}, {}
for m in MODS:
    M = importlib.import_module(m); E.update(M.E); TR.update(M.TR); VREF.update(M.VREF)
EV = {'fr': ('fr-FR-DeniseNeural', '-4%', '+0Hz'), 'es': ('es-MX-DaliaNeural', '-4%', '+0Hz')}
f5m, edm, imm = [], [], []
for e in EPS:
    d = E[e]; os.makedirs(f'{R}/ep/{e}', exist_ok=True)
    rows = [r for r in d['L'] if len(r) == 3]
    json.dump({'en0': [[r[0], r[2], 0] for r in rows]}, open(f'{R}/ep/{e}/lines.json', 'w'), indent=0, ensure_ascii=False)
    json.dump({s: [p, 1344, 768] + ([w6.refs_for(p, war_eps6.CHARS)] if w6.is_w6(e) else []) for s, p in d['shots'].items()}, open(f'{R}/ep/{e}/shots.json', 'w'), indent=0, ensure_ascii=False)
    json.dump(d['motion'], open(f'{R}/ep/{e}/motion.json', 'w'), indent=0, ensure_ascii=False)
    for i, lang in enumerate(('fr', 'es')):
        J = {}
        for r in rows:
            ref = VREF.get((e, r[0]))
            J[r[0]] = [*EV[lang], bib.verse(lang, ref) if ref else TR[e][r[0]][i]]
        json.dump(J, open(f'{R}/ep/{e}/edge_{lang}.json', 'w'), indent=0, ensure_ascii=False)
        edm.append({'ep': e, 'l': lang})
    f5m += [{'ep': e, 'k': 'en0', 'p': p, 'np': 3} for p in range(3)]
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
if '--nof5' not in sys.argv:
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
if W6 and '--noimg' not in sys.argv:
    used = {k for e in EPS for p in E[e]['shots'].values() for k in w6.refs_for(p, war_eps6.CHARS)}
    new = w6.stage(R, used, war_eps6.CHARS); print('refs used', sorted(used), 'new', sorted(new))
    wf += w6.jobs(BR, J, PUSH, imm, new, 2626, mot='--nomot' not in sys.argv)
elif '--noimg' not in sys.argv:
    wf += f'''  img:
    runs-on: ubuntu-latest
    strategy: {{ fail-fast: false, max-parallel: 12, matrix: {J(imm)} }}
    steps:
      - uses: actions/checkout@v4
      - run: pip install -q gradio_client pillow; SEED=2121 EP=${{{{ matrix.ep }}}} SID=${{{{ matrix.s }}}} python3 ep/img.py || true
{PUSH("b2-${{ matrix.ep }}-img-${{ matrix.s }}")}
'''
    if '--nomot' not in sys.argv:
        wf += f'''  i2v:
    needs: img
    if: always()
    runs-on: ubuntu-latest
    timeout-minutes: 60
    strategy: {{ fail-fast: false, max-parallel: 6, matrix: {J(imm)} }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {{ python-version: '3.11' }}
      - run: |
          mkdir -p img; git fetch -q origin b2-${{{{ matrix.ep }}}}-img-${{{{ matrix.s }}}} && git archive FETCH_HEAD out | tar -x -C img --strip-components=1 || true
          pip install -q gradio_client; EP=${{{{ matrix.ep }}}} SID=${{{{ matrix.s }}}} python3 ep/i2v.py || true
{PUSH("b2-${{ matrix.ep }}-mot-${{ matrix.s }}")}
'''
open(f'{R}/.github/workflows/b1.yml', 'w').write(wf)
print(len(f5m), 'f5', len(edm), 'edge', len(imm), 'img')
