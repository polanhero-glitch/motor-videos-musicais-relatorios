# M232 — “Apesar de Você” — Chico Buarque · fan edit de @thedekuedits (Deku Edits デク)

Status: ANALISADA_COMPLETA · Nível de esforço: PROFUNDA · Frente brasileira do Lote 16 (M231–M235).

## Identificação e acesso
- Obra: “Apesar de Você” — Chico Buarque. Editor/conta: @thedekuedits (Deku Edits デク).
- Fonte direta pública: https://www.tiktok.com/@thedekuedits/video/7466212896381357318 (publicado em 2025-01-31; 3.900.000 visualizações e 406.200 curtidas nos metadados públicos baixados).
- Autoria graduada: MÉDIA-ALTA — publicação direta, título nomeia obra e editor (“Apesar De Você - Chico Buarque | Deku Edits”) e marca d’água do editor no quadro; o título indica encomenda (“Order: @…”), o que confirma autoria de edição sem declaração “editado por mim”.
- Acesso local completo por download público sem login; download não é licença — nenhuma licença de reutilização foi localizada, e o material é tratado só como referência de estudo.
- Arquivo analisado: 1080x1080, 30.0 fps originais, codec hevc, 39.567 s, 1187 frames decodificados, 2631098 bytes, SHA-256 `ca3c8d3f232ac1344738ae6b09e9ebfed24e8615f6177441e902135fda8c1f66`.
- Formato real do conteúdo: 1:1 cheio de conteúdo (1080×1080; cropdetect integral em 38/40 amostras). Não é 9:16: é quadrado nativo, sem faixa nem letterbox.

## Método e amostragem
Passagem integral muted em velocidade normal com log JSON (player HTML + Chrome/Xvfb); contato 1 fps; 4 fps cobrindo 100% em folhas de 8 s com timestamp visível; três janelas 8 fps antes/durante/depois; uma janela 12 fps de microevento; crops ampliados de detalhe tipográfico; inventário computacional frame a frame separado da inspeção visual. Áudio muted declarado: envelope é medição sem escuta e nenhum sincronismo fino com voz/letra é alegado.

- Contato 1 fps: 40 quadros gerados e inspecionados.
- 4 fps (100%): 158 quadros gerados e inspecionados.
- 8 fps: 11,0–15,0 s, 15,0–19,0 s, 29,0–33,0 s (32 quadros cada); 12 fps: 12,5–14,5 s (24 quadros); crops de detalhe em 15,0 s e 28,0 s.
- Total visual gerado e inspecionado: 320 quadros (contato + 4 + 8 + 12 fps + crops), além do inventário computacional de todos os 1187 frames.
- Medição: diff mediano 0.14, p90 1.03; cortes candidatos 6; grupos diff≥10: 18; áudio RMS mediano 0.2094, silêncio 2.3% (medição, sem escuta).

## Inventário temporal (inspeção visual)
0–3 s cartão de player com capa e vinil; 3–9,4 s fundo creme, frase serifada miúda “Quando chegar o momento, esse meu sofrimento” com palavras acendendo; 9,4–13,2 s fundo verde-musgo, “Vou cobrar com juros,” e “juro” gigante condensado; 13,2–21,4 s creme, pilha sans pesada “TODO ESSE AMOR REPRIMIDO, ESSE GRITO CONTIDO” com linhas outline alternadas; 18–21 s verde “ESTE SAMBA NO ESCURO”; 21–31 s palavras serifadas isoladas no centro (“Você / que / a / tristeza / Ora, / fineza / de / desinventar”); 31–39,6 s verde→creme com “Você vai pagar e é dobrado” e fecho miúdo.

## Eventos de movimento
| Evento | Antes | Durante | Depois | Duração | Direção/easing | Camadas | Técnica provável | Legibilidade | Confiança |
|---|---|---|---|---|---|---|---|---|---|
| Acendimento palavra a palavra 3–9,4 s | frase em outline apagado | palavras ganham preenchimento em sequência | frase sólida | ~6 s | reveal por palavra, sem deslocamento | fundo + texto | máscara de preenchimento por palavra (screen-space) | alta | alta |
| Pilha “TODO ESSE AMOR…” 13,2–17 s | fundo creme vazio | linhas entram empilhando, alternando sólido/outline | bloco de 5 linhas | ~4 s | entrada seca por linha, leve inclinação | fundo + pilha | reveal por linha com instância outline | alta | alta |
| Palavra isolada no centro 21–31 s | creme/verde chapado | uma palavra serifada por vez, troca seca | sequência de palavras | ~10 s | troca por corte | fundo + palavra | cartão tipográfico por palavra | alta | alta |

## Refinamento interpretativo (8/12 fps e detalhe)
A janela 12 fps 12,5–14,5 s mostra “juro” parado em coordenadas de tela e a pilha entrando linha a linha sem deformação contínua: é reveal discreto, não movimento de câmera nem tracking. O crop em 15,0 s confirma a alternância sólido/outline como recurso de hierarquia, não máscara sobre footage.

## Tracking, máscara, parallax — distinção explícita
Sem tracking real: não há footage; toda a peça é tipografia sobre fundo chapado em screen-space. Em síntese: máscara, camada fixa em tela, parallax e plano 3D são distinguidos caso a caso acima; tracking real de footage só é afirmado com aderência demonstrada em múltiplos quadros a objeto/região de filmagem que se move — e, nesta referência, isso não ocorre.

## Leitura humanizada
Tipografia pura com disciplina de cor (creme/verde) e três registros (serifada miúda, sans pesada, serifada isolada). A palavra “juro” gigante é o gesto memorável; o trecho de palavras isoladas alonga.

## Transferência para o motor
Motor: pilha tipográfica com alternância sólido/outline por linha; acendimento palavra a palavra; cartão de palavra isolada; paleta de dois fundos como sistema.

## Fichas ligadas
Análise: [ANALISE-M232](../../lote-16/M232/ANALISE-M232.md) · Estilo: [STYLE-M232-creme-verde-pilha-outline](../../BIBLIOTECA-DE-ESTILOS/STYLE-M232-creme-verde-pilha-outline.md) · Técnica: [TECH-M232-acendimento-e-pilha-outline](../../BIBLIOTECA-DE-TECNICAS/TECH-M232-acendimento-e-pilha-outline.md) · Princípio: [PRINCIPIO-M232-a-linha-outline-e-a-voz-contida](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M232-a-linha-outline-e-a-voz-contida.md)

## Veredito e limitações
Referência válida para o bloco de fan edits brasileiros: obra e editor conferidos contra o corpus M001–M230 e os 19 extras (conferência registrada em `../trocas-M231-M235.md`). Limitações: áudio não ouvido (sincronismo fino não validado); autoria graduada conforme evidência pública; formato real declarado sem inflar canvas/faixa; licença de reutilização não localizada.
