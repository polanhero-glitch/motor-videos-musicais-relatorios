# Registro — passagem visual integral M006

- Data: 2026-12-13. Início 2026-12-13T15:19:10.376Z UTC, fim 2026-12-13T15:26:58.278Z UTC.
- Player: Chrome for Testing 158.0.8127.107, janela sobre display virtual Xvfb, página local `player-passagem-integral-M006.html` com `<video muted>`, `playbackRate=1.0`, amostragem de posição a cada 1 s e log de eventos enviado a servidor local.
- Duração reportada: 466.500 s; posição final: 466.500 s; `ended=true`.
- Eventos: play/playing em t=0; pause/ended somente no fim. Nenhum seeking/seeked/waiting/stalled. 467 amostras, nenhuma pausada, rate 1 em todas. Tempo de relógio play→ended: 467.6 s.
- Áudio: muted; nenhuma escuta alegada (VM sem saída de áudio utilizável). Relação música×imagem apoiada em medição de sinal e inspeção visual, não em escuta.
- Verificação visual: captura da janela aos ~35 s em `../evidencias/M006/captura-passagem-seq-35s.jpg`, inspecionada.
- Tentativas descartadas: (1) Chromium da Meta recusou iniciar (política WebGL); (2) três players em paralelo esticaram o relógio (contenção de CPU) — log guardado como `log-tentativa-paralela-M006.json`; passagem válida refeita sequencialmente, uma obra por vez, do início.
- Limitação: exibição em janela sobre display virtual, conferida por captura e log; não é monitor físico nem escuta.
