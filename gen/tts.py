import json, os
from f5_tts.api import F5TTS
HER_T = "I know that room. I sat in it at seventeen. Nobody asked me what happened, not the police, not the prosecutor, not even the lawyer I paid."
tts = F5TTS(model='F5TTS_v1_Base')
os.makedirs('out', exist_ok=True)
for sid, who, text in json.load(open('gen/lines.json')):
    ref, rt = ('in/her.wav', HER_T) if who == 'mom' else ('in/caleb_ref.wav', '')
    tts.infer(ref_file=ref, ref_text=rt, gen_text=text, speed=0.9 if who=='mom' else 0.95,
              nfe_step=48, cfg_strength=2.2, seed=1234, remove_silence=False, file_wave=f'out/{sid}_{who}.wav')
    print(sid, 'ok', flush=True)
