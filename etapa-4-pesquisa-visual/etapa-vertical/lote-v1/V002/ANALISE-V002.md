# V002 — "Mais Ninguém" (Banda do Mar) — @riusto (lyric manuscrito em papel rasgado)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: MÉDIO** — lyric físico/manuscrito vertical (25,52 s). Sem duplicar obra/editor do corpus M001–M250 nem dos 19 extras (grep em 2026-12-14, sem ocorrências).

## Identificação e acesso
- Obra: "Mais Ninguém" — Banda do Mar (MPB contemporânea), declarada na legenda com `#mpbbrasil`. **Editor/uploader: RIUSTO (@riusto)** — marca `@RIUSTO` visível na parte inferior dos quadros e catálogo consistente de lyric em papel do mesmo criador. **Confiança de autoria: ALTA para a edição/manuscrito**.
- Fonte direta: https://www.instagram.com/reel/De2c4jYgIoc/ — cópia local baixada sem login em 2026-12-14; publicado em 2026-10-23 (`upload_date 20261023`, ano conferido). **Status: LOCAL_COMPLETO**. Uma republicação posterior no Facebook não foi usada como fonte. Vídeo protegido **não redistribuído**.
- Licença: nenhuma de reutilização demonstrada.
- Arquivo: 720×1280 (**9:16**), 30 fps, VP9, 764 frames, SHA-256 `a12b5a41a9a0cade95276e60693bdd7fb6ba677e1a3856565a3a734f2196dd48`.
- **Vertical (medição):** área ativa (25 amostras) altura 100% em todas, cropdetect `720:1280:0:0` em 23 amostras; ex. 0,5 s ativo 99,8%. **FRACO, sem inflar**: a medição é inflada pelo fundo claro liso — ela prova ausência de letterbox, não força compositiva. Visualmente o papel/texto principal fica no centro/meio-inferior; só na segunda metade os rabiscos (corações, notas, hashtags desenhadas) se espalham mais pela altura. Não é faixa com preto nem crop; é composição concebida para a coluna, porém concentrada. Inclusão justificada como lyric manuscrito físico de MPB, técnica rara na frente.
- Popularidade observada em 2026-12-14: 3 curtidas e 5 comentários nos metadados baixados (visualizações não expostas); um resultado de busca externo indicava números maiores — divergência registrada, valendo só os metadados baixados. Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted (ended=true) + contato 1 fps (25), **4 fps 100%** (102), **8 fps em 3 janelas** (0–2 s; 10–12 s; 20–22 s — 48) e **12 fps** (3–4,5 s, 18). **Total: 195 thumbs** (+ capturas e 2 crops). Sem escuta; sincronismo fino não alegado; amostragem não é frame a frame.

## Inventário temporal (observado/medido)
- Diff mediano 0,47 (plano quase parado entre trocas), p90 15,46; 3 cortes candidatos (3,40 s; 20,87 s; 24,93 s) e 43 grupos diff ≥ 10 — o movimento é o papel pulsando/escalando e deslizando, não cortes. Áudio (medição): RMS mediano 0,156, silêncio 0,8%, 4 onsets.
1. **0–3,4 s — fundo azul-claro.** Papel rasgado com "Mesmo que não venha" pulsa de escala; aos ~1,6 s troca para "MAIS! NINGUÉM".
2. **3,4–9,8 s — fundo creme.** Corte de fundo aos 3,40 s; "Ficamos só Eu e Você", "Fazemos a festa" e "Somos do mundo" em papéis que crescem e encolhem como respiração.
3. **9,8–14,8 s — papel maior, rabiscos nascem.** "Sempre fomos bons de conversar" ocupa mais largura com sombra serrilhada; depois "eu só espero", "que não venha" e "MAIS NINGUÉM" cercados de corações/notas desenhados.
4. **14,8–20,9 s — intimidade possessiva.** "Ai, eu tenho você", "só pra mim", "Roubo teu sono" e "quero teu tudo", papéis deslizando para as bordas.
5. **20,9–25,5 s — dois papéis.** "se mais alguém vier" entra pela direita e "Não vou notar" pousa ao lado; a dupla segura até o fim, com os rabiscos ocupando topo e base.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Troca de fundo | 3,33 s papel no azul | 3,40–3,50 s corte para creme | 3,58 s "Ficamos só Eu e Você" |
| Entrada dos rabiscos | 11,75 s papel sozinho | 12,00–12,25 s corações/notas ao redor | 14,00 s "MAIS NINGUÉM" cercado |
| Dupla final | 21,50 s um papel | 21,75–22,75 s segundo papel entra | 23,00 s "Não vou notar" ao lado |

## Refinamento 8/12 fps + crops
8 fps confirma pulso de escala contínuo do papel (cresce/encolhe sem corte) e deslizamentos laterais nas trocas de verso. **12 fps 3–4,5 s** isola o corte seco de fundo azul→creme entre 3,33–3,50 s. Crops 6,0 s (textura do papel amassado, tinta, sombra, marca @RIUSTO) e 22,0 s (papel cortado pela borda esquerda, rabiscos à direita).

## Tracking / composição
Sem tracking: o papel é objeto físico/fotografado animado em screen-space (escala/posição), com sombra própria que acompanha o objeto — parenting objeto–sombra, sem máscara demonstrada além do recorte do papel. Z-order: rabiscos no fundo, papel à frente, marca por cima. Método exato (foto animada vs. render) indeterminado.

## Leitura humanizada
Sensação de bilhete de amor amassado achado no bolso: a letra vira objeto íntimo, e o pulso de escala faz o papel "respirar" com a canção. Gancho discreto — quem fica é pela textura, não por impacto. Momento memorável: os dois papéis lado a lado no fim, como conversa. Defeitos: centro concentrado com topo/base vazios na primeira metade, legibilidade irregular da caligrafia e repetição do mesmo gesto de pulso.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V002-verso-objeto-intimo](../../principios/PRINCIPIO-V002-verso-objeto-intimo.md). Style: [STYLE-V002-lyric-manuscrito-papel-rasgado](../../estilos/STYLE-V002-lyric-manuscrito-papel-rasgado.md). Técnica: [TECH-V002-troca-papel-zoom-rabiscos](../../tecnicas/TECH-V002-troca-papel-zoom-rabiscos.md). Ideia original: lyric vertical com versos em objetos físicos fotografados (papel, tecido, parede) que pulsam e se acumulam pela altura em constelação, sem copiar obra, caligrafia ou conta. O motor precisa de: textura com sombra coerente, pulso de escala ancorado, entrada lateral de cartões e camada de rabiscos que cresce com a música.

## Veredito
**ANALISADA_COMPLETA** (lyric manuscrito, vertical FRACO justificado). Limitações: sem escuta; popularidade divergente registrada.

## Registro da passagem integral
Chrome/Xvfb (:91, 8911), muted, velocidade normal — `log-reproducao-integral-V002.json` (ended=true); capturas em `~/workspace/motor-validacao/etapa-vertical-v1/evidencias/V002/capturas-passagem-integral-V002.jpg`. Inspeção: 25 + 102 + 48 + 18 + 2 = 195 thumbs.
