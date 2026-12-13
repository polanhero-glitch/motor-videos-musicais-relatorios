# Nota de inventário — M069

- Cópia analisada: `M069.webm`, 960x720, 29.97 fps, codec vp9, duração 978.077 s, 206588657 bytes.
- Inventário completo: **29313 frames** decodificados e medidos (decode integral reduzido a 160 px de largura, aspecto preservado); CSV de todos os frames fica no workspace de validação (`etapa-4-lote5/M069/inventario-M069-todos-frames.csv`), fora do staging documental.
- No staging: `inventario-M069-resumido.csv` (1 linha/segundo + picos de corte), `metricas-resumo-M069.json`, `audio-envelope-M069.json`, `log-reproducao-integral-M069.json` e `player-passagem-integral-M069.html`.
- Método: ffmpeg decode integral scale 160x120 rgb24 (aspecto preservado); diff/luma/sat/nitidez numpy; corte candidato diff>=max(18,p99.5) agrupado 0.4s. Áudio: RMS em janelas de 0,1 s (mono, 8 kHz); onset = salto de RMS > 0,08 com RMS > 0,12. **Medição não é escuta** e inventário computacional não é inspeção humana de todos os frames; a inspeção visual foi feita sobre contato 1 fps, 2 folhas densas e capturas da passagem integral.
- Resumo medido: diff mediano 2.29, p90 9.35, transições fortes agrupadas (diff ≥ 25) 110, picos pelo limiar do pipeline (65.89) 75, luma médio 33.9, saturação média 18.8%, frames quase parados 8388.
