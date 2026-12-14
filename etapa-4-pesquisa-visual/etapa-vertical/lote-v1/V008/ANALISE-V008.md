# V008 — "Acontece" (Jão) na TV do McQueen — @tvdomcqueen (pop, tipografia dentro de objeto físico)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — pop / lyric em objeto físico vertical (61.633 s). Sem duplicar obra/editor do corpus M001–M250 nem dos 19 extras (grep nos títulos/identificações do staging em 2026-12-14, sem ocorrências de obra/editor desta referência).

## Identificação e acesso
- Obra: trecho de "Acontece", de Jão (versos na tela: "nós dois no carro embolados daquele jeito", "a música do teu peito", "não me esquece", "o que o amor vira quando chega o fim?"), exibido numa TV CRT vermelha em forma de carro de corrida sobre uma mesa. **Editor/uploader: Tv do Mcqueen (@tvdomcqueen)** — assinatura manuscrita "@tvdomcqueen" na mesa (crop 3,0 s) e conta temática do objeto — **confiança de autoria: MÉDIA-ALTA para filmagem/encenação do objeto; MÉDIA para a tipografia** (há assinatura pequena na parte inferior da tela, parcialmente legível, sugerindo crédito do edit de letra exibido). Faixa e personagem da TV são de terceiros, sem licença.
- Fonte direta: https://www.instagram.com/reel/DZSbaydxmRd/ — cópia local baixada sem login em 2026-12-14; publicado em 2026-06-07 (ano conferido). **Status: LOCAL_COMPLETO** (61,63 s; acima dos 60 s preferidos por conter dois ciclos da TV liga/desliga + início do terceiro — mantido e declarado). Não redistribuído.
- Licença: nenhuma demonstrada.
- Arquivo: 1080×1920 (**9:16**), 60 fps, VP9, 3.698 frames, SHA-256 `f9d1304856006b4750b3bf523e134eceba3bffad35b92e746e522741e7827f40`.
- **Vertical (medição):** área ativa y 0,00–1,00 em todas as 62 amostras (mediana 100%, cropdetect 1080:1920:0:0 em 60); ativo 79–92% nos instantes citados (0,5 s 91,6%; 9,5 s 79,0%; 14,5 s 80,9%). **FORTE**: parede e sombra no topo, TV-carro no meio, mesa e cabos embaixo — o quarto inteiro é a coluna, e a tela física dentro dela é a página da letra. Não é crop nem letterbox: a câmera de celular enquadra o objeto em pé no ambiente. Ressalva: a tipografia ocupa só a tela (~1/4 da altura); quem usa a altura é a encenação.
- Popularidade observada em 2026-12-14: 80.673 curtidas, 124 comentários (metadados baixados em 2026-12-14; visualizações não expostas).

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas com timestamp: contato 1 fps (62), **4 fps 100%** em folhas de 8 s (247), **8 fps em 3 janelas** (16.5–19 s; 28.5–31 s; 45.5–48 s — 60) e **12 fps em microevento** (1.5–3 s, 18). **Total gerado e inspecionado: 389 thumbs** (+ capturas da passagem e 2 crops). Inventário computacional de todos os frames é medição separada; amostragem não é frame a frame. Sem escuta de áudio (passagem muted); envelope/onsets são medição computacional e sincronismo fino não é alegado.

## Inventário temporal (observado/medido)
- Diff mediano 0,68, p90 1,67 — câmera quase parada; 4 cortes candidatos (17,45; 29,35; 46,78; 58,68 s) são liga/desliga e estouros da tela, não montagem. Saturação média 42–72% (vermelho da TV + azul da tela). Áudio (sem escuta): RMS mediano 0,152, só 5 onsets pelo limiar — sincronismo fino é hipótese. A passagem integral registrou eventos "waiting" do player (decode), com ended=true e posição final = duração.
1. **0–21 s — primeiro ciclo.** Tela acende azul-claro, "nós dois" miúdo vira "CARRO" gigante serifado estourando as bordas da tela (2,17 s), depois "DO / PEITO" (8–9 s), "não me esquece" repetido em azul/branco (10–16 s), "AMOR" (18 s) e a tela apaga (21–28 s), restando o objeto no quarto.
2. **29–51 s — segundo ciclo.** A TV religa com ponto de luz que expande (29,50–29,88 s), repete "CARRO embolados daquele jeito" (31–34 s), "PEITO" (38 s) e fecha com "CHEGA / FIM?" (49–50 s) antes de apagar.
3. **51–61,6 s — espera e terceiro início.** Objeto apagado por ~7 s (só parede, sombra e mesa), flare laranja (58 s) e a tela reacende com "nós dois no / CARRO" no fim — loop pensado para replay.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Palavra estoura a tela | 2,08 s "nós dois no" miúdo | 2,17 s "CARRO" gigante cortado pelas bordas | 2,67 s "em" miúdo entre linhas gigantes |
| TV religa | 29,25 s tela escura, flare na parede | 29,50–29,75 s ponto branco expande | 29,88 s tela azul acesa |
| Apaga e espera | 50,00 s "FIM?" | 51,00 s tela preta | 58,00 s flare anuncia o próximo ciclo |

## Refinamento 8/12 fps + crops
8 fps em 16,5–19,0 / 28,5–31,0 / 45,5–48,0 s: liga/desliga são eventos físicos da tela (ponto que expande, flare na parede), não fade de edição. **12 fps 1,5–3,0 s** (microevento tipográfico: "nós dois no" miúdo → "CARRO" gigante em um frame de troca, com a palavra maior que a tela e a linha seguinte nascendo embaixo). Crops 3,0 s (scanlines, assinatura na mesa, miniatura sobre a TV) e 49,0 s ("CHEGA").

## Tracking / composição
Sem tracking de pós-produção demonstrável: a tipografia está **dentro** da tela física filmada (perspectiva, scanlines e reflexo reais do CRT), não composta sobre o vídeo. Z-order é físico: parede → TV → tela → letra. A câmera tem leve tremor de mão; a letra acompanha porque está no objeto, não por aderência computacional.

## Leitura humanizada
Sensação de quarto de infância à noite: um brinquedo-objeto canta uma canção adulta de término, e a letra gigante não cabe na telinha — o excesso vira emoção. Gancho forte: "CARRO" estourando a tela aos 2,17 s. Momento memorável: a TV apagada por segundos com o sorriso do carro ainda visível (24–28 s). Defeitos: dois ciclos quase iguais alongam para 61,6 s; câmera parada demais no trecho apagado; crédito da tipografia quase ilegível.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V008-letra-mora-num-objeto](../../principios/PRINCIPIO-V008-letra-mora-num-objeto.md). Style: [STYLE-V008-tv-objeto-quarto-escuro](../../estilos/STYLE-V008-tv-objeto-quarto-escuro.md). Técnica: [TECH-V008-tipografia-dentro-da-tela-fisica](../../tecnicas/TECH-V008-tipografia-dentro-da-tela-fisica.md). Ideia original: num lyric vertical original, colocar a tipografia dentro de um objeto físico filmado (TV, celular, letreiro, janela) com perspectiva e luz reais, alternando palavra miúda e palavra maior que a tela, e usar o liga/desliga do objeto como pontuação — sem copiar personagem, objeto ou versos desta obra. O motor precisa de: tela como máscara física, escala tipográfica que estoura o suporte e estados ligado/desligado como capítulos.

## Veredito
**ANALISADA_COMPLETA** (pop / lyric em objeto físico vertical). Limitações: sem escuta; autoria/licença conforme graduação acima; popularidade só dos metadados baixados.

## Registro da passagem integral
Chrome sobre Xvfb (display :92, porta 8912), velocidade normal, muted, sem seek — `log-reproducao-integral-V008.json` (ended=true, posição final = duração); player `player-passagem-integral-V008.html`; capturas em `~/workspace/motor-validacao/etapa-vertical-v1/evidencias/V008/capturas-passagem-integral-V008.jpg`. Inspeção: contato 62 + 4 fps 247 + 8 fps 60 + 12 fps 18 + crops 2 = 389 thumbs em `~/workspace/motor-validacao/etapa-vertical-v1/evidencias/V008/`.
