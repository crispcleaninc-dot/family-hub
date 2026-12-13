import json, glob, os
from faster_whisper import WhisperModel
m = WhisperModel('small', device='cpu', compute_type='int8'); res = {}
for f in sorted(glob.glob('clips/*.mp4')):
    segs, _ = m.transcribe(f, word_timestamps=False, language='en')
    res[os.path.basename(f)[:-4]] = [[round(s.start,2), round(s.end,2), s.text.strip()] for s in segs]
json.dump(res, open('out/tr.json','w'), indent=1)
