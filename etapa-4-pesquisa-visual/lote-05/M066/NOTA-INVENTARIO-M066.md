# Nota de inventário — M066

- Cópia analisada: `M066.mp4`, 720x405, 29.97 fps, codec h264, duração 362.93 s, 273564818 bytes.
- Inventário completo: **10877 frames** decodificados e medidos (decode integral reduzido a 160 px de largura, aspecto preservado); CSV de todos os frames fica no workspace de validação (`etapa-4-lote5/M066/inventario-M066-todos-frames.csv`), fora do staging documental.
- No staging: `inventario-M066-resumido.csv` (1 linha/segundo + picos de corte), `metricas-resumo-M066.json`, `audio-envelope-M066.json`, `log-reproducao-integral-M066.json` e `player-passagem-integral-M066.html`.
- Método: ffmpeg decode integral scale 160x90 rgb24 (aspecto preservado); diff/luma/sat/nitidez numpy; corte candidato diff>=max(18,p99.5) agrupado 0.4s. Áudio: RMS em janelas de 0,1 s (mono, 8 kHz); onset = salto de RMS > 0,08 com RMS > 0,12. **Medição não é escuta** e inventário computacional não é inspeção humana de todos os frames; a inspeção visual foi feita sobre contato 1 fps, 2 folhas densas e capturas da passagem integral.
- Resumo medido: diff mediano 1.48, p90 9.19, transições fortes agrupadas (diff ≥ 25) 123, picos pelo limiar do pipeline (46.69) 54, luma médio 43.1, saturação média 54.5%, frames quase parados 2702.
