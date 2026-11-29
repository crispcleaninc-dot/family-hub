"""Assemble assets for a batch-1 episode and render it. usage: python3 b1_render.py <ep>"""
import sys, os, json, shutil, subprocess, importlib, re
sys.path.insert(0, '/home/claude/v2')
ep = sys.argv[1]; S = importlib.import_module(ep)
B = f'/tmp/b1o/{ep}'; W = f'/tmp/b1r/{ep}'
for d in ('vd', 'id', 'mot'): os.makedirs(f'{W}/{d}', exist_ok=True)
FIXED = {'othniel': ['c09'], 'archers': ['c08', 'c09'], 'david': ['c05', 'c03', 'c04', 'c08'], 'deborah': ['c07', 'c08']}
FX2 = {'archers': ['c08'], 'david': ['c04', 'c05', 'c08'], 'deborah': ['c08']}
def pick(sid, kind, ext):
    order = []
    if ep == 'archers' and sid == 'c08': order = [f'{kind}_crop']
    elif sid in FX2.get(ep, []): order = [f'{kind}_fx2']
    elif sid in FIXED.get(ep, []): order = [f'{kind}_fix']
    else: order = [kind]
    for o in order:
        p = f'{B}/{o}/{sid}.{ext}'
        if os.path.exists(p) and os.path.getsize(p) > 1000: return p
    return None
missing = []
for sid in S.SHOTS:
    im = pick(sid, 'img', 'webp')
    if im: shutil.copy(im, f'{W}/id/{sid}.webp')
    else: missing.append('img ' + sid)
    mv = pick(sid, 'mot', 'mp4')
    if sid in {'deborah': ['c05', 'c11'], 'david': ['c06', 'c09', 'c10']}.get(ep, []): mv = None
    if mv and im: shutil.copy(mv, f'{W}/mot/{sid}.mp4')
    elif os.path.exists(f'{W}/mot/{sid}.mp4'): os.remove(f'{W}/mot/{sid}.mp4')
# voices
asr = {}
ap = f'{B}/voice/asr.json'
if os.path.exists(ap): asr = json.load(open(ap))
def norm(t): return re.sub(r'[^a-z ]', '', t.lower()).split()
def score(sid, v, text):
    f = f'{B}/voice/{sid}__{v}.mp3'
    if not os.path.exists(f) or os.path.getsize(f) < 2000: return -1
    if subprocess.run(['ffprobe', '-v', 'error', f], capture_output=True).returncode: return -1
    h = asr.get(f'{sid}__{v}.mp3')
    if h is None: return 0.5
    a, b = norm(text), set(norm(h)); return sum(w in b for w in a) / max(1, len(a))
OVR = {'david': {'D': 'en-GB-RyanNeural', 'S': 'he-IL-AvriNeural', 'G': 'fa-IR-FaridNeural'}, 'archers': {'D': 'en-GB-RyanNeural', 'A': 'fa-IR-FaridNeural'},
       'deborah': {'D': 'en-US-AvaMultilingualNeural', 'B': 'he-IL-AvriNeural'}, 'othniel': {'C': 'en-GB-RyanNeural'}}
VOICE = {}
for who, cands in S.CAND.items():
    rows = [r for r in S.L if r[1] == who]
    best = OVR.get(ep, {}).get(who) or max(cands, key=lambda v: (sum(score(r[0], v, r[3]) for r in rows), -cands.index(v)))
    assert all(score(r[0], best, r[3]) >= 0 for r in rows), (who, best)
    VOICE[who] = best
    for r in rows: shutil.copy(f'{B}/voice/{r[0]}__{best}.mp3', f'{W}/vd/{r[0]}__{best}.mp3')
for r in S.L:
    if r[1] == 'N':
        src = f'{B}/voice/en_{r[0]}.wav'
        if os.path.exists(src): shutil.copy(src, f'{W}/vd/en_{ep}_{r[0]}.wav')
        else: missing.append('voice ' + r[0])
print(ep, 'voices', VOICE, 'motion', len(os.listdir(f'{W}/mot')), '/', len(S.SHOTS), 'missing', missing)
if (missing and '--force' not in sys.argv) or '--check' in sys.argv: sys.exit(1 if missing else 0)
out = f'/home/claude/v2/out_{ep}.mp4'
env = dict(os.environ, MOTION=f'{W}/mot')
subprocess.run(['python3', '/home/claude/v2/render_short_cine.py', ep, ep, 'en', f'{W}/vd', f'{W}/id', out] +
               [f'{k}={v}' for k, v in VOICE.items()], check=True, env=env)
print('rendered', out)
