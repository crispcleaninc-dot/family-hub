import json
from faster_whisper import WhisperModel
m = WhisperModel('medium.en', device='cpu', compute_type='int8')
segs, _ = m.transcribe('sample2.wav', language='en', word_timestamps=True, beam_size=5)
out = [{'s': s.start, 'e': s.end, 't': s.text.strip(), 'w': [[w.start, w.end, w.word] for w in s.words]} for s in segs]
json.dump(out, open('out/asr.json', 'w'), indent=0)
for s in out: print(f"{s['s']:6.2f}-{s['e']:6.2f} {s['t']}")
