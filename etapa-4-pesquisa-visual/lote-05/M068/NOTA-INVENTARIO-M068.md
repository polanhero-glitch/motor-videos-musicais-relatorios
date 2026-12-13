# Nota de inventário — M068

- Cópia analisada: `M068.mp4`, 640x480, 29.97 fps, codec h264, duração 143.01 s, 14615229 bytes.
- Inventário completo: **4286 frames** decodificados e medidos (decode integral reduzido a 160 px de largura, aspecto preservado); CSV de todos os frames fica no workspace de validação (`etapa-4-lote5/M068/inventario-M068-todos-frames.csv`), fora do staging documental.
- No staging: `inventario-M068-resumido.csv` (1 linha/segundo + picos de corte), `metricas-resumo-M068.json`, `audio-envelope-M068.json`, `log-reproducao-integral-M068.json` e `player-passagem-integral-M068.html`.
- Método: ffmpeg decode integral scale 160x120 rgb24 (aspecto preservado); diff/luma/sat/nitidez numpy; corte candidato diff>=max(18,p99.5) agrupado 0.4s. Áudio: RMS em janelas de 0,1 s (mono, 8 kHz); onset = salto de RMS > 0,08 com RMS > 0,12. **Medição não é escuta** e inventário computacional não é inspeção humana de todos os frames; a inspeção visual foi feita sobre contato 1 fps, 2 folhas densas e capturas da passagem integral.
- Resumo medido: diff mediano 0.2, p90 0.96, transições fortes agrupadas (diff ≥ 25) 1, picos pelo limiar do pipeline (18.0) 1, luma médio 39.7, saturação média 63.9%, frames quase parados 3160.
