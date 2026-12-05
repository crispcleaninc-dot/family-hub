# Faith and Findings podcast re-voice: host lines in Ciarne's F5-TTS voice copy, Jordan lines in the male edge voice.
import json, subprocess, os, sys, asyncio
L = json.load(open('gen/pod_lines.json'))
MODE = sys.argv[1]
os.makedirs('out', exist_ok=True)
if MODE == 'her':
    C = int(os.environ['C']); N = int(os.environ['N'])
    RT = "The first one swung, the bottle was already in my hand. When it was over, her tooth was gone, and I was the one the police wanted."
    items = [(e, i, t) for e in ('e1', 'e2') for i, (s, t) in enumerate(L[e]) if s == 'M']
    for n, (e, i, t) in enumerate(items):
        if n % N != C: continue
        k = '%s_%02d' % (e, i)
        t = t.replace('Koine', 'Koy-nay')
        r = subprocess.run(['f5-tts_infer-cli', '--model', 'F5TTS_v1_Base', '--ref_audio', 'gen/her.wav', '--ref_text', RT, '--gen_text', t,
                            '--output_dir', 'out', '--output_file', k + '.wav', '--speed', '0.95', '--nfe_step', '40', '--cfg_strength', '2.5'],
                           capture_output=True, text=True)
        print(k, r.returncode, r.stderr[-300:], flush=True)
else:
    import edge_tts
    async def go():
        for e in ('e1', 'e2'):
            for i, (s, t) in enumerate(L[e]):
                if s != 'J': continue
                await edge_tts.Communicate(t, 'en-US-AndrewMultilingualNeural').save('out/%s_%02d.mp3' % (e, i))
                print(e, i, flush=True)
    asyncio.run(go())
