# Nota de inventário — M070

- Cópia analisada: `M070.mp4`, 480x360, 30.0 fps, codec h264, duração 218.967 s, 22711487 bytes.
- Inventário completo: **6569 frames** decodificados e medidos (decode integral reduzido a 160 px de largura, aspecto preservado); CSV de todos os frames fica no workspace de validação (`etapa-4-lote5/M070/inventario-M070-todos-frames.csv`), fora do staging documental.
- No staging: `inventario-M070-resumido.csv` (1 linha/segundo + picos de corte), `metricas-resumo-M070.json`, `audio-envelope-M070.json`, `log-reproducao-integral-M070.json` e `player-passagem-integral-M070.html`.
- Método: ffmpeg decode integral scale 160x120 rgb24 (aspecto preservado); diff/luma/sat/nitidez numpy; corte candidato diff>=max(18,p99.5) agrupado 0.4s. Áudio: RMS em janelas de 0,1 s (mono, 8 kHz); onset = salto de RMS > 0,08 com RMS > 0,12. **Medição não é escuta** e inventário computacional não é inspeção humana de todos os frames; a inspeção visual foi feita sobre contato 1 fps, 2 folhas densas e capturas da passagem integral.
- Resumo medido: diff mediano 4.89, p90 18.04, transições fortes agrupadas (diff ≥ 25) 54, picos pelo limiar do pipeline (54.23) 12, luma médio 115.7, saturação média 0.0%, frames quase parados 563.
