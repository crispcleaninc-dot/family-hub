"""Week 6+ helpers shared by mk_war.py / mk_ser.py: reference pictures per character (same face every shot)."""
import os, json, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
def is_w6(ep): return int(''.join(c for c in ep if c.isdigit())) >= 36
def refs_for(prompt, chars):
    hits = []
    for k, descs in chars.items():
        pos = [prompt.find(d) for d in descs if d in prompt]
        if pos: hits.append((min(pos), k))
    return [k for _, k in sorted(hits)][:2]
REFP = ", portrait photo, upper body, facing the camera, plain softly lit background, cinematic, photorealistic, highly detailed, no text, no logos"
ANGP = ", front view, full figure standing, dark background with shafts of golden light, cinematic, photorealistic, highly detailed, no text, no logos"
def stage(R, used, chars):
    """copy the week-6 scripts and existing reference pictures into the repo; return the new characters that need a reference made"""
    os.makedirs(f'{R}/ep/refs', exist_ok=True)
    for f in ('img6.py', 'refgen.py'): shutil.copy(f'{HERE}/gen/{f}', f'{R}/ep/{f}')
    new = {}
    for k in sorted(used):
        if os.path.exists(f'{HERE}/refs/{k}.webp'): shutil.copy(f'{HERE}/refs/{k}.webp', f'{R}/ep/refs/{k}.webp')
        else: new[k] = chars[k][-1] + (ANGP if k == 'angel' else REFP)
    json.dump(new, open(f'{R}/ep/refs_new.json', 'w'), indent=0, ensure_ascii=False)
    return new
def jobs(BR, J, PUSH, imm, new, seed, mot=True):
    wf = ''
    if new:
        wf += f'''  refs:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: pip install -q gradio_client pillow; python3 ep/refgen.py || true
{PUSH(f"b2-{BR}-refs")}
'''
    get = f'''git fetch -q origin b2-{BR}-refs && git archive FETCH_HEAD out | tar -x -C /tmp && cp -n /tmp/out/*.webp ep/refs/ || true''' if new else 'true'
    wf += f'''  img:
{"    needs: refs" + chr(10) if new else ""}    runs-on: ubuntu-latest
    strategy: {{ fail-fast: false, max-parallel: 12, matrix: {J(imm)} }}
    steps:
      - uses: actions/checkout@v4
      - run: {get}
      - run: pip install -q gradio_client pillow; SEED={seed} EP=${{{{ matrix.ep }}}} SID=${{{{ matrix.s }}}} python3 ep/img6.py || true
{PUSH("b2-${{ matrix.ep }}-img-${{ matrix.s }}")}
'''
    if mot:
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
    return wf
