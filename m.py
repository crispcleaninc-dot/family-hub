import os,time,numpy as np,scipy.io.wavfile as wf,torch
from transformers import AutoProcessor,MusicgenForConditionalGeneration
k=int(os.environ['K']); t0=time.time()
Z=", instrumental, no vocals, joyful, high quality live band recording, bright, celebration"
P=["upbeat gospel praise break, hammond organ, slap bass, tambourine and hand claps, fast shout music, 150 bpm",
"joyful black gospel choir style band groove, piano and hammond organ, funky bass and live drums, 118 bpm",
"happy afrobeats party groove, log drum, shakers, bright guitar licks and horns, 108 bpm",
"Nigerian gospel praise highlife, sparkling electric guitar, talking drum, horns, 124 bpm",
"Congolese sebene dance, fast interlocking clean guitars, driving drums and bass, 132 bpm",
"feel good funk party, wah guitar, slap bass, brass section hits, tight drums, 112 bpm",
"soulful disco celebration, four on the floor drums, strings, rhythm guitar, bass, 120 bpm",
"New Orleans second line brass band, sousaphone, trumpets, snare drum, street parade, 104 bpm",
"modern gospel funk, talkbox-like synth lead, organ stabs, claps, deep pocket drums, 98 bpm",
"Caribbean soca party, steel drums, horns, energetic percussion, 128 bpm",
"happy reggae gospel, organ bubble, off-beat guitar, warm bass, horns, 84 bpm",
"Detroit motown style soul groove, tambourine, baritone sax, piano, driving beat, 122 bpm",
"contemporary gospel uptempo, bright piano chords, organ runs, driving drums, brass, 128 bpm",
"amapiano celebration groove, log drum bass, soft piano chords, shakers, 113 bpm",
"South African gospel jive, bright keyboard, bouncing bass, joyful guitar, 116 bpm",
"latin gospel salsa party, piano montuno, congas, horns, 96 bpm",
"go-go funk groove, congas, cowbell, horns, funky keys, 100 bpm",
"happy r&b cookout groove, electric piano, smooth bass, finger snaps, 102 bpm",
"triumphant new year celebration, brass fanfare, cymbals, driving drums, gospel organ, 126 bpm",
"east african gospel praise, benga guitar, keyboard, joyful percussion, 126 bpm",
"roller skating rink funk, bouncing synth bass, claps, bright horns, 114 bpm",
"Chicago gospel house music, piano stabs, four on the floor kick, organ, claps, 124 bpm",
"Ghana highlife party, bright guitars, horns, percussion, 118 bpm",
"family line dance southern soul, bouncy bass, horns, snapping drums, 106 bpm",
"praise break shout music, drum fills, bass walking fast, organ, tambourine, 156 bpm",
"marching band drumline with brass, stadium energy, claps, 116 bpm",
"soulful electric violin lead melody over uplifting gospel hip hop drums, 808 bass, piano, 96 bpm",
"joyful praise dance violin solo, orchestral strings, driving gospel drums, piano, 120 bpm",
"afrobeats party with bright violin lead, log drum, shakers, 108 bpm",
"elegant new year gala, string quartet pizzicato and violin over modern dance drums and bass, 118 bpm"][k]+Z
n='facebook/musicgen-medium'; pr=AutoProcessor.from_pretrained(n); m=MusicgenForConditionalGeneration.from_pretrained(n); sr=m.config.audio_encoder.sampling_rate
os.makedirs('out',exist_ok=True); torch.manual_seed(2700+k)
def save(a): wf.write('out/m%02d.wav'%k,sr,(np.clip(a,-1,1)*32767).astype(np.int16))
a=m.generate(**pr(text=[P],padding=True,return_tensors='pt'),do_sample=True,guidance_scale=3.5,max_new_tokens=1480)[0,0].numpy(); save(a); step=time.time()-t0; print('first',step,flush=True)
ctx=8*sr
while time.time()-t0+step*1.3<42*60 and len(a)<sr*92:
    i=pr(audio=a[-ctx:],sampling_rate=sr,text=[P],padding=True,return_tensors='pt')
    b=m.generate(**i,do_sample=True,guidance_scale=3.5,max_new_tokens=1080)[0,0].numpy(); new=b[ctx:]
    f=int(.05*sr); r=np.linspace(0,1,f); x=b[ctx-f:ctx]*r+a[-f:]*(1-r); a=np.concatenate([a[:-f],x,new]); save(a); print(len(a)/sr,time.time()-t0,flush=True)
