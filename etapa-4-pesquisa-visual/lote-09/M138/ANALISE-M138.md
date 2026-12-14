# M138 — "Tumi Jantei Paro Naa" (Cheeni 2, SVF Music) — caligrafia bengali que sussurra no espaço vazio

**Status: ANALISADA_COMPLETA**. **Nível de esforço: INTERMEDIÁRIO** — escrita bengali ainda não coberta no corpus, em lyrical oficial de cinema de grande alcance; o sistema é claro e contido (caligrafia que se escreve e migra pelo enquadramento), sem a densidade de invenção de M137/M139, mas com valor de escrita, posicionamento e produto.

## Identificação e acesso
- Obra: lyrical de "Tumi Jantei Paro Naa" (তুমি জানতেই পারো না), primeira canção do filme bengali *Cheeni 2*, com a letra completa na tela em escrita bengali. Créditos declarados na descrição da fonte: voz de Mahtim Shakib, direção musical de Mainak Mazoomdar, letra de Nilanjan Chakraborty; em cena, Aparajita, Madhumita, Anirban e Soumya (título da fonte). Oficialidade **alta**: canal da gravadora (SVF Music), descrição declarando o lyrical com letra completa e links oficiais de áudio.
- Fonte direta: https://www.youtube.com/watch?v=fOedIT6-PdY — plataforma pública sem login, baixada com `yt-dlp` (`--no-check-certificates`) em 2026-12-13 (noite, fuso de Angelo); upload em 2023-07-21, coerente com a consulta. Sem contorno de DRM/login/paywall.
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 232,7 s). Data de consulta: 2026-12-13.
- Licença/origem: nenhuma licença declarada na fonte — obra protegida, análise interna apenas, não redistribuída; evidências só contato sheets reduzidas.
- Arquivo: 1920×1080, 25 fps, VP9+Opus, 5.816 frames decodificados, 71.049.675 bytes, SHA-256 `eb6e4cc1d096a3af69b58bd4f63929a1861cce5b45fd3d97c6476f457a66ab78`.
- Popularidade observada na fonte na consulta: 57.346.059 visualizações e 302.450 curtidas — o maior alcance dos três desta entrega.

## Método
Pipeline do lote: todos os **5.816 frames** decodificados e medidos, contato 1 fps + 2 densas a 2 fps (0–15 s: abertura em preto e branco, entrada da cor e da caligrafia; 70–85 s: café, gesto de alimentar e frase migrando de lado), envelope/onsets medidos sem escuta, passagem integral em velocidade normal no Chrome/Xvfb com áudio `muted` e log, segunda passagem de inspeção sobre as folhas. Observação separada de hipótese; sincronismo fino não é alegado (sem escuta). Não leio bengali: analiso o comportamento visual da escrita, não o conteúdo das frases.

## Inventário temporal (observado/medido)
- Diff mediano 1,44/255, p90 4,98 — montagem cinematográfica calma. **27 cortes candidatos** pelo limiar do pipeline (29,52; t = 3,48, 34,68, 44,12, 46,40, 54,24, 56,08, 65,84, 81,28, 85,32, 113,80, 127,00, 128,68, 132,84, 136,68, 139,80, 143,64, 146,76, 151,20, 163,08, 177,20, 182,84, 187,08, 192,12, 196,36, 198,44, 203,24, 205,00 s); 42 grupos diff ≥ 10 (33 a ≥ 18). Luma baixa e saturação média em torno de 30% nos blocos de cor (noite de café), com blocos em preto e branco de saturação perto de zero (0–5 s: 0,2%; 135–140 s: 1,4%) e cartão final parado (225–233 s, diff 0,0).
- Áudio medido: RMS mediano 0,1271, p95 0,2138, máximo 0,3047, silêncio 0,9%, 120 onsets pelo critério de salto — envelope de balada, sem escuta.

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–15 s — memória P&B, depois cor e escrita (densa).** Casal em preto e branco e mural pintado de rosto sorrindo (0–5,5 s), ainda sem letra; corte para o café noturno em cor, violão e luzinhas, e a caligrafia bengali entra se escrevendo palavra a palavra em duas linhas curtas (6,5–11 s); close do cantor com a frase sobre o corpo/violão e migrando (11,5–14,5 s).
2. **15–55 s — quarto, memória e café.** Quarto com casal na cama (15–18 s), memória P&B da mulher (18–23 s), café com violão e frase em posições variadas (23–40 s), conversa com laptop (40–44 s), closes com bokeh e frase ao lado do rosto (44–55 s).
3. **55–90 s — rua P&B e gesto (densa 70–85 s).** Memória P&B do casal (55–58 s), café de novo (58–65 s), rua noturna P&B com figura dançando/correndo (65–70 s), café com frase se completando (70–75 s), gesto de alimentar a parceira com a frase à esquerda e depois à direita (75,5–81 s), close com frase crescendo palavra a palavra ao lado do rosto (81,5–85 s), mulher comendo/pensativa (85–90 s).
4. **90–145 s — olhares e insônia.** Closes alternados dos dois com frase pequena nos respiros (90–104 s), quarto/insônia com celular em plano longo quase parado (104–127 s; blocos 105–125 s com diff mediano 0,16–0,47), closes e memória P&B (127–145 s).
5. **145–205 s — grupo e festa íntima.** Terraço/café com grupo de amigos, violão e frase migrando entre planos abertos (145–180 s), closes e conversa do grupo (180–205 s).
6. **205–233 s — quarto e cartão.** Abraço e quarto (205–224 s); cartão final parado com o título em bengali grande ao lado do casal (225–233 s) — a única vez em que a escrita vira cartaz.

## Técnica/visual
- **Gancho 1–3 s (observado)**: casal em preto e branco em close, sem letra — promessa de memória; a cor e a escrita só entram aos 6,5 s, como presente.
- **Escrita que se escreve**: a frase bengali cursiva branca aparece palavra a palavra (7–11 s; 82–84 s), em 1–2 linhas curtas, traço fino com sombra leve; o acúmulo imita caligrafia, não karaokê.
- **Migração e oclusão evitada**: a frase muda de lado conforme o plano — esquerda, centro, direita, sobre o violão — sempre no espaço livre, nunca sobre o rosto (12–14,5 s; 76–84,5 s). É o inverso de M139: aqui a letra foge do corpo.
- **Letterbox de produto**: barras pretas permanentes com logo SVF e redes na barra inferior separam "filme" de "lyrical de gravadora" e dão respiro à frase.
- **Hipótese (separada)**: a entrada da escrita junto com a cor sugere presente/memória como estrutura; sem escuta e sem ler bengali, não alego correspondência frase a frase.
- **Vertical/celular**: frase pequena e letterbox sofreriam em 9:16; pediria caligrafia maior e âncora inferior, perdendo a migração.
- **Interpretação**: a letra é pensamento sussurrado sobre a cena; a história manda, a escrita acompanha sem interromper.

## Leitura humanizada
Sensação: café noturno com luzinhas e uma frase escrita à mão no ar. Gancho: o P&B de memória que vira cor quando a escrita entra. Momento memorável: a frase se escrevendo ao lado do rosto sem tocá-lo (82–84 s) e o cartão final em que ela enfim cresce (225 s). O que a música ganha: intimidade e leitura sem sair da história. Espontâneo/artesanal/autoral: produto de gravadora bem acabado, sistema contido e repetível — não é preset de karaokê, é direção de posicionamento. Qualidade × popularidade: alcance enorme observado (57,3 milhões) com tipografia mínima — prova de que lyric de cinema pode ser quase só cena + caligrafia. Por que merece espaço entre 200: é a referência de escrita bengali e de âncora tipográfica que foge do rosto.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M138-a-letra-sussurra-no-espaco-vazio](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M138-a-letra-sussurra-no-espaco-vazio.md). Style: [STYLE-M138-caligrafia-bengali-cafe-noturno](../../BIBLIOTECA-DE-ESTILOS/STYLE-M138-caligrafia-bengali-cafe-noturno.md). Técnica: [TECH-M138-escrita-que-migra-e-foge-do-rosto](../../BIBLIOTECA-DE-TECNICAS/TECH-M138-escrita-que-migra-e-foge-do-rosto.md). Ideia original derivada: lyric de MPB romântica sobre cena noturna de bar, com caligrafia fina se escrevendo palavra a palavra e migrando pelos espaços vazios de cada plano, crescendo só no cartão final — sem usar filme, atores, frases ou gravação da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: obra integral de fonte pública sem login, inventário completo medido, contato 1 fps + 2 densas inspecionadas com timestamps, observação/interpretação separadas, cards e princípio produzidos. Limitações: sem escuta (muted) — sincronismo fino é hipótese; não leio bengali, análise do comportamento visual da escrita; download da plataforma não é licença.

## Registro da passagem integral (2026-12-13)
Reprodução visual real em janela do Chrome sobre display virtual Xvfb (:238), velocidade normal (`playbackRate=1`), áudio `muted` (sem escuta alegada), sem seek: início 2026-12-14T02:57:04.377Z, fim 2026-12-14T03:00:58.000Z (noite de 2026-12-13 no fuso de Angelo), duração reportada 232.654 s, posição final 232.654 s, `ended=true`, 233 amostras de posição (salto máximo 1.007 s, 0 pausadas), eventos: play@0.0s, playing@0.0s, pause@232.7s, ended@232.7s. Log bruto: `log-reproducao-integral-M138.json`; player: `player-passagem-integral-M138.html`; capturas da janela durante a reprodução: `evidencias/M138/capturas-passagem-integral-M138.jpg` (workspace de validação). Segunda passagem de inspeção pausada sobre contato 1 fps e as duas densas.
