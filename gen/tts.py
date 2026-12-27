import json, os, sys
from f5_tts.api import F5TTS
HER_T = "I know that room. I sat in it at seventeen. Nobody asked me what happened, not the police, not the prosecutor, not even the lawyer I paid."
part, parts = int(sys.argv[1]), int(sys.argv[2])
tts = F5TTS(model='F5TTS_v1_Base')
os.makedirs('out', exist_ok=True)
for i, (sid, who, text) in enumerate(json.load(open('gen/lines.json'))):
    if i % parts != part: continue
    tts.infer(ref_file='in/her.wav', ref_text=HER_T, gen_text=text, speed=0.92,
              nfe_step=48, cfg_strength=2.2, seed=1234, remove_silence=False, file_wave=f'out/{sid}.wav')
    print(sid, 'ok', flush=True)
