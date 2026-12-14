# Manifesto técnico — 19 extras do usuário (EXTRA-T01–T05, EXTRA-Y01–Y14)

> Rastreabilidade técnica do bloco complementar dos 19 links extras, levantada em 2026-12-14 a partir dos arquivos locais do Lote 11 (`~/workspace/motor-validacao/etapa-4-lote11/`). **Sem ID M, fora das quotas/corpus M001–M200 e M201–M250. Nenhuma mídia publicada por este manifesto** — só metadados, hashes e os logs JSON originais da passagem. Pesquisa da Etapa 4 do motor de vídeos musicais — absorção de referência, não edit para postar nem produto final.

## Método e fontes de cada campo

- **URL original / URL final**: transcritas das análises `ANALISE-EXTRA-*.md` desta pasta e conferidas contra `webpage_url`/`original_url` dos metadados do yt-dlp em `meta-extras/<ID>.json` (19/19 sem divergência; a URL final dos metadados do TikTok traz parâmetros de rastreio `_r/_t`, omitidos na análise — registrado no CSV em `url_final_meta`).
- **Arquivo local / tamanho / SHA-256**: `downloads-extras/<ID>.mp4` no workspace de validação; SHA-256 **recalculado em 2026-12-14** e comparado com `hashes-extras.txt` do Lote 11 — **19/19 conferem**.
- **Resolução/FPS/duração/codec**: `ffprobe` sobre a cópia local em 2026-12-14.
- **Data/hora de coleta**: `mtime` do arquivo local (UTC) — é a fonte declarada; não é carimbo da plataforma.
- **Status de acesso**: como declarado na análise de cada extra (LOCAL_COMPLETO nos 19), agora sustentado pelos itens abaixo.
- **Log da passagem integral**: log JSON **original** localizado em `evidencias-extras/EXTRA-<ID>/log-reproducao-integral-EXTRA-<ID>.json` e copiado **sem alteração de conteúdo** para `logs/` desta pasta (cópia conferida por SHA-256, 19/19 idênticas). Nenhum log foi reconstruído ou fabricado. Nos 19, `ended=true` e posição final = duração.
- **Imagens de evidência**: os 4 JPGs por extra do pacote publicado do Lote 11 (`pacote-evidencias-lote-11/EXTRA-<ID>/`, dentro do ZIP da Release `etapa4-lote-11`; ver `../lote-11/EVIDENCIAS-LOTE-11.md`): contato 1 fps, duas densas e capturas da passagem.

## Resumo da conferência

| Verificação | Resultado |
|---|---|
| Arquivos locais presentes | 19/19 |
| SHA-256 recalculado = `hashes-extras.txt` | 19/19 |
| Log JSON original da passagem localizado e copiado íntegro | 19/19 (`logs/`) |
| `ended=true`, posição final = duração no log | 19/19 |
| 4 imagens de evidência no pacote do Lote 11 | 19/19 |
| Lacunas | nenhuma neste levantamento |

Como não houve lacuna, o status declarado nas análises (LOCAL_COMPLETO, passagem integral concluída) fica **confirmado no nível comprovado pelos arquivos**, sem necessidade de rebaixamento em nenhum item. As análises individuais não foram reescritas.

## Tabela dos 19

| ID | URL original | URL final | Arquivo local | Bytes | Resolução | FPS | Duração (s) | Coleta (mtime UTC) | Hash | Log original |
|---|---|---|---|---:|---|---:|---:|---|---|---|
| EXTRA-T01 | https://vt.tiktok.com/ZSGAv21W4/ | https://www.tiktok.com/@paocosmico/video/7718757683330862354 | `downloads-extras/T01.mp4` | 918692 | 720x902 (hevc) | 30.0 | 21.419 | 2026-12-14T14:08:56.706704+00:00 | confere | sim, `ended=true` |
| EXTRA-T02 | https://vt.tiktok.com/ZSGAvSJ7h/ | https://www.tiktok.com/@paocosmico/video/7715177292355341576 | `downloads-extras/T02.mp4` | 924820 | 1430x1080 (hevc) | 60.0 | 15.488 | 2026-12-14T14:08:55.298704+00:00 | confere | sim, `ended=true` |
| EXTRA-T03 | https://vt.tiktok.com/ZSGAvf73C/ | https://www.tiktok.com/@paocosmico/video/7713361495643426066 | `downloads-extras/T03.mp4` | 2422021 | 1430x1080 (hevc) | 48.0 | 21.13 | 2026-12-14T14:08:56.809704+00:00 | confere | sim, `ended=true` |
| EXTRA-T04 | https://vt.tiktok.com/ZSGAvmEJr/ | https://www.tiktok.com/@paocosmico/video/7711842603007888641 | `downloads-extras/T04.mp4` | 7519520 | 1430x1080 (hevc) | 30.0 | 13.633 | 2026-12-14T14:08:59.835704+00:00 | confere | sim, `ended=true` |
| EXTRA-T05 | https://vt.tiktok.com/ZSGAvhBAr/ | https://www.tiktok.com/@paocosmico/video/7711456665652038930 | `downloads-extras/T05.mp4` | 1550238 | 1430x1080 (hevc) | 30.0 | 25.9 | 2026-12-14T14:09:03.443704+00:00 | confere | sim, `ended=true` |
| EXTRA-Y01 | https://youtu.be/9-3RLq9jF20 | https://www.youtube.com/watch?v=9-3RLq9jF20 | `downloads-extras/Y01.mp4` | 1051766 | 1088x1080 (av1) | 20.0 | 21.274 | 2026-12-14T14:09:59.000704+00:00 | confere | sim, `ended=true` |
| EXTRA-Y02 | https://youtu.be/qZ3GQ1CTyUU | https://www.youtube.com/watch?v=qZ3GQ1CTyUU | `downloads-extras/Y02.mp4` | 5650767 | 1920x1080 (h264) | 24.0 | 25.934 | 2026-12-14T14:09:09.796704+00:00 | confere | sim, `ended=true` |
| EXTRA-Y03 | https://youtu.be/P1dXp9oCNtk | https://www.youtube.com/watch?v=P1dXp9oCNtk | `downloads-extras/Y03.mp4` | 4370019 | 1440x1080 (av1) | 18.0 | 37.574 | 2026-12-14T14:09:09.187704+00:00 | confere | sim, `ended=true` |
| EXTRA-Y04 | https://youtu.be/h6TBXbf0OFM | https://www.youtube.com/watch?v=h6TBXbf0OFM | `downloads-extras/Y04.mp4` | 2898387 | 1090x1080 (av1) | 23.976 | 26.994 | 2026-12-14T14:09:14.500704+00:00 | confere | sim, `ended=true` |
| EXTRA-Y05 | https://youtu.be/ejMh7IIB3FM | https://www.youtube.com/watch?v=ejMh7IIB3FM | `downloads-extras/Y05.mp4` | 5747247 | 1440x1080 (av1) | 23.976 | 30.134 | 2026-12-14T14:09:21.983704+00:00 | confere | sim, `ended=true` |
| EXTRA-Y06 | https://youtu.be/NLRr94ny4BE | https://www.youtube.com/watch?v=NLRr94ny4BE | `downloads-extras/Y06.mp4` | 3832592 | 1440x1080 (av1) | 18.0 | 34.854 | 2026-12-14T14:09:23.654704+00:00 | confere | sim, `ended=true` |
| EXTRA-Y07 | https://youtu.be/mcHiJn7NgII | https://www.youtube.com/watch?v=mcHiJn7NgII | `downloads-extras/Y07.mp4` | 1284431 | 2560x960 (av1) | 24.0 | 13.554 | 2026-12-14T14:09:19.799704+00:00 | confere | sim, `ended=true` |
| EXTRA-Y08 | https://youtu.be/83eH9xSgnUw | https://www.youtube.com/watch?v=83eH9xSgnUw | `downloads-extras/Y08.mp4` | 1930053 | 1920x1080 (av1) | 24.0 | 14.074 | 2026-12-14T14:10:11.188704+00:00 | confere | sim, `ended=true` |
| EXTRA-Y09 | https://youtu.be/GtU74N6KVBM | https://www.youtube.com/watch?v=GtU74N6KVBM | `downloads-extras/Y09.mp4` | 2760900 | 1920x1080 (av1) | 24.0 | 16.214 | 2026-12-14T14:09:27.565704+00:00 | confere | sim, `ended=true` |
| EXTRA-Y10 | https://youtu.be/aIp2ipTAI38 | https://www.youtube.com/watch?v=aIp2ipTAI38 | `downloads-extras/Y10.mp4` | 14275379 | 1920x1080 (av1) | 30.0 | 39.874 | 2026-12-14T14:09:49.721704+00:00 | confere | sim, `ended=true` |
| EXTRA-Y11 | https://youtu.be/mQeIUz6GfL8 | https://www.youtube.com/watch?v=mQeIUz6GfL8 | `downloads-extras/Y11.mp4` | 983344 | 1920x1080 (av1) | 30.0 | 24.454 | 2026-12-14T14:10:38.833654+00:00 | confere | sim, `ended=true` |
| EXTRA-Y12 | https://youtu.be/LlDXrWl8n70 | https://www.youtube.com/watch?v=LlDXrWl8n70 | `downloads-extras/Y12.mp4` | 1223645 | 1096x1080 (av1) | 15.0 | 15.154 | 2026-12-14T14:09:33.094704+00:00 | confere | sim, `ended=true` |
| EXTRA-Y13 | https://youtu.be/jSlRdjbu8zA | https://www.youtube.com/watch?v=jSlRdjbu8zA | `downloads-extras/Y13.mp4` | 6789877 | 1920x1080 (av1) | 24.0 | 36.014 | 2026-12-14T14:11:05.672654+00:00 | confere | sim, `ended=true` |
| EXTRA-Y14 | https://youtu.be/l5ZO9Px71Vk | https://www.youtube.com/watch?v=l5ZO9Px71Vk | `downloads-extras/Y14.mp4` | 847933 | 1090x1080 (av1) | 23.976 | 16.194 | 2026-12-14T14:09:33.221704+00:00 | confere | sim, `ended=true` |

## Detalhe por item

### EXTRA-T01 — EXTRA-T01 — “A tamba” (Jorge Ben Jor) — @paocosmico (TikTok)

- Análise: [ANALISE-EXTRA-T01.md](ANALISE-EXTRA-T01.md)
- URL original: https://vt.tiktok.com/ZSGAv21W4/
- URL final resolvida: https://www.tiktok.com/@paocosmico/video/7718757683330862354 (metadados yt-dlp: https://www.tiktok.com/@paocosmico/video/7718757683330862354?_r=1&_t=ZS-9CDlEssmx8P)
- Arquivo local: `~/workspace/motor-validacao/etapa-4-lote11/downloads-extras/T01.mp4` — 918692 bytes, 720x902, hevc, 30.0 fps, 21.419 s (ffprobe, 2026-12-14)
- SHA-256 recalculado: `a377e5c6711480acd0740eab01d658f3f6b519e35721508c0ac52456a5bbb5d3` — confere com `hashes-extras.txt`
- Coleta: 2026-12-14T14:08:56.706704+00:00 (mtime do arquivo local, UTC)
- Status de acesso declarado na análise: **LOCAL_COMPLETO** — cópia pública integral via yt-dlp, sem login/contorno; passagem visual integral muted em velocidade normal concluída (`ended=True`, posição final = duração 21,42 s; log em evidências)
- Log original da passagem: [logs/log-reproducao-integral-EXTRA-T01.json](logs/log-reproducao-integral-EXTRA-T01.json) — cópia íntegra (SHA-256 idêntico ao original em `evidencias-extras/EXTRA-T01/`); início 2026-12-14T14:17:42.001Z, fim 2026-12-14T14:18:29.784Z, duração 21.418685 s, posição final 21.418685 s, `ended=true`, 47 amostras
- Evidências publicadas (pacote Lote 11, `pacote-evidencias-lote-11/EXTRA-T01/`): `capturas-passagem-integral-EXTRA-T01.jpg`, `contato-1fps-EXTRA-T01.jpg`, `densa-0-10.7093425s-EXTRA-T01.jpg`, `densa-10.7093425-21.418685s-EXTRA-T01.jpg`

### EXTRA-T02 — EXTRA-T02 — “Terezinha” (Jorge Ben Jor) — @paocosmico (TikTok)

- Análise: [ANALISE-EXTRA-T02.md](ANALISE-EXTRA-T02.md)
- URL original: https://vt.tiktok.com/ZSGAvSJ7h/
- URL final resolvida: https://www.tiktok.com/@paocosmico/video/7715177292355341576 (metadados yt-dlp: https://www.tiktok.com/@paocosmico/video/7715177292355341576?_r=1&_t=ZS-9CDlI83p51h)
- Arquivo local: `~/workspace/motor-validacao/etapa-4-lote11/downloads-extras/T02.mp4` — 924820 bytes, 1430x1080, hevc, 60.0 fps, 15.488 s (ffprobe, 2026-12-14)
- SHA-256 recalculado: `744bfe4fd8ea1f61b5a0994d23023cca7934a5fab9f0f5a7e45f16236f0dfb8c` — confere com `hashes-extras.txt`
- Coleta: 2026-12-14T14:08:55.298704+00:00 (mtime do arquivo local, UTC)
- Status de acesso declarado na análise: **LOCAL_COMPLETO** — cópia pública integral via yt-dlp, sem login/contorno; passagem integral muted concluída (`ended=True`, 15,49 s)
- Log original da passagem: [logs/log-reproducao-integral-EXTRA-T02.json](logs/log-reproducao-integral-EXTRA-T02.json) — cópia íntegra (SHA-256 idêntico ao original em `evidencias-extras/EXTRA-T02/`); início 2026-12-14T14:17:42.007Z, fim 2026-12-14T14:18:11.605Z, duração 15.48771 s, posição final 15.48771 s, `ended=true`, 29 amostras
- Evidências publicadas (pacote Lote 11, `pacote-evidencias-lote-11/EXTRA-T02/`): `capturas-passagem-integral-EXTRA-T02.jpg`, `contato-1fps-EXTRA-T02.jpg`, `densa-0-7.743855s-EXTRA-T02.jpg`, `densa-7.743855-15.487710s-EXTRA-T02.jpg`

### EXTRA-T03 — EXTRA-T03 — “Maria Domingas” (Jorge Ben Jor) — @paocosmico (TikTok)

- Análise: [ANALISE-EXTRA-T03.md](ANALISE-EXTRA-T03.md)
- URL original: https://vt.tiktok.com/ZSGAvf73C/
- URL final resolvida: https://www.tiktok.com/@paocosmico/video/7713361495643426066 (metadados yt-dlp: https://www.tiktok.com/@paocosmico/video/7713361495643426066?_r=1&_t=ZS-9CDlJMdqEtw)
- Arquivo local: `~/workspace/motor-validacao/etapa-4-lote11/downloads-extras/T03.mp4` — 2422021 bytes, 1430x1080, hevc, 48.0 fps, 21.13 s (ffprobe, 2026-12-14)
- SHA-256 recalculado: `c44462f9561b3a43c4964374a64b4f18514eaf6442ea00204e0aba0ef22f12f6` — confere com `hashes-extras.txt`
- Coleta: 2026-12-14T14:08:56.809704+00:00 (mtime do arquivo local, UTC)
- Status de acesso declarado na análise: **LOCAL_COMPLETO** — cópia pública integral via yt-dlp, sem login/contorno; passagem integral muted concluída (`ended=True`, 21,13 s)
- Log original da passagem: [logs/log-reproducao-integral-EXTRA-T03.json](logs/log-reproducao-integral-EXTRA-T03.json) — cópia íntegra (SHA-256 idêntico ao original em `evidencias-extras/EXTRA-T03/`); início 2026-12-14T14:17:43.087Z, fim 2026-12-14T14:18:21.203Z, duração 21.13 s, posição final 21.13 s, `ended=true`, 38 amostras
- Evidências publicadas (pacote Lote 11, `pacote-evidencias-lote-11/EXTRA-T03/`): `capturas-passagem-integral-EXTRA-T03.jpg`, `contato-1fps-EXTRA-T03.jpg`, `densa-0-10.565s-EXTRA-T03.jpg`, `densa-10.565-21.130000s-EXTRA-T03.jpg`

### EXTRA-T04 — EXTRA-T04 — Jorge Ben Jor (edit psicodélico sem letra) — @paocosmico (TikTok)

- Análise: [ANALISE-EXTRA-T04.md](ANALISE-EXTRA-T04.md)
- URL original: https://vt.tiktok.com/ZSGAvmEJr/
- URL final resolvida: https://www.tiktok.com/@paocosmico/video/7711842603007888641 (metadados yt-dlp: https://www.tiktok.com/@paocosmico/video/7711842603007888641?_r=1&_t=ZS-9CDlL4M0Xav)
- Arquivo local: `~/workspace/motor-validacao/etapa-4-lote11/downloads-extras/T04.mp4` — 7519520 bytes, 1430x1080, hevc, 30.0 fps, 13.633 s (ffprobe, 2026-12-14)
- SHA-256 recalculado: `2feb6d364b8b6774ef32d2e06cf25994cdabbde4f244cebff0d20595c5660bd0` — confere com `hashes-extras.txt`
- Coleta: 2026-12-14T14:08:59.835704+00:00 (mtime do arquivo local, UTC)
- Status de acesso declarado na análise: **LOCAL_COMPLETO** — cópia pública integral via yt-dlp, sem login/contorno; passagem integral muted concluída (`ended=True`, 13,63 s)
- Log original da passagem: [logs/log-reproducao-integral-EXTRA-T04.json](logs/log-reproducao-integral-EXTRA-T04.json) — cópia íntegra (SHA-256 idêntico ao original em `evidencias-extras/EXTRA-T04/`); início 2026-12-14T14:18:21.186Z, fim 2026-12-14T14:18:45.309Z, duração 13.633333 s, posição final 13.633333 s, `ended=true`, 24 amostras
- Evidências publicadas (pacote Lote 11, `pacote-evidencias-lote-11/EXTRA-T04/`): `capturas-passagem-integral-EXTRA-T04.jpg`, `contato-1fps-EXTRA-T04.jpg`, `densa-0-6.8166665s-EXTRA-T04.jpg`, `densa-6.8166665-13.633333s-EXTRA-T04.jpg`

### EXTRA-T05 — EXTRA-T05 — “Katarina” (Jorge Ben Jor) — @paocosmico (TikTok)

- Análise: [ANALISE-EXTRA-T05.md](ANALISE-EXTRA-T05.md)
- URL original: https://vt.tiktok.com/ZSGAvhBAr/
- URL final resolvida: https://www.tiktok.com/@paocosmico/video/7711456665652038930 (metadados yt-dlp: https://www.tiktok.com/@paocosmico/video/7711456665652038930?_r=1&_t=ZS-9CDlLSN5OoG)
- Arquivo local: `~/workspace/motor-validacao/etapa-4-lote11/downloads-extras/T05.mp4` — 1550238 bytes, 1430x1080, hevc, 30.0 fps, 25.9 s (ffprobe, 2026-12-14)
- SHA-256 recalculado: `b31f09b2c948d960ecbad88122857618036d660649792b2de07406275241561e` — confere com `hashes-extras.txt`
- Coleta: 2026-12-14T14:09:03.443704+00:00 (mtime do arquivo local, UTC)
- Status de acesso declarado na análise: **LOCAL_COMPLETO** — cópia pública integral via yt-dlp, sem login/contorno; passagem integral muted concluída (`ended=True`, 25,90 s)
- Log original da passagem: [logs/log-reproducao-integral-EXTRA-T05.json](logs/log-reproducao-integral-EXTRA-T05.json) — cópia íntegra (SHA-256 idêntico ao original em `evidencias-extras/EXTRA-T05/`); início 2026-12-14T14:18:30.074Z, fim 2026-12-14T14:19:15.100Z, duração 25.9 s, posição final 25.9 s, `ended=true`, 44 amostras
- Evidências publicadas (pacote Lote 11, `pacote-evidencias-lote-11/EXTRA-T05/`): `capturas-passagem-integral-EXTRA-T05.jpg`, `contato-1fps-EXTRA-T05.jpg`, `densa-0-12.95s-EXTRA-T05.jpg`, `densa-12.95-25.900000s-EXTRA-T05.jpg`

### EXTRA-Y01 — EXTRA-Y01 — “Darling, I — Typography” — @y6richo (YouTube)

- Análise: [ANALISE-EXTRA-Y01.md](ANALISE-EXTRA-Y01.md)
- URL original: https://youtu.be/9-3RLq9jF20
- URL final resolvida: https://www.youtube.com/watch?v=9-3RLq9jF20
- Arquivo local: `~/workspace/motor-validacao/etapa-4-lote11/downloads-extras/Y01.mp4` — 1051766 bytes, 1088x1080, av1, 20.0 fps, 21.274 s (ffprobe, 2026-12-14)
- SHA-256 recalculado: `d696ab2f59fe12bc7f5d3eb69d5cb6843e1fb26f67e147697c2acbb2a45122fa` — confere com `hashes-extras.txt`
- Coleta: 2026-12-14T14:09:59.000704+00:00 (mtime do arquivo local, UTC)
- Status de acesso declarado na análise: **LOCAL_COMPLETO** — cópia pública integral via yt-dlp (após 1ª tentativa com checagem de bot do YouTube; 2ª tentativa pública sem login funcionou); passagem integral muted concluída (`ended=True`, 21,27 s)
- Log original da passagem: [logs/log-reproducao-integral-EXTRA-Y01.json](logs/log-reproducao-integral-EXTRA-Y01.json) — cópia íntegra (SHA-256 idêntico ao original em `evidencias-extras/EXTRA-Y01/`); início 2026-12-14T14:18:37.683Z, fim 2026-12-14T14:19:20.223Z, duração 21.274 s, posição final 21.274 s, `ended=true`, 42 amostras
- Evidências publicadas (pacote Lote 11, `pacote-evidencias-lote-11/EXTRA-Y01/`): `capturas-passagem-integral-EXTRA-Y01.jpg`, `contato-1fps-EXTRA-Y01.jpg`, `densa-0-10.637s-EXTRA-Y01.jpg`, `densa-10.637-21.274000s-EXTRA-Y01.jpg`

### EXTRA-Y02 — EXTRA-Y02 — “Cologne — beabadoobee, mixed media mograph” — Mika Colina (YouTube)

- Análise: [ANALISE-EXTRA-Y02.md](ANALISE-EXTRA-Y02.md)
- URL original: https://youtu.be/qZ3GQ1CTyUU
- URL final resolvida: https://www.youtube.com/watch?v=qZ3GQ1CTyUU
- Arquivo local: `~/workspace/motor-validacao/etapa-4-lote11/downloads-extras/Y02.mp4` — 5650767 bytes, 1920x1080, h264, 24.0 fps, 25.934 s (ffprobe, 2026-12-14)
- SHA-256 recalculado: `549955997a3fbfb739ddb32dad518e36f7b29e69a2785886007dd90aeb0d2224` — confere com `hashes-extras.txt`
- Coleta: 2026-12-14T14:09:09.796704+00:00 (mtime do arquivo local, UTC)
- Status de acesso declarado na análise: **LOCAL_COMPLETO** — cópia pública integral via yt-dlp, sem login; passagem integral muted concluída (`ended=True`, 25,93 s)
- Log original da passagem: [logs/log-reproducao-integral-EXTRA-Y02.json](logs/log-reproducao-integral-EXTRA-Y02.json) — cópia íntegra (SHA-256 idêntico ao original em `evidencias-extras/EXTRA-Y02/`); início 2026-12-14T14:18:52.792Z, fim 2026-12-14T14:19:43.489Z, duração 25.934 s, posição final 25.934 s, `ended=true`, 50 amostras
- Evidências publicadas (pacote Lote 11, `pacote-evidencias-lote-11/EXTRA-Y02/`): `capturas-passagem-integral-EXTRA-Y02.jpg`, `contato-1fps-EXTRA-Y02.jpg`, `densa-0-12.967s-EXTRA-Y02.jpg`, `densa-12.967-25.934000s-EXTRA-Y02.jpg`

### EXTRA-Y03 — EXTRA-Y03 — “.feast ‘Tarot’ — Motion Graphics” — @y6richo (YouTube)

- Análise: [ANALISE-EXTRA-Y03.md](ANALISE-EXTRA-Y03.md)
- URL original: https://youtu.be/P1dXp9oCNtk
- URL final resolvida: https://www.youtube.com/watch?v=P1dXp9oCNtk
- Arquivo local: `~/workspace/motor-validacao/etapa-4-lote11/downloads-extras/Y03.mp4` — 4370019 bytes, 1440x1080, av1, 18.0 fps, 37.574 s (ffprobe, 2026-12-14)
- SHA-256 recalculado: `ccc1c38bc63d634808ffb33206ffe9f787b1dcdc385d4028fa53aeb39e8b676f` — confere com `hashes-extras.txt`
- Coleta: 2026-12-14T14:09:09.187704+00:00 (mtime do arquivo local, UTC)
- Status de acesso declarado na análise: **LOCAL_COMPLETO** — cópia pública integral via yt-dlp, sem login; passagem integral muted concluída (`ended=True`, 37,57 s)
- Log original da passagem: [logs/log-reproducao-integral-EXTRA-Y03.json](logs/log-reproducao-integral-EXTRA-Y03.json) — cópia íntegra (SHA-256 idêntico ao original em `evidencias-extras/EXTRA-Y03/`); início 2026-12-14T14:19:25.975Z, fim 2026-12-14T14:20:30.489Z, duração 37.574 s, posição final 37.574 s, `ended=true`, 64 amostras
- Evidências publicadas (pacote Lote 11, `pacote-evidencias-lote-11/EXTRA-Y03/`): `capturas-passagem-integral-EXTRA-Y03.jpg`, `contato-1fps-EXTRA-Y03.jpg`, `densa-0-18.787s-EXTRA-Y03.jpg`, `densa-18.787-37.574000s-EXTRA-Y03.jpg`

### EXTRA-Y04 — EXTRA-Y04 — “Earrings — Typography” — @y6richo (YouTube)

- Análise: [ANALISE-EXTRA-Y04.md](ANALISE-EXTRA-Y04.md)
- URL original: https://youtu.be/h6TBXbf0OFM
- URL final resolvida: https://www.youtube.com/watch?v=h6TBXbf0OFM
- Arquivo local: `~/workspace/motor-validacao/etapa-4-lote11/downloads-extras/Y04.mp4` — 2898387 bytes, 1090x1080, av1, 23.976 fps, 26.994 s (ffprobe, 2026-12-14)
- SHA-256 recalculado: `fa082a80d6e5fb20bf1240674e551c9d2d11f7c47f7280421bd95c0926ae9ebd` — confere com `hashes-extras.txt`
- Coleta: 2026-12-14T14:09:14.500704+00:00 (mtime do arquivo local, UTC)
- Status de acesso declarado na análise: **LOCAL_COMPLETO** — cópia pública integral via yt-dlp, sem login; passagem integral muted concluída (`ended=True`, 26,99 s)
- Log original da passagem: [logs/log-reproducao-integral-EXTRA-Y04.json](logs/log-reproducao-integral-EXTRA-Y04.json) — cópia íntegra (SHA-256 idêntico ao original em `evidencias-extras/EXTRA-Y04/`); início 2026-12-14T14:19:30.489Z, fim 2026-12-14T14:20:16.203Z, duração 26.994 s, posição final 26.994 s, `ended=true`, 45 amostras
- Evidências publicadas (pacote Lote 11, `pacote-evidencias-lote-11/EXTRA-Y04/`): `capturas-passagem-integral-EXTRA-Y04.jpg`, `contato-1fps-EXTRA-Y04.jpg`, `densa-0-13.497s-EXTRA-Y04.jpg`, `densa-13.497-26.994000s-EXTRA-Y04.jpg`

### EXTRA-Y05 — EXTRA-Y05 — “extra feelings — Motion Graphics/Typography” — @y6richo (YouTube)

- Análise: [ANALISE-EXTRA-Y05.md](ANALISE-EXTRA-Y05.md)
- URL original: https://youtu.be/ejMh7IIB3FM
- URL final resolvida: https://www.youtube.com/watch?v=ejMh7IIB3FM
- Arquivo local: `~/workspace/motor-validacao/etapa-4-lote11/downloads-extras/Y05.mp4` — 5747247 bytes, 1440x1080, av1, 23.976 fps, 30.134 s (ffprobe, 2026-12-14)
- SHA-256 recalculado: `61dd1805472d0c151acacfe3b3be6162283993fd20abc56b8b1c9dd833948950` — confere com `hashes-extras.txt`
- Coleta: 2026-12-14T14:09:21.983704+00:00 (mtime do arquivo local, UTC)
- Status de acesso declarado na análise: **LOCAL_COMPLETO** — cópia pública integral via yt-dlp, sem login; passagem integral muted concluída (`ended=True`, 30,13 s)
- Log original da passagem: [logs/log-reproducao-integral-EXTRA-Y05.json](logs/log-reproducao-integral-EXTRA-Y05.json) — cópia íntegra (SHA-256 idêntico ao original em `evidencias-extras/EXTRA-Y05/`); início 2026-12-14T14:19:55.484Z, fim 2026-12-14T14:20:49.112Z, duração 30.134 s, posição final 30.134 s, `ended=true`, 53 amostras
- Evidências publicadas (pacote Lote 11, `pacote-evidencias-lote-11/EXTRA-Y05/`): `capturas-passagem-integral-EXTRA-Y05.jpg`, `contato-1fps-EXTRA-Y05.jpg`, `densa-0-15.067s-EXTRA-Y05.jpg`, `densa-15.067-30.134000s-EXTRA-Y05.jpg`

### EXTRA-Y06 — EXTRA-Y06 — “Living a lie — Motion Graphics” — @y6richo (YouTube)

- Análise: [ANALISE-EXTRA-Y06.md](ANALISE-EXTRA-Y06.md)
- URL original: https://youtu.be/NLRr94ny4BE
- URL final resolvida: https://www.youtube.com/watch?v=NLRr94ny4BE
- Arquivo local: `~/workspace/motor-validacao/etapa-4-lote11/downloads-extras/Y06.mp4` — 3832592 bytes, 1440x1080, av1, 18.0 fps, 34.854 s (ffprobe, 2026-12-14)
- SHA-256 recalculado: `bd3926d8f9014e0e2b9b5571897e82fb8db15bbd3b6c7eaca4630d4c1adae0ef` — confere com `hashes-extras.txt`
- Coleta: 2026-12-14T14:09:23.654704+00:00 (mtime do arquivo local, UTC)
- Status de acesso declarado na análise: **LOCAL_COMPLETO** — cópia pública integral via yt-dlp, sem login; passagem integral muted concluída (`ended=True`, 34,85 s)
- Log original da passagem: [logs/log-reproducao-integral-EXTRA-Y06.json](logs/log-reproducao-integral-EXTRA-Y06.json) — cópia íntegra (SHA-256 idêntico ao original em `evidencias-extras/EXTRA-Y06/`); início 2026-12-14T14:20:26.874Z, fim 2026-12-14T14:21:28.682Z, duração 34.854 s, posição final 34.854 s, `ended=true`, 61 amostras
- Evidências publicadas (pacote Lote 11, `pacote-evidencias-lote-11/EXTRA-Y06/`): `capturas-passagem-integral-EXTRA-Y06.jpg`, `contato-1fps-EXTRA-Y06.jpg`, `densa-0-17.427s-EXTRA-Y06.jpg`, `densa-17.427-34.854000s-EXTRA-Y06.jpg`

### EXTRA-Y07 — EXTRA-Y07 — “‘us’ — Motion Graphics” — @y6richo (YouTube)

- Análise: [ANALISE-EXTRA-Y07.md](ANALISE-EXTRA-Y07.md)
- URL original: https://youtu.be/mcHiJn7NgII
- URL final resolvida: https://www.youtube.com/watch?v=mcHiJn7NgII
- Arquivo local: `~/workspace/motor-validacao/etapa-4-lote11/downloads-extras/Y07.mp4` — 1284431 bytes, 2560x960, av1, 24.0 fps, 13.554 s (ffprobe, 2026-12-14)
- SHA-256 recalculado: `5fabfa8cbb3e9a3a94e471f21d98c5dd320256a5e334972df382772c5fafdd59` — confere com `hashes-extras.txt`
- Coleta: 2026-12-14T14:09:19.799704+00:00 (mtime do arquivo local, UTC)
- Status de acesso declarado na análise: **LOCAL_COMPLETO** — cópia pública integral via yt-dlp, sem login; passagem integral muted concluída (`ended=True`, 13,55 s)
- Log original da passagem: [logs/log-reproducao-integral-EXTRA-Y07.json](logs/log-reproducao-integral-EXTRA-Y07.json) — cópia íntegra (SHA-256 idêntico ao original em `evidencias-extras/EXTRA-Y07/`); início 2026-12-14T14:20:40.588Z, fim 2026-12-14T14:21:07.683Z, duração 13.554 s, posição final 13.554 s, `ended=true`, 27 amostras
- Evidências publicadas (pacote Lote 11, `pacote-evidencias-lote-11/EXTRA-Y07/`): `capturas-passagem-integral-EXTRA-Y07.jpg`, `contato-1fps-EXTRA-Y07.jpg`, `densa-0-6.777s-EXTRA-Y07.jpg`, `densa-6.777-13.554000s-EXTRA-Y07.jpg`

### EXTRA-Y08 — EXTRA-Y08 — “Darling, I mograph edit” — Mika Colina (YouTube)

- Análise: [ANALISE-EXTRA-Y08.md](ANALISE-EXTRA-Y08.md)
- URL original: https://youtu.be/83eH9xSgnUw
- URL final resolvida: https://www.youtube.com/watch?v=83eH9xSgnUw
- Arquivo local: `~/workspace/motor-validacao/etapa-4-lote11/downloads-extras/Y08.mp4` — 1930053 bytes, 1920x1080, av1, 24.0 fps, 14.074 s (ffprobe, 2026-12-14)
- SHA-256 recalculado: `ba1bf7a6f4d9390a85e9a9e251d8131008ccb5a8667d06a3bc669da59ae1a8b0` — confere com `hashes-extras.txt`
- Coleta: 2026-12-14T14:10:11.188704+00:00 (mtime do arquivo local, UTC)
- Status de acesso declarado na análise: **LOCAL_COMPLETO** — cópia pública integral via yt-dlp (1ª tentativa com checagem de bot; depois pública sem login); passagem integral muted concluída (`ended=True`, 14,07 s)
- Log original da passagem: [logs/log-reproducao-integral-EXTRA-Y08.json](logs/log-reproducao-integral-EXTRA-Y08.json) — cópia íntegra (SHA-256 idêntico ao original em `evidencias-extras/EXTRA-Y08/`); início 2026-12-14T14:20:59.880Z, fim 2026-12-14T14:21:25.208Z, duração 14.074 s, posição final 14.074 s, `ended=true`, 25 amostras
- Evidências publicadas (pacote Lote 11, `pacote-evidencias-lote-11/EXTRA-Y08/`): `capturas-passagem-integral-EXTRA-Y08.jpg`, `contato-1fps-EXTRA-Y08.jpg`, `densa-0-7.037s-EXTRA-Y08.jpg`, `densa-7.037-14.074000s-EXTRA-Y08.jpg`

### EXTRA-Y09 — EXTRA-Y09 — “Please Me — Bruno Mars ft. Cardi B, mograph” — Mika Colina (YouTube)

- Análise: [ANALISE-EXTRA-Y09.md](ANALISE-EXTRA-Y09.md)
- URL original: https://youtu.be/GtU74N6KVBM
- URL final resolvida: https://www.youtube.com/watch?v=GtU74N6KVBM
- Arquivo local: `~/workspace/motor-validacao/etapa-4-lote11/downloads-extras/Y09.mp4` — 2760900 bytes, 1920x1080, av1, 24.0 fps, 16.214 s (ffprobe, 2026-12-14)
- SHA-256 recalculado: `832bd75249129e555da00f0cab908ecbf76d694c695818a186a8ba52652bbced` — confere com `hashes-extras.txt`
- Coleta: 2026-12-14T14:09:27.565704+00:00 (mtime do arquivo local, UTC)
- Status de acesso declarado na análise: **LOCAL_COMPLETO** — cópia pública integral via yt-dlp, sem login; passagem integral muted concluída (`ended=True`, 16,21 s; um `waiting` breve aos 10,3 s no player local, sem perda de posição)
- Log original da passagem: [logs/log-reproducao-integral-EXTRA-Y09.json](logs/log-reproducao-integral-EXTRA-Y09.json) — cópia íntegra (SHA-256 idêntico ao original em `evidencias-extras/EXTRA-Y09/`); início 2026-12-14T14:21:18.307Z, fim 2026-12-14T14:21:51.203Z, duração 16.214 s, posição final 16.214 s, `ended=true`, 32 amostras
- Evidências publicadas (pacote Lote 11, `pacote-evidencias-lote-11/EXTRA-Y09/`): `capturas-passagem-integral-EXTRA-Y09.jpg`, `contato-1fps-EXTRA-Y09.jpg`, `densa-0-8.107s-EXTRA-Y09.jpg`, `densa-8.107-16.214000s-EXTRA-Y09.jpg`

### EXTRA-Y10 — EXTRA-Y10 — “i feel stupid in my skin” — Mika Colina (YouTube)

- Análise: [ANALISE-EXTRA-Y10.md](ANALISE-EXTRA-Y10.md)
- URL original: https://youtu.be/aIp2ipTAI38
- URL final resolvida: https://www.youtube.com/watch?v=aIp2ipTAI38
- Arquivo local: `~/workspace/motor-validacao/etapa-4-lote11/downloads-extras/Y10.mp4` — 14275379 bytes, 1920x1080, av1, 30.0 fps, 39.874 s (ffprobe, 2026-12-14)
- SHA-256 recalculado: `6da85ac5a7b351be6e484b61d73f26843da81abed0e522ace704cb0c416ec1e7` — confere com `hashes-extras.txt`
- Coleta: 2026-12-14T14:09:49.721704+00:00 (mtime do arquivo local, UTC)
- Status de acesso declarado na análise: **LOCAL_COMPLETO** — cópia pública integral via yt-dlp, sem login; passagem integral muted concluída (`ended=True`, 39,87 s; `waiting` breves do player local, sem perda)
- Log original da passagem: [logs/log-reproducao-integral-EXTRA-Y10.json](logs/log-reproducao-integral-EXTRA-Y10.json) — cópia íntegra (SHA-256 idêntico ao original em `evidencias-extras/EXTRA-Y10/`); início 2026-12-14T14:21:36.694Z, fim 2026-12-14T14:23:13.486Z, duração 39.874 s, posição final 39.874 s, `ended=true`, 96 amostras
- Evidências publicadas (pacote Lote 11, `pacote-evidencias-lote-11/EXTRA-Y10/`): `capturas-passagem-integral-EXTRA-Y10.jpg`, `contato-1fps-EXTRA-Y10.jpg`, `densa-0-19.937s-EXTRA-Y10.jpg`, `densa-19.937-39.874000s-EXTRA-Y10.jpg`

### EXTRA-Y11 — EXTRA-Y11 — “Oh No! — MARINA, Kinetic Typography Lyric Video” — iva dsign (YouTube)

- Análise: [ANALISE-EXTRA-Y11.md](ANALISE-EXTRA-Y11.md)
- URL original: https://youtu.be/mQeIUz6GfL8
- URL final resolvida: https://www.youtube.com/watch?v=mQeIUz6GfL8
- Arquivo local: `~/workspace/motor-validacao/etapa-4-lote11/downloads-extras/Y11.mp4` — 983344 bytes, 1920x1080, av1, 30.0 fps, 24.454 s (ffprobe, 2026-12-14)
- SHA-256 recalculado: `2f12e94d88b9c7d6692f9cfcd226535105d726e1d7a7e50a024959bc4956afb4` — confere com `hashes-extras.txt`
- Coleta: 2026-12-14T14:10:38.833654+00:00 (mtime do arquivo local, UTC)
- Status de acesso declarado na análise: **LOCAL_COMPLETO** — cópia pública integral via yt-dlp (após checagem de bot em tentativa anterior; pública sem login); passagem integral muted concluída (`ended=True`, 24,45 s)
- Log original da passagem: [logs/log-reproducao-integral-EXTRA-Y11.json](logs/log-reproducao-integral-EXTRA-Y11.json) — cópia íntegra (SHA-256 idêntico ao original em `evidencias-extras/EXTRA-Y11/`); início 2026-12-14T14:21:41.414Z, fim 2026-12-14T14:22:29.984Z, duração 24.454 s, posição final 24.454 s, `ended=true`, 48 amostras
- Evidências publicadas (pacote Lote 11, `pacote-evidencias-lote-11/EXTRA-Y11/`): `capturas-passagem-integral-EXTRA-Y11.jpg`, `contato-1fps-EXTRA-Y11.jpg`, `densa-0-12.227s-EXTRA-Y11.jpg`, `densa-12.227-24.454000s-EXTRA-Y11.jpg`

### EXTRA-Y12 — EXTRA-Y12 — “Finding Peace — Alight Motion [Free Project File]” — @y6richo (YouTube)

- Análise: [ANALISE-EXTRA-Y12.md](ANALISE-EXTRA-Y12.md)
- URL original: https://youtu.be/LlDXrWl8n70
- URL final resolvida: https://www.youtube.com/watch?v=LlDXrWl8n70
- Arquivo local: `~/workspace/motor-validacao/etapa-4-lote11/downloads-extras/Y12.mp4` — 1223645 bytes, 1096x1080, av1, 15.0 fps, 15.154 s (ffprobe, 2026-12-14)
- SHA-256 recalculado: `2a3828c6063559dcbe01652fdbc237b2cfe5c88f25e19ef3fc2b1bc0e6b93f4c` — confere com `hashes-extras.txt`
- Coleta: 2026-12-14T14:09:33.094704+00:00 (mtime do arquivo local, UTC)
- Status de acesso declarado na análise: **LOCAL_COMPLETO** — cópia pública integral via yt-dlp, sem login; passagem integral muted concluída (`ended=True`, 15,15 s)
- Log original da passagem: [logs/log-reproducao-integral-EXTRA-Y12.json](logs/log-reproducao-integral-EXTRA-Y12.json) — cópia íntegra (SHA-256 idêntico ao original em `evidencias-extras/EXTRA-Y12/`); início 2026-12-14T14:22:02.781Z, fim 2026-12-14T14:22:34.782Z, duração 15.154 s, posição final 15.154 s, `ended=true`, 31 amostras
- Evidências publicadas (pacote Lote 11, `pacote-evidencias-lote-11/EXTRA-Y12/`): `capturas-passagem-integral-EXTRA-Y12.jpg`, `contato-1fps-EXTRA-Y12.jpg`, `densa-0-7.577s-EXTRA-Y12.jpg`, `densa-7.577-15.154000s-EXTRA-Y12.jpg`

### EXTRA-Y13 — EXTRA-Y13 — “Love Me Not [3D Typography Edit] 4K” — iluxhaep (YouTube)

- Análise: [ANALISE-EXTRA-Y13.md](ANALISE-EXTRA-Y13.md)
- URL original: https://youtu.be/jSlRdjbu8zA
- URL final resolvida: https://www.youtube.com/watch?v=jSlRdjbu8zA
- Arquivo local: `~/workspace/motor-validacao/etapa-4-lote11/downloads-extras/Y13.mp4` — 6789877 bytes, 1920x1080, av1, 24.0 fps, 36.014 s (ffprobe, 2026-12-14)
- SHA-256 recalculado: `f8f3949ba6b52b1f5d9243e132405038dbf1858178cf80d0553e86a2a3df7a4d` — confere com `hashes-extras.txt`
- Coleta: 2026-12-14T14:11:05.672654+00:00 (mtime do arquivo local, UTC)
- Status de acesso declarado na análise: **LOCAL_COMPLETO** — cópia pública integral via yt-dlp (após checagem de bot em tentativa anterior; pública sem login); passagem integral muted concluída (`ended=True`, 36,01 s)
- Log original da passagem: [logs/log-reproducao-integral-EXTRA-Y13.json](logs/log-reproducao-integral-EXTRA-Y13.json) — cópia íntegra (SHA-256 idêntico ao original em `evidencias-extras/EXTRA-Y13/`); início 2026-12-14T14:22:40.294Z, fim 2026-12-14T14:23:45.700Z, duração 36.014 s, posição final 36.014 s, `ended=true`, 65 amostras
- Evidências publicadas (pacote Lote 11, `pacote-evidencias-lote-11/EXTRA-Y13/`): `capturas-passagem-integral-EXTRA-Y13.jpg`, `contato-1fps-EXTRA-Y13.jpg`, `densa-0-18.007s-EXTRA-Y13.jpg`, `densa-18.007-36.014000s-EXTRA-Y13.jpg`

### EXTRA-Y14 — EXTRA-Y14 — “got nothin to lose — AM [Free Project File]” — @y6richo (YouTube)

- Análise: [ANALISE-EXTRA-Y14.md](ANALISE-EXTRA-Y14.md)
- URL original: https://youtu.be/l5ZO9Px71Vk
- URL final resolvida: https://www.youtube.com/watch?v=l5ZO9Px71Vk
- Arquivo local: `~/workspace/motor-validacao/etapa-4-lote11/downloads-extras/Y14.mp4` — 847933 bytes, 1090x1080, av1, 23.976 fps, 16.194 s (ffprobe, 2026-12-14)
- SHA-256 recalculado: `055ddd0a16ba9fcfc68a93d0f3ea61b43cf697c0bb9a6a32013f530b3cfe6957` — confere com `hashes-extras.txt`
- Coleta: 2026-12-14T14:09:33.221704+00:00 (mtime do arquivo local, UTC)
- Status de acesso declarado na análise: **LOCAL_COMPLETO** — cópia pública integral via yt-dlp, sem login; passagem integral muted concluída (`ended=True`, 16,19 s)
- Log original da passagem: [logs/log-reproducao-integral-EXTRA-Y14.json](logs/log-reproducao-integral-EXTRA-Y14.json) — cópia íntegra (SHA-256 idêntico ao original em `evidencias-extras/EXTRA-Y14/`); início 2026-12-14T14:22:46.209Z, fim 2026-12-14T14:23:20.076Z, duração 16.194 s, posição final 16.194 s, `ended=true`, 33 amostras
- Evidências publicadas (pacote Lote 11, `pacote-evidencias-lote-11/EXTRA-Y14/`): `capturas-passagem-integral-EXTRA-Y14.jpg`, `contato-1fps-EXTRA-Y14.jpg`, `densa-0-8.097s-EXTRA-Y14.jpg`, `densa-8.097-16.194000s-EXTRA-Y14.jpg`

## Arquivos deste manifesto

- `MANIFESTO-TECNICO-EXTRAS-19.md` (este arquivo) e `MANIFESTO-TECNICO-EXTRAS-19.csv` (mesmos campos, uma linha por extra).
- `logs/log-reproducao-integral-EXTRA-*.json` — 19 logs originais copiados sem alteração.
- Mídia dos extras **não** redistribuída: as cópias integrais ficam só no workspace local de validação.
