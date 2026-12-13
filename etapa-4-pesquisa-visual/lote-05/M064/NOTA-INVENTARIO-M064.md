# Nota de inventário — M064

- Cópia analisada: `M064.mp4`, 652x444, 25.0 fps, codec h264, duração 253.24 s, 54211236 bytes.
- Inventário completo: **6331 frames** decodificados e medidos (decode integral reduzido a 160 px de largura, aspecto preservado); CSV de todos os frames fica no workspace de validação (`etapa-4-lote5/M064/inventario-M064-todos-frames.csv`), fora do staging documental.
- No staging: `inventario-M064-resumido.csv` (1 linha/segundo + picos de corte), `metricas-resumo-M064.json`, `audio-envelope-M064.json`, `log-reproducao-integral-M064.json` e `player-passagem-integral-M064.html`.
- Método: ffmpeg decode integral scale 160x108 rgb24 (aspecto preservado); diff/luma/sat/nitidez numpy; corte candidato diff>=max(18,p99.5) agrupado 0.4s. Áudio: RMS em janelas de 0,1 s (mono, 8 kHz); onset = salto de RMS > 0,08 com RMS > 0,12. **Medição não é escuta** e inventário computacional não é inspeção humana de todos os frames; a inspeção visual foi feita sobre contato 1 fps, 2 folhas densas e capturas da passagem integral.
- Resumo medido: diff mediano 8.73, p90 48.57, transições fortes agrupadas (diff ≥ 25) 290, picos pelo limiar do pipeline (135.19) 23, luma médio 80.1, saturação média 0.0%, frames quase parados 702.
