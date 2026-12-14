import os, numpy as np, scipy.io.wavfile as wf, torch
from transformers import AutoProcessor, MusicgenForConditionalGeneration
k = os.environ['K']
P = {
 'a1': "ancient biblical lyre (kinnor) solo, slow gentle plucked strings, prayerful and tender, soft reverb like a stone room before dawn, meditative, no drums, no piano, no modern instruments, no vocals",
 'a2': "ancient shepherd's reed flute (ney) melody over a soft plucked lyre and a low drone, slow, sorrowful turning hopeful, Middle Eastern antiquity, no piano, no modern strings, no drums, no vocals",
 'a3': "solemn ancient temple music, a distant ram's horn call then slow harp and plucked lyre with a soft frame drum heartbeat, holy and reverent, biblical antiquity, no piano, no modern instruments, no vocals",
 'a4': "ancient harp and psaltery, slow rising arpeggios, peaceful dawn breaking, hopeful and healing, warm and intimate, biblical antiquity, no piano, no drums, no modern instruments, no vocals",
}[k]
proc = AutoProcessor.from_pretrained("facebook/musicgen-medium"); m = MusicgenForConditionalGeneration.from_pretrained("facebook/musicgen-medium")
torch.manual_seed(7)
inp = proc(text=[P], padding=True, return_tensors="pt")
a = m.generate(**inp, do_sample=True, guidance_scale=3.5, max_new_tokens=1500)
sr = m.config.audio_encoder.sampling_rate
os.makedirs('out', exist_ok=True); wf.write(f'out/{k}.wav', sr, (a[0, 0].numpy() * 32767).astype(np.int16)); print(k, 'ok', sr)
