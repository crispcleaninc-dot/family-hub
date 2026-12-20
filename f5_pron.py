import os, json, traceback, time
ep = os.environ['EP']; k = os.environ['K']; lang = k[:2]
items = json.load(open(f'ep/{ep}/lines.json'))[k]
P = int(os.environ.get('P', '0')); NP = int(os.environ.get('NP', '1')); items = items[P::NP]
REF_T = "I know that room. I sat in it at seventeen. Nobody asked me what happened, not the police, not the prosecutor, not even the lawyer I paid."
os.makedirs('out', exist_ok=True)
from f5_tts.api import F5TTS
tts = F5TTS(model='F5TTS_v1_Base'); sp = 0.88
PRON = [('To God be the glory', 'To God, be the glory'), ('to God be the glory', 'to God, be the glory')]
for sid, text, slow in items:
    for a, b in PRON: text = text.replace(a, b)
    t0 = time.time()
    try:
        tts.infer(ref_file='ep/her.wav', ref_text=REF_T, gen_text=text, speed=(sp * 0.86 if slow else sp),
                  nfe_step=48, cfg_strength=2.2, seed=1234, remove_silence=False, file_wave=f'out/{lang}_{sid}.wav')
        print(sid, 'ok', round(time.time() - t0), flush=True)
    except Exception:
        print(sid, 'FAIL', traceback.format_exc()[-1500:], flush=True)
