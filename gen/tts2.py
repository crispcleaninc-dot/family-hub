import json, os, subprocess
from f5_tts.api import F5TTS
tts = F5TTS(model='F5TTS_v1_Base')
os.makedirs('out', exist_ok=True)
for sid, who, text in json.load(open('gen/lines.json')):
    if who != 'caleb': continue
    raw = f'out/{sid}_{who}_raw.wav'
    tts.infer(ref_file='in/caleb_ref.wav', ref_text='', gen_text=text, speed=0.95,
              nfe_step=48, cfg_strength=2.2, seed=1234, remove_silence=False, file_wave=raw)
    # deeper: down 2.5 semitones, same speed
    subprocess.run(['sox', raw, f'out/{sid}_{who}.wav', 'pitch', '-250'], check=True)
    print(sid, 'ok', flush=True)
