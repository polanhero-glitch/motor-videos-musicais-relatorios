# M026 — "Passinho Foda: Treino de Quarta!" (Samuel Samuka Silva / Os Dancy, 2019) — o corpo inteiro na praça vertical

**Status: ANALISADA_COMPLETA**.

## Identificação e acesso
- Obra: registro de treino de passinho — dança brasileira de rua nascida nas favelas do Rio, mistura de funk, samba, capoeira, frevo e break — filmado em vertical numa praça à noite: um dançarino solo, de camiseta branca, bermuda preta e descalço, executa sequências de passinho diante de parede de grafite, com assinatura "@Os Dancy / @DancySamuka" em vermelho no canto inferior. Entra pelo subterritório dança brasileira filmada, fora do ecossistema K-pop: dança de rua brasileira em formato vertical nativo, corpo inteiro, plano único.
- Fonte direta: https://archive.org/details/treino-de-quarta — arquivo "Treino de quarta!.mp4" baixado do download oferecido pelo archive.org em 2026-12-13 (30.349.268 bytes, confere com os metadados do item; criador declarado: Samuel Samuka Silva; data declarada: 2019-09-26; descrição declarada: "Treino de quarta!…").
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 101,73 s). Data de consulta: 2026-12-13.
- Licença/origem: metadados sem licença declarada; obra protegida, análise interna apenas, não redistribuída; evidências só contato sheets reduzidas. Download oferecido não é licença de reutilização.
- Arquivo: 720×1280 (vertical 9:16), 29,96 fps, H.264+AAC, 3.048 frames, SHA-256 `021cb5fde24d47695ad595075eaf75bf84e7e46586e2aaaf50b8b3a5cff2a263`. A cópia não é master; conclusões valem para ela.

## Método
Mesmo pipeline dos Lotes 1–2 (adaptação do piloto M001): todos os **3.048 frames** decodificados e medidos (decode integral 90×160, aspecto preservado), contato 1 fps + 2 densas (14–30 s, primeira sequência acrobática; 88–102 s, fecho com braços altos e saída), envelope/onsets de áudio medidos sem escuta, passagem integral em velocidade normal no Chrome/Xvfb com áudio `muted` e log, segunda passagem de inspeção com pausas sobre as folhas e eventos. Observação separada de hipótese; sincronismo fino passo×batida não é alegado (sem escuta). Inventário integral no workspace; aqui vão CSV resumido, métricas e nota.

## Inventário temporal (observado/medido)
- Diff mediano 4,14/255, p90 7,47, diff máximo apenas 15,06 e **zero cortes detectados** (limiar 18,0): é um plano único contínuo de 101,7 s, sem montagem. Só 1 frame quase parado (≤0,6) — mesmo nos respiros, corpo e câmera de mão se movem. Luma médio 101,0, saturação média 26,6% (RGB médio 117/99/88, concreto quente sob luz de praça). Bloco mais agitado: 20–30 s (diff mediano 6,94, sequência acrobática); mais quietos: 0–10 s (1,81, aquecimento) e 70–80 s (2,87, alongamento/respiro). O bloco final 100–101,7 s marca 8,66 porque o dançarino sai andando e a câmera acompanha.
- Áudio medido: RMS mediano 0,176, p95 0,273, máximo 0,337, silêncio 0,0%, 67 onsets pelo critério de salto de RMS em 101,7 s — envelope contínuo e denso, compatível com funk tocando na praça durante todo o treino (hipótese; sem escuta, não afirmo qual música nem correspondência passo×batida). Medição de envelope não prova sincronismo.

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–14 s — aquecimento e enquadramento.** O dançarino se posiciona no concreto, gesticula, testa passos curtos (0–13 s); a câmera de mão ajusta a distância até o corpo inteiro caber com folga de chão e sombra. A assinatura vermelha já está no canto: o vídeo nasce como post, não como registro neutro.
2. **14–30 s — primeira sequência acrobática.** Braços abertos em cruz, joelho alto alternado, saltos com perna dobrada, giros, agachamento baixo e retomada (14–29,5 s, densa). É o bloco mais agitado medido (20–30 s, diff mediano 6,94). A sombra longa no concreto duplica cada gesto — segunda coreografia no chão.
3. **30–48 s — deslocamento e grafite.** Sequências laterais diante da parede grafitada (30–39 s), volta para a frente da câmera com passos marcados e pausas curtas de pose (40–47 s). O fundo muda porque o corpo anda, não porque a câmera corta.
4. **48–64 s — respiro dentro do treino.** Passos menores, quase parados, olhando para a câmera (48–54 s), agachamento e giro (55–57 s), retomada (58–63 s). O treino mostra o cansaço e a concentração entre sequências — estrutura de esforço e pausa, não de show contínuo.
5. **64–88 s — alongamento e segunda retomada.** Andando devagar, mãos na cintura (64–71 s), tronco dobrado em alongamento de costas (72–78 s, bloco quieto medido), retomada com braços e passos (80–87 s). Uma criança atravessa o fundo (85–88 s): a praça continua existindo ao redor do treino.
6. **88–101,7 s — fecho e saída.** Braços cruzados e depois altos sobre a cabeça (88–92 s), salto com braço estendido (93–95 s), giros rápidos de perna (96–100 s) e o dançarino sai andando de perfil (100–101,7 s, densa). Sem pose final de palco: o vídeo termina porque o treino parou.

## Técnica/visual
- **Plano único vertical**: zero cortes medidos em 101,7 s; formato 9:16 nativo com corpo inteiro, chão e sombra dentro do quadro. A câmera de mão acompanha em pequenos ajustes, sem nunca fragmentar o corpo — contraponto direto ao fragmento corporal e à montagem rápida do clipe comercial.
- **Sombra como segundo dançarino**: a luz da praça projeta sombra longa e nítida no concreto (visível em toda a densa 14–30 s); cada salto e giro ganha eco gráfico no chão, de graça, sem efeito.
- **Assinatura-assinatura**: "@Os Dancy" em vermelho no canto inferior durante toda a obra — o @ como marca de autoria de rua, equivalente vernacular da cartela-assinatura do filme de dança comercial (M020), mas desenhado pelo próprio dançarino sobre o próprio vídeo.
- **Estrutura esforço/respiro**: sequências acrobáticas alternam com aquecimento, pausa, alongamento e saída andando; o diff medido por bloco desenha essa curva (1,81 → 6,94 → 2,87 → fecho). O treino, não o espetáculo, é a forma.
- **Relação com a música (hipótese sem escuta)**: o envelope contínuo e os 67 onsets medidos são compatíveis com funk de praça marcando as sequências; afirmo o comportamento visual e a medição, não o sincronismo fino passo×batida.
- **Interpretação**: é a dança brasileira de rua em seu formato contemporâneo real — vertical, plano único, praça, grafite, assinatura no canto — o oposto do palco neon: aqui quem filma, dança e assina é a mesma cultura.

## Leitura humanizada
Sensação: estar na praça à noite vendo um treino de verdade, com cansaço, sombra e criança passando atrás. Gancho: a primeira sequência acrobática (14–20 s), quando o corpo sai do aquecimento e voa com os braços em cruz. Momento memorável: o salto com joelho alto e sombra duplicada no concreto (16–17,5 s) e a saída andando sem pose final (100–101,7 s). O que a música ganha: um corpo brasileiro inteiro, descalço, marcando o ritmo no chão da praça — a batida vira desenho de pernas e sombra. Espontâneo/artesanal/autoral: espontâneo e autoral ao mesmo tempo; é treino filmado para postar, com assinatura própria. Por que merece espaço entre 300: é a referência de dança brasileira filmada em formato vertical nativo e plano único, gramática diretamente transferível para o motor 1080×1920 sem copiar passo, pessoa ou praça.

## Transferência (sem copiar)
Princípio: ver `../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M026-respiro-entre-sequencias.md`. Ideia original derivada: edit vertical de funk/samba em plano único desenhado — recorte de dançarino original de corpo inteiro sobre chão de concreto fotografado, sombra longa animada duplicando o gesto, sequências rápidas alternando com respiros de alongamento e o @tchelo.mp4 assinado no canto como marca de rua, sem usar imagem, passos ou assinatura da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: obra integral baixada da fonte que oferece download, inventário completo medido, contato 1 fps + 2 densas inspecionadas com timestamps, observação/interpretação separadas, cards e princípio produzidos. Limitações: sem escuta (muted), sincronismo fino é hipótese; licença não declarada — obra protegida, uso interno; registro de treino com câmera de mão e assinatura sobreposta, não produção de palco — declarado como tal.

## Registro da passagem integral (2026-12-13)
Reprodução visual real em janela do Chrome sobre display virtual Xvfb, velocidade normal (`playbackRate=1`), áudio `muted` (sem escuta alegada), sem seek: início 2026-12-13T16:55:25.147Z, fim 2026-12-13T16:57:07.651Z, duração reportada 101.725692 s, posição final 101.725692 s, `ended=true`, 102 amostras de posição (salto máximo 1.003 s, nenhuma pausada), eventos apenas play/playing no início e pause/ended no fim. Log bruto: `log-reproducao-integral-M026.json`; player: `player-passagem-integral-M026.html`; capturas da janela durante a reprodução (8, 53, 98 s): `evidencias/M026/capturas-passagem-integral-M026.jpg` (workspace de validação). Segunda passagem de inspeção pausada sobre contato 1 fps e densas 14–30 s e 88–102 s.
