# V020 — "Living Proof" (Bon Jovi com Jelly Roll) — reel oficial (cartaz amassado, letra descendo a coluna)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — frente D (V016–V020), etapa extra vertical do motor de vídeos musicais. Sem duplicar obra/editor do corpus M001–M250 nem dos 19 extras (grep nos títulos das análises antes de fechar a escolha).

## Identificação e acesso
- Obra: "Living Proof", de Bon Jovi com Jelly Roll (legenda anuncia a faixa e o lyric video oficial; álbum *Forever (Legendary Edition)*).
- Editor/uploader: conta oficial Bon Jovi; autor da peça não creditado na legenda (trecho vertical do lyric video oficial, segundo a legenda) — **confiança de autoria: MÉDIA-ALTA para origem oficial; BAIXA para o animador individual; ressalva: a legenda aponta para o lyric video no YouTube — o reel pode ser recorte vertical da peça oficial, mas a composição observada é concebida para a coluna (texto descendo a altura, overflow lateral deliberado), não faixa horizontal em canvas**.
- Fonte direta: https://www.instagram.com/reel/DOybPTgDlYZ/ — cópia local de análise interna baixada sem login/conta (yt-dlp público) em 2026-12-14; publicado em 2025-09-19 (data dos metadados baixados, ano conferido). **Status: LOCAL_COMPLETO** (45,140 s). Vídeo protegido **não redistribuído**; evidências só em escala de análise.
- Licença: nenhuma de reutilização demonstrada. Download não é licença.
- Arquivo: 1080×1920, 30 fps, VP9, 1354 frames, SHA-256 `9288c8c445b46959f83a4de2bccebf6f9daf32edad15189521505f28d986f100`.
- **Verificação vertical — FORTE:** área ativa a 1 fps: altura 100% em todas as amostras de 0,5–28,5 s (e fundo de cartaz integral até o fim), ativo 79–100%. A letra desce a coluna linha a linha em todas as cenas ("is there ANYTHING left for a SINNER like ME?", "SOMEDAY / ALL THAT WE'VE BEEN GIVEN ARE THE DOG DAYS", "ME and YOU / WE'RE THE LIVING PROOF") com overflow lateral das palavras grandes — composição de cartaz vertical. Não é letterbox. **Proveniência vertical: INDETERMINADA (correção pós-auditoria)** — o formato final 9:16 e a composição em coluna não provam criação vertical nativa; a legenda aponta para o lyric video oficial no YouTube e o reel pode ser recorte/recomposição vertical dessa peça. Não tratar como prova de origem vertical nativa sem evidência adicional.
- Popularidade observada em 2026-12-14: 10.206 curtidas, 229 comentários (metadados públicos baixados; visualizações não expostas). Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas com timestamp: contato 1 fps (45), **4 fps 100%** em folhas de 8 s (181), **8 fps em 3 janelas** (4.8–6.0 s (10); 20.3–21.5 s (10); 39.1–40.3 s (10)) e **12 fps em microevento** (13.0–14.0 s (12)), mais 2 crops de detalhe. **Total gerado e inspecionado: 270 thumbs** (contagem do manifesto de amostragem). Inventário computacional dos 1354 frames é medição separada — amostragem visual não é "frame a frame". Sem escuta de áudio: envelope/onsets são medição computacional (RMS mediano 0.1275, silêncio 0.0%, 2 onsets pelo limiar); sincronismo fino não alegado.

## Inventário temporal (observado/medido)
Diff mediano 0.8, p90 3.55; cortes candidatos em 5.4, 7.2, 20.867, 32.367, 39.7, 42.867, 43.7 s.
1. **0–5,4 s** cartaz vermelho amassado: "is there ANYTHING left for a SINNER like ME?" monta linha a linha descendo a coluna, misturando script miúda e display gigante com overflow.
2. **5,4–7,2 s** creme: "I'M TIRED of TALKING" em vermelho com estrela e script — frase cortada pela borda direita.
3. **7,2–13,2 s** amarelo: "SOMEDAY" gigante no topo e a frase miúda "ALL THAT WE'VE BEEN GIVEN ARE THE DOG DAYS" descendo em degraus até a base (8–12 s).
4. **13,2–20,87 s** rosa: "Nothing is forgiven, it's the hard way" miúdo no topo (13,0–14,0 s, 12 fps: entrada palavra a palavra) e "RIGHT or WRONG" gigante ocupando meio e base (17–20 s).
5. **20,87–23,0 s** lilás: "I'M TIRED of TALKING ABOUT" em azul (20,3–21,5 s, 8 fps: remontagem após o corte).
6. **23,0–32,37 s** creme: "SOMEHOW / WAKE UP AND IT'S WELCOME TO YOUR BREAKDOWN / THIS FAMILY TREE'S GOT NOTHING LEFT / PROVE NOW" — bloco denso descendo a coluna inteira.
7. **32,37–39,7 s** azul petróleo: "ME and YOU / WE'RE THE LIVING PROOF" com script "and" e overflow lateral (crop 36,0 s).
8. **39,7–45,14 s** amarelo: silhuetas da banda de costas em vermelho/preto subindo pela direita (40–42 s), cartaz vazio e foto P&B final sobre azul (44 s).

## Eventos antes/durante/depois
| Janela | Antes | Durante | Depois |
|---|---|---|---|
| 0–4 s | cartaz vermelho vazio de frase | linhas entram descendo | pergunta completa até a base |
| 13,0–13,92 s | "DOG DAYS" no amarelo | corte p/ rosa, frase miúda nasce | "Nothing is forgiven," no topo |
| 20,3–21,43 s | "RIGHT or WRONG" | corte p/ lilás | "I'M TIRED of" remontado |
| 39,1–40,3 s | "LIVING PROOF" completo | corte p/ amarelo | silhuetas sobem pela coluna |

## Refinamento 8/12 fps + crops
8 fps: remontagem da frase após corte seco de cor (20,3–21,5 s) e entrada das silhuetas (39,1–40,3 s). 12 fps (13,0–14,0 s, microevento: nascimento da frase miúda): palavras entram uma a uma no topo enquanto o resto da coluna fica vazio de propósito — respiro antes do "RIGHT or WRONG" gigante. Crops (3,0 e 36,0 s): textura de papel amassado com vincos sobre a letra, grão e script fina contrastando com a display pesada; o vinco atravessa as letras (textura por cima, z-order).

## Tracking e construção espacial
Sem footage móvel a rastrear (silhuetas e foto final são imagens fixas com deslocamento de camada). Screen-space 2D com textura de papel sobreposta; parallax não demonstrado além de deslize de camada.

## Leitura humanizada
Sensação de cartaz de rua colado e amassado que vai sendo lido de cima a baixo. Gancho: a pergunta inteira descendo o vermelho nos primeiros 4 s. Momento memorável: o contraste entre a frase miúda no topo rosa e o "RIGHT or WRONG" gigante embaixo (17–20 s) — a coluna vira tensão entre sussurro e grito. Defeitos: overflow corta palavras ("TALKING", "SOMEDAY") e cobra leitura; trecho 23–32 s é denso e lento; fecho com silhuetas/foto abandona a tipografia.

## Transferência para o motor de vídeos musicais (sem copiar obra/personagem/asset)
cartaz vertical com textura de papel por cima da letra, frase descendo a coluna linha a linha com mistura de script miúda e display gigante, overflow lateral deliberado e contraste sussurro/grito entre topo e base — sem copiar paleta, fontes ou imagens desta peça.
- Style: [STYLE-V020-cartaz-amassado-coluna](../../estilos/STYLE-V020-cartaz-amassado-coluna.md)
- Técnica: [TECH-V020-cartaz-amassado-coluna](../../tecnicas/TECH-V020-cartaz-amassado-coluna.md)
- Princípio: [PRINCIPIO-V020-cartaz-amassado-coluna](../../principios/PRINCIPIO-V020-cartaz-amassado-coluna.md)

## Veredito
**ANALISADA_COMPLETA**. **Vertical 9:16 de verdade: SIM, FORTE** (medição acima). Limitações: sem escuta; autoria individual conforme a confiança declarada.

**Correção pós-auditoria (2026-12-14): PROVENIÊNCIA VERTICAL INDETERMINADA.** Mantido como referência de composição em coluna no formato final; não conta como prova de captação/criação vertical nativa.
