import os, time, shutil, json
from gradio_client import Client
V = 'photorealistic, cinematic, warm natural light'
ANC = ', ancient Near East, period-correct clothing of rough linen and wool, long sleeves covering the wrists, no wristwatches, no modern objects, brown-skinned people'
P = {
 # Workplace Prayer redo (vertical)
 'wp_b':('a professional Black woman standing in a bright modern office holding a leather Bible to her chest, calm and confident, coworkers blurred in background, '+V, 768,1344),
 'wp_e':('close up of a Black woman praying with her forehead resting on folded hands over an open Bible on an office desk, warm lamp light, shallow depth of field, '+V, 768,1344),
 'wp_f':('a Black woman in a professional suit smiling peacefully while shaking hands with her supervisor in a modern office, '+V, 768,1344),
 # In Transition, ancient (16:9)
 'it1a':('the prophet Elijah, a weathered bearded man in a rough mantle, sitting beside a dried-up brook bed of cracked stones in a rocky ravine, ravens overhead, dry heat, '+V+ANC, 1344,768),
 'it2a':('a great golden eagle stirring her nest high on a cliff ledge, young eaglets at the edge, wings spread over them, vast canyon below at sunrise, '+V+', no people', 1344,768),
 'it3a':('Abram, an older bearded man, leading his wife, servants, camels and flocks away from a mud-brick city at dawn onto an open road, looking toward the horizon, '+V+ANC, 1344,768),
 'it4a':('a long line of Hebrew families walking through a vast desert wilderness with flocks and carts, a pillar of cloud ahead in the sky, dust and golden light, '+V+ANC, 1344,768),
 'it5a':('two women on a dusty road between hills, the young widow Ruth embracing her older mother-in-law Naomi, determined faces, travel bundles, golden afternoon light, '+V+ANC, 1344,768),
 'it6a':('a fresh stream of water flowing through a dry desert wilderness, green shoots springing up along a newly made path, morning light breaking over the hills, '+V+', no people', 1344,768),
 # In Transition, modern "unseen side" (16:9)
 'it1m':('a tired Black woman sitting on the floor of an emptying apartment surrounded by moving boxes at dawn, holding a coffee mug, quiet and thoughtful, '+V, 1344,768),
 'it2m':('a young Black man standing at a bus stop with one suitcase before sunrise, city lights behind him, nervous but hopeful, '+V, 1344,768),
 'it3m':('a Black woman walking out of an office building carrying a small box of her desk things, looking up at the sky, morning light, '+V, 1344,768),
 'it4m':('a Black family driving at dusk on a long empty highway, seen from behind, a packed car, road stretching toward the sunset, '+V, 1344,768),
 'it5m':('two Black women, a younger and an older, hugging tightly beside a car at a gas station on a long road trip, emotional, golden hour, '+V, 1344,768),
 'it1b':('ravens bringing bread and meat in their beaks to the prophet Elijah, a bearded man in a rough mantle whose long woven sleeves cover his wrists, no rings, no jewelry, sitting by a flowing brook in a rocky ravine at morning, '+V+ANC, 1344,768),
 'it1c':('close-up of a dry cracked streambed with a few last puddles drying in the sun, smooth stones, a single worn leather sandal print, harsh light, '+V+', no people', 1344,768),
 'it1d':('Elijah, a bearded prophet in a rough mantle with a walking staff, walking away from a dry ravine along a road toward a distant coastal town at sunrise, seen from behind, '+V+ANC, 1344,768),
 'it1e':('a poor widow at the gate of an ancient stone town gathering two sticks, holding a small clay jar of meal, her young son beside her, evening light, '+V+ANC, 1344,768),
 'it1f':('inside a simple stone house, a widow pouring oil from a small clay cruse into a bowl of flour, the jar still full, lamp light, a bearded prophet seated nearby with his hands hidden inside his wide mantle sleeves, bare wrists, no wristwatch, no bracelet, '+V+ANC, 1344,768),
 'it1v':('the prophet Elijah, a weathered bearded man in a rough mantle, sitting beside a dried-up brook bed of cracked stones in a rocky ravine, looking up to the sky, '+V+ANC, 768,1344),
 'it1w':('a tired Black woman sitting on the floor of an emptying apartment surrounded by moving boxes at dawn, holding a coffee mug, quiet and thoughtful, '+V, 768,1344),
 'it6m':('a Black woman unlocking the door of a new small apartment, sunlight pouring in, a few boxes on the floor, a hopeful smile, '+V, 1344,768),
}
NEG = ', no text, no letters, no watermark, natural hands'
keys = os.environ.get('KEYS','').split(',') if os.environ.get('KEYS') else list(P)
c=None
for a in range(3):
    try: c = Client("black-forest-labs/FLUX.1-schnell"); break
    except Exception as e: time.sleep(20)
os.makedirs('out', exist_ok=True); log=[]
for k in keys:
    p,w,h = P[k]
    for a in range(3):
        try:
            r=c.predict(prompt=p+NEG, seed=int(os.environ.get('SEED','5100'))+a, randomize_seed=False, width=w, height=h, num_inference_steps=4, api_name="/infer")
            shutil.copy(r[0] if isinstance(r,(list,tuple)) else r, f'out/{k}.webp'); log.append(k+' ok'); break
        except Exception as e: log.append(f'{k} fail {str(e)[:120]}'); time.sleep(30)
open('out/log.txt','w').write('\n'.join(log)); print('\n'.join(log))
