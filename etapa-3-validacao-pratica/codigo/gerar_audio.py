#!/usr/bin/env python3
"""Trilha instrumental ORIGINAL sintetizada por codigo (Etapa 3).

Obra propria gerada nesta etapa: progressao de acordes generica
(Am - F - C - G), baixo, arpejo e percussao sintetizados com NumPy.
Sem samples, sem gravacao de terceiros, sem voz.
Licenca declarada: gerada para esta prova; uso livre pelo autor do projeto.
Deterministico: seed fixa, sem relogio.
"""
import json, math, struct, sys, wave
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SR = 44100
DUR = 10.0
BPM = 96.0
BEAT = 60.0 / BPM  # 0.625 s

def nota(semi_from_a4):
    return 440.0 * 2 ** (semi_from_a4 / 12.0)

# acordes (semitons rel. A4): Am, F, C, G  (fundamental, terca, quinta, oitava)
ACORDES = [
    [-12, -9, -5, 0],    # Am: A3 C4 E4 A4
    [-16, -12, -9, -4],  # F:  F3 A3 C4 F4
    [-21, -16, -12, -9], # C:  C3 F? -> ajustado abaixo
    [-19, -14, -10, -7], # G:  G3 B3 D4 G4
]
ACORDES[2] = [-21, -17, -14, -9]  # C: C3 E3 G3 C4

def tom(freq, t, dur, ataque=0.01, decaimento=3.0, harmonicos=(1.0, 0.35, 0.12)):
    x = np.zeros_like(t)
    env = np.minimum(1.0, t / ataque) * np.exp(-decaimento * t / dur)
    for i, amp in enumerate(harmonicos, 1):
        x += amp * np.sin(2 * np.pi * freq * i * t)
    return x * env

def main():
    rng = np.random.default_rng(20261213)
    n = int(SR * DUR)
    t = np.arange(n) / SR
    mix = np.zeros(n)
    eventos_plantados = []  # verdade de construcao (NAO usada pelo detector)

    compasso = 4 * BEAT  # 2.5 s por acorde, 4 acordes = 10 s
    for ci, acorde in enumerate(ACORDES):
        t0 = ci * compasso
        # pad de acorde (ataque suave)
        seg = (t >= t0) & (t < t0 + compasso)
        tt = t[seg] - t0
        env = np.minimum(1.0, tt / 0.25) * np.minimum(1.0, (compasso - tt) / 0.4)
        for s in acorde:
            mix[seg] += 0.055 * np.sin(2 * np.pi * nota(s) * tt) * env
            mix[seg] += 0.018 * np.sin(2 * np.pi * nota(s) * 2 * tt + 0.3) * env
        # baixo na fundamental, tempos 1 e 3 (e sincopa no 4.5 do ultimo compasso)
        for b in (0, 2):
            tb = t0 + b * BEAT
            seg = (t >= tb) & (t < tb + BEAT * 0.95)
            mix[seg] += 0.30 * tom(nota(acorde[0] - 12), t[seg] - tb, BEAT, 0.008, 2.2,
                                   (1.0, 0.25))
            eventos_plantados.append({"t": round(tb, 4), "tipo": "baixo"})
        # arpejo em colcheias (notas do acorde, padrao sobe-desce)
        padrao = [0, 1, 2, 3, 2, 1, 2, 3]
        for i, idx in enumerate(padrao):
            ta = t0 + i * BEAT / 2
            if ta >= DUR - 0.05:
                continue
            seg = (t >= ta) & (t < min(ta + BEAT * 0.9, DUR))
            mix[seg] += 0.10 * tom(nota(acorde[idx] + 12), t[seg] - ta, BEAT, 0.005, 4.0)
    # percussao: bumbo nos tempos, caixa (ruido filtrado simples) 2 e 4, chimbal nas colcheias
    ruido = rng.standard_normal(n)
    ruido_suave = np.convolve(ruido, np.ones(24) / 24, mode="same")
    for b in range(int(DUR / BEAT)):
        tb = b * BEAT
        seg = (t >= tb) & (t < tb + 0.22)
        tt = t[seg] - tb
        f = 130 * np.exp(-18 * tt) + 48
        fase = 2 * np.pi * np.cumsum(f) / SR
        mix[seg] += 0.55 * np.sin(fase) * np.exp(-14 * tt)
        eventos_plantados.append({"t": round(tb, 4), "tipo": "bumbo"})
        if b % 2 == 1:  # caixa
            seg = (t >= tb) & (t < tb + 0.16)
            tt = t[seg] - tb
            mix[seg] += 0.22 * (ruido[seg] - ruido_suave[seg]) * np.exp(-26 * tt)
            mix[seg] += 0.10 * np.sin(2 * np.pi * 190 * tt) * np.exp(-30 * tt)
            eventos_plantados.append({"t": round(tb, 4), "tipo": "caixa"})
    for i in range(int(DUR / (BEAT / 2))):
        ta = i * BEAT / 2 + BEAT / 2  # contratempo
        if ta >= DUR:
            continue
        seg = (t >= ta) & (t < ta + 0.05)
        tt = t[seg] - ta
        mix[seg] += 0.05 * (ruido[seg] - ruido_suave[seg]) * np.exp(-90 * tt)
    # fade final e normalizacao
    fade = np.minimum(1.0, (DUR - t) / 0.35)
    mix *= fade
    pico = np.max(np.abs(mix))
    mix = mix / pico * 0.89
    pcm = (mix * 32767).astype(np.int16)
    out = ROOT / "audio" / "trilha.wav"
    out.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    dados = {"arquivo": "audio/trilha.wav", "sr": SR, "duracao_s": DUR, "bpm": BPM,
             "beat_s": BEAT, "pico_antes_norm": float(pico),
             "origem": "sintese propria por codigo (NumPy), sem samples/voz/terceiros",
             "licenca": "obra original gerada nesta etapa para a prova; uso livre pelo autor",
             "eventos_plantados_construcao": eventos_plantados}
    (ROOT / "dados" / "audio.json").write_text(json.dumps(dados, indent=1, ensure_ascii=False))
    print(f"OK {out} {DUR}s {SR}Hz pico_norm=0.89 eventos_plantados={len(eventos_plantados)}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
