# M085 — Koopiskeva, “Euphoria” (AMV, 2003) — a janela que recorta a memória

**Status: ANALISADA_COMPLETA**.

## Identificação e acesso
- Obra: AMV (anime music video) de *RahXephon* com “Must Be Dreaming”, do Frou Frou, de Koopiskeva / Random Variable Productions; estreia informada pelo AnimeMusicVideos.org em 2003-04-01. Os créditos manuscritos abrem (“A Random Variable Production”, “Euphoria”, 0–8 s) e fecham a obra (250–259 s, com “Special Thanks” e nomes), declarando a autoria de fã dentro do quadro.
- Fonte direta: https://archive.org/details/AMVs-collection — derivada H.264 oferecida pelo archive.org (“[Koop] Euphoria (HR).mp4”, 24.694.026 bytes, confere com os metadados) baixada em 2026-12-13; o item também oferece o AVI original (90.136.576 bytes). Conclusões valem para a cópia analisada (640×480).
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 259,67 s). Data de consulta: 2026-12-13.
- Licença/origem: metadados sem licença declarada; anime e música são materiais de terceiros protegidos — análise interna apenas, não redistribuída; evidências só folhas reduzidas. Download oferecido não é licença de reutilização.
- Arquivo: 640×480, 24 fps, H.264, 6.232 frames, SHA-256 `c398d889567777f37297adf8f185de34da4fd23d1a3b064e12cdfc7cc6b6871a`.
- Reconhecimento observado: resultado do amvnews.ru consultado em 2026-12-13 registra prêmios técnicos/de drama e “Video of the Year” no VCA 2004 para este AMV. É registro histórico observado nessa data, não métrica atual de audiência.

## Método
Mesmo pipeline dos Lotes 1–5 (adaptação do piloto M001): todos os **6.232 frames** decodificados e medidos (decode integral em escala reduzida, aspecto preservado), contato 1 fps + 2 densas inspecionadas visualmente com timestamps, envelope/onsets de áudio medidos sem escuta, passagem integral em velocidade normal no Chrome/Xvfb com áudio `muted` e log. Observação separada de medição e de hipótese; sincronismo fino corte×batida não é alegado (sem escuta) — apenas co-ocorrência medida entre onsets e grupos de mudança. Inventário integral no workspace de validação; aqui vão CSV resumido, métricas, envelope e nota. Inventário computacional de todos os frames ≠ inspeção visual humana de cada frame.

## Registro da passagem integral
Passagem integral muted no Chrome sobre Xvfb (display virtual, sem escuta): início 2026-12-13T20:17:44.308Z, fim 2026-12-13T20:22:04.990Z, duração 259.67 s, posição final 259.67 s, `ended`=true, 260 amostras a ~1/s com rate 1,0, eventos: play@0.0s, playing@0.0s, pause@259.7s, ended@259.7s. Sem seek, sem pausa intermediária. Capturas da janela em `evidencias/M085/capturas-passagem-integral-M085.jpg`; log completo em `log-reproducao-integral-M085.json`.

## Inventário temporal (observado/medido)
- Diff mediano 5,75/255, p90 17,59, máximo 164,77; só 27 cortes candidatos pelo limiar alto (69,6), mas 378 grupos de mudança a diff ≥ 10 (217 a ≥ 18) — a edição mora em máscaras, faixas e sobreposições, não em corte seco de cena. Luma médio 84,1, saturação média 17,8% (muito preto e branco/cinza). Blocos mais agitados: 165–180 s (diff mediano 13,6–14,4) e 200–205 s (14,4); abertura 0–10 s quase parada (0–0,01: créditos sobre preto) e fecho 240–250 s em preto total (0,0).
- Áudio medido: RMS mediano 0,2251, p95 0,3893, silêncio 10,6%, 218 onsets; o primeiro onset só aparece aos 21,8 s — os primeiros ~20 s são respiro/ambientação antes da grade rítmica (co-ocorrência medida, sem escuta).

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–21 s — créditos e a primeira janela.** Preto com caligrafia (0–8 s); depois uma cena monocromática surge como retângulo flutuante no preto (9–13 s), cortada por faixas horizontais que deslizam (10,5–12 s, 14–15 s nas densas) e por uma linha fina ondulada que atravessa o quadro como um fio. O gancho não é impacto: é a promessa de que a imagem vai ser recortada, não mostrada inteira.
2. **21–65 s — cor entra em pedaços.** Rostos em sobreposição (23–24 s), personagem de amarelo sob céu azul (25 s), olho em close (34 s, 45 s), silhueta contra luz (44 s), grito (46 s) e painéis inclinados que giram como cartas (48–53 s). Mãos que se tocam (67–68 s) viram motivo. Preto e branco e cor coexistem no mesmo quadro, separados por máscara.
3. **65–125 s — círculos e olhos.** Olho vermelho (65 s), figura em círculo laranja (80 s), olho dourado (94 s), rostos dentro de círculos que se multiplicam e giram (100–105 s), emblema circular (110 s), mãos apertadas ao pôr do sol (119–120 s). A máscara circular vira a gramática dominante: memória vista por uma lente.
4. **125–180 s — clímax de painéis.** Explosão monocromática (125–129 s), olho com reflexo (135 s), depois a densa 164–180 s mostra o auge: painéis verticais estreitos com rostos, olho gigante, molduras retangulares sobre céu, mãos que se alcançam (174 s) e o rosto em moldura que “sai” para o quadro cheio gritando (176–179 s). É o bloco de maior diff mediano da obra.
5. **180–240 s — dissolução.** Esferas de fogo em círculos (192–196 s), figuras verticais estreitas como tiras de filme (198–203 s), batalha em preto e branco (211–216 s), mão que segura outra contra o céu (225 s), queda (227–228 s) e o rosto dormindo que desbota de cor para cinza (229–239 s).
6. **240–259,7 s — preto e créditos manuscritos.** Dez segundos de preto antes dos créditos finais em caligrafia (250–259 s): o AMV termina como começou, com a mão do autor.

## Técnica/visual
- **Gancho 1–3 s (observado)**: nenhum impacto — caligrafia sobre preto. O gancho real é aos 9–15 s, quando a primeira janela recortada aparece; a obra confia no contexto de convenção/AMV, não no feed. Registrar como anti-gancho deliberado de época.
- **Sistema reproduzível**: máscaras geométricas animadas (retângulo, faixas, círculo, painel vertical, moldura) sobre cenas, com preto como fundo-moldura permanente e mistura P&B/cor por região. Custo qualitativo: **médio** — cada máscara é simples (recorte + movimento), mas a coreografia de dezenas delas ao longo de 4 min exige partitura; no motor, é um sistema de janelas parametrizáveis sobre material existente.
- **Tipografia integrada**: só créditos manuscritos de abertura/fecho; durante a obra, quem “escreve” são as máscaras.
- **Arco**: janela → pedaços de cor → círculos/olhos → clímax de painéis → dissolução → preto. A emoção sobe pela densidade de recortes, não pela velocidade de corte.

## Leitura humanizada
Sensação: lembrar de alguém em fragmentos — nunca a cena inteira, sempre o pedaço que ficou. Momento memorável: as mãos que se alcançam dentro da moldura aos 174 s e o rosto que rompe a moldura aos 178 s. O que a música ganha: um corpo de memória; a faixa de sonho (“must be dreaming”) ganha janelas que abrem e fecham como pálpebras. Autoral: edição de fã de altíssimo acabamento para 2003, com assinatura manuscrita — artesanato de era pré-YouTube, feito para convenção e download. Por que merece espaço entre 300: é o AMV clássico como prova de que máscara geométrica simples, coreografada, sustenta emoção por 4 min sem nenhum efeito “caro” — gramática direta para o motor recortar fotos/vídeos em janelas sobre preto.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M085](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M085-mostrar-pedacos-para-sentir-inteiro.md). Style: [STYLE-M085](../../BIBLIOTECA-DE-ESTILOS/STYLE-M085-janela-que-recorta-a-memoria.md). Técnica: [TECH-M085](../../BIBLIOTECA-DE-TECNICAS/TECH-M085-mascara-geometrica-sobre-cena.md). Ideia original derivada: lyric/edit de MPB em que fotos e trechos licenciados aparecem só dentro de janelas geométricas animadas sobre fundo escuro — faixas no verso, círculos no refrão, painéis verticais no clímax, moldura que se rompe no pico — com letra ocupando o preto ao redor das janelas. Sem usar anime, personagens ou música da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: obra integral da fonte que oferece download, autoria declarada nos créditos do quadro, inventário completo medido, contato 1 fps + 2 densas inspecionadas, cards e princípio produzidos. Limitações: cópia é a derivada oferecida (640×480); sem escuta (muted), sincronismo fino é hipótese por co-ocorrência; reconhecimento citado é registro histórico observado em 2026-12-13, não audiência atual; licença não declarada — materiais de terceiros protegidos, uso interno.
