import time, subprocess
from deep_translator import GoogleTranslator
for lang in ('es','sw'):
    G=GoogleTranslator(source='en',target=lang)
    for s in ['God is smiling over you.','Not tolerating you. Not putting up with you. Rejoicing over you, out loud, with singing.','When did you last let yourself be delighted in?']:
        t=time.time()
        try: v=G.translate(s)
        except Exception as e: v='ERR %r'%e
        print(lang, round(time.time()-t,2), v, flush=True)
t=time.time(); subprocess.run(['edge-tts','--voice','es-MX-DaliaNeural','--text','Dios se alegra por ti.','--write-media','a.mp3']); print('tts', round(time.time()-t,2), flush=True)
