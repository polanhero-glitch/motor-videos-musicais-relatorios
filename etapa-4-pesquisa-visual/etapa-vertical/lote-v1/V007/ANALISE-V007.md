# V007 — "A Morte do Autotune" (Matuê, ao vivo) — Rap Box (performance trap vertical, letra amarela)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: MÉDIO** — trap / performance ao vivo com lyric (38.9 s). Sem duplicar obra/editor do corpus M001–M250 nem dos 19 extras (grep nos títulos/identificações do staging em 2026-12-14, sem ocorrências de obra/editor desta referência).

## Identificação e acesso
- Obra: trecho ao vivo de "A Morte do Autotune", de Matuê (versos exibidos conferem: "tuezin do 085", "sento no sofá e fumo 5", "eu nasci na guerra dos meus pais / agora que eu tô velho eu só tô querendo paz"). **Editor/uploader: Rap Box (@rapboxoficial)** — marca "RAPBOX" no quadro abaixo da letra; é página de cortes de show com legenda própria — **confiança de autoria: MÉDIA para a legenda/edição (marca no quadro), BAIXA para a filmagem do show (terceiro não creditado)**.
- Fonte direta: https://www.instagram.com/reel/DEVrpdIRmoL/ — cópia local baixada sem login em 2026-12-14; publicado em 2025-01-02 (ano conferido). **Status: LOCAL_COMPLETO** (38,90 s). Não redistribuído.
- Licença: nenhuma demonstrada.
- Arquivo: 1080×1920 (**9:16**), 30 fps, VP9, 1.167 frames, SHA-256 `236931ba2a7871422a9dabbfe4c35ea66649ff88eeb847519db12cd09df10169`.
- **Vertical (medição):** área ativa y 0,00–0,71 em todas as 39 amostras de 1 fps (altura ativa constante de 71,2%; cropdetect 1080:1388:0:0 e variantes); o terço inferior é gradiente preto onde pousa a letra amarela. Ex.: 0,5 s ativo 37,0%; 9,5 s 53,8%; 14,5 s 30,3% — sempre teto em 0,71. **FRACO (justificado)**: o arquivo é 9:16 e o palco usa o topo (treliça de luz) e o meio (corpo), mas ~29% da altura é zona escura de legenda; entra porque é o registro trap/performance da frente e a zona escura é funcional (contraste da letra), sem inflar a classificação. Não é letterbox de horizontal (sem barras laterais; a escuridão é do palco/gradiente), mas também não é composição que explore a altura inteira.
- Popularidade observada em 2026-12-14: 41.109 curtidas, 49 comentários (metadados baixados em 2026-12-14; visualizações não expostas).

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas com timestamp: contato 1 fps (39), **4 fps 100%** em folhas de 8 s (156), **8 fps em 3 janelas** (13–15.5 s; 19–21.5 s; 34–36.5 s — 60) e **12 fps em microevento** (22.5–24 s, 18). **Total gerado e inspecionado: 275 thumbs** (+ capturas da passagem e 2 crops). Inventário computacional de todos os frames é medição separada; amostragem não é frame a frame. Sem escuta de áudio (passagem muted); envelope/onsets são medição computacional e sincronismo fino não é alegado.

## Inventário temporal (observado/medido)
- Diff mediano 1,71, p90 3,18 — plano contínuo de show, sem montagem; 4 cortes candidatos (13,70; 15,17; 16,87; 19,90 s) são estouros de luz, não cortes. Saturação média 25–52% conforme a cor do palco (azul 5 s, laranja 15–20 s, branco 21–24 s). Áudio (sem escuta): RMS mediano 0,135, 50 onsets — sincronismo fino é hipótese.
1. **0–7 s — entrada no escuro.** Matuê de regata preta, óculos e crucifixo, microfone no pedestal; LED verde atrás, letra amarela em caixa-alta itálica na zona escura inferior.
2. **7–15 s — luz branca e laranja.** Foco estoura no topo (8–10 s), corpo em contraluz; versos trocam a cada ~2 s sempre no mesmo lugar.
3. **15–24 s — clímax gestual.** Palco laranja (19,88 s), depois branco; aos 23,17–23,50 s ele levanta os dois braços com dedos apontados — o gesto mais vertical do vídeo.
4. **24–38,9 s — fecho emocional.** Luz volta ao laranja; "eu nasci na guerra dos meus pais" (32–34 s) e braço erguido em "eu só tô querendo paz" (36–38 s).

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Estouro de luz | 19,75 s laranja estável | 19,88–20,12 s flare branco-laranja no topo | 20,50 s corpo em contraluz |
| Braços levantam | 23,08 s mãos na cabeça/microfone | 23,17–23,42 s braços sobem | 23,50 s pose sustentada, dedos para cima |
| Troca de verso | 21,00 s verso anterior some | 21,12 s "que meu flow num é sujo" | legenda fixa até ~22,5 s |

## Refinamento 8/12 fps + crops
8 fps em 13,0–15,5 / 19,0–21,5 / 34,0–36,5 s: a letra troca por corte seco de legenda, sem animação; a luz é quem faz o movimento. **12 fps 22,5–24,0 s** (microevento gestual: mãos na cabeça → braços erguidos em ~0,35 s). Crops 8,0 s (flare + letra) e 23,0 s (crucifixo, marca RAPBOX e letra sobre o gradiente).

## Tracking / composição
Sem tracking: legenda screen-space fixa; câmera de show com leve movimento, sem aderência demonstrada entre texto e corpo. Z-order: letra e marca sobre footage. Nenhuma máscara/parallax de pós-produção demonstrável.

## Leitura humanizada
Sensação de estar na grade do show com o celular levantado: luz estourando, corpo pequeno no meio e a letra amarela gritando embaixo como legenda de fã. Gancho: o LED verde e o crucifixo já identificam o artista aos 2 s. Momento memorável: braços erguidos aos 23,5 s sob o foco branco. Defeitos: terço inferior morto; letra sempre no mesmo lugar/tamanho; filmagem tremida de terceiro sem crédito.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V007-luz-de-palco-como-capitulo](../../principios/PRINCIPIO-V007-luz-de-palco-como-capitulo.md). Style: [STYLE-V007-palco-escuro-letra-amarela](../../estilos/STYLE-V007-palco-escuro-letra-amarela.md). Técnica: [TECH-V007-performance-vertical-legenda-zona-escura](../../tecnicas/TECH-V007-performance-vertical-legenda-zona-escura.md). Ideia original: num edit de performance vertical, reservar deliberadamente uma zona escura inferior para a letra em caixa-alta de alto contraste e deixar a luz do palco fazer os capítulos de cor — sem copiar artista, palco ou versos. O motor precisa de: gradiente de proteção tipográfica, legenda por verso com troca seca e leitura de flare como evento visual. Registrar também o limite: zona morta de 29% é custo, não virtude.

## Veredito
**ANALISADA_COMPLETA** (trap / performance ao vivo com lyric). Limitações: sem escuta; autoria/licença conforme graduação acima; popularidade só dos metadados baixados.

## Registro da passagem integral
Chrome sobre Xvfb (display :92, porta 8912), velocidade normal, muted, sem seek — `log-reproducao-integral-V007.json` (ended=true, posição final = duração); player `player-passagem-integral-V007.html`; capturas em `~/workspace/motor-validacao/etapa-vertical-v1/evidencias/V007/capturas-passagem-integral-V007.jpg`. Inspeção: contato 39 + 4 fps 156 + 8 fps 60 + 12 fps 18 + crops 2 = 275 thumbs em `~/workspace/motor-validacao/etapa-vertical-v1/evidencias/V007/`.
