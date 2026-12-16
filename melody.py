# Gospel melody handler, melody-guided (Dec 16 2026).
# Upgrade of the text-only MusicGen handler: musicgen-melody also listens to a GUIDE recording and follows its
# key, chords and groove. The guide is our own original beat (guide.wav), so nothing copyrighted goes in.
import os, numpy as np, scipy.io.wavfile as wf, torch
from transformers import AutoProcessor, MusicgenMelodyForConditionalGeneration
k = os.environ['K']
STYLE = ("slow modern afro gospel worship groove at 68 BPM in F sharp major, deep warm 808 bass boom on every beat, "
         "crisp soft clap, light ticking hi-hats, warm Rhodes electric piano and lush worship pads, "
         "intimate and anointed, polished modern gospel production, instrumental only, no vocals, no singing, no choir")
P = {
 'm1': STYLE,
 'm2': STYLE + ", gentle shaker and soft rim clicks, airy reverb",
 'm3': STYLE + ", soft piano chords instead of Rhodes, subtle synth bass",
 'm4': STYLE + ", afrobeat bounce in the percussion, soft talking drum accents",
}[k]
seed = {'m1': 11, 'm2': 22, 'm3': 33, 'm4': 44}[k]
name = 'facebook/musicgen-melody'
proc = AutoProcessor.from_pretrained(name); m = MusicgenMelodyForConditionalGeneration.from_pretrained(name)
sr0, g = wf.read('guide.wav'); g = g.astype(np.float32) / 32768.0
if g.ndim > 1: g = g.mean(1)
torch.manual_seed(seed)
inp = proc(audio=g, sampling_rate=sr0, text=[P], padding=True, return_tensors="pt")
a = m.generate(**inp, do_sample=True, guidance_scale=3.5, max_new_tokens=1500)
sr = m.config.audio_encoder.sampling_rate
x = a[0, 0].numpy(); x = x / max(1e-6, np.abs(x).max()) * 0.95
os.makedirs('out', exist_ok=True); wf.write(f'out/{k}.wav', sr, (x * 32767).astype(np.int16)); print(k, 'ok', sr, len(x) / sr)
