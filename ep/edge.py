import json, asyncio, os, subprocess, edge_tts
ep = os.environ['EP']; lang = os.environ['LANG2']; os.makedirs('out', exist_ok=True)
J = json.load(open(f'ep/{ep}/edge_{lang}.json'))
FB = {'en': 'en-US-AvaNeural', 'fr': 'fr-FR-DeniseNeural', 'es': 'es-MX-DaliaNeural'}[lang]
async def one(lid, voice, rate, pitch, text):
    for v in (voice, FB):
        try:
            await edge_tts.Communicate(text, v, rate=rate, pitch=pitch).save(f'out/{lid}.mp3')
            if os.path.getsize(f'out/{lid}.mp3') > 2000: return v
        except Exception as e: print(lid, v, 'FAIL', str(e)[:120])
    return None
async def main():
    for lid, (voice, rate, pitch, text) in J.items():
        v = await one(lid, voice, rate, pitch, text)
        if v:
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'out/{lid}.mp3', '-ar', '24000', '-ac', '1', f'out/{lang}_{lid}.wav'], check=True)
            os.remove(f'out/{lid}.mp3'); print(lid, 'ok', v)
asyncio.run(main())
