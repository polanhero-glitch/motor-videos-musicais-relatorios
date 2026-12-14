# M234 — “Imprevisto” — Yago Oproprio (part. Rô Rosa) · fan edit de @mg.brs

Status: ANALISADA_COMPLETA · Nível de esforço: PROFUNDA · Frente brasileira do Lote 16 (M231–M235).

## Identificação e acesso
- Obra: “Imprevisto” — Yago Oproprio (part. Rô Rosa). Editor/conta: @mg.brs.
- Fonte direta pública: https://www.tiktok.com/@mg.brs/video/7462450122153004294 (publicado em 2025-01-21; 231.000 visualizações e 8.951 curtidas nos metadados públicos baixados).
- Autoria graduada: MÉDIA — publicação direta com #tipografia/#mpb e título “imprevisto”; construção tipográfica integral coerente, sem declaração de autoria nem marca legível, por isso MÉDIA.
- Acesso local completo por download público sem login; download não é licença — nenhuma licença de reutilização foi localizada, e o material é tratado só como referência de estudo.
- Arquivo analisado: 1440x1080, 30.0 fps originais, codec hevc, 33.467 s, 1004 frames decodificados, 1754496 bytes, SHA-256 `dc33a31f16b6da4e3c10f7d7e29a07559c109c5809beeba89a62d8787a04b04b`.
- Formato real do conteúdo: 4:3 cheio de conteúdo (1440×1080; cropdetect integral em 30/33 amostras). Não é 9:16 nem faixa em canvas vertical.

## Método e amostragem
Passagem integral muted em velocidade normal com log JSON (player HTML + Chrome/Xvfb); contato 1 fps; 4 fps cobrindo 100% em folhas de 8 s com timestamp visível; três janelas 8 fps antes/durante/depois; uma janela 12 fps de microevento; crops ampliados de detalhe tipográfico; inventário computacional frame a frame separado da inspeção visual. Áudio muted declarado: envelope é medição sem escuta e nenhum sincronismo fino com voz/letra é alegado.

- Contato 1 fps: 33 quadros gerados e inspecionados.
- 4 fps (100%): 134 quadros gerados e inspecionados.
- 8 fps: 2,0–6,0 s, 14,0–18,0 s, 24,0–28,0 s (32 quadros cada); 12 fps: 15,0–17,0 s (24 quadros); crops de detalhe em 4,0 s e 26,0 s.
- Total visual gerado e inspecionado: 289 quadros (contato + 4 + 8 + 12 fps + crops), além do inventário computacional de todos os 1004 frames.
- Medição: diff mediano 0.95, p90 13.92; cortes candidatos 6; grupos diff≥10: 35; áudio RMS mediano 0.139, silêncio 0.0% (medição, sem escuta).

## Inventário temporal (inspeção visual)
Cartões serifados alternando preto e branco por frase ao longo de 33,5 s: “chegou na postura / ninguém segura”, “trouxe esse buquê”, “a vida é dura / nunca foi / só de pressa”, “entendi na conversa”, “só cheguei suado / pela viatura”, “sempre na / ninguém segura”, “vida de dublê / mas sem atadura”, “raso não interessa”, “na testa”, “aqueles / já perde a postura”, “e eu entenderia / pra falar meu / te enfeitiçar”, “fico sentindo / batimento / de um modo”. Escala varia por palavra (destaques gigantes “foi”, “esse”, “falar”).

## Eventos de movimento
| Evento | Antes | Durante | Depois | Duração | Direção/easing | Camadas | Técnica provável | Legibilidade | Confiança |
|---|---|---|---|---|---|---|---|---|---|
| Troca de cartão por frase 0–33,5 s | cartão anterior | corte seco com inversão preto/branco frequente | novo cartão serifado | por frase | corte | fundo + texto | cartão tipográfico sequencial | alta | alta |
| Palavra-destaque gigante (“foi” 6 s, “falar” 26 s) | frase em escala normal | uma palavra salta de escala dentro do cartão | hierarquia interna | ~1 s | salto de escala discreto | fundo + frase | escala por palavra | alta | alta |
| Empilhamento interno (“chegou/na/postura”) | primeira palavra | linhas seguintes entram abaixo | bloco de 3 linhas | ~1 s | reveal por linha | fundo + pilha | reveal discreto | alta | alta |

## Refinamento interpretativo (8/12 fps e detalhe)
A janela 12 fps 15,0–17,0 s mostra trocas secas de cartão sem movimento contínuo entre eles; o crop em 26,0 s confirma hierarquia só por escala e peso serifado. Nada adere a footage — não há footage.

## Tracking, máscara, parallax — distinção explícita
Sem tracking real: tipografia pura sobre fundo chapado. Em síntese: máscara, camada fixa em tela, parallax e plano 3D são distinguidos caso a caso acima; tracking real de footage só é afirmado com aderência demonstrada em múltiplos quadros a objeto/região de filmagem que se move — e, nesta referência, isso não ocorre.

## Leitura humanizada
O sistema preto/branco com serifada clássica dá solenidade a um rap romântico; a variação de escala por palavra evita monotonia apesar de 33 s só de cartões. Limite: nenhum elemento visual além da letra.

## Transferência para o motor
Motor: sequenciador de cartões tipográficos com inversão de fundo, escala por palavra e empilhamento interno como parâmetros.

## Fichas ligadas
Análise: [ANALISE-M234](../../lote-16/M234/ANALISE-M234.md) · Estilo: [STYLE-M234-serifada-preto-branco-cartoes](../../BIBLIOTECA-DE-ESTILOS/STYLE-M234-serifada-preto-branco-cartoes.md) · Técnica: [TECH-M234-cartao-por-frase-escala-palavra](../../BIBLIOTECA-DE-TECNICAS/TECH-M234-cartao-por-frase-escala-palavra.md) · Princípio: [PRINCIPIO-M234-a-palavra-grande-e-o-gesto](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M234-a-palavra-grande-e-o-gesto.md)

## Veredito e limitações
Referência válida para o bloco de fan edits brasileiros: obra e editor conferidos contra o corpus M001–M230 e os 19 extras (conferência registrada em `../trocas-M231-M235.md`). Limitações: áudio não ouvido (sincronismo fino não validado); autoria graduada conforme evidência pública; formato real declarado sem inflar canvas/faixa; licença de reutilização não localizada.
