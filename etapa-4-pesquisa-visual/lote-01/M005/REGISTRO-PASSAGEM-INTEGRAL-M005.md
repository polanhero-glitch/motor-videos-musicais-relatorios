# Registro — passagem visual integral M005

- Data: 2026-12-13. Início 2026-12-13T15:27:04.105Z UTC, fim 2026-12-13T15:30:11.297Z UTC.
- Player: Chrome for Testing 158.0.8127.107, janela sobre display virtual Xvfb, página local `player-passagem-integral-M005.html` com `<video muted>`, `playbackRate=1.0`, amostragem de posição a cada 1 s e log de eventos enviado a servidor local.
- Duração reportada: 186.553 s; posição final: 186.553 s; `ended=true`.
- Eventos: play/playing em t=0; pause/ended somente no fim. Nenhum seeking/seeked/waiting/stalled. 186 amostras, nenhuma pausada, rate 1 em todas. Tempo de relógio play→ended: 187.1 s.
- Áudio: muted; nenhuma escuta alegada (VM sem saída de áudio utilizável). Relação música×imagem apoiada em medição de sinal e inspeção visual, não em escuta.
- Verificação visual: captura da janela aos ~35 s em `../evidencias/M005/captura-passagem-seq-35s.jpg`, inspecionada.
- Tentativas descartadas: (1) Chromium da Meta recusou iniciar (política WebGL); (2) três players em paralelo esticaram o relógio (contenção de CPU) — log guardado como `log-tentativa-paralela-M005.json`; passagem válida refeita sequencialmente, uma obra por vez, do início.
- Limitação: exibição em janela sobre display virtual, conferida por captura e log; não é monitor físico nem escuta.
