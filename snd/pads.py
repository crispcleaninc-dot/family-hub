"""Original music beds for the side series (free, made in code): six slow pad progressions -> /tmp/mmus/cs1..cs6.wav (48 kHz mono, 64 s).
Used by render_war.py / render_ser.py when her chosen beat is not on this machine."""
import numpy as np, soundfile as sf, os
SR = 48000; T = 64; os.makedirs('/tmp/mmus', exist_ok=True)
def note(m): return 440 * 2 ** ((m - 69) / 12)
PROG = {1: [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)],   # Am F C G
        2: [(50, 53, 57), (46, 50, 53), (41, 45, 48), (48, 52, 55)],   # Dm Bb F C
        3: [(52, 55, 59), (48, 52, 55), (55, 59, 62), (50, 54, 57)],   # Em C G D
        4: [(48, 52, 55), (55, 59, 62), (57, 60, 64), (53, 57, 60)],   # C G Am F
        5: [(55, 58, 62), (51, 55, 58), (46, 50, 53), (53, 57, 60)],   # Gm Eb Bb F
        6: [(53, 57, 60), (50, 53, 57), (46, 50, 53), (48, 52, 55)]}   # F Dm Bb C
t = np.arange(SR * T) / SR
for k, prog in PROG.items():
    out = np.zeros_like(t); bar = T / 8
    for i in range(8):
        ch = prog[i % 4]; a = int(i * bar * SR); b = int(min(T, (i + 1) * bar + 2) * SR); tt = t[a:b] - t[a]
        env = np.minimum(1, tt / 2.5) * np.minimum(1, np.maximum(0, (bar + 2 - tt) / 2.5))
        sig = sum(np.sin(2 * np.pi * note(m) * tt + 0.3 * np.sin(2 * np.pi * 0.2 * tt)) + 0.35 * np.sin(2 * np.pi * 2 * note(m) * tt) for m in ch)
        sig += 0.8 * np.sin(2 * np.pi * note(ch[0] - 12) * tt)  # soft bass
        pulse = 0.25 * np.sin(2 * np.pi * note(ch[2] + 12) * tt) * (0.5 + 0.5 * np.cos(2 * np.pi * tt * (72 / 60) / 2)) ** 8  # gentle eighth-note shimmer
        out[a:b] += (sig * 0.12 + pulse) * env
    # simple room: two short delays
    for d, g in ((0.031, 0.35), (0.067, 0.25), (0.113, 0.18)):
        n = int(d * SR); out[n:] += g * out[:-n]
    out *= 0.25 / (np.sqrt(np.mean(out ** 2)) + 1e-9) * 0.4
    sf.write(f'/tmp/mmus/cs{k}.wav', np.clip(out, -0.95, 0.95).astype(np.float32), SR)
print('ok', sorted(os.listdir('/tmp/mmus')))
