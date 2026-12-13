#!/usr/bin/env python3
"""Deteccao de onsets sobre o WAV final + geracao do arquivo de eventos editavel.

Metodo registrado: envelope de energia em janelas de 5 ms (hop 5 ms),
funcao de novidade = derivada positiva do log da energia suavizada,
picos acima de limiar adaptativo (mediana + k*MAD) com distancia minima
de 180 ms. Sem voz na trilha: detecta batida/onset instrumental,
NAO silaba vocal.

Saida: config/eventos.json (EDITAVEL = override manual; o renderer le dele)
e dados/onsets.json (detector bruto + comparacao com a verdade de construcao,
apenas para avaliacao — o detector nao usa a verdade).
"""
import json, sys, wave
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent

def main():
    with wave.open(str(ROOT / "audio" / "trilha.wav")) as w:
        sr = w.getframerate(); n = w.getnframes()
        x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64) / 32768.0
    hop = int(sr * 0.005)  # 5 ms
    frames = len(x) // hop
    energia = np.array([np.mean(x[i*hop:(i+1)*hop] ** 2) for i in range(frames)])
    log_e = np.log(energia + 1e-9)
    suave = np.convolve(log_e, np.ones(3) / 3, mode="same")
    novidade = np.maximum(0.0, np.diff(suave, prepend=suave[0]))
    med = np.median(novidade)
    mad = np.median(np.abs(novidade - med)) + 1e-9
    limiar = med + 8.0 * mad
    candidatos = [i for i in range(1, frames - 1)
                  if novidade[i] > limiar and novidade[i] >= novidade[i-1]
                  and novidade[i] >= novidade[i+1]]
    # distancia minima 180 ms, mantendo o pico mais forte
    escolhidos = []
    for i in sorted(candidatos, key=lambda i: -novidade[i]):
        if all(abs(i - j) * 0.005 >= 0.18 for j in escolhidos):
            escolhidos.append(i)
    escolhidos.sort()
    onsets = [{"t": round(i * 0.005, 4), "forca": round(float(novidade[i]), 4)}
              for i in escolhidos]
    # avaliacao contra a verdade de construcao (so relatorio)
    verdade = json.loads((ROOT / "dados" / "audio.json").read_text())["eventos_plantados_construcao"]
    tempos_v = sorted({e["t"] for e in verdade})
    erros = []
    for tv in tempos_v:
        if onsets:
            erros.append(min(abs(o["t"] - tv) for o in onsets))
    dados = {"metodo": "envelope energia 5ms, derivada positiva log, limiar mediana+8*MAD, dist.min 180ms",
             "limiar": float(limiar), "onsets_detectados": onsets,
             "verdade_construcao_tempos": tempos_v,
             "erro_max_s_vs_verdade": max(erros) if erros else None,
             "erro_medio_s_vs_verdade": float(np.mean(erros)) if erros else None,
             "nota": "sem voz: onset instrumental/batida, nao silaba vocal"}
    (ROOT / "dados" / "onsets.json").write_text(json.dumps(dados, indent=1, ensure_ascii=False))

    # eventos de animacao amarrados a onsets detectados (escolha registrada;
    # o arquivo e editavel = override manual)
    def onset_perto(alvo):
        return min(onsets, key=lambda o: abs(o["t"] - alvo))["t"]
    eventos = {
        "_comentario": "EDITAVEL: override manual de sincronia. t em segundos. "
                       "Gerado a partir dos onsets detectados em dados/onsets.json; "
                       "editar um t aqui muda a animacao sem tocar no codigo.",
        "arco_revela":      {"t": onset_perto(0.0),  "origem": "onset_detectado"},
        "heroi_entra":      {"t": onset_perto(1.25), "origem": "onset_detectado"},
        "frase_palavras":   {"t": onset_perto(3.75), "origem": "onset_detectado",
                             "passo_palavra_s": 0.3125},
        "transicao_estado": {"t": onset_perto(6.25), "origem": "onset_detectado",
                             "duracao_s": 1.25},
        "assinatura_entra": {"t": onset_perto(7.5),  "origem": "onset_detectado"},
        "pulso_displacement": {"t": onset_perto(6.25), "origem": "onset_detectado"},
    }
    (ROOT / "config" / "eventos.json").write_text(json.dumps(eventos, indent=1, ensure_ascii=False))
    print(f"OK onsets={len(onsets)} tempos={[o['t'] for o in onsets]}")
    print(f"erro vs verdade: medio={dados['erro_medio_s_vs_verdade']:.4f}s max={dados['erro_max_s_vs_verdade']:.4f}s")
    print("eventos:", {k: v["t"] for k, v in eventos.items() if not k.startswith("_")})
    return 0

if __name__ == "__main__":
    sys.exit(main())
