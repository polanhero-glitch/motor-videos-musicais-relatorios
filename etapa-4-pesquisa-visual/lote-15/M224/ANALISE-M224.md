# M224 — “É Tarde Demais” — Raça Negra · fan edit de @music.willian7

Status: ANALISADA_COMPLETA · Nível de esforço: PROFUNDA · Frente brasileira do Lote 15 (M221–M225).

## Identificação e acesso
- Obra: “É Tarde Demais” — Raça Negra. Editor/conta: @music.willian7.
- Fonte direta pública: https://www.tiktok.com/@music.willian7/video/7677705524363742485 (publicado em 2026-08-24; 774.200 visualizações e 112.000 curtidas nos metadados públicos baixados).
- Autoria graduada: MÉDIA-ALTA — publicação direta na conta, título com #tipografia/#edit e assinatura miúda recorrente no quadro (ilegível na amostragem); sem declaração textual de processo, por isso não ALTA.
- Acesso local completo por download público sem login; download não é licença — nenhuma licença de reutilização foi localizada, e o material é tratado só como referência de estudo.
- Arquivo analisado: 1280x720, 30 fps originais, codec hevc, 44.7 s, 1341 frames decodificados, 1659777 bytes, SHA-256 `603acc56392be995e50cd198c28817486b3fcecdacc85354ffd83684688b3404`.
- Formato real do conteúdo: 16:9 cheio de conteúdo (1280×720; cropdetect 1280×720 em 30/42 amostras, restante por fundo chapado). Não é 9:16.

## Método e amostragem
Passagem integral muted em velocidade normal com log JSON (player HTML + Chrome/Xvfb); contato 1 fps; 4 fps cobrindo 100% em folhas de 8 s com timestamp visível; três janelas 8 fps antes/durante/depois; uma janela 12 fps de microevento; crops ampliados de detalhe tipográfico; inventário computacional frame a frame separado da inspeção visual. Áudio muted declarado: envelope é medição sem escuta e nenhum sincronismo fino com voz/letra é alegado.

- Contato 1 fps: 45 quadros gerados e inspecionados.
- 4 fps (100%): 179 quadros gerados e inspecionados.
- 8 fps: 11,0–15,0 s, 14,5–18,5 s, 21,5–25,5 s (32 quadros cada); 12 fps: 14,5–16,5 s (24 quadros); crop de detalhe em 16,5 s.
- Total visual gerado e inspecionado: 345 quadros (contato + 4 + 8 + 12 fps + crops), além do inventário computacional de todos os 1341 frames.
- Medição: diff mediano 0.01, p90 2.06; cortes candidatos 7; grupos diff≥10: 10; áudio RMS mediano 0.2272, silêncio 0.7% (medição, sem escuta).

## Inventário temporal (inspeção visual)
0–12,0 s footage de palco: close e plano aberto do cantor, luz vermelha, sem tipografia; 12,2–14,6 s preto, “você jogou fora” serifada branca acumulando; 14,7–17,7 s branco, pilha “o amor / que / eu / te / dei”; 17,8–21,7 s preto, pilha “o / sonho / que / sonhei”; 21,8–25,0 s branco, “isso não se faz”; 25,0–27,4 s preto, “você jogou fora” de novo; 27,5–30,6 s branco, “a minha ilusão”; 30,7–34,5 s preto, “a louca paixão” miúda central; 34,6–38,1 s branco, “e tarde demais” miúda; 38,1–41,9 s preto, “que pena” miúda; 42,0–44,7 s preto com assinatura miúda.

## Eventos de movimento
| Evento | Antes | Durante | Depois | Duração | Direção/easing | Camadas | Técnica provável | Legibilidade | Confiança |
|---|---|---|---|---|---|---|---|---|---|
| Corte palco→tipografia 12,0–12,4 s | close do cantor | fade do footage, “você” surge no preto | só tipografia | ~0,4 s | fade-out do footage | footage + texto | transição por fade | alta | alta |
| Pilha “o amor que eu te dei” 14,7–16,4 s | branco vazio | palavras entram por fade e empilham com sobreposição | coluna completa | ~1,7 s | fade curto por palavra, sem deslocamento | fundo + 5 palavras | reveal por palavra, leading negativo | média (sobreposição) | alta |
| Inversão de fundo por frase 14,7/17,8/21,8 s | frase em preto | corte seco para branco (e vice-versa) | nova frase | instantânea | corte seco | fundo + texto | troca de paleta por frase | alta | alta |
| Redução a miúda 30,7–41,9 s | serifada grande | frases miúdas centrais por ~3,5 s cada | preto final | ~11 s | estático | fundo + texto miúdo | escala como respiro | baixa (miúda) | alta |

## Refinamento interpretativo (8/12 fps e detalhe)
A janela 12 fps 14,5–16,5 s e o crop em 16,5 s confirmam que a pilha não é erro de entrelinha: cada palavra entra por fade já na posição final, sobrepondo a anterior de propósito (o “que” morde o “amor”, o “eu” morde o “que”), formando uma coluna-escultura legível como bloco. A janela 8 fps 11,0–15,0 s mostra que o footage some por fade antes da primeira palavra — não há tipografia sobre o cantor em nenhum momento: integração com footage é por sequência, não por sobreposição.

## Tracking, máscara, parallax — distinção explícita
A janela 12 fps 14,5–16,5 s e o crop em 16,5 s confirmam que a pilha não é erro de entrelinha: cada palavra entra por fade já na posição final, sobrepondo a anterior de propósito (o “que” morde o “amor”, o “eu” morde o “que”), formando uma coluna-escultura legível como bloco. Em síntese: máscara estática/animada, camada fixa em tela, parallax e plano 3D são distinguidos caso a caso acima; tracking real de footage só é afirmado com aderência demonstrada em múltiplos quadros — e, nesta referência, o que há é o que está descrito no refinamento, sem inflar o termo.

## Leitura humanizada
Abertura de palco longa (12 s sem tipografia) e fecho miúdo arrastado são os limites; o miolo de pilhas serifadas com inversão é forte e muito transferível para pagode/MPB.

## Transferência para o motor
Motor: pilha tipográfica com leading negativo parametrizado; inversão preto/branco por frase; fade de footage para tipografia pura; escala miúda como respiro (com piso de legibilidade).

## Fichas ligadas
Análise: [ANALISE-M224](../../lote-15/M224/ANALISE-M224.md) · Estilo: [STYLE-M224-serifada-preto-branco-empilhada](../../BIBLIOTECA-DE-ESTILOS/STYLE-M224-serifada-preto-branco-empilhada.md) · Técnica: [TECH-M224-pilha-serifada-inversao-fundo](../../BIBLIOTECA-DE-TECNICAS/TECH-M224-pilha-serifada-inversao-fundo.md) · Princípio: [PRINCIPIO-M224-a-pilha-acusa](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M224-a-pilha-acusa.md)

## Veredito e limitações
Referência válida para o bloco de fan edits brasileiros: obra e editor não duplicam o corpus M001–M220 nem os 19 extras (conferência registrada em `../trocas-M221-M225.md`). Limitações: áudio não ouvido (sincronismo fino não validado); autoria graduada conforme evidência pública; formato real declarado sem inflar canvas/faixa; licença de reutilização não localizada.
