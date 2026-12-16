# Gospel Melody Handler — clip-guided template (Dec 16 2026).
# HOW TO USE: drop ONE audio clip (mp3, m4a, wav; up to 30 s is used) into the guides/ folder of the
# melody-handler branch. Optional: edit prompt.txt to describe the sound you want. The newest clip in
# guides/ is used, the run starts by itself, and 4 versions come out on branches melody-out-m1..m4 (mp3).
# The model follows the clip's melody, chords and groove, and the prompt sets the instruments and style.
import os, glob, subprocess, numpy as np, scipy.io.wavfile as wf, torch
from transformers import AutoProcessor, MusicgenMelodyForConditionalGeneration
k = os.environ['K']
clips = sorted(glob.glob('guides/*'), key=lambda p: int(subprocess.check_output(['git', 'log', '-1', '--format=%ct', '--', p]).decode() or 0))
guide = clips[-1] if clips else 'guide.wav'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', guide, '-t', '30', '-ac', '1', '-ar', '32000', 'g.wav'], check=True)
base = open('prompt.txt').read().strip() if os.path.exists('prompt.txt') else 'modern gospel worship instrumental'
NOV = ', instrumental only, no vocals, no singing, no choir'
P = {'m1': base + NOV,
     'm2': base + ', airy reverb, soft shaker' + NOV,
     'm3': base + ', piano-led' + NOV,
     'm4': base + ', fuller drums and bass' + NOV}[k]
seed = {'m1': 11, 'm2': 22, 'm3': 33, 'm4': 44}[k]
name = 'facebook/musicgen-melody'
proc = AutoProcessor.from_pretrained(name); m = MusicgenMelodyForConditionalGeneration.from_pretrained(name)
sr0, g = wf.read('g.wav'); g = g.astype(np.float32) / 32768.0
torch.manual_seed(seed)
inp = proc(audio=g, sampling_rate=sr0, text=[P], padding=True, return_tensors="pt")
a = m.generate(**inp, do_sample=True, guidance_scale=3.5, max_new_tokens=1500)
sr = m.config.audio_encoder.sampling_rate
x = a[0, 0].numpy(); x = x / max(1e-6, np.abs(x).max()) * 0.95
os.makedirs('out', exist_ok=True); wf.write('out/t.wav', sr, (x * 32767).astype(np.int16))
stem = os.path.splitext(os.path.basename(guide))[0]
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'out/t.wav', '-af', 'afade=t=in:d=0.3,areverse,afade=t=in:d=1.5,areverse,loudnorm=I=-16:TP=-1.5', '-b:a', '192k', f'out/{stem}-{k}.mp3'], check=True)
os.remove('out/t.wav'); open('out/README.txt', 'w').write(f'guide: {guide}\nprompt: {P}\n'); print(k, 'ok', guide)
