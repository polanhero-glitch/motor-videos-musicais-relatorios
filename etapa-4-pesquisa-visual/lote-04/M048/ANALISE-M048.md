# M048 — Björk, "Hyperballad" (videoclipe, 1996) — o rosto como tela de projeção

**Status: ANALISADA_COMPLETA**.

## Identificação e acesso
- Obra: videoclipe de "Hyperballad", de Björk — máscaras, partículas e sobreposição: o rosto e o corpo deitados recebem projeções de montanhas, cidade, constelações e um segundo rosto que atravessa o primeiro. É a referência de corpo-tela e profundidade por camadas deste recorte. O ano 1996 é o do lançamento conhecido da obra; os metadados do item não declaram data — registrado como contexto, não como dado da fonte.
- Fonte direta: https://archive.org/details/bjork-hyperballad-official-4-k-video — derivativo MP4 baixado do download oferecido pelo archive.org em 2026-12-13 (24.395.811 bytes, confere com os metadados do item). O item também oferece o arquivo MKV original dito 4K (326.547.026 bytes), não baixado; a análise vale para o derivativo 854×480, mesma duração.
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 240,68 s). Data de consulta: 2026-12-13.
- Licença/origem: metadados sem licença nem criador declarados; obra protegida, análise interna apenas, não redistribuída; evidências só contato sheets reduzidas. Download oferecido não é licença de reutilização.
- Arquivo: 854×480 (com pillarbox — imagem útil ~4:3 centrada, observado nas folhas), 29,97 fps, H.264+AAC, 7.211 frames, SHA-256 `915ce5f1a978fb445d3ba97bce389b40ecdf32e46384fe2337c50cc6bb4144f3`. Derivativo reduzido, não master.

## Método
Mesmo pipeline dos Lotes 1–3: todos os **7.211 frames** decodificados e medidos (decode integral 160×90), contato 1 fps + 2 densas (44–60 s, o segundo rosto atravessa o primeiro; 204–220 s, partículas e cidade projetada), envelope/onsets medidos sem escuta, passagem integral em velocidade normal no Chrome for Testing/Xvfb com áudio `muted` e log, segunda passagem de inspeção com pausas sobre folhas e eventos. Observação separada de hipótese; sincronismo fino não é alegado (sem escuta). Inventário computacional de todos os frames ≠ inspeção humana de todos os frames.

## Inventário temporal (observado/medido)
- Diff mediano 3,09/255, p90 7,53, diff máximo apenas 24,88 — não há corte seco forte em toda a obra; tudo dissolve. Luma médio 37,3 (a obra mais escura do recorte), saturação média 38,9%.
- Só 8 picos pelo limiar de corte (18,0), concentrados nas viradas de projeção (79,3; 168,7; 185,8; 189,0; 212,9–216,0 s) — a montagem é de sobreposição contínua, não de planos.
- Áudio medido: RMS mediano 0,241, p95 0,332, máximo 0,415, silêncio 4,9%, 53 onsets pelo critério de salto; medição declarada, não leitura musical.

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–44 s — montanha e rosto.** Silhueta de montanhas com nuvens-cidade azuis (~0–10 s), depois o rosto deitado entre folhagem escura, olhos fechados, projeções de luz varrendo a pele. A câmera quase não se move; quem se move é a luz.
2. **44–90 s — o segundo rosto.** Um rosto projetado atravessa o rosto real (densa 44–60 s: a boca projetada abre sobre a bochecha ~52–55 s, os dois rostos coexistem ~54–59 s), partículas vermelhas pontilham o fundo, e a cidade de neon azul aparece sobre rochas (~80–90 s).
3. **90–170 s — torres e corpo na paisagem.** Torres de transmissão em wireframe azul sobre o corpo (~90–110 s), corpo deitado entre pedras com nuvens projetadas (~100 s), rosto em perfil com constelações, vermelho quente invadindo o fundo (~170 s).
4. **170–240,7 s — partículas e fecho.** Rosto banhado em vermelho e depois em branco estourado (~200–215 s), cidade projetada sobre a silhueta das montanhas com o rosto fantasma por cima (densa 204–220 s, ~212–220 s), e o retorno à montanha escura com luzinhas vermelhas no fim (~230–240 s) — o loop se fecha na paisagem do início.

## Técnica/visual
- **Máscara viva**: a projeção usa o relevo do rosto — nariz, boca e pálpebras deformam a imagem projetada; a máscara não é recorte plano, é topografia.
- **Profundidade por camadas transparentes**: montanha, cidade, rosto e partículas coexistem sem hierarquia fixa; o olho escolhe o plano. Nenhum corte seco forte (diff máximo 24,88) sustenta essa continuidade.
- **Partícula como poeira de luz**: pontos vermelhos e brilhos sobre a pele funcionam como textura, não como efeito de festa.
- **Relação com a música (hipótese sem escuta)**: o clareamento para branco (~200–220 s) provavelmente acompanha o clímax; afirmo a mudança de luma observada (bloco de 220 s com luma 68,6, o maior da obra), não a correspondência.
- **Interpretação**: a canção de amor e risco vira geologia íntima — o corpo é a montanha de onde se olha a cidade.

## Leitura humanizada
Sensação: sonho de olhos fechados com luz de projetor — íntimo e cósmico ao mesmo tempo. Gancho (1–3 s): a montanha negra com nuvens azuis de cidade; em um segundo, paisagem e delírio. Momento memorável: o segundo rosto abrindo a boca sobre a bochecha do primeiro (~52–55 s). O que a música ganha: um corpo-paisagem; a eletrônica fria ganha pele. Espontâneo/artesanal/autoral: autoral e artesanal — projeção sobre corpo de verdade, com a imperfeição do relevo. Princípio sem copiar: projetar o cenário sobre o rosto em vez de atrás dele. Ideia original para música brasileira: edit de MPB eletrônica/bossa nova contemporânea com foto do cantor de olhos fechados recebendo projeção animada de mar, mata e cidade em camadas transparentes, letra surgindo como constelação sobre a testa. Por que merece espaço entre 300: é a gramática da máscara e da partícula com profundidade — o motor precisa saber deformar imagem sobre relevo, não só empilhar retângulos.

## Transferência (sem copiar)
Princípio: `../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M048-o-corpo-e-a-tela.md`. Style: `../../BIBLIOTECA-DE-ESTILOS/STYLE-M048-rosto-tela-de-projecao.md`. Técnica: `../../BIBLIOTECA-DE-TECNICAS/TECH-M048-sobreposicao-que-atravessa-o-rosto.md`. Evitar cópia: rosto, montanhas e cidade específicos; o transferível é projeção sobre relevo e dissolução sem corte.

**ANALISADA_COMPLETA**: obra integral baixada da fonte que oferece download, inventário completo medido, contato 1 fps + 2 densas inspecionadas com timestamps, observação/interpretação separadas, cards e princípio produzidos. Limitações: sem escuta (muted), sincronismo fino é hipótese; derivativo 854×480 com pillarbox, não o MKV dito 4K do mesmo item; licença não declarada — uso interno.

## Registro da passagem integral (2026-12-13)
Reprodução visual real em janela do Chrome for Testing 158.0.8127.107 sobre display virtual Xvfb, velocidade nominal normal (`playbackRate=1`), áudio `muted` (sem escuta alegada), sem seek: início 2026-12-13T17:52:13.246Z, fim 2026-12-13T17:59:06.066Z, duração reportada 240,68 s, posição final 240,68 s, `ended=true`, 412 amostras de posição (salto máximo 1,0 s, nenhuma pausada), eventos play/playing no início e pause/ended no fim. O tempo de parede (412,8 s) excedeu a duração da obra por contenção de CPU da VM durante passagens paralelas do lote — a reprodução avançou sem seek e sem pausa, mas mais lenta que o relógio; declarado aqui em vez de disfarçado. Log bruto: `log-reproducao-integral-M048.json`; player: `player-passagem-integral-M048.html`; capturas da janela durante a reprodução: `evidencias/M048/capturas-passagem-integral-M048.jpg`. Segunda passagem de inspeção pausada sobre contato 1 fps e densas 44–60 s e 204–220 s.
