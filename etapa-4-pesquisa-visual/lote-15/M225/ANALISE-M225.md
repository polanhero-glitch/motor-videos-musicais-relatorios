# M225 — “Jesus Chorou” — Racionais MC’s · fan edit de @thiago_bleckiin (Thiago; assinatura “Bleckiin” no quadro)

Status: ANALISADA_COMPLETA · Nível de esforço: PROFUNDA · Frente brasileira do Lote 15 (M221–M225).

## Identificação e acesso
- Obra: “Jesus Chorou” — Racionais MC’s. Editor/conta: @thiago_bleckiin (Thiago; assinatura “Bleckiin” no quadro).
- Fonte direta pública: https://www.instagram.com/reel/Dd1QZT1Rb4X/ (publicado em 2026-09-28; 10 curtidas nos metadados públicos baixados; visualizações não expostas).
- Autoria graduada: ALTA — descrição declara “#aftereffectsedit #tipografia” e a assinatura “Bleckiin” aparece no quadro durante todo o vídeo; fonte direta na conta do editor.
- Acesso local completo por download público sem login; download não é licença — nenhuma licença de reutilização foi localizada, e o material é tratado só como referência de estudo.
- Arquivo analisado: 720x720, 30 fps originais, codec h264, 44.4 s, 1332 frames decodificados, 5692635 bytes, SHA-256 `71de71905cc1d0fced401576a7774132140e96d74a4ad6d41273fb372e0931fe`.
- Formato real do conteúdo: canvas 1:1 (720×720) com faixa de conteúdo ~4:3 (720×~540, linhas ativas ~90–628 medidas em amostras); não é 9:16 nem 1:1 de conteúdo.

## Método e amostragem
Passagem integral muted em velocidade normal com log JSON (player HTML + Chrome/Xvfb); contato 1 fps; 4 fps cobrindo 100% em folhas de 8 s com timestamp visível; três janelas 8 fps antes/durante/depois; uma janela 12 fps de microevento; crops ampliados de detalhe tipográfico; inventário computacional frame a frame separado da inspeção visual. Áudio muted declarado: envelope é medição sem escuta e nenhum sincronismo fino com voz/letra é alegado.

- Contato 1 fps: 44 quadros gerados e inspecionados.
- 4 fps (100%): 178 quadros gerados e inspecionados.
- 8 fps: 4,0–8,0 s, 12,0–16,0 s, 24,0–28,0 s (32 quadros cada); 12 fps: 5,5–7,5 s (24 quadros); crops de detalhe em 6,5 s e 15,0 s.
- Total visual gerado e inspecionado: 344 quadros (contato + 4 + 8 + 12 fps + crops), além do inventário computacional de todos os 1332 frames.
- Medição: diff mediano 6.44, p90 14.77; cortes candidatos 3; grupos diff≥10: 52; áudio RMS mediano 0.1181, silêncio 1.6% (medição, sem escuta).

## Inventário temporal (inspeção visual)
0–4,0 s leões ciano/laranja em cena 3D com luz e néon; 4,1–5,9 s fumaça, “PISCA SÓ / NO CINZA ESCURO” condensada; 6,0–7,0 s a frase vira esfera que encolhe e sai girando sobre nuvens; 7,1–12,4 s nuvens P&B, palavras com deformação (“chuva”, “lá fora”, “e aumenta o ritmo”, “sozinho eu sou agora o meu inimigo íntimo”); 12,5–13,8 s deformação líquida cromática virando “lembranças más vem” em néon; 13,9–18,6 s Fusca e personagem, frase em perspectiva parcialmente ocluída, placa “me ajude”, arma sobre o teto; 18,7–24,0 s fundo orgânico P&B, palavras com glow e reflexo (“ACREDITO”, “GOSTO”, “ADMIRO”, “BRIGAVA POR JUSTIÇA E PAZ”, “LEVOU TIRO”); 24,1–33,1 s cartas 3D com ícones girando em profundidade; 33,2–40,7 s placa entre os leões com texto distorcido em sequência rápida; 40,8–44,4 s preto, “Jesus chorou” serifada com glow crescente e assinatura.

## Eventos de movimento
| Evento | Antes | Durante | Depois | Duração | Direção/easing | Camadas | Técnica provável | Legibilidade | Confiança |
|---|---|---|---|---|---|---|---|---|---|
| Esfera tipográfica 6,0–7,0 s | frase plana na fumaça | plano curva em esfera, encolhe e gira para baixo-direita | some nas nuvens | ~1,0 s | encolhimento + rotação, ease-in | nuvens + esfera-texto | deformação esférica de camada (não tracking) | média→baixa | alta |
| Frase ocluída no Fusca 14,0–17,4 s | cena do Fusca sem frase | frase em perspectiva avança com a câmera; cabeça oculta o início | frase sai do quadro | ~3,4 s | push-in de câmera virtual | cena 3D + texto em plano 3D + personagem na frente | camada 3D com oclusão por objeto; aderência de câmera, sem prova de tracking de footage | média | alta |
| Cartas de ícones 24,1–33,1 s | “LEVOU TIRO” | cartas giram em Y, avançam e recuam em profundidade | última carta vira para os leões | ~9,0 s | rotação 3D contínua | fundo + cartas em profundidades | planos 3D com verso ornamental | n/a | alta |
| Placa entre leões 33,2–40,7 s | cartas | placa em perspectiva com palavras distorcidas trocando rápido | preto | ~7,5 s | troca seca com deformação | leões + placa + texto | texto em plano 3D com displacement | baixa-média | alta |

## Refinamento interpretativo (8/12 fps e detalhe)
A janela 12 fps 5,5–7,5 s confirma a esfera: o plano da frase curva progressivamente (bordas dobram antes do centro) e encolhe girando — deformação de camada, não máscara. A janela 8 fps 12,0–16,0 s e o crop em 15,0 s refinam o trecho do Fusca: a frase “MOMENTOS BONS VAI” está num plano inclinado em perspectiva, o início é ocluído pela cabeça da personagem e a aderência acompanha o avanço da câmera virtual. Isso prova oclusão + plano 3D; não prova tracking de footage real, porque a cena é renderizada/3D e a câmera é virtual. A janela 24,0–28,0 s mostra as cartas com verso ornamental ao girar: planos 3D de dupla face.

## Tracking, máscara, parallax — distinção explícita
A janela 12 fps 5,5–7,5 s confirma a esfera: o plano da frase curva progressivamente (bordas dobram antes do centro) e encolhe girando — deformação de camada, não máscara. Em síntese: máscara estática/animada, camada fixa em tela, parallax e plano 3D são distinguidos caso a caso acima; tracking real de footage só é afirmado com aderência demonstrada em múltiplos quadros — e, nesta referência, o que há é o que está descrito no refinamento, sem inflar o termo.

## Leitura humanizada
A referência mais densa tecnicamente do lote: texto-objeto em 3D, oclusão real por personagem, deformação líquida e cartas em profundidade. Limites: faixa 4:3 em canvas quadrado e legibilidade baixa na placa final.

## Transferência para o motor
Motor: texto como plano 3D com perspectiva e oclusão por objetos; deformação esférica/líquida de camada; cartas de dupla face em profundidade; glow+reflexo como estado da palavra.

## Fichas ligadas
Análise: [ANALISE-M225](../../lote-15/M225/ANALISE-M225.md) · Estilo: [STYLE-M225-leoes-placa-3d-cartas-icones](../../BIBLIOTECA-DE-ESTILOS/STYLE-M225-leoes-placa-3d-cartas-icones.md) · Técnica: [TECH-M225-texto-plano-3d-oclusao-camera](../../BIBLIOTECA-DE-TECNICAS/TECH-M225-texto-plano-3d-oclusao-camera.md) · Princípio: [PRINCIPIO-M225-a-palavra-e-objeto-da-cena](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M225-a-palavra-e-objeto-da-cena.md)

## Veredito e limitações
Referência válida para o bloco de fan edits brasileiros: obra e editor não duplicam o corpus M001–M220 nem os 19 extras (conferência registrada em `../trocas-M221-M225.md`). Limitações: áudio não ouvido (sincronismo fino não validado); autoria graduada conforme evidência pública; formato real declarado sem inflar canvas/faixa; licença de reutilização não localizada.
