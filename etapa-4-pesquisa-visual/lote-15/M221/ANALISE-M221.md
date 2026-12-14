# M221 — “Oceano” — Djavan · fan edit de @scott.wy (scott)

Status: ANALISADA_COMPLETA · Nível de esforço: PROFUNDA · Frente brasileira do Lote 15 (M221–M225).

## Identificação e acesso
- Obra: “Oceano” — Djavan. Editor/conta: @scott.wy (scott).
- Fonte direta pública: https://www.tiktok.com/@scott.wy/video/7623055782933777672 (publicado em 2026-03-30; 1.000.000 visualizações e 245.800 curtidas nos metadados públicos baixados).
- Autoria graduada: MÉDIA-ALTA — publicação direta na conta do editor, título com #tipografia/#mpb e construção tipográfica integral coerente; sem declaração textual “editado por mim” nem assinatura legível no quadro, por isso não ALTA.
- Acesso local completo por download público sem login; download não é licença — nenhuma licença de reutilização foi localizada, e o material é tratado só como referência de estudo.
- Arquivo analisado: 1920x1080, 30 fps originais, codec hevc, 22.4 s, 672 frames decodificados, 838311 bytes, SHA-256 `6ff57ec06cb2e411f49141fb8753984ba43bfa1b066cd40a0cc3610c4051af4d`.
- Formato real do conteúdo: 16:9 cheio de conteúdo (1920×1080; cropdetect 1920×1080 em 16/20 amostras a 1 fps). Não é 9:16.

## Método e amostragem
Passagem integral muted em velocidade normal com log JSON (player HTML + Chrome/Xvfb); contato 1 fps; 4 fps cobrindo 100% em folhas de 8 s com timestamp visível; três janelas 8 fps antes/durante/depois; uma janela 12 fps de microevento; crops ampliados de detalhe tipográfico; inventário computacional frame a frame separado da inspeção visual. Áudio muted declarado: envelope é medição sem escuta e nenhum sincronismo fino com voz/letra é alegado.

- Contato 1 fps: 22 quadros gerados e inspecionados.
- 4 fps (100%): 90 quadros gerados e inspecionados.
- 8 fps: 2,5–6,5 s, 10,5–14,5 s, 18,4–22,4 s (32 quadros cada); 12 fps: 2,8–4,8 s (24 quadros); crops de detalhe em 4,0 s e 12,0 s.
- Total visual gerado e inspecionado: 234 quadros (contato + 4 + 8 + 12 fps + crops), além do inventário computacional de todos os 672 frames.
- Medição: diff mediano 0.56, p90 6.89; cortes candidatos 1; grupos diff≥10: 19; áudio RMS mediano 0.1843, silêncio 0.0% (medição, sem escuta).

## Inventário temporal (inspeção visual)
0–2,3 s close de Djavan ao microfone, “VEM ME FAZER FELIZ” empilhando palavra a palavra à esquerda; 2,5–2,9 s “PORQUE”; 3,0–6,0 s “EU TE AMO” em letras-recorte atravessando o rosto; 5,7–6,9 s corte para plano aberto do palco com a mesma frase; 7,0–10,9 s fundo azul chapado, serifada dourada “você deságua em mim / e EU”, flor rosa e silhuetas de linha; 11,1–13,2 s padrão “OCEANOOOO” outline com uma linha preenchida; 13,3–19,1 s fundo amarelo, “E ESQUEÇO QUE AMAR é QUASE UMA” em sans azul com mancha vermelha fixa; 19,2–22,4 s “DOOOOR” em bolha branca em arco, fundo virando vermelho por wipe irregular e saída lateral.

## Eventos de movimento
| Evento | Antes | Durante | Depois | Duração | Direção/easing | Camadas | Técnica provável | Legibilidade | Confiança |
|---|---|---|---|---|---|---|---|---|---|
| Empilhamento “VEM ME FAZER FELIZ” 0–2,3 s | só “VEM” | palavra nova entra abaixo a cada ~0,5 s | bloco de 4 linhas | ~2,3 s | entrada seca, sem deslocamento | footage + texto | reveal por palavra em posição fixa | alta | alta |
| “EU TE AMO” recorte 3,0–6,0 s | “PORQUE” à esquerda | letras-recorte fixas atravessam o rosto; boca/olhos se movem atrás | frase persiste no plano aberto | ~3,0 s | texto parado; movimento é do rosto/câmera | footage atrás, letras na frente | camada fixa em tela (screen-space), sem tracking | média (letras cortam o rosto) | alta |
| Padrão OCEANOOOO 11,1–13,2 s | azul com flor | linhas outline surgem e uma linha fica preenchida | padrão sai e resta uma palavra | ~2,1 s | preenchimento progressivo | fundo + padrão + palavra sólida | repetição com máscara/instância destacada | alta | alta |
| Wipe amarelo→vermelho 20,4–21,0 s | amarelo com DOOOOR | borda irregular avança da direita | vermelho integral | ~0,6 s | direita→esquerda, borda orgânica | fundo A, fundo B, palavra por cima | máscara animada irregular (não tracking) | alta | alta |

## Refinamento interpretativo (8/12 fps e detalhe)
A janela 12 fps 2,8–4,8 s e o crop ampliado em 4,0 s refinam a leitura inicial de “integração com o rosto”: as letras-recorte de “EU TE AMO” ficam fixas em coordenadas de tela enquanto o rosto se desloca atrás delas — o “E” de TE é parcialmente coberto pela bochecha num quadro e reaparece no seguinte sem a letra se mover. Isso é oclusão por z-order com camada fixa, não tracking nem máscara animada seguindo o rosto. A janela 8 fps 10,5–14,5 s confirma que o padrão OCEANOOOO entra por linhas e que só uma linha é preenchida; a de 18,4–22,4 s mostra “DOOOOR” ganhando letras (D entra depois) e o wipe de fundo com borda irregular.

## Tracking, máscara, parallax — distinção explícita
A janela 12 fps 2,8–4,8 s e o crop ampliado em 4,0 s refinam a leitura inicial de “integração com o rosto”: as letras-recorte de “EU TE AMO” ficam fixas em coordenadas de tela enquanto o rosto se desloca atrás delas — o “E” de TE é parcialmente coberto pela bochecha num quadro e reaparece no seguinte sem a letra se mover. Em síntese: máscara estática/animada, camada fixa em tela, parallax e plano 3D são distinguidos caso a caso acima; tracking real de footage só é afirmado com aderência demonstrada em múltiplos quadros — e, nesta referência, o que há é o que está descrito no refinamento, sem inflar o termo.

## Leitura humanizada
Edit de fã com direção gráfica forte: três atos de cor e uma família tipográfica por frase. O rosto atrás da letra-recorte dá profundidade barata e eficaz. Limite: depois de 13 s o fundo chapado com mancha fixa fica estático por ~6 s.

## Transferência para o motor
Motor: camada tipográfica screen-space sobre footage com z-order explícito; gerador de padrão repetido outline com instância sólida; wipe de fundo com máscara orgânica; troca de sistema tipográfico por frase como parâmetro de cena.

## Fichas ligadas
Análise: [ANALISE-M221](../../lote-15/M221/ANALISE-M221.md) · Estilo: [STYLE-M221-azul-amarelo-vermelho-letra-recortada](../../BIBLIOTECA-DE-ESTILOS/STYLE-M221-azul-amarelo-vermelho-letra-recortada.md) · Técnica: [TECH-M221-letra-recortada-fixa-rosto-atras](../../BIBLIOTECA-DE-TECNICAS/TECH-M221-letra-recortada-fixa-rosto-atras.md) · Princípio: [PRINCIPIO-M221-a-vogal-vira-padrao](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M221-a-vogal-vira-padrao.md)

## Veredito e limitações
Referência válida para o bloco de fan edits brasileiros: obra e editor não duplicam o corpus M001–M220 nem os 19 extras (conferência registrada em `../trocas-M221-M225.md`). Limitações: áudio não ouvido (sincronismo fino não validado); autoria graduada conforme evidência pública; formato real declarado sem inflar canvas/faixa; licença de reutilização não localizada.
