# Registro de seleção e trocas — M011, M012, M013 (Lote 2, Etapa 4)
Território: BRASIL CONTEMPORÂNEO — videoclipes brasileiros atuais com cor saturada (funk/rap/trap; forró/piseiro/samba/choro atual; pop/MPB contemporâneo). Consulta em 2026-12-13.

## Escolhidas (3 completas, download oferecido pela fonte)
- M011 (funk/rap/trap) — Dennis, Ludmilla e Xamã, "Deixa de Onda" (clipe de 2021), item do archive.org `dennis-ludmilla-e-xama-deixa-de-onda`, 180,04 s. Cópia é captura da Trace Brasil (logo "FOCUS/TRACE" e tarjas verdes de TV no quadro, declarados na análise).
- M012 (forró/piseiro) — Mari Fernandez e Eduardinho dos Teclados, "Farra É Comigo" (single/clipe de novembro de 2026), item do archive.org `mari-fernandez-e-eduardinho-dos-teclados-farra-e-comigo-mp-4-1080p`, 172,20 s.
- M013 (pop contemporâneo) — IZA, "Sem Filtro" (clipe de 2021, direção de Felipe Sassi), item do archive.org `youtube-fWVTtwI4Rco`, 272,30 s; análise sobre o derivativo MP4 oferecido pelo próprio archive.org (o arquivo principal do item é MKV AV1 1440p, mesma duração).

## Candidatas verificadas e descartadas antes da análise (não viraram referência)
- Gloria Groove, Pabllo Vittar, Anitta, Matuê, João Gomes, Duda Beat, Liniker, BaianaSystem, Gilsons, Tim Bernardes, Bala Desejo: busca por título no archive.org e no Wikimedia Commons em 2026-12-13 não localizou clipe integral com download oferecido (só comentários, entrevistas, trechos de TV ou nada). DESCARTADAS por acesso; os nomes do briefing que tinham cópia verificável (Ludmilla, Mari Fernandez, IZA) ocuparam os três lugares.
- Emicida, "Rua Augusta" (item `RuaAugusta-Emicida`, licença CC BY 3.0 declarada nos metadados, 236,5 s): cópia limpa e licenciada, mas clipe de 2011 de cor contida/narrativa urbana — fora do recorte "atual com cor saturada" deste trio. DESCARTADA por território, registrada como candidata forte para lote de rap narrativo.
- Xand Avião, MC Danny e DJ Ivis, "Não Pode Se Apaixonar" (2021, item `nao-pode-se-apaixonar-xand-aviao.mc-danny.dj-ivis-clipe-oficial`, ~176,8 s no WebM): piseiro/forró eletrônico de neon muito saturado, reserva válida do lugar M012; Mari Fernandez foi preferida por ser nome do briefing e lançamento atual (2026). Os dois arquivos do item divergem de duração (MP4 167,9 s × WebM 176,8 s), outro motivo para não usá-lo sem conferência adicional.
- Pabllo Vittar, "100% FEFOSA" (item `youtube-ojug_178ATo`): o arquivo é vídeo de comentário de terceiro, não o clipe. DESCARTADA por não ser a obra.
- Kell Smith, "Era Uma Vez" (2017) e Urias, "Meu Mundo É o Barro" (2018): cópias localizadas no archive.org, reservas do lugar M013; IZA foi preferida por ser nome do briefing e pela linguagem sci-fi de cor por bloco.

## Limitações do método nesta rodada
- Sem OpenCV na VM: métricas por decodificação integral via ffmpeg + NumPy (diff, % alterado, luma, saturação, cor média, nitidez por gradiente), sem fluxo óptico — adaptação declarada do script do Lote 1.
- Cortes detectados são candidatos por limiar alto; em clipes de montagem rápida subcontam os cortes reais (declarado em cada análise).
- Áudio sempre `muted` nas passagens; relação música×imagem por medição de envelope/onsets e estrutura visual, sem alegar escuta nem sincronismo fino.
- Exibição em display virtual (Xvfb) conferida por capturas e log, não em monitor físico.
- Download oferecido não é licença de reutilização: sem licença declarada nos três itens, obras protegidas, análise interna, evidências só contato sheets reduzidas.
