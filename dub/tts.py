import json, asyncio, edge_tts, os
D = json.load(open('dub/dub3.json')); V = {'fr': 'fr-FR-DeniseNeural', 'sw': 'sw-KE-ZuriNeural', 'es': 'es-MX-DaliaNeural'}
os.makedirs('out', exist_ok=True)
async def main():
    for L, v in V.items():
        for k, t in D['hook'][L].items():
            for i in range(4):
                try:
                    await edge_tts.Communicate(t, v, rate='-4%').save(f'out/{L}_{k}.mp3'); break
                except Exception as e: print('retry', L, k, e); await asyncio.sleep(5)
asyncio.run(main())
print(sorted(os.listdir('out')))
