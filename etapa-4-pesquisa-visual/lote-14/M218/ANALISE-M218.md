# M218 — "magnetic" — flwrypjy (mograph pop de celular, uma palavra em muitos estados)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: INTERMEDIÁRIO** — fan edit internacional curto (11,5 s) de mograph feito em Alight Motion (celular), sem footage: a palavra "you" é repetida em dezenas de estados gráficos sobre fundos chapados. Sem duplicar obra/editor do corpus M001–M210/extras (conferido por grep no staging).

## Identificação e acesso
- Obra: mograph lyric edit de "Magnetic" (título "magnetic"; versos exibidos: "this time / i want you you you / like it's magnetic / super 이끌림" — artista da faixa não declarado na descrição consultada e não afirmado). **Editor/uploader: flwrypjy** — descrição declara "rm ib alteryzk" (remake/inspired by alteryzk), "first time making mograph", feito em dias, e a assinatura "made by flwrypjy" aparece no fecho (9,75–10,25 s), seguida de "rm alteryzk" (10,50–11,25 s) — **confiança de autoria: ALTA para a execução (conta + assinatura no quadro) e MÉDIA para o conceito (remake declarado de alteryzk)**.
- Fonte direta: https://www.youtube.com/watch?v=DH-OtUatk9c — cópia local de análise interna baixada sem login/conta (yt-dlp público) em 2026-12-14; publicado em 2024-04-12 (timestamp da plataforma, conferido contra a data de coleta). **Status: LOCAL_COMPLETO** (11,454 s). Vídeo protegido **não redistribuído**; evidências só em escala de análise.
- Licença: nenhuma de reutilização; faixa protegida. Download não é licença.
- Arquivo: 1440×1080 (**4:3 cheio, conteúdo preenchendo o quadro** — cropdetect 1440×1080 e inspeção visual, sem letterbox; **não é 9:16**), 30 fps, AV1+Opus, 343 frames, 674436 bytes, SHA-256 `5f0d625ec1e245df1dd395622a2c05479ed92b6631992c5ea646afaaa872c7a8`.
- Popularidade observada em 2026-12-14: 294.115 visualizações, 9.925 curtidas, 107 comentários (metadados públicos) — a maior audiência relativa do lote para um primeiro mograph declarado. Popularidade separada de qualidade.

## Método — amostragem ampliada (nova exigência do Lote 14)
Passagem integral muted em velocidade normal (log JSON abaixo) + folhas com timestamp visível: contato 1 fps (11 quadros), **4 fps cobrindo 100%** em 2 folhas (46 quadros), **8 fps em 3 janelas** (1,8–4,3 s; 4,3–6,8 s; 6,8–9,3 s — 60 quadros, antes/durante/depois) e **12 fps em microevento** (2,2–3,7 s, 18 quadros; justificativa: três trocas de estado da palavra em 1,5 s, com cortes medidos em 2,43 s e 2,87 s). FPS original 30; intervalos 1 s / 0,25 s / 0,125 s / ≈0,083 s. **Total gerado e inspecionado: 135 thumbs** (+ capturas). Inventário computacional dos 343 frames é medição separada.

## Inventário temporal (observado/medido)
- Diff mediano 1,27 com p90 7,89 (baixo: fundos chapados e repousos); 14 grupos diff ≥ 10 e 2 cortes candidatos no limiar alto (119,69; em 2,43 s e 2,87 s — exatamente as trocas de estado do microevento). Luma médio 183,1 (o mais claro do lote), saturação 37,1%. Áudio: RMS mediano 0,286, silêncio 0,9%, 20 onsets pelo limiar adotado, sem escuta.
1. **0–1,2 s — círculo e "THIS TIME".** Fundo rosa, círculo mais claro cresce do centro com "THIS" inclinado dentro (0,25–0,50 s) e "TIME" entra embaixo (0,75–1,00 s); estrelinhas ao redor. Gancho imediato: palavra + forma em <0,5 s.
2. **1,2–2,4 s — "i WANT".** O ponto do "i" é um círculo vazado que desce e se encaixa (1,25–1,50 s); "WANT" amarelo entra da direita com o círculo rolando para o fim da palavra (1,75–1,93 s a 8 fps); fundo vira amarelo e as letras de "YOU" caem separadas, com fantasmas translúcidos atrás (2,05–2,37 s).
3. **2,4–4,2 s — "YOU" em três estados (8 fps + 12 fps).** Corte para fundo preto com "YOU" gigante rosa de extrusão amarela, inclinado e cortado pelas bordas (2,45–2,80 s, quase estático com micro-balanço); corte para três colunas rosa com Y / losango / U brancos — o O vira losango vazado (2,87–3,20 s, letras assentando com leve rotação); corte para padrão diagonal azul-marinho de "YOU" repetido cobrindo a tela, deslizando devagar (3,28–3,67 s); faixa rosa diagonal varre e deixa um "YOU" miúdo embaixo (3,80–4,05 s).
4. **4,2–5,7 s — "LIKE ITS MAGNETIC" (8 fps).** "LIKE" entra inclinado da esquerda (4,17–4,30 s), "ITS" desce embaixo (4,42 s) e "MAGNETIC" se monta sílaba a sílaba embaixo, menor (MAG 4,67 s → MAGNE 4,92 s → MAGNETIC 5,42 s), com confetes triangulares caindo; o bloco inteiro deriva devagar para a direita durante a montagem — legibilidade alta em repouso.
5. **5,7–7,2 s — "YOU" muda de fonte e de fundo (8 fps).** A mesma palavra, miúda e centrada, troca de fundo chapado e de desenho a cada ~0,25 s: lilás, azul com O-losango, bege, azul-marinho, azul-claro, vermelho com serifada, verde-azulado (5,67–7,05 s) — catálogo de estados em ritmo de troca de carta.
6. **7,2–9,7 s — enxame e "SUPER".** Muitos "YOU" rosa de tamanhos e focos diferentes flutuam sobre creme, um "you" vermelho miúdo e nítido no centro (7,17–7,92 s) — profundidade por blur/escala; depois "SUPER" rosa entra e o hangul 이끌림 se monta embaixo com fade (8,05–8,68 s), repouso até 9,50 s.
7. **9,7–11,5 s — assinatura.** Fundo rosa chapado com "made by flwrypjy" miúdo no centro (9,75–10,25 s) e depois "rm alteryzk" (10,50–11,25 s); preto final breve. Fecho de ~1,8 s para um edit de 11,5 s — proporção alta, registrada como defeito.

## Análise de movimento por evento
- **Montagem por sílaba (4,17–5,42 s):** cada bloco entra com translação curta + assentamento inclinado; o bloco deriva para a direita enquanto cresce — easing de saída suave (confiança alta a 8 fps: deslocamentos decrescentes entre quadros). Camadas: fundo / confete / texto com sombra deslocada.
- **Três estados de "YOU" (2,45–3,67 s):** **refinamento 12 fps** — a 4 fps os três estados pareciam um único plano animado; a 12 fps são três planos com corte seco (2,43 s e 2,87 s, conferindo com os cortes medidos) e, dentro de cada um, movimento mínimo (balanço, assentamento, deslize do padrão). A energia vem da troca de estado, não do movimento interno — técnica de catálogo, não de animação contínua.
- **Catálogo de fontes (5,67–7,05 s):** troca seca de fundo+desenho a cada ~0,25 s mantendo posição/escala da palavra — o olho lê a variação porque o resto não muda.
- **Enxame (7,17–7,92 s):** instâncias da palavra em escalas/focos distintos derivando em direções diferentes; o único nítido e vermelho ancora o centro — profundidade sem câmera 3D declarada (hipótese: escala+blur por camada, confiança média).
- **Máscara/tracking/oclusão:** não há footage nem máscara sobre imagem; a única oclusão é o corte das letras gigantes pelas bordas do quadro (2,45 s) e a faixa diagonal que varre o padrão (3,80 s). Declarado sem inflar.

## Técnica/visual
- **Uma palavra, muitos estados:** o edit inteiro é variação gráfica sobre "you" — extrusão 3D, losango no lugar do O, padrão repetido, enxame, catálogo de fontes.
- **Fundo chapado como capítulo:** cada troca de cor de fundo é um capítulo; nenhum cenário, nenhuma foto.
- **Sombra deslocada e inclinação** como assinatura pop consistente em todos os estados.
- **Feito no celular** (Alight Motion declarado): prova de que a gramática é de camadas 2D simples, não de software pesado.

## Leitura humanizada
Sensação de adesivo animado: fofo, direto, impossível não ler. Momento memorável: o O virando losango nas colunas rosa (2,9 s). Defeitos: conceito é remake declarado; fecho de assinatura longo demais; depois do enxame, "SUPER" repete a montagem já vista sem novidade.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M218-uma-palavra-muitos-estados](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M218-uma-palavra-muitos-estados.md). Style: [STYLE-M218-rosa-pop-fundo-chapado](../../BIBLIOTECA-DE-ESTILOS/STYLE-M218-rosa-pop-fundo-chapado.md). Técnica: [TECH-M218-troca-de-estado-da-palavra](../../BIBLIOTECA-DE-TECNICAS/TECH-M218-troca-de-estado-da-palavra.md). Ideia original: palavra-chave de um refrão MPB repetida em estados gráficos desenhados pelo motor sobre fundos chapados verticais — cada repetição da letra é um estado novo, sem copiar fontes, cores ou ordem desta obra.

## Veredito
**ANALISADA_COMPLETA** (fan edit internacional, mograph pop). Limitações: remake declarado (conceito de alteryzk); proporção 4:3 declarada (não 9:16); sem escuta.

## Registro da passagem integral
Reprodução visual real em janela do Chrome sobre display virtual Xvfb (:218), velocidade normal (`playbackRate=1`), áudio `muted` (sem escuta alegada), sem seek: início 2026-12-14T16:47:53.028Z, fim 2026-12-14T16:48:04.945Z, duração reportada 11.454 s, posição final 11.454 s, `ended=true`, 11 amostras de posição, eventos: play@0.0s, playing@0.0s, pause@11.5s, ended@11.5s. Sem waiting/seek/pausa do operador. Log bruto: `log-reproducao-integral-M218.json`; player: `player-passagem-integral-M218.html`; capturas: `evidencias/M218/capturas-passagem-integral-M218.jpg`. Inspeção ampliada: contato 1 fps (11), folhas 4 fps integrais (46), janelas 8 fps 1,8–4,3/4,3–6,8/6,8–9,3 s (60), micro 12 fps 2,2–3,7 s (18) — 135 thumbs inspecionados em `~/workspace/motor-validacao/etapa-4-lote14/evidencias/M218/`.
