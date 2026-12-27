# Her voice copy (F5-TTS, her own reference recording) for every line of one long program -> vo/<key>.wav
import os, sys, time, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plan import all_lines
REF_T = "I know that room. I sat in it at seventeen. Nobody asked me what happened, not the police, not the prosecutor, not even the lawyer I paid."
os.makedirs('vo', exist_ok=True)
from f5_tts.api import F5TTS
tts = F5TTS(model='F5TTS_v1_Base'); t00 = time.time()
for k, text in all_lines(sys.argv[1], sys.argv[2]):
    out = 'vo/%s.wav' % k
    if os.path.exists(out): continue
    t0 = time.time()
    try:
        tts.infer(ref_file='her.wav', ref_text=REF_T, gen_text=text, speed=0.9, nfe_step=32, cfg_strength=2.2, seed=1234,
                  remove_silence=False, file_wave=out)
        print(k, 'ok', round(time.time() - t0), flush=True)
    except Exception:
        print(k, 'FAIL', traceback.format_exc()[-800:], flush=True)
    if time.time() - t00 > 95 * 60: print('time box reached; the rest falls back'); break
