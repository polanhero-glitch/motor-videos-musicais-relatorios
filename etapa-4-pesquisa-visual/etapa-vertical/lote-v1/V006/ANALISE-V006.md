# V006 — "louco pra sempre…" (rap brasileiro) — @thzin.ps (montagem litorânea vertical, letra miúda)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: MÉDIO** — rap / lyric montage vertical (17.067 s). Sem duplicar obra/editor do corpus M001–M250 nem dos 19 extras (grep nos títulos/identificações do staging em 2026-12-14, sem ocorrências de obra/editor desta referência).

## Identificação e acesso
- Obra: trecho de rap brasileiro exibido em versos na tela ("sou voz de Deus / porque vim do povo / djonga, se rendam / ret, boladão / sem rodeio, só visão / apenas faça / tu pode não ter talento / mas raça é obrigação / sem perdão / louco pra sempre"); a legenda declara só "louco pra sempre…" + #filiperet e o verso cita Djonga e Ret — **artista/faixa não identificados com segurança a partir dos metadados; não atribuir além disso**. **Editor/uploader: th (@thzin.ps)** — montagem de paisagens litorâneas aparentemente de celular, sem assinatura no quadro — **confiança de autoria: MÉDIA-ALTA para a montagem/legenda (conta pessoal, footage de viagem coerente); BAIXA para a faixa**.
- Fonte direta: https://www.instagram.com/reel/DUPA_hREeOs/ — cópia local de análise interna baixada sem login/conta (yt-dlp público) em 2026-12-14; publicado em 2026-02-02 (timestamp da plataforma, ano conferido). **Status: LOCAL_COMPLETO** (17,07 s). Vídeo protegido **não redistribuído**; evidências só em escala de análise.
- Licença: nenhuma de reutilização demonstrada. Download não é licença.
- Arquivo: 1080×1920 (**9:16**), 30 fps, VP9, 512 frames, SHA-256 `c6e9a625596c3c193473762017afd57beeca7fd396233101cae558bfa29e5cc6`.
- **Vertical (medição):** área ativa (area_ativa.py, 1 fps) y 0,00–1,00 em 16 de 17 amostras (mediana de altura ativa 100%, cropdetect 1080:1920:0:0 em 15 amostras); a exceção é a transição escura ~7 s. Ex.: 0,5 s ativo 93,5%; 4,5 s 77,3%; 9,5 s 75,5%; 14,5 s 79,7%, sempre altura 100%. **FORTE**: praia/molhado, vidro de elevador panorâmico, praça de pedra, telhados ao entardecer e para-brisa empilham céu–horizonte–chão na coluna; não é crop de horizontal nem letterbox (sem barras; a letra miúda pousa no terço inferior sobre água/pedra/painel). Ressalva honesta: a tipografia é mínima — quem usa a altura é a paisagem, não a letra.
- Popularidade observada em 2026-12-14: 74.886 curtidas, 42 comentários (metadados públicos baixados em 2026-12-14; visualizações não expostas). Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas com timestamp: contato 1 fps (17), **4 fps 100%** em folhas de 8 s (68), **8 fps em 3 janelas** (3–5.5 s; 6–8.5 s; 10–12.5 s — 60) e **12 fps em microevento** (4.2–5.7 s, 18). **Total gerado e inspecionado: 165 thumbs** (+ capturas da passagem e 2 crops). Inventário computacional de todos os frames é medição separada; amostragem não é frame a frame. Sem escuta de áudio (passagem muted); envelope/onsets são medição computacional e sincronismo fino não é alegado.

## Inventário temporal (observado/medido)
- Diff mediano 5,12, p90 11,28; 1 corte candidato pelo limiar (4,77 s) e 6 grupos diff ≥ 10 (3,33; 4,43; 4,77; 6,83; 10,30; 10,70 s) — as trocas reais são fades para preto entre paisagens, que o limiar de corte seco subconta. Saturação média sobe de 19,5% (0–5 s, praia nublada) a 37,4% (5–10 s, vidro/azul). Áudio (medição, sem escuta): RMS mediano 0,129, silêncio 0,6%, 17 onsets pelo limiar — sincronismo fino é hipótese.
1. **0–3,6 s — praia espelhada.** Areia molhada reflete céu e prédios; a câmera desliza e a espuma entra por baixo (3,0–3,5 s). Versos em serifada branca miúda no terço inferior. Gancho contemplativo, não de impacto.
2. **3,6–6,8 s — elevador de vidro.** Fade para preto (3,62–3,88 s) e surge a nuca de boné bucket diante de painéis de vidro; mar, palmeiras e igreja lá embaixo, céu ocupando o topo — a coluna vira mirante.
3. **6,8–10,7 s — praça e mural.** Outro fade escuro (~7 s) para calçamento de pedra em primeiro plano, mural pintado no meio e copa de árvores no topo: três faixas horizontais empilhadas na vertical.
4. **10,7–13,2 s — telhados ao entardecer.** Fade (10,75–11,25 s) para fileiras de telha embaixo e gradiente de céu em cima; "louco pra sempre" pousa sobre as telhas.
5. **13,2–17,1 s — para-brisa.** Interior do carro emoldura palmeira, guarda-sol e banhistas; a câmera avança e a árvore atravessa o quadro (15,5–16 s), fechando no escuro da lateral.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Fade praia→vidro | 3,50 s espuma subindo | 3,62–3,88 s escurece até quase preto, verso troca para "ret, boladão" | 4,00 s nuca e painéis de vidro |
| Fade praça→telhados | 10,50 s pedra e mural | 10,75–11,00 s preto | 11,25 s céu de entardecer sobre telhas |
| Árvore atravessa | 15,00 s guarda-sol centrado | 15,50 s palmeira desloca para a direita | 16,00 s tronco escuro domina a direita |

## Refinamento 8/12 fps + crops
8 fps em 3,0–5,5 / 6,0–8,5 / 10,0–12,5 s confirma fades (não cortes secos) e a troca de verso dentro do escuro. **12 fps 4,2–5,7 s** (microevento: a câmera sobe pelo vidro e o horizonte do mar desce no quadro entre 4,87–5,03 s, com os montantes do painel varrendo a coluna). Crops 2,0 s (letra sobre água) e 14,0 s (letra sobre o painel do carro, palmeira como eixo vertical central).

## Tracking / composição
Sem tracking demonstrado: a letra é screen-space fixa no terço inferior enquanto a paisagem se move atrás (parallax natural da câmera, não aderência a objeto). Z-order simples: legenda sobre footage. Método de composição: montagem com fades — nada além disso é afirmável.

## Leitura humanizada
Sensação de diário de viagem de quem ouve rap olhando o mar: o verso vira legenda de foto de celular, íntima e quase escondida. Gancho fraco nos 3 primeiros segundos (paisagem parada), compensado pelo mirante de vidro aos 4 s. Momento memorável: o céu azul recortado pelos montantes do elevador (5,0 s). Defeitos: letra pequena demais para leitura rápida; artista não identificado na legenda; fades longos comem ~1 s dos 17.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V006-verso-como-diario-de-viagem](../../principios/PRINCIPIO-V006-verso-como-diario-de-viagem.md). Style: [STYLE-V006-paisagem-litoranea-letra-miuda](../../estilos/STYLE-V006-paisagem-litoranea-letra-miuda.md). Técnica: [TECH-V006-montagem-paisagem-fade-legenda-baixa](../../tecnicas/TECH-V006-montagem-paisagem-fade-legenda-baixa.md). Ideia original: num lyric vertical de rap/MPB, empilhar paisagens próprias em três faixas (céu/horizonte/chão) com fades no escuro e verso serifado miúdo ancorado na faixa inferior de cada plano — sem copiar paisagens, versos ou conta desta obra. O motor precisa de: fade-para-preto como transição de capítulo, âncora tipográfica por plano e leitura de profundidade por faixas.

## Veredito
**ANALISADA_COMPLETA** (rap / lyric montage vertical). Limitações: sem escuta; autoria/licença conforme graduação acima; popularidade só dos metadados baixados.

## Registro da passagem integral
Chrome sobre Xvfb (display :92, porta 8912), velocidade normal, muted, sem seek — `log-reproducao-integral-V006.json` (ended=true, posição final = duração); player `player-passagem-integral-V006.html`; capturas em `~/workspace/motor-validacao/etapa-vertical-v1/evidencias/V006/capturas-passagem-integral-V006.jpg`. Inspeção: contato 17 + 4 fps 68 + 8 fps 60 + 12 fps 18 + crops 2 = 165 thumbs em `~/workspace/motor-validacao/etapa-vertical-v1/evidencias/V006/`.
