# M075 — Di Santos — "Te Vejo Em Um Sorriso (Official Lyric Video)" — capa estática e script teal

**Status: ANALISADA_COMPLETA**.

## Identificação e acesso
- Obra: lyric video oficial em português, pop/reggae romântico de Di Santos (a descrição do item traz links de streaming Deezer/Spotify/Napster do single; agregadores datam o single de 2016). Classificação: **lyric direto** (linha de letra sobre capa fixa), fora do gospel. **Nacionalidade do artista não verificada** em fonte primária nesta rodada — declarado como obra em português/lusófona, sem afirmar "brasileiro" como fato documental (ver `../trocas-M073-M076.md`).
- Fonte direta: https://archive.org/details/DiSantosTeVejoEmUmSorrisoOnDeezerSpotifyOfficialLyricVideo — arquivo "Di Santos-Te Vejo Em Um Sorriso  on Deezer Spotify (Official Lyric Video).mp4" baixado do download oferecido pelo archive.org em 2026-12-13 (7.293.250 bytes, confere com os metadados; item publicado em 2017-05-16, sem criador declarado).
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 181,7 s). Data de consulta: 2026-12-13.
- Licença/origem: metadados sem licença declarada; obra protegida, análise interna apenas, não redistribuída; evidências só contato sheets reduzidas. Download oferecido não é licença de reutilização.
- Arquivo: 640×360, 29,97 fps, H.264+AAC, 5.446 frames, SHA-256 `421fd934951cca8ca58e6dd8e8603d643c17d207e9a9d904b7320974b37a1162`. A cópia não é master (360p); conclusões valem para ela.
- Popularidade: 136 downloads do item no archive.org observados em 2026-12-13; audiência original não verificável nesta rota.

## Método
Mesmo pipeline dos Lotes 1–5: todos os **5.446 frames** decodificados e medidos (decode integral 160×90, aspecto preservado), contato 1 fps + 2 densas a 2 fps (0–16 s, abertura/primeiras linhas; 84–100 s, interjeição repetida), envelope/onsets de áudio medidos sem escuta, passagem integral em velocidade normal no Chrome/Xvfb com áudio `muted` e log, segunda passagem de inspeção com pausas sobre as folhas e eventos. Observação separada de hipótese; sincronismo fino linha×verso não é alegado (sem escuta). Inventário integral no workspace; aqui vão CSV resumido, métricas e nota. Inventário computacional de todos os frames ≠ inspeção visual humana de cada frame.

## Inventário temporal (observado/medido)
- Diff mediano 0,03/255, p90 0,04, máximo 4,37: **nenhum corte e nenhum grupo de mudança** medido — a imagem é uma foto parada por 181,7 s (5.313 frames quase parados; os 61 com diff > 2 são trocas de linha/fades). Luma médio 109,8 e saturação 44,7%, estáveis em todos os blocos de 5 s (luma ~111 do início ao fim, queda só no fecho ~180 s).
- Áudio medido: RMS mediano 0,172, p95 0,3107, máximo 0,3778, silêncio 1,4%, 346 onsets — canção pop contínua (medição, não escuta).

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–16 s — capa que acende, primeira linha cedo.** Preto, a capa surge em fade (0,5–1,5 s): rosto de mulher segurando duas flores amarelas sobre os olhos, faixa amarela com "Di Santos" no topo, laterais borradas da mesma foto preenchendo o 16:9. Primeira linha ~2 s ("Te vejo num sorriso"), depois "Te vejo numa lembrança" (4–7 s), "Te vejo em qualquer lugar" (7–12 s), "Te vejo e me lembro / do tempo que ficamos juntos" (12–16 s). Hook 1–3 s: capa colorida + título da canção como primeira linha — o mais "correto" do quarteto.
2. **16–84 s — verso/refrão em script.** Linhas únicas em caligrafia teal no terço inferior, ~4 s cada, sem contorno nem sombra, sobre a foto (pele, cabelo, fundo claro): "Só queria a chance de viver com você outra vez" (23–29 s), "Será que é tarde para me desculpar?" (33–37 s), "Agora vejo que preciso de você pra viver" (45–53 s), retorno do refrão (57–84 s).
3. **84–100 s — interjeição como página.** "Ohhhh" em script teal segura ~15 s com a capa imóvel (densa) — o ponto mais parado da obra.
4. **100–181,7 s — repetições e fecho.** "E o tempo pode passar / mas não pode apagar" (100–117 s), refrão final (130–170 s), última linha "Te vejo num sorriso" e escurecimento ~180 s. Nenhuma variação visual em nenhum bloco.

## Técnica/visual
- **Gancho 1–3 s (observado)**: capa saturada (flores amarelas) + primeira linha aos 2 s. Gancho de capa de single, eficaz em miniatura.
- **Palavra×imagem**: a imagem ilustra o título (sorriso/flores/olhos tapados = "te vejo" sem ver) uma única vez e depois não responde a nenhuma frase; a letra vira legenda de karaokê sobre pôster.
- **Hierarquia/legibilidade**: a hierarquia é da capa (rosto/flores/faixa); a linha teal em script, sem suporte, perde contraste sobre pele e fundo claro — legível com esforço em 360p, frágil em celular. É o erro clássico de contraste calculado contra a média, não contra o fundo local.
- **Transições/movimento**: nenhum — nem zoom lento, nem respiro. Diff mediano 0,03 é a assinatura do áudio-com-foto.
- **Densidade/respiro**: densidade visual zero, textual baixa (linha a cada ~4 s); sobra tempo, falta mundo.
- **Interpretação**: lyric oficial de catálogo/streaming resolvido com a capa do single — economia compreensível para lançamento independente, mas como linguagem é o contraexemplo do quarteto: oficial não significa tipográfico.

## Leitura humanizada
Sensação: ouvir a música olhando a capa na prateleira. Gancho: as flores amarelas. Momento memorável: nenhum visual depois dos 3 s — e isso é o dado. O que a música ganha: presença em vídeo com custo mínimo; o que perde: qualquer chance de a letra virar imagem. Espontâneo/artesanal/autoral: artesanal de lançamento, molde de distribuidora. Por que merece espaço entre 300: documenta, com medição, o piso do lyric oficial em português fora do gospel — capa parada + script sem suporte — para o motor saber exatamente o que não fazer e o que a capa pode virar quando se abre.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M075](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M075-capa-nao-e-cenario.md). Style: [STYLE-M075](../../BIBLIOTECA-DE-ESTILOS/STYLE-M075-capa-estatica-script-teal.md). Técnica: [TECH-M075](../../BIBLIOTECA-DE-TECNICAS/TECH-M075-legenda-sobre-capa-sem-suporte.md). Ideia original derivada: capa original do motor como primeiro quadro que se abre — flores/objeto da capa recortados viram cenário, a linha ganha fonte desenhada com suporte de contraste e cada verso troca um elemento da cena. Sem usar foto, flores, faixa ou script da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: obra integral baixada da fonte que oferece download, classificação direta declarada com nacionalidade não verificada, inventário completo medido, contato 1 fps + 2 densas inspecionadas com timestamps, observação/interpretação separadas, cards e princípio produzidos. Limitações: sem escuta (muted) — sincronismo linha×verso não verificado; cópia em 360p; licença não declarada — obra protegida, uso interno.

## Registro da passagem integral (2026-12-13)
Reprodução visual real em janela do Chrome sobre display virtual Xvfb, velocidade normal (`playbackRate=1`), áudio `muted` (sem escuta alegada), sem seek: início 2026-12-13T20:23:25.149Z, fim 2026-12-13T20:26:27.955Z, duração reportada 181,719365 s, posição final 181,719365 s, `ended=true`, 182 amostras de posição (salto máximo 1,002 s, nenhuma pausada), eventos apenas play/playing no início e pause/ended no fim. Log bruto: `log-reproducao-integral-M075.json`; player: `player-passagem-integral-M075.html`; capturas da janela durante a reprodução (8, 53, 98 e 143 s de parede): `evidencias/M075/capturas-passagem-integral-M075.jpg` (workspace de validação). Segunda passagem de inspeção pausada sobre contato 1 fps e densas 0–16 s e 84–100 s.
