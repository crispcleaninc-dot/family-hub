import json, asyncio, edge_tts, os
K = os.environ['K']; L = K.split('_')[0]
V = {'fr': 'fr-FR-DeniseNeural', 'es': 'es-MX-DaliaNeural'}[L]
items = json.load(open('aud/items.json'))[K]; os.makedirs('out', exist_ok=True)
async def main():
    for it in items:
        for a in range(5):
            try: await edge_tts.Communicate(it['text'], V).save(f"out/{it['k']}.mp3"); break
            except Exception as e: print('retry', it['k'], e); await asyncio.sleep(4)
asyncio.run(main()); print(len(os.listdir('out')))
