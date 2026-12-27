"""Redo chosen week 6+ shots (pictures + motion) on a new branch. usage: python3 fix6.py BRANCH ep:shot,ep:shot,... [--newref lorna,angel]
Uses the ep/<ep>/shots.json + motion.json already in the /tmp/b4 clone, the reference pictures in refs/, ROUNDS=3 retries for the free GPU quota."""
import sys, os, json, shutil
sys.path.insert(0, '/home/claude/war')
import w6, war_eps6, ser_eps6, war_eps7, ser_eps7
R = '/tmp/b4'; BR = sys.argv[1]; L = [x.split(':') for x in sys.argv[2].split(',')]
NEWREF = sys.argv[sys.argv.index('--newref') + 1].split(',') if '--newref' in sys.argv else []
CH = {**ser_eps6.CHARS, **war_eps6.CHARS}
used = {k for e, s in L for k in json.load(open(f'{R}/ep/{e}/shots.json'))[s][3]}
for k in NEWREF:
    if os.path.exists(f'{w6.HERE}/refs/{k}.webp'): os.remove(f'{w6.HERE}/refs/{k}.webp')
for f in os.listdir(f'{R}/ep/refs'):
    if f[:-5] in NEWREF: os.remove(f'{R}/ep/refs/{f}')
new = w6.stage(R, used, CH); print('refs', sorted(used), 'new', sorted(new))
imm = [{'ep': e, 's': s} for e, s in L]
J = lambda m: json.dumps({'include': m})
PUSH = lambda name: f'''      - if: always()
        run: |
          git config user.name "v2"; git config user.email "noreply@anthropic.com"
          git checkout --orphan {name} && git rm -rq --cached . && git add -f out && git commit -qm o && git push -f origin {name}'''
wf = f'''name: {BR}
on: {{ push: {{ branches: [{BR}] }} }}
permissions: {{ contents: write }}
jobs:
''' + w6.jobs(BR, J, PUSH, imm, new, 3737).replace('max-parallel: 12', 'max-parallel: 5').replace('python3 ep/img6.py', 'ROUNDS=3 python3 ep/img6.py')
open(f'{R}/.github/workflows/b1.yml', 'w').write(wf); print(len(imm), 'shots')
