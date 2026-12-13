# Nota de inventário — M065

- Cópia analisada: `M065.mp4`, 854x480, 29.97 fps, codec h264, duração 788.856 s, 76235086 bytes.
- Inventário completo: **23642 frames** decodificados e medidos (decode integral reduzido a 160 px de largura, aspecto preservado); CSV de todos os frames fica no workspace de validação (`etapa-4-lote5/M065/inventario-M065-todos-frames.csv`), fora do staging documental.
- No staging: `inventario-M065-resumido.csv` (1 linha/segundo + picos de corte), `metricas-resumo-M065.json`, `audio-envelope-M065.json`, `log-reproducao-integral-M065.json` e `player-passagem-integral-M065.html`.
- Método: ffmpeg decode integral scale 160x90 rgb24 (aspecto preservado); diff/luma/sat/nitidez numpy; corte candidato diff>=max(18,p99.5) agrupado 0.4s. Áudio: RMS em janelas de 0,1 s (mono, 8 kHz); onset = salto de RMS > 0,08 com RMS > 0,12. **Medição não é escuta** e inventário computacional não é inspeção humana de todos os frames; a inspeção visual foi feita sobre contato 1 fps, 2 folhas densas e capturas da passagem integral.
- Resumo medido: diff mediano 1.04, p90 6.18, transições fortes agrupadas (diff ≥ 25) 243, picos pelo limiar do pipeline (40.97) 115, luma médio 47.1, saturação média 28.3%, frames quase parados 9406.
