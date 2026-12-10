# Regional worship beds for the language lives. Strictly instrumental (no vocals), checked afterwards with Demucs.
import os, numpy as np, scipy.io.wavfile as wf, torch
from transformers import AutoProcessor, MusicgenForConditionalGeneration
k = os.environ['K']
NOV = ", instrumental only, no vocals, no singing, no choir, no humming, soft and calm, gentle, worship mood, under spoken word"
P = {
 'es1': "gentle Latin American worship ballad, soft nylon-string acoustic guitar arpeggios and warm piano" + NOV,
 'es2': "slow Mexican-style acoustic guitar and soft piano praise instrumental, warm, prayerful" + NOV,
 'es3': "soft Latin worship instrumental, fingerpicked Spanish guitar with light strings, peaceful" + NOV,
 'es4': "calm Colombian-style acoustic praise, gentle tiple and nylon guitar, soft pad" + NOV,
 'es5': "quiet Latin piano worship instrumental, slow, warm, hopeful" + NOV,
 'es6': "soft bolero-style worship guitar instrumental, slow tempo, warm and tender" + NOV,
 'fr1': "soft Congolese gospel rumba instrumental, gentle clean electric guitar sebene played slowly, warm bass, calm" + NOV,
 'fr2': "gentle West African kora melody with soft acoustic guitar, peaceful worship, slow" + NOV,
 'fr3': "calm Ivorian gospel instrumental, soft balafon and warm piano, slow and prayerful" + NOV,
 'fr4': "slow African worship ballad, soft Congolese guitar picking and warm keyboard pad" + NOV,
 'fr5': "gentle kora and soft strings, West African sacred mood, slow, reflective" + NOV,
 'fr6': "soft Francophone African praise instrumental, clean guitar arpeggios, light shaker, calm" + NOV,
 'sw1': "soft East African gospel instrumental, gentle Kenyan benga-style clean guitar played slowly, warm bass, calm" + NOV,
 'sw2': "slow Tanzanian gospel ballad instrumental, soft keyboard and clean guitar, prayerful" + NOV,
 'sw3': "gentle East African worship, soft marimba and acoustic guitar, peaceful, slow" + NOV,
 'sw4': "calm Swahili gospel style instrumental, warm piano with soft guitar licks, hopeful" + NOV,
 'sw5': "soft African worship pad with gentle nyatiti-like plucked strings, slow, reflective" + NOV,
 'sw6': "slow East African praise instrumental, soft guitar arpeggios and warm organ, calm" + NOV,
}[k]
seed = sum(map(ord, k)) * 7
name = 'facebook/musicgen-medium'
proc = AutoProcessor.from_pretrained(name); m = MusicgenForConditionalGeneration.from_pretrained(name)
torch.manual_seed(seed)
inp = proc(text=[P], padding=True, return_tensors="pt")
a = m.generate(**inp, do_sample=True, guidance_scale=4.0, max_new_tokens=1500)
sr = m.config.audio_encoder.sampling_rate
os.makedirs('out', exist_ok=True); wf.write(f'out/{k}.wav', sr, (a[0, 0].numpy() * 32767).astype(np.int16)); print(k, 'ok', sr)
