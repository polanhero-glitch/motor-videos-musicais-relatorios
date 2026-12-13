# M013 — IZA, "Sem Filtro" (2021) — sci-fi vermelho e azul, um mundo por bloco

**Status: ANALISADA_COMPLETA**.

## Identificação e acesso
- Obra: videoclipe oficial de "Sem Filtro", de IZA (single e clipe lançados em 18–19/11/2021; direção de Felipe Sassi, roteiro de Felipe Sassi, INDIO e IZA, segundo a ficha técnica divulgada no lançamento). Pop/R&B com narrativa de ficção científica: IZA como robô num universo futurista.
- Fonte direta: https://archive.org/details/youtube-fWVTtwI4Rco — baixado do download oferecido em 2026-12-13. O item traz o arquivo principal em MKV AV1 2560×1440 (82.776.566 bytes, 272,30 s) e o derivativo MP4 gerado pelo próprio archive.org (26.221.916 bytes, 854×480, 272,28 s); **a análise foi feita sobre o derivativo MP4**, mesma duração e mesmo conteúdo, declarado aqui.
- **Status de acesso: LOCAL_COMPLETO** (item integral, 272,3 s). Data de consulta: 2026-12-13.
- Licença/origem: metadados sem licença declarada; obra protegida, análise interna apenas, não redistribuída; evidências só contato sheets reduzidas.
- Arquivo analisado: 854×480, 23,98 fps, H.264+AAC, SHA-256 `d9c33bf4a128607004cee337b3e915b2f367f792d483c3ffb66d503b66906249`.

## Método
Pipeline do Lote 1 adaptado: todos os **6.529 frames** do derivativo decodificados e medidos (diff/luma/saturação/cor/nitidez em 160×90, ffmpeg + NumPy, sem OpenCV), contato 1 fps em 2 folhas + 2 densas (títulos-cartaz 22–38 s; caleidoscópio de corpos 74–92 s), envelope/onsets de áudio medidos sem escuta, passagem integral em velocidade normal no Chrome/Xvfb com áudio `muted` e log, segunda passagem de inspeção pausada sobre as folhas e eventos. Cortes detectados são candidatos por limiar alto (diff ≥ máx(18, p99,5)).

## Inventário temporal (observado/medido)
- Diff mediano 1,71/255 (baixo) com p90 12,24 (alto): planos lentos e sustentados, trocas de mundo bruscas. 1.691 frames quase parados — títulos, cidade, nuvens e cirurgia seguram a imagem.
- Luma médio 45,1, saturação média 45,9% (a maior dos três), RGB médio 43,0/40,8/51,5 — azul/roxo no conjunto, com o vermelho dos títulos e figurinos como acento.
- 26 picos de corte candidatos, concentrados em dois eventos: o caleidoscópio de corpos (76,69–92,41 s) e o globo de grade (141,33–162,72 s) — exatamente onde a geometria da imagem muda a cada plano.
- Áudio medido: RMS mediano 0,403, p95 0,638, máximo 0,752, silêncio 3,6%, 79 onsets estimados (medição apenas, sem escuta).

### Blocos
1. **0–19 s — cidade roxa.** Preto inicial, depois cidade noturna sob céu roxo (1–8 s), interiores de máquinas e monitores (9–15 s), personagem de costas diante de uma forma orgânica roxa (16–19 s). Mundo apresentado antes da música "começar" visualmente.
2. **20–37,5 s — títulos-cartaz.** "UM FILME DE" (20–21 s), rosto do personagem (22 s), "IZA" (23–24 s), rosto (25 s), "SASSI" (26–27 s), forma orgânica (28–29 s), "SEM FILTRO" sustentado (30–32,5 s) — vermelho condensado gigante sobre preto, levemente desfocado (densa de títulos). Depois, a mão opera um console verde com coração na tela (33–37,5 s).
3. **38–67 s — laboratório vermelho/azul.** Olho-máquina azul (38–39 s), closes fragmentados do corpo de IZA em figurino vermelho (40–50 s), ela diante de janela circular vermelha (51–52 s, 55 s, 59–60 s), o personagem masculino de roupa estampada (53–54 s, 58 s, 67 s), IZA dançando sob luz azul (61–66 s).
4. **68–93 s — caleidoscópio de corpos.** Dançarinas de vermelho em palco escuro (68–75 s) e a virada geométrica: vista de cima, corpos dispostos em círculo ao redor de um disco preto, girando como mandala (76,5–92 s, densa do caleidoscópio), alternando com pilhas de corpos no chão (84–85 s, 87–88 s, 90–91 s).
5. **94–111 s — rua futurista.** IZA de roupa metálica roxa e capacete transparente (94–100 s), console de rua (101–102 s), quadriciclo e personagem na rua azul-esverdeada (103–110 s).
6. **112–136 s — túnel verde.** Coreografia em túnel com luz verde e fileiras de lâmpadas no teto (112–136 s), IZA de rosa/magenta no centro da formação.
7. **137–162 s — globo branco.** Transição por forma orgânica e anéis (137–140 s) para estúdio branco com um globo de grade (141–162 s): dançarinos de preto/branco/azul ao redor e dentro da esfera, IZA de azul turquesa no centro.
8. **163–195 s — triângulo roxo.** Cenário de triângulo neon roxo (164–188 s), dança em formação geométrica, close do olho do personagem com lágrima/circuito (182 s), IZA de preto brilhante.
9. **196–228 s — nuvens e cidade.** Personagem caindo/voando sobre nuvens roxas (196–214 s), cidade noturna vista de cima (215–228 s), corpo estendido sobre uma mesa no escuro (225–228 s).
10. **229–272,3 s — cirurgia e cartão final.** Braços robóticos operam o peito de IZA (229–234 s), corpo em cápsula oval (234–236 s), close da incisão que se fecha (237–242 s), laboratório escuro com mesas (243–255 s), cérebro em cúpula (249–251 s), retorno ao console do coração (256–258 s), olho-máquina (259 s), rosto de IZA olhando para a câmera e sorrindo (260–262 s) e cartão final "SEM FILTRO" com créditos em vermelho sobre preto (264–272,3 s).

## Técnica/visual
- **Tipografia**: título-cartaz como capítulo — uma palavra por tela, vermelho saturado sobre preto, sustentado até 2,5 s, alternando com rosto. O mesmo cartão fecha o clipe com os créditos.
- **Composição**: simetria e geometria em todos os blocos (círculo de corpos, túnel em perspectiva, globo, triângulo); IZA quase sempre no centro geométrico da formação.
- **Câmera/montagem**: planos lentos dentro de cada mundo, corte seco entre mundos; a cor de cada bloco funciona como capítulo.
- **Cor/textura**: saturação alta e paleta por bloco (roxo, vermelho/azul, verde, branco, roxo neon); figurino brilhante/metalizado contra fundos chapados.
- **Relação com a música (hipótese sem escuta)**: os blocos de cor provavelmente acompanham verso/refrão/ponte e o console do coração abre e fecha a narrativa; afirmo a estrutura visual, não a correspondência com a forma da canção.
- **Interpretação**: o clipe se apresenta como filme ("UM FILME DE") e cumpre: abertura, capítulos de cor, clímax geométrico e epílogo cirúrgico com cartão de créditos.

## Leitura humanizada
Sensação: assistir a um curta de ficção científica em capítulos de cor, não a um clipe de performance. O gancho é a sequência de títulos vermelhos gigantes (20–32,5 s) — a tipografia sozinha segura 12 segundos. Momento memorável: o caleidoscópio de corpos vistos de cima (76,5–92 s), mandala humana girando ao redor do disco preto. O que a música ganha: mundo e narrativa — a canção vira história de robô, coração e conserto. Espontâneo/artesanal/autoral: é o mais autoral dos três (roteiro da própria cantora, segundo a ficha técnica), ainda que produção grande de gravadora. Por que merece espaço entre 300: pop brasileiro contemporâneo em linguagem de cinema sci-fi, e ensina cor-como-capítulo e título-cartaz como estrutura.

## Transferência (sem copiar)
Princípio: ver `../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M013-cor-e-capitulo.md`. Ideia original derivada: edit de MPB em que cada parte da letra ganha uma cor de fundo chapada e um título-cartaz próprio abrindo a seção, com a letra na cor complementar. Nada da imagem, dos figurinos ou dos cenários da artista é reutilizado.

## Veredito
**ANALISADA_COMPLETA**: item integral baixado da fonte oferecida, inventário completo medido sobre o derivativo declarado, contato 1 fps + 2 densas, eventos com timestamps, observação/interpretação separadas, cards e princípio produzidos. Limitações: sem escuta (muted); análise sobre derivativo 480p do archive.org (original AV1 1440p no mesmo item); correspondência letra×cena é hipótese.

## Registro da passagem integral (2026-12-13)
Reprodução visual real em janela do Chrome for Testing 158.0.8127.107 sobre display virtual Xvfb, velocidade normal (`playbackRate=1`), áudio `muted` (sem escuta alegada), sem seek, sobre o derivativo MP4 declarado: início 2026-12-13T16:10:49.468Z, fim 2026-12-13T16:15:22.554Z, duração reportada 272,284 s, posição final 272,284 s, `ended=true`, 273 amostras de posição (salto máximo 1,004 s, nenhuma pausada), eventos apenas play/playing no início e pause/ended no fim. Log bruto: `log-reproducao-integral-M013.json`; player: `player-passagem-integral-M013.html`; capturas da janela durante a reprodução (8/53/98/143/188/233 s): `evidencias/M013/capturas-passagem-integral-M013.jpg`.
