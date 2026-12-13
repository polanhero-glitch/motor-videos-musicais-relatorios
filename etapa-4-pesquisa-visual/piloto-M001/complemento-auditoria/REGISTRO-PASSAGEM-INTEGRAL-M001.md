# Registro — passagem visual integral do piloto M001

Complemento à reavaliação do piloto M001 (única pendência bloqueante).
Não altera os relatórios originais. Não inicia M001–M150, implementação
nem experimentos.

## Passagem realizada

- **Data:** 2026-12-13
- **Horário:** início da reprodução às 11:31:08 (America/Sao_Paulo,
  14:31:08 UTC), término às 11:31:28 (14:31:28 UTC).
- **Obra:** edit Tyler assinado EDITED BY SYDZ, cópia local de análise
  interna (`tyler_melhor.mp4`, 1080×1080, 30 fps, 580 frames,
  duração 19,333 s). Obra protegida, não redistribuída; nenhum vídeo
  completo nem áudio de terceiros foi publicado.
- **Player/procedimento:** exibição visual real em janela de reprodução
  do Chrome for Testing 158.0.8127.107, rodando com interface gráfica
  sobre display virtual Xvfb (1280×1280), página local mínima com um
  elemento `<video>` de 1080×1080 apontando para o arquivo local.
  Comando exato:

  ```bash
  Xvfb :99 -screen 0 1280x1280x24 &
  DISPLAY=:99 chrome --no-sandbox --no-first-run \
    --no-default-browser-check --disable-default-apps \
    --disable-extensions --disable-dev-shm-usage \
    --autoplay-policy=no-user-gesture-required \
    --window-size=1120,1220 --window-position=0,0 \
    --user-data-dir=<perfil-descartavel> \
    "file://<pasta>/player.html"
  ```

  A página chama `video.play()` com `playbackRate = 1.0` ao carregar os
  metadados, registra eventos (`play`, `playing`, `pause`, `seeking`,
  `seeked`, `waiting`, `stalled`, `ended`) e amostra `currentTime`,
  `playbackRate`, `paused` e `readyState` a cada 500 ms; ao evento
  `ended`, envia o log JSON para um servidor local. O HTML do player e
  o log bruto acompanham este registro
  (`player-passagem-integral.html`, `log-reproducao-integral.json`).

- **Confirmação de duração completa, sem saltos:** duração reportada
  pelo player 19,333333 s; posição final 19,333333 s; `ended = true`.
  Eventos registrados: `play` e `playing` em t=0; `pause` e `ended`
  somente em t=19,33. Nenhum evento `seeking`/`seeked`/`waiting`/
  `stalled`. 40 amostras de posição, monotônicas, salto máximo entre
  amostras consecutivas de 0,502 s (intervalo de amostragem de 0,5 s),
  `playbackRate = 1` em todas, nenhuma amostra pausada. Primeira
  amostra t=0, última t=19,307 s.
- **Verificação visual durante a reprodução:** capturas da janela do
  player (x11grab sobre o display) aos ~3 s, ~8 s, ~14 s e ~18 s de
  relógio, inspecionadas visualmente: pôster de abertura com
  "Call Me If You Get Lost / EDITED BY SYDZ", pôster "WHAT MAKES YOU
  THINK", objeto circular varrendo o quadro e pôster "WHY AM I HERE"
  com a mão sobre as TVs. Montagem reduzida das quatro capturas:
  `capturas-passagem-integral.jpg`, 64.457 bytes, SHA-256
  `2f516dabf9f524041b76675d50fe6df1d7009d7d2ef06d035354a0f14bed76fb`
  (evidência reduzida em escala de análise, mantida localmente com
  hash registrado; hashes das capturas individuais no log da sessão).
- **Áudio:** reprodução **sem áudio** (`muted`). A VM não tem saída de
  áudio utilizável para escuta; nenhuma escuta é alegada. A passagem
  valida a exibição visual integral; a relação música×imagem segue
  apoiada nas medições e na segunda passagem já documentadas, não em
  escuta nova.
- **Limitação declarada:** a exibição foi em janela de navegador sobre
  display virtual, conferida por capturas e pelo log do player; não é
  uma exibição em monitor físico nem uma escuta. Uma primeira
  tentativa, minutos antes, foi bloqueada pela tela de boas-vindas do
  Chrome e descartada; a passagem registrada acima foi refeita do
  início, integral, sem saltos.

## Comandos exatos de reprodução da análise (melhoria de reprodutibilidade)

A partir da cópia local autorizada do vídeo, na pasta do piloto:

```bash
# 1. Extração integral dos 580 frames (30 fps, sem salto)
mkdir -p frames_todos
ffmpeg -i tyler_melhor.mp4 -vsync 0 frames_todos/frame_%04d.png
# conferência: 580 arquivos, frame_0001.png .. frame_0580.png

# 2. Análise de movimento (diff, fluxo óptico Farnebäck, phase
#    correlation, máscaras HSV, componentes) — gera
#    metricas_frames.csv/.json, folhas_densas/, onsets.json
python3 script-analise-movimento.py

# 3. Análise complementar (brilho, nitidez, rosa, afim ORB/RANSAC,
#    resumos por segmento) — lê metricas_frames.json e gera
#    metricas_extra.json e metricas_afim.json
python3 script-analise-movimento2.py
```

Dependências dos scripts: Python 3 com OpenCV (`cv2`) e NumPy no
ambiente de análise; FFmpeg 8.1.2 para a extração. Os scripts esperam
a pasta `frames_todos/` ao lado deles (`BASE` = pasta do script).

O CSV resumido publicado (`inventario-580-frames.csv`, colunas
`frame,timestamp_s,diff_medio,changed_pct,flow_med_px,flow_p90_px,
shift_x,shift_y,cream_pct,dark_pct,pastel_pct,photo_pct`) é a projeção
das colunas correspondentes de `metricas_frames.csv` gerado no passo 2
(`frame,t,diff,changed_pct,flow_med_px,flow_p90_px,shift_x,shift_y,
cream_pct,dark_pct,pastel_pct,photo_pct`), com renomeação de
`t`→`timestamp_s` e `diff`→`diff_medio` e descarte das colunas de
centroide/bbox/componentes. Reprodução da projeção:

```bash
python3 - <<'PY'
import csv
rows=list(csv.DictReader(open('metricas_frames.csv')))
with open('inventario-580-frames.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['frame','timestamp_s','diff_medio','changed_pct',
      'flow_med_px','flow_p90_px','shift_x','shift_y','cream_pct',
      'dark_pct','pastel_pct','photo_pct'])
    for r in rows:
        w.writerow([r['frame'],r['t'],r['diff'],r['changed_pct'],
          r['flow_med_px'],r['flow_p90_px'],r['shift_x'],r['shift_y'],
          r['cream_pct'],r['dark_pct'],r['pastel_pct'],r['photo_pct']])
PY
```

## Estado

Pendência bloqueante executada conforme descrito acima. Aguardando
confirmação final da auditoria independente antes de qualquer escala
aos 15 lotes M001–M150.
