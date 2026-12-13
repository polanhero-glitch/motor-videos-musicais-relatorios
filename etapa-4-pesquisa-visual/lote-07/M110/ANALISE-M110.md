# M110 — Fernand Léger/Dudley Murphy, *Ballet Mécanique* (1924), versão Gestalt OrchestrA

**Status: ANALISADA_COMPLETA** · Território D (motion/visualizers/experimental) · **Nível de análise: profundo** — justificativa: montagem rítmica de objetos/números/rostos em loop com palavra que se decompõe em forma dançante; sistema de repetição/escala diretamente transferível ao motor. Esforço proporcional: contato 1 fps integral (787 thumbs), 2 densas a 2 fps (zeros e garrafas), inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: *Ballet Mécanique* (1924), concebido/escrito/codirigido por Fernand Léger e Dudley Murphy, fotografia com Man Ray, nas fontes consultadas; estreia silenciosa em 24 de setembro de 1924 em Viena; durações variam por versão nas fontes (11–19 min). A partitura de George Antheil era mais longa que o filme e só foi casada em restaurações posteriores — **não é a trilha desta cópia**.
- Versão analisada: a do item, com "music mashup by Gestalt OrchestrA" (música de "Objet petit Dada") declarado na descrição do item — trilha posterior; imagem analisada como filme de 1924, som como camada declarada desta versão, sem alegar sincronismo original.
- Fonte legítima com download oferecido: https://archive.org/details/BalletMecanique_1924_Man_Ray_Fernand_Leger_Dudley_Murphy_DADA_Visual_Poetry — item "Le Ballet MEcanique: Man Ray [cinematographer], Fernand Leger and Dudley Murphy [directors]", creator Fernand Leger, publicado no archive.org em 2015-04-04, uploader `morne@free.fr`. Consulta e download em 2026-12-13. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: arquivo original do item, 70.160.593 bytes, 640×512, 25 fps, 787,32 s, SHA-256 `bc28634e012332bb190de5dddc214a6d009521aaecd44b6af3519289ee1c2934`.
- Licença: `licenseurl` declarada no item é CC BY-NC-SA 3.0 — declaração do uploader, que não cobre necessariamente filme e música incorporados; tratada como declaração, não como licença da obra. Análise interna, sem redistribuição.
- Popularidade: não verificável a partir do item consultado; qualidade e popularidade separadas.

## Método

Pipeline do lote (decode integral, diff/luma/saturação, cortes candidatos, grupos de sensibilidade, blocos de 5 s, envelope RMS/onsets). Folhas inspecionadas visualmente: contato 1 fps integral (787 thumbs, 14 colunas × 110 px) e densas a 2 fps de 440–455 s e 714–729 s, em `~/workspace/motor-validacao/etapa-4-lote7/evidencias/M110/`. Áudio `muted`: sem escuta; envelope é medição do mashup posterior. Inventário computacional ≠ inspeção humana de cada frame.

## Inventário temporal (observado/medido)

Medição geral: 19.683 frames, diff mediano 5,74, p90 23,21; limiar de corte 69,66 → 64 cortes candidatos extremos, mas 1.151 grupos a diff ≥ 10 e 829 a diff ≥ 18 — é o filme mais "cortado" do lote, montagem rápida contínua. Saturação média baixa (P&B) com picos nos flashes de cor pintada: bloco 95–100 s = 27,6%, 160–175 s = 17,7–29,8%, 275–280 s = 34,0%, 325–330 s = 43,6%, 565–575 s = 11,0–44,7%, 645–670 s = 16,5–44,2%. Envelope do mashup: RMS mediano 0,0336, p95 0,0995, máximo 0,2713, silêncio 4,0%, 43 onsets pelo critério do pipeline, sem escuta.

Blocos observados nas folhas:

- **0–35 s** — créditos desenhados, Charlot cubista desarticulado, mulher no balanço, título manuscrito "présentent le Ballet Mécanique" (~18–20 s).
- **35–94 s** — objetos isolados sobre fundo neutro: números "1 2 3" (36 s), garrafas (38 s), chapéu (39–41 s), boca de Kiki em close sorrindo (42–55 s), esferas/pendulum e formas girando (56–94 s).
- **95–161 s** — formas geométricas coloridas (triângulo/círculo verde-água 95–100 s), engrenagens e utensílios de cozinha girando (101–125 s), olhos de Kiki abrindo/fechando (126–131 s), caleidoscópio de rostos/objetos (132–161 s).
- **162–266 s** — formas roxas/azuis (162–173 s), colagem de letras/formas (174–209 s), máquinas/pistões e sorriso intercalado (210–266 s; diff mediano dos blocos 210–270 s = 13,2–24,5, trecho mais agitado).
- **267–391 s** — rua/carro, formas azuis/amarelas (276–279 s), engrenagens e rodas de parque (280–324 s), círculos amarelos (325–330 s), rostos de cabeça para baixo e olhos (336–391 s).
- **392–443 s** — lavadeira subindo a escada com o fardo em loop, intercalada com a boca sorrindo (392–443 s no contato): ação humana como engrenagem.
- **440–531 s** — palavra→número→forma (densa 440–455 s): zero gigante sozinho (441–443,5 s), frase inteira "ON A VOLÉ UN COLLIER DE PERLES DE 5 MILLIONS" (444–448,5 s), depois só os zeros — dois, três, perto, longe (449–455 s) — dançando até ~503 s, inclusive espelhados e de cabeça para baixo (504–531 s); diff mediano cai a 1,2–2,8 nos blocos 440–535 s: o ritmo aqui é troca de escala, não agitação de frame.
- **532–667 s** — rostos de perfil e sorrisos (534–568 s), formas azuis (569–573 s), colares/pérolas girando (574–583 s), utensílios e números "12/25" (584–643 s), círculos azuis/verdes (644–667 s).
- **668–747 s** — pernas de manequim com liga (668–688 s), chapéu e olho alternando (689–713 s), cabeça de Kiki girando e close de olhos/boca (714–718,5 s, densa 714–729 s), garrafas em fila alternando em pé/deitadas (719–747 s, densa: alternância a cada ~0,5–1 s).
- **748–787,3 s** — mulher no balanço e Charlot desarticulado fechando (748–783 s), preto final (785–787,3 s; luma do bloco final = 0,1).

Hipótese (não observação): a relação desta montagem com a partitura de Antheil não é avaliável nesta versão; o ritmo observado é o da edição e, no som, o do mashup posterior medido sem escuta.

## Técnica/visual

Sistema: poucos elementos repetidos com variação mínima — objeto cotidiano isolado, número/palavra gigante, fragmento de rosto, forma geométrica colorida — alternando escala, orientação (em pé/deitado, espelhado, de cabeça para baixo) e duração, com corte seco. Dois gestos centrais: a palavra que se decompõe no número e o número que vira forma rítmica (444–531 s), e o loop de ação humana como engrenagem (lavadeira, 392–443 s). Custo no motor: baixo (recorte + transformação), sofisticação na partitura de repetições e no pulso. Distinto no corpus: não é edit autoral narrativo (território C), não é lyric — é montagem-objeto como visualizer.

## Leitura humanizada

É uma feira de objetos dançando: garrafa, chapéu, zero, boca, olho, perna de manequim — tudo ganha o mesmo estatuto rítmico, e a frase do colar de cinco milhões, depois de lida, vira tambor de zeros por um minuto. A lavadeira subindo a escada para sempre, intercalada com um sorriso, é a piada e a tese: gente também é máquina quando o ritmo manda. Para MPB rítmica e canção-lista, é a matriz de como fazer muito com pouquíssimos elementos sem cair em GIF.

## Transferência (sem copiar)

- Estilo: [STYLE-M110-objetos-que-dancam.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M110-objetos-que-dancam.md)
- Técnica: [TECH-M110-loop-de-objeto-e-numero.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M110-loop-de-objeto-e-numero.md)
- Princípio: [PRINCIPIO-M110-o-numero-danca.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M110-o-numero-danca.md)

Aplicação original: 6–8 objetos reais da letra fotografados/recortados isolados, 2–3 estados por objeto (escala/orientação), frase-chave mostrada inteira uma vez e decomposta no número/letra forte dançando no pulso, loop de ação curta como engrenagem. Não copiar imagens, sequência, frase nem objetos de 1924; não confundir o mashup com Antheil. Referência de pesquisa para o motor (montagem rítmica de baixo custo), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — filme integral nesta versão (787,32 s), sistema de loop objeto/número distinto no corpus, evidências proporcionais ao nível profundo, limitações declaradas (trilha posterior declarada, licença do uploader não cobre incorporados, durações variam por versão, sem escuta).

## Registro da passagem integral

Chrome/Xvfb (display :97, porta 8917), velocidade normal, `muted`, sem saltos/seek/pausa pelo operador. Início wall 2026-12-13T22:29:42.089Z, fim wall 2026-12-13T22:42:50.769Z (UTC); duração reportada 787,320 s, posição final 787,320 s, `ended=true`; 788 amostras de posição; eventos: play/playing a t=0, pause/ended a t=787,320 s; capturas x11grab programadas (8; 53; 98; 143; 188; 233; 278; 323; 368; 413; 458; 503; 548; 593; 638; 683; 728; 773 s de parede) montadas em `capturas-passagem-integral-M110.jpg` nas evidências. Limitações: display virtual, sem escuta de áudio (a trilha da cópia é o mashup posterior declarado); parede (~789 s) próxima da duração do vídeo nesta passagem; não é inspeção humana contínua de todos os frames.
