# M200 — Boogarins, “Corredor Polonês” (Official Video, 2017)

Status: ANALISADA_COMPLETA (fonte oficial integral, passagem integral muted, contato 1 fps + 2 densas inspecionados). Território: D (motion design/visualizers/visual music/experimental). Nível de análise: profunda — sistema único e legível (cadeia de escala/predação em paleta posterizada fechada), brasileiro contemporâneo; fecha o corpus M001–M200. Pesquisa da Etapa 4 do motor de vídeos musicais — teste/validação de capacidade e absorção de referência, não edit para postar nem produto final.

## Identificação e acesso

- Obra: Boogarins, “Corredor Polonês” (Official Video, 2017), do álbum *Lá Vem a Morte*.
- Fonte: https://www.youtube.com/watch?v=aA23AKI8k6o — “Boogarins - Corredor Polonês (Official Video)”, canal da gravadora Overseas Artists Recordings, upload em 2017-11-27.
- Consulta/download: 2026-12-14. Popularidade observada na fonte nessa data: 114.352 visualizações (metadados do download; número daquela consulta, não promessa atual).
- Cópia local de análise: 60.003.403 bytes, H.264/Opus, 1280×720, 24 fps, duração 244,05 s. Status: LOCAL_COMPLETO.
- SHA-256 da cópia: `c704d0dd6ccb953610cdf24b92c2e251c20563088eb2cb162d495b35034a21d2`.
- Licença: nenhuma licença livre declarada localizada nos metadados do upload (campo de licença vazio; descrição traz ℗/© 2017 Silliterme Produções Musicais Ltda., sob licença exclusiva à OAR). Download para análise interna não é licença nem autorização de reuso.
- Duplicação: conferida por grep no corpus — “Boogarins” só aparecia em registros de busca/descarte dos Lotes 2, 7 e 8, nunca como obra analisada.

## Método

Pipeline da Etapa 4 (`pipeline.py`, `contato.py`, `passagem_integral.py` em `~/workspace/motor-validacao/etapa-4-lote12-D/`, adaptados do Lote 11): inventário computacional de todos os frames (diff, luma, saturação), folha de contato a 1 fps e duas folhas densas a 2 fps inspecionadas visualmente, envelope de áudio medido sem escuta e passagem integral muted em velocidade normal com log JSON e capturas. Inventário computacional ≠ inspeção humana de cada frame: a cobertura integral é por medição; a inspeção visual é amostral densa. Sem escuta, não se afirma sincronismo fino entre imagem e som. Observação das folhas é separada de informação de terceiros, sempre marcada. Download público com yt-dlp até 720p só para análise interna, sem redistribuição; download não é licença. Na VM foi necessário `--no-check-certificates` por falha de cadeia TLS do proxy local — sem login, cookies, DRM, paywall ou contorno de bot-check.

## Inventário temporal (observado nas folhas + medido)

- ~0–18 s: créditos em tipografia derretida/psicodélica sobre fundos chapados — “Boogarins” roxo sobre verde-água (~1–6 s), “APRESENTA” sobre ciano (~7–10 s), “Corredor Polonês” amarelo sobre laranja (~11–18 s).
- ~19–32 s: célula laranja sobre verde se divide em duas, depois em colônia; surge forma alongada tipo bactéria.
- ~33–44 s: folha com formigas; uma formiga grande em close (~36 s); depois formiga minúscula sozinha sobre laranja e na teia.
- Densa 45–60 s: a aranha roxa entra na teia e cresce sobre a formiga, ocupa o quadro de frente (~47,5–50 s); o abdômen vira alvo concêntrico que pulsa e troca de paleta (~50,5–54 s) e se resolve na cabeça posterizada da iguana (~54,5 s), que mastiga em close até sair de quadro (~59,5 s).
- ~60–81 s: lagarto na teia, aranha de volta, iguana de novo; língua da cobra em fundo amarelo (~66–73 s), cobra vermelha enrolada (~76–77 s), escorpião sobre laranja (~78–81 s).
- ~82–107 s: sol amarelo, águia voando sobre mata ciano/verde, cabeça da águia em close, flechas cruzando o céu (~99–104 s).
- ~108–127 s: flecha atinge a águia (~107–108 s), penas caindo, figura indígena de cocar amarelo (~120–124 s), onça sobre galho (~125–127 s).
- ~128–151 s: onça frontal sobre roxo com chamas (~128–131 s), rosto humano gritando/chorando (~132–133 s), braço estendido (~135–138 s), onça correndo, mão com pistola (~144–147 s), cano da arma de frente (~149–150 s), explosão (~151 s).
- ~152–167 s: cabeça da onça como brasão sobre amarelo, homem de costas diante da TV, “BREAKING NEWS” enchendo a tela (~159–163 s), símbolo radioativo ciano sobre laranja (~164–167 s).
- ~168–183 s: lançamento de míssil com selo “LIVE” em paisagem verde-água; densa 180–195 s mostra a decolagem, o voo diagonal e horizontal sobre roxo estrelado (~184–191 s) e o corte para o rosto vermelho que chora com lágrimas ciano (~191,5–195 s).
- ~196–223 s: TV de novo, cogumelo atômico “LIVE” (~201–206 s), planeta ciano sobre roxo (~207–210 s), poeira/estrelas, fundos amarelo e roxo vazios.
- ~224–244 s: cartão “FIM” roxo sobre ciano, parado, apagando devagar até o preto (~235–244 s).
- Medição: 22 cortes detectados (limiar 38,35); diff mediano 2,14, p90 9,53; saturação média 71,9% (paleta fechada muito saturada), luma médio 130,8. Áudio (sem escuta): RMS mediano 0,324, silêncio 2,1%, 73 onsets — pulso contínuo medido, sem afirmar sincronismo com os capítulos.

## Técnica e sistema visual

Animação 2D posterizada em paleta fechada (verde-água, ciano, laranja, amarelo, roxo), fundos chapados de um matiz por capítulo e contorno escuro. Informação de terceiros (descrição do upload): direção de Nei Caetano da Silva e Tom Yaniv, ilustrações de Nei Caetano da Silva, animação de Tom Yaniv, tipografia de Leandro Senna. O sistema gráfico é a cadeia: cada capítulo é um ser maior/mais letal que o anterior — célula → formiga → aranha → iguana → cobra/escorpião → águia → flecha → gente → onça → arma → TV → míssil → bomba → planeta — e as trocas nascem do centro do motivo anterior (abdômen que vira alvo que vira cabeça) ou por corte seco de fundo chapado. Frente a D anteriores, não é abstração nem metamorfose de um corpo: é escalada de escala com a cor como única constante.

## Leitura

A regra cabe numa frase e sustenta 4 minutos: tudo que vive é devorado por algo maior, na mesma paleta, até a bomba e o “FIM”. Para o motor, a transferência forte é dupla — posterização de foto/recorte em paleta fechada como tratamento único de um edit inteiro, e estrutura em degraus de escala (um motivo por seção, sempre maior) com transição por zoom de centro.

## Custo de reprodução no motor

Ilustração quadro a quadro: alto. Posterização + capítulos: baixo a médio — reduzir foto/recorte a 5–6 cores chapadas, trocar o fundo por capítulo e escalar o motivo é viável no motor e mantém a regra sem copiar desenho nenhum.

## Transferência sem copiar

- Style: [Posterização psicodélica em paleta fechada (M200)](../../BIBLIOTECA-DE-ESTILOS/STYLE-M200-posterizacao-psicodelica-cadeia.md)
- Technique: [Escala que devora, transição por centro (M200)](../../BIBLIOTECA-DE-TECNICAS/TECH-M200-escala-que-devora.md)
- Princípio: [O corredor é a cadeia (M200)](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M200-o-corredor-e-a-cadeia.md)

## Veredito

Manter como referência D de fechamento do corpus: brasileiro contemporâneo, sistema gráfico único e transferível (paleta posterizada + escalada de escala). Transferir a paleta e os degraus, não as ilustrações nem a ordem exata da cadeia.

## Registro da passagem integral

Passagem integral muted em velocidade normal via player local (`player-passagem-integral-M200.html`), display :300, porta 8300. Log: `log-reproducao-integral-M200.json` (início/fim UTC, posição final, `ended`, amostras e eventos registrados pelo player). Capturas e folhas em `~/workspace/motor-validacao/etapa-4-lote12/evidencias/M200/` (contato 1 fps; densas 2 fps de 45–60 s e 180–195 s; capturas da passagem), copiadas também para `~/workspace/motor-validacao/etapa-4-lote12-D/evidencias/M200/`.

Registro medido: início 2026-12-14T15:30:28.748Z, fim 2026-12-14T15:35:18.861Z (UTC), duração do vídeo 244.054 s, posição final 244.054 s, `ended`=true, 290 amostras, eventos ['play', 'playing', 'pause', 'ended'], capturas programadas em [8, 53, 98, 143, 188, 233, 278] s. O tempo de parede foi maior que a duração do vídeo por contenção de CPU das frentes paralelas na VM (buffering do player); a posição final e o evento `ended` confirmam a passagem integral sem salto de conteúdo.
