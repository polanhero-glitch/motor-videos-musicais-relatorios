# M241 — “Essa Moça Tá Diferente” — Chico Buarque · fan edit de Densetsu

Status: ANALISADA_COMPLETA · Nível de esforço: PROFUNDA · Frente brasileira do Lote 17 (M241–M245).

## Identificação e acesso
- Obra: “Essa Moça Tá Diferente” — Chico Buarque. Editor/conta: Densetsu.
- Fonte direta pública: https://www.youtube.com/watch?v=xSfqnS-uB0A (publicado em 2026-07-14; 184 visualizações e 9 curtidas nos metadados públicos baixados).
- Autoria graduada: MÉDIA-ALTA — publicação direta no canal do editor, título declara “Motion Graphics” e a assinatura “By Densetsu” aparece no quadro (0–5 s e ~40 s); sem declaração textual de autoria na descrição, por isso não ALTA. Editor já citado como candidato descartado por acesso nos lotes 13/14 (outra obra, sem cópia completa), nunca analisado no corpus — não é retorno de editor do corpus.
- Acesso local completo por download público sem login; download não é licença — nenhuma licença de reutilização foi localizada, e o material é tratado só como referência de estudo.
- Arquivo analisado: 1906x1080, 60.0 fps originais, codec h264, 62.0 s, 3720 frames decodificados, 44113942 bytes, SHA-256 `1e7665ac6922859684ff1a1028000210082f06b0440ccf46521704cc76835887`.
- Formato real do conteúdo: ~1,76:1 cheio (1906×1080; área ativa 99–100% da altura e 100% da largura nas cinco amostras medidas) — horizontal cheio, não é 9:16 nem faixa.

## Método e amostragem
Passagem integral muted em velocidade normal com log JSON (player HTML + Chrome/Xvfb, ended=true); contato 1 fps; 4 fps cobrindo 100% em folhas de 8 s com timestamp visível; três janelas 8 fps antes/durante/depois; uma janela 12 fps de microevento; crops ampliados de detalhe tipográfico; inventário computacional frame a frame separado da inspeção visual. Áudio muted declarado: envelope é medição sem escuta e nenhum sincronismo fino com voz/letra é alegado.

- Contato 1 fps: 62 quadros gerados e inspecionados.
- 4 fps (100%): 248 quadros gerados e inspecionados.
- 8 fps: 0,0–4,0 s, 11,0–15,0 s, 41,0–45,0 s (32 quadros cada); 12 fps: 14,0–16,0 s (24 quadros); crops de detalhe em 4,50 s e 45,50 s.
- Total visual gerado e inspecionado: 432 quadros (contato + 4 + 8 + 12 fps + crops), além do inventário computacional de todos os 3720 frames.
- Medição: diff mediano 2.82, p90 15.5; cortes candidatos 9; grupos diff≥10: 50; áudio RMS mediano 0.1075, silêncio 4.7% (medição, sem escuta).

## Inventário temporal (inspeção visual)
0–11 s cartão de título em colagem amarela/azul (“Essa Moça Tá Diferente / By Densetsu”, Chico com violão em P&B, silhueta feminina entra à esquerda); 11–13 s “Já Não Me Conhece Mais” com balão de quadrinhos; 14–16 s bloco azul “ESTÁ PRA / Lá De / Pra Frente” em faixas inclinadas; 17–19 s silhuetas e emoji sobre grade azul (“Está me passando Pra Trás”); 20–25 s casa supermoderna com recortes (“SUPERMODERNIZAR”); 26–28 s silhueta dançando em palco escuro (“Ela só samba escondida”); 29–31 s cortina vermelha; 32–37 s “Eu cultivo Rosas & Rimas” com rosas e piano, “ACHANDO MUITO BOM” em caixa alta; 38–43 s “Ela me olha De cima” e faixa corrida “VAI DESINVENTAR O SOM”; 44–49 s gato tocando flauta sobre azul (“Faço de um Conserto De Flauta”, Chico recortado entra à direita); 50–59 s TV com astronauta (“Ela quer ver o Astronauta / Descer na Televisão”); 60–62 s escurecimento final.

## Eventos de movimento
| Evento | Antes | Durante | Depois | Duração | Direção/easing | Camadas | Técnica provável | Legibilidade | Confiança |
|---|---|---|---|---|---|---|---|---|---|
| Faixas “ESTÁ PRA / Lá De / Pra Frente” 14,0–15,9 s | azul vazio | três faixas inclinadas entram por translação/escala com máscara de borda, palavra a palavra | frase completa em três registros | ~1,9 s | entrada lateral + assentamento | fundo + 3 faixas tipográficas | camadas 2D com máscara e keyframes (screen-space) | alta | alta |
| Faixa corrida “VAI DESINVENTAR O SOM” 40,5–43,5 s | colagem amarela com “Ela me olha” | letra condensada gigante atravessa o quadro em translação contínua, ocluindo e sendo ocluída por recortes | frase sai do quadro e cena troca para o gato flautista | ~3,0 s | translação horizontal contínua | colagem + faixa tipográfica + recortes | translação keyframed com z-order fixo; não é tracking | média (letra cortada pelo quadro é o efeito) | alta |
| Gato flautista 44,0–49,0 s | azul com notas musicais | gato recortado estático à esquerda, “De Flauta” entra em script laranja, Chico recortado entra à direita | trio assentado | ~5,0 s | reveal por palavra | fundo + 2 recortes + 2 registros tipográficos | camadas fixas com reveal; sem movimento de footage | alta | alta |

## Refinamento interpretativo (8/12 fps e detalhe)
A janela 12 fps 14,0–16,0 s mostra as faixas assentando por translação com borda mascarada (a palavra nasce cortada e completa), sem deformação de perspectiva: é keyframe 2D em screen-space. A folha 4 fps 40–48 s confirma a faixa “DESINVENTAR” atravessando em velocidade constante sobre a colagem, com oclusão por z-order dos recortes (gramofone à frente), sem aderência a objeto móvel.

## Tracking, máscara, parallax — distinção explícita
Sem tracking real: não há footage móvel; há colagem 2D, recortes fixos, faixas tipográficas keyframed e z-order. Parallax/translação de colagem não é tracking de footage. Em síntese: máscara, camada fixa em tela, parallax e plano 3D são distinguidos caso a caso acima; tracking real de footage só é afirmado com aderência demonstrada em múltiplos quadros a objeto/região de filmagem que se move — e, nesta referência, isso não ocorre.

## Leitura humanizada
MPB forte de verdade: cada verso ganha um mundo (casa, palco, cortina, gato flautista, TV-astronauta) e a letra muda de registro a cada mundo. O preço é a duração (62 s) e trechos de cartão de título longos no início.

## Transferência para o motor
Motor: cena-mundo por verso com paleta própria; faixa tipográfica gigante em translação com oclusão por recortes; três registros tipográficos simultâneos (script, condensada, caixa alta) como parâmetro.

## Fichas ligadas
Análise: [ANALISE-M241](../../lote-17/M241/ANALISE-M241.md) · Estilo: [STYLE-M241-colagem-amarela-azul-mundos-por-verso](../../BIBLIOTECA-DE-ESTILOS/STYLE-M241-colagem-amarela-azul-mundos-por-verso.md) · Técnica: [TECH-M241-faixa-tipografica-translacao-oclusao](../../BIBLIOTECA-DE-TECNICAS/TECH-M241-faixa-tipografica-translacao-oclusao.md) · Princípio: [PRINCIPIO-M241-cada-verso-um-mundo](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M241-cada-verso-um-mundo.md)

## Veredito e limitações
Referência válida para o bloco de fan edits brasileiros: obra e editor conferidos contra o corpus M001–M240 e os 19 extras (conferência registrada em `../trocas-M241-M245.md`). Limitações: áudio não ouvido (sincronismo fino não validado); autoria graduada conforme evidência pública; formato real declarado sem inflar canvas/faixa; licença de reutilização não localizada.
