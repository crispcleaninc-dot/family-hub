import os, sys, numpy as np, soundfile as sf, json
k = os.environ['K']; d = f'sep/htdemucs/{k}'
v, sr = sf.read(f'{d}/vocals.wav'); n, _ = sf.read(f'{d}/no_vocals.wav')
def db(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
fr = int(sr); worst = -200
for i in range(0, len(v) - fr, fr):
    worst = max(worst, db(v[i:i+fr]) - db(n[i:i+fr]))
json.dump({'k': k, 'worst_vocal_vs_music_db': round(float(worst), 1), 'ok': bool(worst < -40)}, open(f'out/{k}.json', 'w')); print(k, worst)
