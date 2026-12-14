# M147 — PES, *Fresh Guacamole* (2012)

**Status: ANALISADA_COMPLETA** · Território D (motion/visualizers/experimental) · **Nível de análise: intermediário** — justificativa: obra curta (100,9 s) de sistema único e legível (substituição de objetos em stop-motion), distinto do clay de M015/M112 e dos objetos vivos de M049; contato integral + 2 densas bastam sem reduzir a cobertura. Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps, inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: *Fresh Guacamole*, curta de stop-motion de PES (Adam Pesapane), lançado em março de 2012 (encomendado pela Showtime, segundo a descrição do upload) e indicado ao Oscar de curta de animação em 2013. Sem artista de faixa: o som é design de efeitos do próprio PES, segundo os créditos da descrição; nenhuma escuta é alegada.
- Fonte legítima pública sem login: https://www.youtube.com/watch?v=dNJdJIwCF_Y — "Fresh Guacamole by PES | Oscar Nominated Short", canal `PES`, publicado em 2013-03-07 (após o período no canal da Showtime, 2012-03-07 a 2013-03-07, segundo a descrição). Uploader é o autor. Consulta e download em 2026-12-13/14. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: 8.578.408 bytes, 1280×720, 24 fps, 100,94 s (inventário: 100,83 s), codec AV1, SHA-256 `f5e4f08af1f91aa7f12dda33d4a8d2104a7b596f38ac6624c22a12c0a207ed73`.
- Licença: nenhuma licença livre declarada no upload. Download público não é licença; uso aqui é análise interna, sem redistribuição.
- Popularidade: 496.065.414 visualizações no upload na consulta (número público do upload); qualidade e popularidade avaliadas separadamente.

## Método

Pipeline do lote (decode integral com ffmpeg em escala reduzida preservando aspecto; diff/luma/saturação/nitidez via numpy; corte candidato diff ≥ max(18, p99,5) agrupado em 0,4 s; grupos de sensibilidade diff ≥ 10/18 agrupados em 0,25 s; blocos de 5 s; áudio RMS em janelas de 0,1 s, mono 8 kHz, onset = salto > 0,08 com RMS > 0,12). Folhas de contato inspecionadas visualmente: contato 1 fps integral (101 thumbs) e densas a 2 fps de 10–25 s e 72–87 s, em `~/workspace/motor-validacao/etapa-4-lote9/evidencias/M147/`. Áudio sempre `muted`: nenhuma escuta é alegada, nenhum sincronismo fino é afirmado; envelope/onsets são medição. Inventário computacional de todos os frames ≠ inspeção humana de cada frame. Observação e hipótese estão separadas abaixo; descrições de terceiros não foram usadas como observação própria.

## Inventário temporal (observado/medido)

Medição geral: 2.420 frames decodificados, diff mediano 0,05, p90 14,74, máximo 107,64; 1.402 frames quase parados (stop-motion: movimento em degraus) e 950 com diff > 2. Limiar de corte 57,55 → 10 cortes candidatos (4,208; 15,833; 45,167; 54,125; 55,708; 69,458; 76,167; 82,458; 90,083; 94,625 s), que marcam trocas de etapa e revelações; grupos diff ≥ 10 = 155 e diff ≥ 18 = 73. Luma médio 70,6, saturação média 47,8%, RGB médio [92,6; 68,4; 50,8] — madeira quente. Envelope: RMS mediano 0,0034, p95 0,0333, máximo 0,2148, silêncio 80,8%, 12 onsets pelo critério do pipeline — efeitos pontuais sobre silêncio, sem escuta.

Blocos observados nas folhas (timestamps da cópia):

- **0–3,9 s** — assinatura "PES" desenhada em verde sobre preto (0–1 s) e título "FRESH GUACAMOLE BY PES" em verde fino (2–3 s). Corte medido a 4,208 s.
- **4–20 s** — faca afiada, tigela de granadas; uma granada é fatiada e abre em duas metades de polpa verde com caroço-bola de bilhar vermelha (10–16 s, densa 10–25 s); a polpa é retirada com colher para o pilão de pedra (16–20 s).
- **21–38 s** — bolas de beisebol gastas em tigela; casca removida revelando bola nova (23–24 s), fatiada e picada em dados brancos (25–35 s), varridos para o pilão (36–38 s).
- **39–46 s** — tomate vermelho de alfineteiro ralado sobre o pilão (40–45 s); corte medido a 45,167 s.
- **47–56 s** — bola de golfe verde rolada, cortada e espremida em espremedor de limão (47–55 s); cortes medidos a 54,125 e 55,708 s.
- **57–71 s** — lâmpadas verdes em arvorinha decorativa colhidas (57–59 s), uma lâmpada fatiada e picada em cubos verdes (60–69 s) e adicionada ao pilão (69–71 s); corte medido a 69,458 s.
- **72–83 s** — sal/pimenta de peças de xadrez (72–75 s, densa 72–87 s) e pilão amassando a mistura colorida até virar massa verde homogênea (72–81 s, densa 72–87 s); cortes medidos a 76,167 e 82,458 s.
- **84–94,5 s** — tecido listrado colorido, prato azul com o pilão, fichas de pôquer ao redor e como acompanhamento sobre a guacamole (84–94 s); corte medido a 90,083 s.
- **94,6–100,9 s** — preto com título repetido (95–97 s) e assinatura "PES" (98–100 s).

Hipótese (não observação): a técnica exata de cada troca (objeto preparado, substituição entre frames) não é separável em todos os casos nesta cópia; afirma-se o gesto contínuo e a revelação.

## Técnica/visual

Sistema: pares objeto↔ingrediente por semelhança de forma/cor, gesto culinário real e contínuo das mãos, revelação no corte/abertura, mesa e luz constantes e tipografia mínima só em título/assinatura. O que ensina ao corpus: metáfora visual executada por substituição, distinta de massinha narrativa (M015/M112), objetos que dançam (M049/M110) e palavra-objeto de fita (M057); é motion de custo baixo com regra explícita.

## Leitura humanizada

A piada é perfeita porque a forma já rimava: granada e abacate têm o mesmo corpo, e a faca só confirma. Em 100 segundos há receita completa — começo, etapas e prato — sem uma palavra além do título. Para o motor, é o modelo de transformar palavra forte em objeto que rima, executado com o gesto do verbo.

## Transferência (sem copiar)

- Estilo: [STYLE-M147-cozinha-objeto-substituto.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M147-cozinha-objeto-substituto.md)
- Técnica: [TECH-M147-substituicao-stop-motion.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M147-substituicao-stop-motion.md)
- Princípio: [PRINCIPIO-M147-ingrediente-e-metafora.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M147-ingrediente-e-metafora.md)

Aplicação original: "receita" da canção com objetos cotidianos substituindo ingredientes/verbos por rima de forma/cor, gesto-âncora contínuo e tipografia só em título/fecho. Não copiar os objetos, a receita nem a assinatura do PES. Isto é referência de pesquisa para o motor (teste/validação de capacidade de substituição objeto↔palavra), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (100,94 s), sistema visual distinto no corpus, evidências proporcionais ao nível intermediário (contato 1 fps + 2 densas + capturas da passagem), limitações declaradas (técnica exata de troca não separável, som de efeitos sem escuta).

## Registro da passagem integral

Passagem integral muted em Chrome/Xvfb (display :247, porta 9147), velocidade normal, sem seek nem pausa pelo operador: início 2026-12-14T02:48:12.062Z, fim 2026-12-14T02:50:52.154Z, duração 100.937 s, posição final 100.937 s, ended=True, 159 amostras de posição registradas; eventos: play em 0.000 s, playing em 0.000 s, pause em 100.937 s, ended em 100.937 s. Capturas periódicas da tela em `evidencias/M147/capturas-passagem-integral-M147.jpg`; log completo em `log-reproducao-integral-M147.json` e player em `player-passagem-integral-M147.html`. Áudio muted declarado: nenhuma escuta é alegada. Segunda passagem pausada = inspeção das folhas de contato e densas declaradas no método.
