# M069 — Future Crew, *Second Reality* (1993) — capítulos de efeito em tempo real

**Status: ANALISADA_COMPLETA**. Território do Lote 5, bloco D (motion/visualizers): solução generativa/demoscene — motion musical calculado em tempo real, restrição de hardware como espetáculo.

## Identificação e acesso
- Obra: demo para DOS do grupo finlandês Future Crew, apresentada na Assembly 1993 (1º lugar na competição de demos para PC) e lançada em outubro de 1993; colocada em domínio público com código-fonte compartilhado no 20º aniversário (2013), segundo as fontes consultadas. Os créditos em tela da captura confirmam o grupo, os autores de gráficos/música/código por capítulo e a rolagem final de saudações. Autoria sustentável: grupo creditado na obra e nas fontes; não é fan edit.
- Fonte direta: captura em vídeo hospedada no Wikimedia Commons — https://upload.wikimedia.org/wikipedia/commons/a/a7/Future_Crew_-_Second_Reality_%281993%29_%2860fps%29_%28iw17c70uJes%29.webm — baixada em 2026-12-13 (206.588.657 bytes). O item correspondente no Archive.org (`FutureCrewSecondReality`) está marcado como restrito a usuários logados e **não foi usado nem contornado**; outro item (`demoscene_SecondReality-FutureCrew`) é o executável emulado, não uma captura comparável.
- **Status de acesso: LOCAL_COMPLETO** da captura (978,08 s). A captura inclui a demo integral com introdução, capítulos de efeito, créditos por capítulo com miniaturas (~540–660 s) e a rolagem longa de saudações/textos (~660–978 s). Analiso a captura como documento da obra em tempo real; a obra original é o programa, não o vídeo.
- Licença/origem: demo em domínio público segundo as fontes; a captura é de terceiro (canal de capturas de demoscene) hospedada no Commons. Download não é licença irrestrita de reutilização da captura; análise interna apenas, evidências só contato sheets reduzidas.
- Arquivo: 960×720 (4:3), 29,97 fps nesta transcodificação do Commons (o nome do arquivo indica captura a 60 fps; a cópia analisada está a 29,97 — limitação declarada), VP9+Opus, 29.313 frames decodificados, SHA-256 `4145a344eef7eb6026838a22d90db08c5aa97ed0cf1bee36c2baa2820d8713cd`.

## Método
Pipeline dos lotes anteriores: todos os **29.313 frames** decodificados e medidos (decode integral reduzido a 160 px de largura), contato 1 fps + 2 densas (108–124 s, título e nascimento do poliedro; 420–436 s, espada sobre bolas reflexivas), envelope/onsets medidos sem escuta, passagem integral no Chrome/Xvfb com áudio `muted` e log, segunda passagem pausada sobre as folhas. Sem escuta: a relação efeito-música é descrita pela estrutura de capítulos e pelas curvas medidas, não por percepção auditiva. Inventário computacional ≠ inspeção humana de todos os frames.

## Inventário temporal (observado/medido)
- Diff mediano 2,29/255, p90 9,35, com 8.388 frames quase parados — os créditos e a rolagem de saudações pesam no total. No corpo da demo, o comportamento é o oposto: o capítulo de plasma/moiré (~172–225 s) concentra dezenas de picos de diff (o limiar do pipeline, 65,89, dispara 75 vezes, quase todas ali) e blocos de 10 s com diff mediano de 59,61 (180–190 s) e 36,17 (210–220 s) — tela inteira se deformando a cada frame.
- Luma médio 33,9, saturação média 18,8%: fundo preto dominante, cor concentrada nos objetos de cada capítulo (poliedro vermelho, plasma roxo, bolas azuis).
- Áudio medido: RMS mediano 0,059, p95 0,088, máximo 0,161, silêncio 2,7%, apenas 3 onsets pelo critério de salto — trilha contínua e densa, sem silêncios estruturais (medição, sem escuta).

### Blocos (observado nas folhas 1 fps e densas, com timestamps da captura)
1. **0–107 s — introdução.** Preto, créditos iniciais pequenos (12–35 s) e paisagem noturna com rolagem de créditos sobre montanhas e céu estrelado (36–107 s) — abertura lenta, quase um plano de espera.
2. **~108–171 s — título e poliedro.** Logotipo "SECOND REALITY" com criatura desenhada (108–116 s, densa), plano xadrez em perspectiva e poliedro facetado que cresce, gira e muda de cor até o vermelho dominante (117–171 s).
3. **~172–239 s — plasma e moiré.** Anéis concêntricos, padrões de interferência roxos/brancos em tela cheia deformando sem parar (172–225 s), figura sentada como vinheta (226–231 s) e floresta com lua (232–239 s).
4. **~240–343 s — rosto e matéria.** Rosto calvo renderizado em close que se multiplica em grade (240–299 s), grades de cabeças e texturas (300–319 s), campos de cor fluida azul/verde (320–343 s).
5. **~344–479 s — objetos e voo.** Cubo com gradiente térmico girando (344–371 s), linhas de partículas e grade de pontos (372–407 s), bolas azuis reflexivas com espada em chamas atravessando o quadro e se desintegrando em partículas (408–443 s, densa 420–436 s), superfície ondulada azul (444–471 s) e figura alada em miniatura (472–479 s).
6. **~480–539 s — cidade 3D.** Voo por cidade poligonal de cores chapadas, com prédios, árvores e câmera em movimento contínuo (480–531 s), logotipo "Future Crew" em 3D deformando (532–539 s).
7. **~540–978 s — créditos e saudações.** Créditos por capítulo com miniatura do efeito e nomes de gráficos/música/código (540–659 s) e rolagem longa de textos e saudações a grupos da cena sobre preto (660–978 s).

## Técnica/visual
- **Capítulos de efeito**: a operação observável é uma suíte de sistemas procedurais — poliedro facetado, plasma/moiré, grade de rostos, gradiente térmico, partículas, cidade poligonal — cada um com sua gramática, paleta e câmera, sucedendo-se como faixas de um disco. O princípio de construção é generativo em tempo real: formas calculadas, não desenhadas quadro a quadro; não afirmo algoritmos específicos além do observável (deformação contínua de padrão, rotação de objeto facetado, voo de câmera).
- **Restrição como espetáculo**: tudo roda em hardware de 1993; a limitação vira estética — cores chapadas, facetamento visível, padrões matemáticos em tela cheia. Para o motor, é a prova de que sistema + restrição gera identidade.
- **Gancho 1–3 s**: preto e crédito pequeno — gancho nulo em feed. O gancho real é o título aos 108 s e o poliedro crescendo. Lição: capítulos de efeito precisam começar pelo efeito, não pela moldura.
- **Arco**: introdução lenta → suíte de efeitos em intensidade crescente → cidade como clímax de câmera → créditos com miniaturas. O arco é de demonstração: cada capítulo promete "e também fazemos isto".
- **Imagem × música**: trilha contínua medida sem silêncios; a troca de capítulo é a estrutura visível correspondente a seções musicais — hipótese estrutural, sem escuta e sem sincronismo fino alegado.
- **Densidade/respiro**: densidade máxima nos capítulos de padrão em tela cheia (diff mediano de bloco até 59,61); respiro na introdução, nas vinhetas e nos créditos. A rolagem final de saudações é respiro social, não visual.
- **Tipografia integrada**: logotipos desenhados (título com criatura, "Future Crew" 3D deformando), créditos por capítulo com miniaturas — a ficha técnica vira parte do espetáculo e ensina a creditar por sistema.
- **Transições motivadas**: corte de capítulo, muitas vezes com flash de tela cheia (branco/preto) entre sistemas; dentro do capítulo, movimento contínuo sem corte.
- **Vertical/celular**: objetos centrados (poliedro, cubo, bolas) e padrões em tela cheia sobrevivem ao crop 9:16; a cidade em voo perde laterais, mas mantém o movimento. Padrões de moiré em tela pequena podem vibrar — risco declarado.
- **Interpretação**: uma banda de programadores tocando o computador como instrumento; cada efeito é um solo. A obra é motion musical sem câmera, sem ator e sem arquivo — só sistema.

## Leitura humanizada
Sensação: uma feira de invenções em que cada banca acende uma máquina mais impossível que a anterior. Gancho: o título com a criatura e o poliedro vermelho crescendo sobre o xadrez (108–140 s). Momento memorável: a espada em chamas atravessando as bolas azuis e se desfazendo em partículas (420–436 s, densa) — objeto, reflexo e destruição num sistema só. O que a música ganha: uma suíte visual com capítulos, como faixas. Espontâneo/artesanal/autoral: autoral de grupo, artesanal de código, com assinatura coletiva creditada por capítulo. Por que merece espaço entre 300: é a referência maior de motion generativo musical de baixo custo material — prova de que capítulos de sistema procedural, com restrição assumida, sustentam uma obra longa e memorável.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M069](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M069-restricao-vira-espetaculo.md). Style: [STYLE-M069](../../BIBLIOTECA-DE-ESTILOS/STYLE-M069-capitulos-de-efeito-em-tempo-real.md). Técnica: [TECH-M069](../../BIBLIOTECA-DE-TECNICAS/TECH-M069-sistemas-procedurais-por-capitulo.md). Ideia original derivada: visualizer vertical de MPB como suíte de capítulos procedurais — um sistema por seção da canção (padrão de interferência no verso, objeto facetado no refrão, voo de câmera na ponte), com créditos finais por sistema e restrição estética assumida (paleta curta, facetamento), sem efeitos, imagens nem estrutura literal da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: captura integral baixada do Wikimedia Commons (item restrito do Archive.org não usado), autoria sustentada por créditos e fontes, inventário completo medido, contato 1 fps + 2 densas inspecionadas com timestamps, observação/interpretação separadas, cards e princípio produzidos. Limitações: sem escuta (muted); a cópia analisada é transcodificação a 29,97 fps de uma captura indicada como 60 fps e inclui créditos/saudações longos (~540–978 s); a obra original é um programa em tempo real, analisado via captura de terceiro.

## Registro da passagem integral
- Chrome for Testing/Xvfb, player local `player-passagem-integral-M069.html`, vídeo `muted`, `playbackRate=1.0`, sem seek: eventos registrados [('play', 0), ('playing', 0), ('pause', 978.1), ('ended', 978.1)] — nenhum `seeking`/`seeked`/`waiting`/`stalled`.
- Início 2026-12-13T19:11:39.194Z, fim 2026-12-13T19:30:25.014Z (parede: 1126 s para 978.1 s de obra — reproduções em paralelo na mesma VM avançaram abaixo do tempo real estrito, limitação declarada como nos lotes anteriores; `playbackRate` permaneceu 1.0 e a posição avançou monotonicamente).
- 1125 amostras de posição (1 por segundo de parede), salto mediano 1.000 s, salto máximo 1.011 s, nenhuma amostra pausada antes do fim, posição final 978.08 s, `ended=true`.
- Capturas da janela em `evidencias/M069/capturas-passagem-integral-M069.jpg` (workspace de validação). Áudio muted: sem escuta, sem alegação de sincronismo fino.
