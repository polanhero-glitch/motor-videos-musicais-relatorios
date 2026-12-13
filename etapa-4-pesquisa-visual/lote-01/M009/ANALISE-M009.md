# M009 — Rhythmus 21 (Hans Richter, 1921)

**Status: ANALISADA_COMPLETA** · Território: MATÉRIA / cinema absoluto — visualizer de formas, luz e ritmo

## Identificação e acesso
- Obra: *Rhythmus 21* (*Film ist Rhythmus*), Hans Richter, 1921; filme absoluto em P&B, originalmente mudo. Cartões na cópia: "UN FILM DE HANS RICHTER", "Réalisé en 1921" (10–16 s) e "fin." (~193 s).
- URL direta: https://archive.org/details/Rhythmus21 · arquivo baixado: https://archive.org/download/Rhythmus21/Rhytmus21_512kb.mp4
- Criador: Hans Richter. A cópia é uma edição posterior com música composta e executada por Sue Harshe (cartão final, 194–202 s; "Special contents of this edition © 2005") — **a trilha não é de 1921** e não é tratada como parte original da obra.
- Duração da cópia: 202,26 s (3:22, incluindo cartões de edição); 320×240, 29,98 fps, 6.051 frames (H.264) + AAC; 14.580.916 bytes; SHA-256 `5b6e4e41ea847e0fb9dff58a123442811fbc4dc9c94acbcfdd74a021e89516c4`.
- Data de consulta: 2026-12-13. **Status de acesso: LOCAL_COMPLETO** (download oferecido pelo archive.org).
- Licença/origem: o item não declara licença nos metadados; obra de 1921 (publicada há mais de um século), baixada da oferta pública do archive.org para análise interna. Não se afirma domínio público universal (Richter morreu em 1976; prazos variam por país) nem licença de reuso; evidências limitadas a contato sheets reduzidas, obra não redistribuída.

## Inventário temporal (observado/medido)
Decodificação integral dos 6.051 frames: diff mediano 1,27/255, p90 5,90, máximo 230,9 (inversões totais preto↔branco em 33,09 s e 34,99 s, 100% dos pixels alterados); 1.760 frames praticamente parados (cartões e formas em hold); brilho médio 58,5, saturação 0,16 (P&B puro). 41 eventos de mudança brusca candidatos em `metricas-resumo-M009.json`; CSV completo em `inventario-frames-M009.csv`. Contato 1 fps e densa das inversões de escala (60–69 s, 5 fps) em `../evidencias/M009/`.
Blocos (observação): cartão de edição 0–10 s · cartões de autoria 10–16,5 s · retângulos verticais que nascem/encolhem 17–27 s · quadrado que pulsa e some 27–33 s · faixas horizontais e inversão total do campo 33–40 s · retângulos em grade instável 40–52 s · quadrados que crescem até tomar o quadro e recuam 52–74 s (densa 60–69 s: dois retângulos encolhem, corte para campo branco quase total em 61,5 s, retorno ao quadrado pequeno em 63,4 s — alternância grande/pequeno a cada ~1–2 s) · formas pequenas e esparsas, campo escuro 74–96 s · blocos que se montam como arquitetura 96–120 s · composição mais densa, retângulos sobrepostos 120–150 s (diff mediano sobe para 2,01 em 120–140 s) · campo claro com formas pretas (inversão de polaridade sustentada) 150–176 s, brilho médio do bloco 160–180 s = 126 · faixas verticais e retorno ao escuro 176–192 s · quadrado preto em campo branco, "fin." e créditos da edição 192–202 s.

## Duas passagens
- **Passagem 1 — integral, velocidade normal:** 2026-12-13, 11:55:41–11:59:06 America/Sao_Paulo (14:55:41–14:59:06 UTC); duração reportada 202,261 s, posição final 202,261 s, `ended=true`, 411 amostras, eventos apenas play/playing no início e pause/ended no fim — nenhum seeking/seeked/waiting/stalled, nenhuma amostra pausada. Procedimento: reprodução visual real em Chrome for Testing 158.0.8127.107 sobre Xvfb (display virtual, como no M001), página local mínima com `<video>` (player em `player-passagem-integral.html`), playbackRate=1,0, amostras a cada 500 ms, log bruto em `log-passagem-integral-M009.json`, capturas da janela durante a reprodução inspecionadas visualmente em `../evidencias/M009/capturas-passagem-integral-M009.jpg`. Áudio **muted**; nenhuma escuta é alegada. A trilha da cópia é de 2005 (Sue Harshe), não da obra de 1921; o envelope medido (`audio-envelope-M009.json`: silêncio nos cartões iniciais, RMS ~0,21 nos blocos centrais, queda em 160–170 s e 190–200 s) descreve só essa edição.
- **Passagem 2 — pausas/inspeção:** contato 1 fps integral + densa 60–69 s; eventos: nascimento dos retângulos (18 s), inversão total (33,09 s), alternância de escala (61,5 s/63,4 s), campo claro sustentado (165 s), quadrado final (192,4 s).

## Análise técnica (observação separada de interpretação)
- **Matéria/luz (observação):** só há dois materiais — preto e branco — e três operações: crescer, encolher, inverter. As bordas das formas são suaves/vinhetadas (fotografia de recortes de papel, hipótese consistente com a técnica conhecida do filme absoluto), com grão e riscos de película visíveis nos campos brancos.
- **Montagem/ritmo (observação):** o ritmo nasce de durações, não de cortes narrativos: holds longos (1.760 frames parados) alternados com inversões de 1 frame (diff 230,9). A frequência de eventos bruscos aumenta em 61–74 s (8 eventos em 13 s) e em 151–158 s (6 em 7 s) — acelerações mensuráveis.
- **Composição/profundidade (observação):** profundidade zero; as formas flutuam num campo sem chão. A escala é o único "zoom": um quadrado que cresce até virar o próprio fundo (61,5 s) e depois volta a ser objeto (63,4 s).
- **Corpo/câmera:** não há corpo nem câmera que se mova — o gesto é da forma. Interpretação: é dança sem dançarino; o retângulo faz o papel do corpo (expande, contrai, some).
- **Relação com a música (interpretação, sem escuta):** o filme foi pensado como música visual antes de ter trilha fixa; qualquer música que o acompanhe hoje é leitura posterior. Para o motor, isso é a lição: a estrutura rítmica visual pode existir antes e independente da faixa.

## Leitura humanizada (interpretação)
Sensação: respirar com os olhos — o quadro enche e esvazia como um pulmão de papel. Gancho: a primeira inversão total (33,09 s), quando o fundo vira figura sem aviso. Momento memorável: 61,5 s, o quadrado cresce até engolir a tela e, dois segundos depois, volta a ser um quadradinho perdido no preto — escala como susto e alívio. O que a música ganha (em qualquer trilha que se ponha): um metrônomo visual que não marca só o tempo, marca a respiração entre frases. Artesanal/autoral: bordas imperfeitas, grão, formas que tremem levemente — papel recortado fotografado quadro a quadro, o oposto do vetor limpo. Princípio sem copiar: **uma única forma simples, três operações (crescer, encolher, inverter), ritmo por duração de hold**; não copiar retângulos P&B. Ideia original para edit MPB: a sílaba tônica de cada verso vira uma forma de papel recortado (círculo de sol, meia-lua, janela) que cresce até virar o fundo da cena seguinte; nos refrões, inversão de polaridade da colagem inteira por 1 frame no ataque. Por que merece espaço entre 300: é a gramática mínima do visualizer, de 1921, e continua sendo o teste de que ritmo visual não precisa de imagem reconhecível.

## Cards
Style, Technique e princípio em `../cards/` (STYLE-M009, TECH-M009, PRINCIPIO-M009).

## Veredito
Método cumprido, com ressalvas declaradas (licença não afirmada; trilha da cópia é edição de 2005, não da obra). **ANALISADA_COMPLETA.**
