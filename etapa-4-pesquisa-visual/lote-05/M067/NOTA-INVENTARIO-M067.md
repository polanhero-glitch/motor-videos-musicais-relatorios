# Nota de inventário — M067

- Cópia analisada: `M067.mp4`, 1440x1080, 23.976 fps, codec h264, duração 459.209 s, 216790895 bytes.
- Inventário completo: **11010 frames** decodificados e medidos (decode integral reduzido a 160 px de largura, aspecto preservado); CSV de todos os frames fica no workspace de validação (`etapa-4-lote5/M067/inventario-M067-todos-frames.csv`), fora do staging documental.
- No staging: `inventario-M067-resumido.csv` (1 linha/segundo + picos de corte), `metricas-resumo-M067.json`, `audio-envelope-M067.json`, `log-reproducao-integral-M067.json` e `player-passagem-integral-M067.html`.
- Método: ffmpeg decode integral scale 160x120 rgb24 (aspecto preservado); diff/luma/sat/nitidez numpy; corte candidato diff>=max(18,p99.5) agrupado 0.4s. Áudio: RMS em janelas de 0,1 s (mono, 8 kHz); onset = salto de RMS > 0,08 com RMS > 0,12. **Medição não é escuta** e inventário computacional não é inspeção humana de todos os frames; a inspeção visual foi feita sobre contato 1 fps, 2 folhas densas e capturas da passagem integral.
- Resumo medido: diff mediano 2.14, p90 16.44, transições fortes agrupadas (diff ≥ 25) 110, picos pelo limiar do pipeline (41.48) 31, luma médio 73.2, saturação média 66.3%, frames quase parados 4043.
