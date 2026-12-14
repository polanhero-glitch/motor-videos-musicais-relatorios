# M131 — Chico Science & Nação Zumbi, "Maracatu Atômico" (videoclipe, 1996, dir. Raul Machado)

**Status: ANALISADA_COMPLETA** · Território A (videoclipes/performance/narrativa) · **Nível de análise: profundo** — justificativa: direção de arte manguebeat canônica ausente no corpus; capítulos de matéria (lama, caboclo, fachada, palco) com grande-angular e cor saturada são sistema transferível ao motor, distinto de palco de arquivo e de coreografia. Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps, inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: videoclipe de "Maracatu Atômico", Chico Science & Nação Zumbi (álbum *Afrociberdelia*, 1996; canção originalmente de Jorge Mautner, 1974, segundo as fontes consultadas), dirigido por Raul Machado e filmado em 1996 (abril, segundo uma das fontes). A participação de Gilberto Gil é mencionada na descrição do upload; a identidade de cada figura nas folhas não foi afirmada só pela imagem.
- Fonte legítima pública sem login: https://www.youtube.com/watch?v=_G63uF288T4 — "Chico Science & Nação Zumbi - Maracatu Atômico (New Remastered Copy)", publicado em 2010-05-18 pelo canal `Raul Machado`, o próprio diretor, com relato em primeira pessoa da filmagem em 16 mm no Recife na descrição. Autoria do upload coincide com a direção; distinta da autoria da faixa. Consulta e download em 2026-12-13/14. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: 35.600.849 bytes, 982×720, 29,97 fps, 283,91 s (inventário: 283,85 s), codec AV1, SHA-256 `b8950de8fafd0daec4a2cb855f98f686060a29433770bdd84280d39a11182290`.
- Licença: nenhuma licença livre declarada no upload. Download público não é licença; uso aqui é análise interna, sem redistribuição.
- Popularidade: 6.082.923 visualizações no upload na consulta (número público do upload); qualidade e popularidade avaliadas separadamente.

## Método

Pipeline do lote (decode integral com ffmpeg em escala reduzida preservando aspecto; diff/luma/saturação/nitidez via numpy; corte candidato diff ≥ max(18, p99,5) agrupado em 0,4 s; grupos de sensibilidade diff ≥ 10/18 agrupados em 0,25 s; blocos de 5 s; áudio RMS em janelas de 0,1 s, mono 8 kHz, onset = salto > 0,08 com RMS > 0,12). Folhas de contato inspecionadas visualmente: contato 1 fps integral (284 thumbs) e densas a 2 fps de 72–87 s e 135–150 s, em `~/workspace/motor-validacao/etapa-4-lote9/evidencias/M131/`. Áudio sempre `muted`: nenhuma escuta é alegada, nenhum sincronismo fino é afirmado; envelope/onsets são medição. Inventário computacional de todos os frames ≠ inspeção humana de cada frame. Observação e hipótese estão separadas abaixo; descrições de terceiros não foram usadas como observação própria.

## Inventário temporal (observado/medido)

Medição geral: 8.507 frames decodificados, diff mediano 9,99, p90 30,1, máximo 192,49; 1.738 frames quase parados e 6.538 com diff > 2. Limiar de corte 87,44 (p99,5 altíssimo: a agitação interna satura o detector) → 42 cortes candidatos; grupos diff ≥ 10 = 490 e diff ≥ 18 = 351 — montagem e movimento densos dentro de capítulos reconhecíveis. Luma médio 100,3, saturação média 68,8%, RGB médio [129,5; 100,0; 71,3] — imagem quente e saturada. Envelope: RMS mediano 0,2353, p95 0,3041, máximo 0,3868, silêncio 0,7%, 253 onsets pelo critério do pipeline, sem escuta.

Blocos observados nas folhas (timestamps da cópia):

- **0–29 s** — close escuro de figurino de caboclo: fitas, penas, óculos escuros, rosto colado na lente; saturação alta e fundo quase preto (blocos 0–25 s com luma 43–69).
- **30–49 s** — corpos cobertos de lama sobre pedra contra céu azul saturado, contra-plongée de grupo; luma sobe (74–101) e a saturação chega a 87,2% no bloco 30–35 s.
- **50–71 s** — homem de camisa amarela em grande-angular diante de fachada antiga, rosto deformado pela proximidade; blocos mais claros (luma 114–131) e diff mediano menor (5,5–9,0): capítulo de respiro relativo.
- **72–95 s** — rua/procissão de caboclos com lanças, palmeiras e céu claro, câmera dentro do grupo (densa 72–87 s: óculos de aviador, cabeleira amarela/vermelha, fitas em movimento). Blocos 75–90 s com diff mediano 24,6–26,9, dos maiores da obra; cortes medidos a 76,143; 77,110; 78,545; 79,880; 81,048; 92,826 s.
- **96–117 s** — retorno dos corpos de lama contra céu azul, agora com mais escala de grupo e gestos para a câmera.
- **118–134 s** — retorno da fachada/camisa amarela em grande-angular, com figuras nas janelas/porta.
- **135–156 s** — virada de registro: palco P&B e fundo branco estourado com figura sem camisa (135–149 s, densa 135–150 s; saturação dos blocos cai a 24,8–29,1%), depois palco colorido quente (150–156 s). Cortes medidos a 134,501; 137,404; 139,973; 142,309; 144,945; 146,913; 149,783; 155,355 s.
- **157–209 s** — alternância rápida de motivos já apresentados: lama/pedra, caboclos na rua, fundo branco, palco; bloco 170–175 s quase branco (luma 177,4, diff 3,19).
- **210–263 s** — montagem mais fragmentada (cortes medidos frequentes entre 209,810 e 259,259 s): rua, palco P&B, fundo branco (234–239 s, luma 184,0), palco laranja (245–251 s) e retorno de caboclos (255–263 s).
- **264–283,9 s** — palco verde saturado (blocos 265–280 s com saturação 90,4–97,5% e diff mediano ≤ 1,13: imagem quase chapada de cor) e fecho vermelho (281–283 s).

Hipótese (não observação): que os capítulos correspondam a seções específicas da faixa (verso/refrão) não é afirmado sem escuta; afirma-se o retorno visual dos motivos. Também é hipótese a identidade do homem de camisa amarela como convidado citado na descrição.

## Técnica/visual

Sistema: capítulos de matéria/lugar com cor-campo própria (lama+azul, fachada+amarelo, rua+verde de palmeira, palco P&B/branco, palco verde), grande-angular que deforma rosto e arquitetura, figurino como textura e retorno de motivos como refrão visual. Não há tipografia de letra na tela; a identidade vem do corpo e do lugar. O que ensina ao corpus: direção de arte brasileira de território sem palco genérico, distinta de arquivo de TV (M002/M004/M071), roda de samba (M021), mesa de bar (M052), clay brasileiro (M112) e coreografia-disco (M111).

## Leitura humanizada

O clipe filma o mangue como colagem viva: o caboclo de lança usa óculos de aviador, o corpo de lama posa contra um céu de cartão-postal e a fachada antiga entorta na lente. Nada é explicado; a tese — tradição e tecnologia no mesmo corpo — está em cada frame. Para o motor, é a prova de que matéria e lente fazem direção de arte sem cenário caro, e de que retornar um motivo vale mais que inventar um novo a cada verso.

## Transferência (sem copiar)

- Estilo: [STYLE-M131-mangue-saturado-caboclo-lama.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M131-mangue-saturado-caboclo-lama.md)
- Técnica: [TECH-M131-capitulos-de-materia-grande-angular.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M131-capitulos-de-materia-grande-angular.md)
- Princípio: [PRINCIPIO-M131-tradicao-com-oculos-de-aviador.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M131-tradicao-com-oculos-de-aviador.md)

Aplicação original: capítulos de matéria do lugar da canção com cor-campo por capítulo, deformação grande-angular simulada, tipografia como fita/placa do cenário ocluída pelos corpos e retorno de motivos. Não copiar figurino de caboclo de lança, rostos, locações nem a gravação. Isto é referência de pesquisa para o motor (teste/validação de capacidade de capítulos de matéria e cor-campo), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (283,91 s), sistema visual distinto e brasileiro no corpus, evidências proporcionais ao nível profundo (contato 1 fps + 2 densas + capturas da passagem), limitações declaradas (cópia remasterizada pelo diretor, identidades/locações exatas de terceiros, sem escuta).

## Registro da passagem integral

Passagem integral muted em Chrome/Xvfb (display :231, porta 9131), velocidade normal, sem seek nem pausa pelo operador: início 2026-12-14T02:36:58.658Z, fim 2026-12-14T02:44:12.646Z, duração 283.910 s, posição final 283.910 s, ended=True, 433 amostras de posição registradas; eventos: play em 0.000 s, playing em 0.000 s, pause em 283.910 s, ended em 283.910 s. Capturas periódicas da tela em `evidencias/M131/capturas-passagem-integral-M131.jpg`; log completo em `log-reproducao-integral-M131.json` e player em `player-passagem-integral-M131.html`. Áudio muted declarado: nenhuma escuta é alegada. Segunda passagem pausada = inspeção das folhas de contato e densas declaradas no método.
