import os, asyncio, edge_tts, json, traceback
os.makedirs('out', exist_ok=True)
line = "Oh, demons definitely understand sarcasm. They understand a lot more than we do."
async def main():
    for v in ['en-US-BrianNeural', 'en-US-AndrewMultilingualNeural', 'en-US-ChristopherNeural']:
        await edge_tts.Communicate(line, v, rate='+4%').save(f'out/caleb_{v}.mp3')
asyncio.run(main())
from f5_tts.api import F5TTS
tts = F5TTS(model='F5TTS_v1_Base')
tts.infer(ref_file='in/caleb_ref.wav', ref_text='', gen_text=line, speed=1.0, nfe_step=64, cfg_strength=1.8, sway_sampling_coef=-1, seed=77, remove_silence=False, file_wave='out/caleb_clone_v2.wav')
