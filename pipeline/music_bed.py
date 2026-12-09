"""Trilha de fundo original (gerada aqui, sem direitos de terceiros): pad cinematográfico,
baixo grave e um piano suave em arpejo. Cada episódio usa uma tonalidade/progressão
diferente (semente), para os vídeos não soarem iguais."""
import subprocess, sys
import numpy as np

SR = 48000
PROGRESSIONS = [  # graus em semitons a partir da tônica (acordes menores/maiores)
    [(0, "m"), (-4, "M"), (3, "M"), (-2, "M")],     # i - VI - III - VII
    [(0, "m"), (5, "m"), (-4, "M"), (-2, "M")],     # i - iv - VI - VII
    [(0, "m"), (-2, "M"), (-4, "M"), (-5, "M")],    # i - VII - VI - V
    [(0, "m"), (3, "M"), (-2, "M"), (5, "m")],      # i - III - VII - iv
]
TONICS = [57, 55, 52, 50, 53]  # A3, G3, E3, D3, F3 (MIDI)

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)

def chord(root, kind):
    third = 3 if kind == "m" else 4
    return [root, root + third, root + 7, root + 12]

def env(n, a, r):
    e = np.ones(n); ai, ri = int(a * SR), int(r * SR)
    e[:ai] = np.linspace(0, 1, ai); e[-ri:] = np.linspace(1, 0, ri); return e

def pad(freqs, dur):
    n = int(dur * SR); t = np.arange(n) / SR; out = np.zeros(n)
    for f in freqs:
        for det in (-0.12, 0.0, 0.12):                     # leve desafinação = som "largo"
            ph = 2 * np.pi * f * 2 ** (det / 12) * t
            out += np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.15 * np.sin(3 * ph)
    return out / (len(freqs) * 3) * env(n, dur * 0.35, dur * 0.35)

def pluck(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    tone = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t) + 0.1 * np.sin(6 * np.pi * f * t)
    return tone * np.exp(-t * 2.2) * env(n, 0.005, 0.2)

def build(seconds, seed, out_wav, fade=True):
    """fade=False deixa começo e fim sem fade (usado pelo modo loop dos Shorts)."""
    rng = np.random.default_rng(seed)
    prog = PROGRESSIONS[seed % len(PROGRESSIONS)]; tonic = TONICS[seed % len(TONICS)]
    bar = 6.0                                            # 6 s por acorde (calmo, ~60 bpm)
    total = int(seconds * SR) + SR * 8; mix = np.zeros(total)
    i, t0 = 0, 0.0
    while t0 < seconds + 2:
        deg, kind = prog[i % len(prog)]; root = tonic + deg; notes = chord(root, kind)
        s = int(t0 * SR)
        p = pad([hz(m) for m in notes], bar + 3.0); mix[s:s + len(p)] += 0.55 * p[: total - s]
        b = pad([hz(root - 12)], bar + 2.0); mix[s:s + len(b)] += 0.45 * b[: total - s]
        if i % 8 >= 2:                                   # piano entra depois da introdução
            arp = [notes[0] + 12, notes[1] + 12, notes[2] + 12, notes[3] + 12, notes[2] + 12, notes[1] + 12]
            for k, m in enumerate(arp):
                if rng.random() < 0.8:
                    ps = s + int(k * bar / len(arp) * SR); pl = pluck(hz(m), 2.5)
                    mix[ps:ps + len(pl)] += 0.16 * pl[: total - ps]
        t0 += bar; i += 1
    mix = mix[: int(seconds * SR)]
    if fade:
        f = int(4 * SR); mix[:f] *= np.linspace(0, 1, f); mix[-f:] *= np.linspace(1, 0, f)
    mix /= np.max(np.abs(mix)) + 1e-9
    raw = (mix * 0.9 * 32767).astype(np.int16)
    # reverb + filtro suave para soar como trilha de documentário
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-",
                          "-af", "aecho=0.8:0.85:60|170|420:0.35|0.25|0.18,lowpass=f=5200,highpass=f=40,"
                                 "aformat=channel_layouts=stereo,loudnorm=I=-20:TP=-2",
                          "-ar", str(SR), str(out_wav)], stdin=subprocess.PIPE)
    p.stdin.write(raw.tobytes()); p.stdin.close(); p.wait()
    return out_wav

if __name__ == "__main__":
    build(float(sys.argv[1]), int(sys.argv[2]), sys.argv[3])
