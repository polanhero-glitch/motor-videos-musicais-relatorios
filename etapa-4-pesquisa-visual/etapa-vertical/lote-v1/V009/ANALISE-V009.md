# V009 — "Última Saudade" (atribuição incerta: apenas tags da legenda citam Henrique & Juliano / Gusttavo Lima, sem confirmação) — @musical.typography (sertanejo, plateia que canta)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: MÉDIO** — sertanejo / lyric sobre plateia (22.64 s). Sem duplicar obra/editor do corpus M001–M250 nem dos 19 extras (grep nos títulos/identificações do staging em 2026-12-14, sem ocorrências de obra/editor desta referência).

## Identificação e acesso
- Obra: trecho sertanejo exibido em versos ("então ignora", "de frente, de costas", "seu humor é estranho", "só ignora.."); a legenda marca @henriqueejulia/@juliano_hej e as tags #ultimasaudade #gusttavolima #henriqueejuliano — **faixa atribuída pelas tags da própria legenda, sem confirmação independente**. **Editor/uploader: musical.typography (@musical.typography)** — legenda declara "Tipografias editadas por mim" e há watermark "@MUSICAL.TYPOGRAPHY" no quadro — **confiança de autoria: ALTA para a tipografia; BAIXA para a filmagem da plateia (terceiro não creditado)**.
- Fonte direta: https://www.instagram.com/reel/DbWxxp_Jyxn/ — cópia local baixada sem login em 2026-12-14; publicado em 2026-07-29 (ano conferido). **Status: LOCAL_COMPLETO** (22,64 s). Não redistribuído.
- Licença: nenhuma demonstrada.
- Arquivo: 1080×1920 (**9:16**), 30 fps, VP9, 678 frames, SHA-256 `7c8099ce4bcf290e8830c8e355307804319ce8d9fd06ca1465277bfdccde846a`.
- **Vertical (medição):** área ativa y 0,00–1,00 em todas as 23 amostras (mediana 100%, cropdetect 1080:1920:0:0 em 21); ativo 85,6–92,2% (0,5 s 90,4%; 9,5 s 91,4%; 14,5 s 85,6%). **FORTE**: parede de pedra e celulares no ar no topo, multidão em camadas no meio, grade diagonal e copos embaixo — profundidade de plateia empilhada na coluna. Não é letterbox nem crop evidente (câmera de celular na plateia). Ressalva: a letra amarela miúda ocupa faixa pequena; quem usa a altura é a multidão.
- Popularidade observada em 2026-12-14: like_count=3 e 25 comentários nos metadados baixados em 2026-12-14 (valor de curtidas anômalo/incompleto na fonte; transcrito como veio, sem corrigir; visualizações não expostas).

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas com timestamp: contato 1 fps (23), **4 fps 100%** em folhas de 8 s (90), **8 fps em 3 janelas** (3.5–6 s; 13–15.5 s; 17.5–20 s — 60) e **12 fps em microevento** (20.5–22 s, 18). **Total gerado e inspecionado: 193 thumbs** (+ capturas da passagem e 2 crops). Inventário computacional de todos os frames é medição separada; amostragem não é frame a frame. Sem escuta de áudio (passagem muted); envelope/onsets são medição computacional e sincronismo fino não é alegado.

## Inventário temporal (observado/medido)
- Diff mediano 4,11, p90 6,26; nenhum corte candidato — plano contínuo de plateia com câmera na mão; 8 grupos diff ≥ 10 são gestos/flashes. Saturação média ~40% estável. Áudio (sem escuta): RMS mediano 0,140, 10 onsets — sincronismo fino é hipótese.
1. **0–7 s — o fã que canta.** Homem de camiseta preta no centro canta gesticulando, copo na mão, cercado de gente filmando com celular; letra amarela miúda sobre a cintura dele.
2. **7–15 s — gesto e riso.** Ele aponta, ri, leva a mão ao peito (13–15 s) enquanto a câmera deriva levemente; a multidão atrás continua em camadas até o topo.
3. **15–22,6 s — "só ignora".** Mão espalmada para a câmera (20,50–21,92 s, 12 fps) como quem manda parar/ignorar, fechando o trecho no gesto que ilustra o verso.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Mão no peito | 12,75 s gesto aberto | 13,00–14,50 s mão fechada no peito, cantando | 15,25 s mão sobe ao rosto |
| Palma para a câmera | 20,50 s mão baixa | 20,83–21,50 s palma espalmada avança | 21,92 s dedo aponta, "só ignora.." na tela |
| Celulares no ar | 0,00 s poucos aparelhos | 8,00 s vários celulares erguidos no topo | multidão vira fundo luminoso |

## Refinamento 8/12 fps + crops
8 fps em 3,5–6,0 / 13,0–15,5 / 17,5–20,0 s: letra troca por corte seco, sempre miúda e no mesmo lugar; o movimento é do corpo e da câmera. **12 fps 20,5–22,0 s** (microevento gestual: palma que avança para a lente em ~0,7 s). Crops 2,0 s e 21,0 s (watermark, letra "só ignora.." e copo na mão).

## Tracking / composição
Sem tracking: letra e watermark screen-space fixos enquanto a câmera deriva; nenhuma aderência a corpo/objeto demonstrada. Z-order: tipografia sobre footage de plateia. Sem máscara/parallax de pós.

## Leitura humanizada
Sensação de estar dentro da sofrência coletiva: quem canta não é o artista no palco, é o fã de camiseta preta com copo na mão, e a multidão inteira vira coro. Gancho imediato pelo rosto expressivo no centro. Momento memorável: a palma espalmada no "só ignora" (21 s). Defeitos: letra pequena e repetitiva; filmagem de terceiro sem crédito; watermark compete com o verso.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V009-quem-canta-e-a-plateia](../../principios/PRINCIPIO-V009-quem-canta-e-a-plateia.md). Style: [STYLE-V009-plateia-sertaneja-celular-no-ar](../../estilos/STYLE-V009-plateia-sertaneja-celular-no-ar.md). Técnica: [TECH-V009-lyric-sobre-multidao-gesto-do-fa](../../tecnicas/TECH-V009-lyric-sobre-multidao-gesto-do-fa.md). Ideia original: num edit sertanejo/MPB vertical, filmar/usar a plateia como protagonista em camadas (celulares no topo, rosto no meio, grade/copos embaixo) e deixar o gesto do fã ilustrar o verso, com letra discreta ancorada — sem copiar pessoas, faixa ou watermark. O motor precisa de: profundidade em camadas verticais, âncora tipográfica sobre corpo em movimento e seleção de gesto como clímax.

## Veredito
**ANALISADA_COMPLETA** (sertanejo / lyric sobre plateia). Limitações: sem escuta; autoria/licença conforme graduação acima; popularidade só dos metadados baixados.

## Registro da passagem integral
Chrome sobre Xvfb (display :92, porta 8912), velocidade normal, muted, sem seek — `log-reproducao-integral-V009.json` (ended=true, posição final = duração); player `player-passagem-integral-V009.html`; capturas em `~/workspace/motor-validacao/etapa-vertical-v1/evidencias/V009/capturas-passagem-integral-V009.jpg`. Inspeção: contato 23 + 4 fps 90 + 8 fps 60 + 12 fps 18 + crops 2 = 193 thumbs em `~/workspace/motor-validacao/etapa-vertical-v1/evidencias/V009/`.
