# M222 — “Minha mãe” — Gal Costa · fan edit de @idkbutmitski

Status: ANALISADA_COMPLETA · Nível de esforço: PROFUNDA · Frente brasileira do Lote 15 (M221–M225).

## Identificação e acesso
- Obra: “Minha mãe” — Gal Costa. Editor/conta: @idkbutmitski.
- Fonte direta pública: https://www.tiktok.com/@idkbutmitski/video/7604612663024389394 (publicado em 2026-02-08; 365.100 visualizações e 76.800 curtidas nos metadados públicos baixados).
- Autoria graduada: MÉDIA — publicação direta na conta com #tipografia/#mpb; a legenda menciona “@𝘐saac” sem papel declarado (dedicatória, crédito ou colaboração não confirmáveis publicamente), por isso a autoria não sobe para MÉDIA-ALTA.
- Acesso local completo por download público sem login; download não é licença — nenhuma licença de reutilização foi localizada, e o material é tratado só como referência de estudo.
- Arquivo analisado: 1440x1080, 60 fps originais, codec hevc, 21.583 s, 1295 frames decodificados, 4330478 bytes, SHA-256 `2caf8c9d39d2c78edf0202980f915edd59ac5c0f31464777f1ac3d7b298a2b7e`.
- Formato real do conteúdo: 4:3 cheio de conteúdo (1440×1080; cropdetect 1440×1080 em 20/20 amostras). Não é 9:16.

## Método e amostragem
Passagem integral muted em velocidade normal com log JSON (player HTML + Chrome/Xvfb); contato 1 fps; 4 fps cobrindo 100% em folhas de 8 s com timestamp visível; três janelas 8 fps antes/durante/depois; uma janela 12 fps de microevento; crops ampliados de detalhe tipográfico; inventário computacional frame a frame separado da inspeção visual. Áudio muted declarado: envelope é medição sem escuta e nenhum sincronismo fino com voz/letra é alegado.

- Contato 1 fps: 22 quadros gerados e inspecionados.
- 4 fps (100%): 86 quadros gerados e inspecionados.
- 8 fps: 0,0–4,0 s, 8,5–12,5 s, 13,5–17,5 s (32 quadros cada); 12 fps: 1,5–3,5 s (24 quadros); crop de detalhe em 3,5 s.
- Total visual gerado e inspecionado: 229 quadros (contato + 4 + 8 + 12 fps + crops), além do inventário computacional de todos os 1295 frames.
- Medição: diff mediano 0.26, p90 5.9; cortes candidatos 7; grupos diff≥10: 33; áudio RMS mediano 0.0698, silêncio 0.5% (medição, sem escuta).

## Inventário temporal (inspeção visual)
0–1,7 s olho que vira galáxia em espiral (zoom/rodopio); 1,8–4,4 s mão contra a luz com girassol, “Pois tudo que é AMOR” em recortes de papel pautado acumulando; 4,5–5,6 s preto; 5,7–9,0 s colagem mar/vinil/casal ao pôr do sol, “parece com VOCÊ”; 9,1–13,6 s colagem de mãos/casal/torrada com “Pense” em estrela amarela e “lembre” manuscrito alternando caixa; 13,7–14,1 s preto; 14,2–19,9 s silhuetas correndo na praia, “NUNCA VOU TE ESQUECER.” condensada fixa com fade final; 20,0–21,6 s estrela de 8 pontas trocando de cor (verde, amarelo, azul, rosa, laranja).

## Eventos de movimento
| Evento | Antes | Durante | Depois | Duração | Direção/easing | Camadas | Técnica provável | Legibilidade | Confiança |
|---|---|---|---|---|---|---|---|---|---|
| Olho→galáxia 0–1,7 s | íris em close | espiral gira e encolhe para o centro | corte para a mão | ~1,7 s | rotação + zoom-out | footage único com efeito | zoom/rodopio sobre imagem (não tracking) | n/a | média |
| Acúmulo “Pois tudo que é AMOR” 1,8–4,4 s | só “Pois” | linhas de recorte entram palavra a palavra | bloco completo sobre a mão | ~2,6 s | entrada seca por palavra | footage + 3 linhas de recorte | reveal por palavra, camada fixa | alta | alta |
| Flicker “lembre/LEMBRE” 11,0–13,6 s | colagem sem a palavra | manuscrita alterna caixa a cada ~0,25 s | some no corte para preto | ~2,6 s | alternância seca | colagem + texto | troca de estado da palavra (2 estados) | média | alta |
| Estrela final 20,0–21,6 s | praia com fade | estrela troca de cor 5 vezes | fim | ~1,6 s | troca seca de cor | fundo preto + forma | forma vetorial com paleta rotativa | n/a | alta |

## Refinamento interpretativo (8/12 fps e detalhe)
A janela 12 fps 1,5–3,5 s mostra que o olho-galáxia é um rodopio contínuo (a espiral gira e encolhe sem corte) e que “AMOR” entra inteiro em ~3,08 s, não letra a letra. O crop em 3,5 s confirma o material: recortes de papel pautado amassado com sombra projetada, letras de fontes distintas por palavra. A janela 8 fps 13,5–17,5 s confirma que “NUNCA VOU TE ESQUECER.” é camada fixa em tela sobre as silhuetas correndo — as pernas passam atrás/na frente sem a frase acompanhar ninguém: oclusão por z-order, sem tracking.

## Tracking, máscara, parallax — distinção explícita
A janela 12 fps 1,5–3,5 s mostra que o olho-galáxia é um rodopio contínuo (a espiral gira e encolhe sem corte) e que “AMOR” entra inteiro em ~3,08 s, não letra a letra. Em síntese: máscara estática/animada, camada fixa em tela, parallax e plano 3D são distinguidos caso a caso acima; tracking real de footage só é afirmado com aderência demonstrada em múltiplos quadros — e, nesta referência, o que há é o que está descrito no refinamento, sem inflar o termo.

## Leitura humanizada
Colagem afetiva coerente, com a tipografia-recorte como assinatura. O trecho da praia é o mais fraco (frase fixa longa), mas o conjunto sustenta a referência MPB.

## Transferência para o motor
Motor: textura de papel pautado por glifo; colagem multicamada com objetos afetivos; flicker de caixa como estado da palavra; forma-assinatura final com troca de cor.

## Fichas ligadas
Análise: [ANALISE-M222](../../lote-15/M222/ANALISE-M222.md) · Estilo: [STYLE-M222-colagem-afetiva-papel-pautado](../../BIBLIOTECA-DE-ESTILOS/STYLE-M222-colagem-afetiva-papel-pautado.md) · Técnica: [TECH-M222-recorte-papel-pautado-colagem-camadas](../../BIBLIOTECA-DE-TECNICAS/TECH-M222-recorte-papel-pautado-colagem-camadas.md) · Princípio: [PRINCIPIO-M222-o-objeto-que-lembra](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M222-o-objeto-que-lembra.md)

## Veredito e limitações
Referência válida para o bloco de fan edits brasileiros: obra e editor não duplicam o corpus M001–M220 nem os 19 extras (conferência registrada em `../trocas-M221-M225.md`). Limitações: áudio não ouvido (sincronismo fino não validado); autoria graduada conforme evidência pública; formato real declarado sem inflar canvas/faixa; licença de reutilização não localizada.
