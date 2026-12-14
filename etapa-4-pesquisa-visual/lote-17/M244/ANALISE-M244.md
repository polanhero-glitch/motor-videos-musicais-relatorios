# M244 — “Vive” — Djavan · fan edit de SRpandaXY

Status: ANALISADA_COMPLETA · Nível de esforço: PROFUNDA · Frente brasileira do Lote 17 (M241–M245).

## Identificação e acesso
- Obra: “Vive” — Djavan. Editor/conta: SRpandaXY.
- Fonte direta pública: https://www.youtube.com/watch?v=mzoN_SCL5EQ (publicado em 2025-04-22; 235 visualizações e 8 curtidas nos metadados públicos baixados).
- Autoria graduada: ALTA — publicação direta no canal do editor, descrição declara “Editor Sony Vegas Pro 22” com #mpb/#edit/#djavan e assinatura “SRPANDAXY” no quadro durante toda a peça.
- Acesso local completo por download público sem login; download não é licença — nenhuma licença de reutilização foi localizada, e o material é tratado só como referência de estudo.
- Arquivo analisado: 1002x720, 29.97 fps originais, codec h264, 45.279 s, 1357 frames decodificados, 9691876 bytes, SHA-256 `36d2fd507f386393ce13b9d53cf0121a2f090422499ff81b148034d0c59c9e3b`.
- Formato real do conteúdo: ~1,39:1 cheio (1002×720; área ativa 100% da altura e ~97% da largura, com vinheta de TV antiga nas bordas; cauda escura após ~40 s declarada) — não é 9:16.

## Método e amostragem
Passagem integral muted em velocidade normal com log JSON (player HTML + Chrome/Xvfb, ended=true); contato 1 fps; 4 fps cobrindo 100% em folhas de 8 s com timestamp visível; três janelas 8 fps antes/durante/depois; uma janela 12 fps de microevento; crops ampliados de detalhe tipográfico; inventário computacional frame a frame separado da inspeção visual. Áudio muted declarado: envelope é medição sem escuta e nenhum sincronismo fino com voz/letra é alegado.

- Contato 1 fps: 45 quadros gerados e inspecionados.
- 4 fps (100%): 181 quadros gerados e inspecionados.
- 8 fps: 7,0–11,0 s, 12,0–16,0 s, 27,0–31,0 s (32 quadros cada); 12 fps: 12,0–14,0 s (24 quadros); crops de detalhe em 13,50 s e 28,50 s.
- Total visual gerado e inspecionado: 348 quadros (contato + 4 + 8 + 12 fps + crops), além do inventário computacional de todos os 1357 frames.
- Medição: diff mediano 8.78, p90 27.55; cortes candidatos 7; grupos diff≥10: 77; áudio RMS mediano 0.1343, silêncio 3.5% (medição, sem escuta).

## Inventário temporal (inspeção visual)
0–6 s anime romântico com vinheta CRT (casal, família), assinatura no rodapé; 6–14 s azul estrelado/submerso, frase miúda (“Meu amor”, “Do seu jeito é muita”) e “DOR” montando letra a letra sobre silhueta; 14–24 s olhos em close, silhuetas em campo de flores/partículas, “Deixa o tempo resolver”; 24–27 s casal sorrindo e personagem de vermelho gesticulando; 27–30 s rosto vermelho à luz de velas com “VIVE” montando letra a letra sobre a boca, zoom até a boca encher o quadro; 30–40 s repetição em P&B dos motivos (casal, família, silhuetas) com a frase; 40–45,3 s escurecimento.

## Eventos de movimento
| Evento | Antes | Durante | Depois | Duração | Direção/easing | Camadas | Técnica provável | Legibilidade | Confiança |
|---|---|---|---|---|---|---|---|---|---|
| “DOR” letra a letra 12,2–13,8 s | silhueta azul | letras entram uma a uma no centro, faíscas ao redor, fundo submerso em movimento | “DOR” completo sobre a silhueta | ~1,6 s | reveal por caractere, posição fixa | footage de anime + texto + faíscas | reveal em screen-space sobre footage móvel; texto não acompanha a silhueta | alta | alta |
| “VIVE” sobre a boca + zoom 27,0–29,6 s | rosto vermelho | “VIVE” monta letra a letra sobre a boca enquanto a câmera virtual aproxima até a boca dominar | zoom extremo e corte para preto | ~2,6 s | zoom-in contínuo | footage + texto | escala keyframed do conjunto (câmera virtual); texto escala junto, sem tracking de boca | alta | alta |
| Repetição em P&B 30,0–40,0 s | motivos coloridos | mesmos planos voltam dessaturados com a frase | fecho em P&B | ~10,0 s | cortes | footage + texto | repetição com grade de cor | média (texto miúdo) | alta |

## Refinamento interpretativo (8/12 fps e detalhe)
A janela 12 fps 12,0–14,0 s mostra “DOR” montando em posição fixa enquanto o fundo submerso e a silhueta se movem atrás: o texto não adere à silhueta — é screen-space sobre footage móvel, o oposto de tracking. A folha 8 fps 27–31 s mostra “VIVE” escalando junto com o zoom do plano inteiro, sem correção de posição sobre a boca.

## Tracking, máscara, parallax — distinção explícita
Sem tracking real: texto fixo/escalando com o plano sobre footage de anime móvel, vinheta CRT e faíscas como camadas. Aderência a objeto móvel não ocorre; método declarado é só o software (Sony Vegas Pro 22, na descrição). Em síntese: máscara, camada fixa em tela, parallax e plano 3D são distinguidos caso a caso acima; tracking real de footage só é afirmado com aderência demonstrada em múltiplos quadros a objeto/região de filmagem que se move — e, nesta referência, isso não ocorre.

## Leitura humanizada
MPB × anime de vinheta CRT: a letra é miúda e íntima, e os dois momentos grandes são palavras únicas montando letra a letra (“DOR”, “VIVE”). A repetição em P&B fecha como memória.

## Transferência para o motor
Motor: vinheta CRT/scanlines como grade; palavra única montando por caractere sobre footage; zoom de conjunto com texto solidário; repetição dessaturada como fecho.

## Fichas ligadas
Análise: [ANALISE-M244](../../lote-17/M244/ANALISE-M244.md) · Estilo: [STYLE-M244-azul-submerso-vinheta-crt](../../BIBLIOTECA-DE-ESTILOS/STYLE-M244-azul-submerso-vinheta-crt.md) · Técnica: [TECH-M244-palavra-letra-a-letra-sobre-footage](../../BIBLIOTECA-DE-TECNICAS/TECH-M244-palavra-letra-a-letra-sobre-footage.md) · Princípio: [PRINCIPIO-M244-a-palavra-unica-como-refrao](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M244-a-palavra-unica-como-refrao.md)

## Veredito e limitações
Referência válida para o bloco de fan edits brasileiros: obra e editor conferidos contra o corpus M001–M240 e os 19 extras (conferência registrada em `../trocas-M241-M245.md`). Limitações: áudio não ouvido (sincronismo fino não validado); autoria graduada conforme evidência pública; formato real declarado sem inflar canvas/faixa; licença de reutilização não localizada.
