# M112 — Sepultura, "Ratamahatta" (1996, dir. Fred Stuhr)

**Status: ANALISADA_COMPLETA** · Território A (videoclipes/performance/narrativa) · **Nível de análise: profundo** — justificativa: música brasileira com direção de arte forte fora do palco comum — stop-motion de bonecos de massinha numa maquete de selva/beco/ritual, sem a banda em cena; sistema de miniatura narrativa ausente no corpus. Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps, inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: videoclipe de "Ratamahatta", Sepultura (álbum *Roots*, 1996; participação de Carlinhos Brown na faixa nas fontes consultadas), dirigido por Fred Stuhr e feito em stop-motion com bonecos, segundo as fontes consultadas; venceu Videoclipe de Rock no MTV Video Music Brasil 1997 nas fontes consultadas.
- Fonte legítima com download oferecido: https://archive.org/details/sepulturavideos — item-coleção "Sepultura Music Video Collection", creator declarado Sepultura, publicado no archive.org em 2024-07-20 (publicdate/addeddate conferidos nos metadados: 2024-07-20 23:27:58, anterior à consulta), uploader `themax.usuario23@gmail.com`, coleção opensource_movies; a descrição do item declara ser uma coleção encontrada "em algum lugar via torrent" — autoria do upload distinta da autoria da obra e tratada com cautela. Consulta e download em 2026-12-13. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: arquivo individual do clipe dentro do item (`Sepultura - Music Videos/09. Ratamahatta.mp4`, derivado h.264), 20.573.765 bytes, 640×480, 29,97 fps, 199,07 s, SHA-256 `5103ceabe9d606e42d9210f160babd9bcaa00624ea849f9a887b1f6ea310ce76`. Conclusões valem para este derivado.
- Licença: nenhuma licença livre declarada no item. Download oferecido não é licença; uso aqui é análise interna, sem redistribuição.
- Popularidade: o item-coleção registrava 785 downloads no archive.org na consulta de 2026-12-13 (número público do item, não da obra isolada); qualidade e popularidade avaliadas separadamente.

## Método

Pipeline do lote (decode integral com ffmpeg em escala reduzida preservando aspecto; diff/luma/saturação/nitidez via numpy; corte candidato diff ≥ max(18, p99,5) agrupado em 0,4 s; grupos de sensibilidade diff ≥ 10/18 agrupados em 0,25 s; blocos de 5 s; áudio RMS em janelas de 0,1 s, mono 8 kHz, onset = salto > 0,08 com RMS > 0,12). Folhas de contato inspecionadas visualmente: contato 1 fps integral (199 thumbs) e densas a 2 fps de 0–15 s e 85–100 s, em `~/workspace/motor-validacao/etapa-4-lote8/evidencias/M112/`. Áudio sempre `muted`: nenhuma escuta é alegada, nenhum sincronismo fino é afirmado; envelope/onsets são medição. Inventário computacional de todos os frames ≠ inspeção humana de cada frame. Observação e hipótese estão separadas abaixo; descrições de terceiros não foram usadas como observação própria.

## Inventário temporal (observado/medido)

Medição geral: 5.966 frames decodificados, diff mediano 3,37, p90 12,41, máximo 137,67; 1.485 frames quase parados (stop-motion segura poses) e 3.690 com diff > 2. Limiar de corte 41,05 → só 10 cortes candidatos, mas grupos diff ≥ 10 = 205 e diff ≥ 18 = 125: a agitação está dentro dos planos (boneco, câmera, luz), não na montagem. Luma médio 29,3, saturação média 77,9% (a maior desta frente), RGB médio [29,4; 28,7; 29,8] — maquete noturna muito saturada. Envelope: RMS mediano 0,0864, p95 0,1428, máximo 0,1824, silêncio 1,6%, 1 onset pelo critério do pipeline (a 112,2 s), sem escuta.

Blocos observados nas folhas (timestamps da cópia):

- **0–11,5 s** — preto, mapa em relevo da América do Sul com nuvens (1–4 s) e zoom contínuo para a copa verde da selva até as folhas encherem a tela (4,5–11 s, densa 0–15 s). Luma do bloco 0–5 s = 75,9 (mapa claro) caindo a 11,7 no bloco 5–10 s (selva escura).
- **11,5–27,2 s** — pouso no beco: casas coloridas de portas vermelhas, boneco magro e cachorro esquelético de olhos saltados (11,5–14,5 s), figura sentada na selva (16–18 s, 26 s), criaturas entre folhas (19–25 s). Bloco 20–25 s com diff mediano 9,12.
- **27,2–55,9 s** — selva e personagens grotescos entre folhas (27–44 s; bloco 35–40 s com o maior diff mediano da obra, 10,75), abertura para a rua da vila à noite (45–55 s). Cortes medidos a 27,160; 27,561; 29,096; 55,923 s.
- **55,9–85,7 s** — interiores e rua: figura de verde dançando/lutando no beco azul (62–71 s), letreiro de parede (68–69 s), criaturas e quedas (72–85 s). Luma sobe nos blocos 60–75 s (30,9–42,7).
- **85,7–111,1 s** — mulher de lenço vermelho com máscara surgindo atrás dela (87–91 s, densa 85–100 s), figura branca de olhos redondos (91,5–92 s, 95–95,5 s), criatura escura sob letreiro "XXX" com raio azul (92,5–99 s), rostos em névoa azul (99–111 s). Cortes medidos a 85,686; 99,466; 101,835; 102,269; 111,111 s; bloco 100–105 s é o mais claro da maquete (luma 53,0).
- **111,1–144,0 s** — interiores vermelhos e azuis: figura de capa vermelha (113–114 s), altar com caveiras (117–120 s), velho de colar de contas (122–123 s), rostos deformados em close azul (134–143 s). Corte medido a 127,194 s, o último pelo limiar alto.
- **144,0–168,0 s** — rua e interiores amarelos: figura de chapéu de cangaceiro (148–150 s), casas coloridas (151–155 s), retorno à selva com multidão de bonecos (156–165 s) e caldeirão vermelho em close (166–167 s).
- **168,0–192,0 s** — ritual ao redor do fogo/caldeirão: multidão de bonecos, mãos gigantes sobre a cena (172–174 s), figura de vermelho gesticulando (175–179 s), círculo ritual amplo (180–192 s). Diff mediano cai (blocos 185–195 s entre 0,52 e 4,25) — planos mais sustentados.
- **192,0–199,1 s** — fechamento com tocador de berimbau em plano médio (192–198 s), gesto final e preto.

Hipótese (não observação): identificar cada boneco com os nomes citados na letra (Zé do Caixão, Lampião, Zumbi etc., nas fontes consultadas) plano a plano exigiria escuta e sincronismo que não são afirmados; observa-se o imaginário (chapéu de cangaceiro, capa, ritual), não a correspondência verso a verso. Também é hipótese que o zoom mapa→selva→beco seja um único movimento de câmera sobre a maquete; na cópia ele lê como contínuo, sem corte medido entre 1,0 e 11,3 s além de grupos de diff intermediários.

## Técnica/visual

Sistema: Brasil como maquete habitável — zoom geográfico que pousa num beco, bonecos de massinha grotescos em cenários construídos, luz teatral por ambiente (selva verde, beco azul, interior vermelho, ritual de fogo) e narrativa por viagem entre cômodos da miniatura, sem banda, sem palco e sem tipografia de letra. O que ensina ao corpus: stop-motion narrativo brasileiro de direção de arte, distinto de arquivo TV (M002/M051/M071), roda de samba (M021), objeto gigante desenhado (M091) e animação cel (M006); a textura tátil e o grotesco são o sistema, não um filtro.

## Leitura humanizada

É um clipe que cheira a massinha e terra: o país vira maquete, os ícones populares viram bonecos deformados e a festa vira ritual em volta de um caldeirão. O zoom inicial (1–11 s) é uma declaração de território em dez segundos, e o fechamento no tocador de berimbau (192–198 s) devolve a maquete à música que a gerou. Para o motor, prova que miniatura com personagem sustenta narrativa inteira sem nenhum rosto real.

## Transferência (sem copiar)

- Estilo: [STYLE-M112-miniatura-clay-brasil-grotesco.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M112-miniatura-clay-brasil-grotesco.md)
- Técnica: [TECH-M112-stop-motion-miniatura-zoom-mapa.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M112-stop-motion-miniatura-zoom-mapa.md)
- Princípio: [PRINCIPIO-M112-zoom-do-mapa-ao-beco.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M112-zoom-do-mapa-ao-beco.md)

Aplicação original: maquete desenhada/fotografada pelo motor de um bairro, terreiro ou festa popular, com bonecos/recortes originais em stop-motion, câmera viajando do mapa ao beco e luz por ambiente. Não copiar bonecos, cenários, personagens-ícone tal como desenhados nem gravação do Sepultura. Isto é referência de pesquisa para o motor (teste/validação de capacidade de miniatura narrativa e stop-motion de recorte), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (199,07 s), sistema visual distinto no corpus e brasileiro fora do palco comum, evidências proporcionais ao nível profundo (contato 1 fps + 2 densas + capturas da passagem), limitações declaradas (derivado de coleção de origem declarada incerta pelo próprio item, correspondência boneco↔verso não afirmada, sem escuta, popularidade só do item-coleção).

## Registro da passagem integral

Chrome/Xvfb (display :98, porta 8918), velocidade normal, `muted`, sem saltos/seek/pausa pelo operador. Início wall 2026-12-14T01:22:48.292Z, fim wall 2026-12-14T01:26:09.015Z (UTC); duração reportada 199.066 s, posição final 199.066 s, `ended=true`; 200 amostras de posição; eventos: play a t=0, playing a t=0, pause a t=199.066 s, ended a t=199.066 s; capturas x11grab nos tempos de parede programados (8; 53; 98; 143; 188 s) montadas em `capturas-passagem-integral-M112.jpg` nas evidências. Limitações: display virtual, sem escuta de áudio, contenção de CPU da VM pode alongar a parede em relação à duração do vídeo; isso não é inspeção humana contínua de todos os frames.
