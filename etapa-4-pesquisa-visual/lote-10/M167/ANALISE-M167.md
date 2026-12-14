# M167 — Tiago Minamisawa, Bruno H Castro e Guto BR, *Sangro* (2019)

**Status: ANALISADA_COMPLETA** · Território D (motion/visualizers/experimental) · **Nível de análise: profundo** — justificativa: animação brasileira contemporânea de técnica mista sobre livro/papel (anatomia antiga, pintura clássica recortada, flipbook) ausente no corpus; sistema de página-como-mundo transferível a lyric video de arquivo/livro. Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps, inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: curta brasileiro de animação em técnica mista (2019, 7min15s segundo fontes), direção de Tiago Minamisawa e Bruno H Castro, co-direção/arte/animação de Guto BR; confissão de pessoa que vive com HIV, segundo sinopse das fontes consultadas (site do animador; Annecy 2019, Anima Mundi 2019). Grafia "Tiago" é a do upload/créditos observados; parte da imprensa grafou "Thiago" — registrada a divergência, vale a do crédito.
- Fonte legítima pública sem login: https://www.youtube.com/watch?v=ekqjlRqZYNE — "Sangro (I Bleed)", canal `Tiago Minamisawa` (um dos diretores), publicado em 2023-01-12. Consulta e download em 2026-12-14. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: 93.220.242 bytes, 1280×720 (com letterbox interno), 24 fps, 435,54 s (inventário: 435,46 s), codec h264, SHA-256 `6d8d6d9094c763da32135a9df99383078ef51ebc59d0299f30c0de7a8913ea19`.
- Licença: nenhuma licença livre declarada no upload; download público não é licença. A pintura de Hieronymus Bosch citada nos créditos (observado a ~406–408 s) é obra antiga, mas isso não licencia o filme nem seus recortes/animação. Uso aqui é análise interna, sem redistribuição.
- Popularidade: 1.227 visualizações no upload na consulta (número público do upload); qualidade e popularidade avaliadas separadamente.

## Método

Pipeline do lote (decode integral com ffmpeg em escala reduzida preservando aspecto; diff/luma/saturação/nitidez via numpy; corte candidato diff ≥ max(18, p99,5) agrupado em 0,4 s; grupos de sensibilidade diff ≥ 10/18 agrupados em 0,25 s; blocos de 5 s; áudio RMS em janelas de 0,1 s, mono 8 kHz, onset = salto > 0,08 com RMS > 0,12). Folhas de contato inspecionadas visualmente: contato 1 fps integral (435 thumbs) e densas a 2 fps de 23–38 s e 201–216 s, em `~/workspace/motor-validacao/etapa-4-lote10/evidencias/M167/`. Áudio sempre `muted`: nenhuma escuta é alegada, nenhum sincronismo fino é afirmado — a narração do filme não foi ouvida; legendas em inglês visíveis nas folhas são observação visual, não transcrição. Envelope/onsets são medição. Inventário computacional de todos os frames ≠ inspeção humana de cada frame.

## Inventário temporal (observado/medido)

Medição geral: 10.451 frames decodificados, diff mediano 0,09, p90 5,09, máximo 85,06; 7.868 frames quase parados e 2.005 com diff > 2 — páginas e quadros quase parados com viradas bruscas. Limiar de corte 34,17 → 42 cortes candidatos; grupos diff ≥ 10 = 245 e diff ≥ 18 = 143. Luma médio 88,4 (letterbox preto pesa), saturação média 27,6%, RGB médio [98,7; 94,3; 72,3]. Envelope: RMS mediano 0,0267, p95 0,0814, máximo 0,2176, silêncio 21,6%, 13 onsets pelo critério do pipeline, sem escuta.

Blocos observados nas folhas (timestamps da cópia):

- **0–22 s** — laureis/apoios sobre papel envelhecido; título "Sangro" escrito em vermelho e cercado de traduções manuscritas (15–21 s).
- **23–39 s** — faixa de gravuras anatômicas antigas rolando com manchas vermelhas de sangue (densa 23–38 s); cortes medidos frequentes entre 29,625 e 39,458 s.
- **40–78 s** — papel quase vazio: forma branca, fio vermelho, mão desenhada que encolhe até virar mancha e se dispersar em partículas (62–67 s).
- **79–107 s** — pintura escura de inferno/instrumentos (Bosch) com recortes animados, tambor e figuras (85–102 s), parede/muro desenhado (103–107 s); blocos 80–100 s com luma 23,6–59,0, os mais escuros.
- **108–132 s** — bebê em berço na floresta pintada, serpente que se enrola (117–129 s), escurecimento.
- **133–182 s** — livro sobre a mesa: páginas desenhadas, muitos livrinhos abertos (156–162 s), mão real virando páginas com figuras anatômicas (163–179 s), livro fechado sob a mão (180–182 s).
- **183–200 s** — desenhos em página de texto: rosto, corpo, coração vermelho em corpo deitado (194–200 s).
- **201–270 s** — *Jardim das Delícias* de Bosch como mundo navegável: plano geral do lago central (201–210 s, densa 201–216 s), zooms em detalhes com legendas (211–256 s), retrato pintado azulado e mãos (257–265 s), margem do lago (266–270 s).
- **271–326 s** — flipbook/bloco de papel sobre mesa escura com desenhos que mudam página a página (271–298 s), retorno à margem pintada e à serpente (299–317 s), balão de texto recortado de página (318–326 s).
- **327–359 s** — paisagem feita de texto impresso: colinas e céu de tipografia de livro, figura pequena atravessando (336–359 s).
- **360–435,5 s** — fio/mancha vermelha sobre papel (360–371 s), créditos manuscritos em vermelho sobre papel (377–431 s), título final "Sangro" (426–431 s) e desvanecimento.

Hipótese (não observação): a relação narração↔imagem não é afirmada sem escuta; identificar cada recorte como Bosch além do crédito observado é hipótese apoiada nas fontes, não observação própria detalhe a detalhe.

## Técnica/visual

Sistema: a página é o mundo — gravura anatômica, pintura clássica, livro de mesa, flipbook e texto impresso são a mesma matéria (papel) em escalas diferentes; a câmera entra na página, a mão real vira a folha e o vermelho (sangue/título/créditos) é a única cor-assinatura constante. Holds longos (diff mediano 0,09) com viradas de página como corte. O que ensina ao corpus: distinto do livro-guia de M136 (lyric) e da colagem de M148 — aqui arquivo pictórico vira cenário navegável e a tipografia impressa vira paisagem, sem letra de canção.

## Leitura humanizada

O corpo é lido como livro antigo: anatomia, pintura, página virada à mão. Para o motor, é o modelo de canção-confissão em que a letra mora dentro de um livro/arquivo próprio e a câmera mergulha na página até a palavra virar lugar.

## Custo de reprodução no motor

**Médio**: recorte/parallax de imagens de arquivo próprias ou em domínio público, virada de página, flipbook e paisagem de texto são compositing implementável; **alto** se exigir pintura clássica animada figura a figura ou desenho autoral equivalente. Justificativa: o sistema é montagem de materiais existentes com câmera virtual, não simulação.

## Transferência (sem copiar)

- Estilo: [STYLE-M167-livro-anatomia-bosch.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M167-livro-anatomia-bosch.md)
- Técnica: [TECH-M167-colagem-livro-flipbook.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M167-colagem-livro-flipbook.md)
- Princípio: [PRINCIPIO-M167-pagina-e-o-corpo.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M167-pagina-e-o-corpo.md)

Aplicação original: livro/arquivo próprio (fotos, gravuras de domínio público, manuscritos) como cenário, letra manuscrita em cor-assinatura, zoom que entra na página e texto que vira paisagem. Não copiar recortes, desenhos, narração nem a gravação. Isto é referência de pesquisa para o motor (teste/validação de capacidade de livro/página navegável), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (435,54 s), sistema visual distinto no corpus, evidências proporcionais ao nível profundo (contato 1 fps + 2 densas + capturas da passagem), limitações declaradas (sem escuta da narração; identificação fina dos recortes é hipótese/fontes).

## Registro da passagem integral

Passagem integral muted em Chrome/Xvfb (display :167, porta 8167), velocidade normal, sem seek nem pausa pelo operador: início 2026-12-14T13:27:21.313Z, fim 2026-12-14T13:38:49.319Z, duração 435.537 s, posição final 435.537 s, ended=True, 687 amostras de posição registradas; eventos: play em 0.000 s, playing em 0.000 s, pause em 435.537 s, ended em 435.537 s. Capturas periódicas da tela em `evidencias/M167/capturas-passagem-integral-M167.jpg`; log completo em `log-reproducao-integral-M167.json` e player em `player-passagem-integral-M167.html`. Áudio muted declarado: nenhuma escuta é alegada. Segunda passagem pausada = inspeção das folhas de contato e densas declaradas no método.
