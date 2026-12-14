# Trocas — Frente C (V011–V015): fan edits verticais internacionais de anime/mangá/games/cinema/séries

Data da pesquisa: 2026-12-14. Regra eliminatória aplicada sem afrouxar: arquivo 9:16 **e** composição concebida para a coluna vertical. Nada publicado no GitHub por esta frente; o coordenador consolida.

## Resultado vertical da frente
**5/5 dentro da régua, todos FORTE** (V013 forte com ressalva declarada de trechos em faixa). Variedade de universo: cinema (Joker), série (Vikings), manhwa (Solo Leveling), game (Wuthering Waves), anime TV (Spy x Family). Nenhuma obra/editor duplica o corpus M001–M250 nem os 19 extras (grep nos títulos das análises em 2026-12-14; as únicas ocorrências dos termos foram falsos positivos: "anya" dentro de título de M088 e URL de M019).

| ID | Obra | Editor | Categoria | Resolução | Duração | Vertical | Nível |
|---|---|---|---|---|---|---|---|
| V011 | Joker (2019) | @_zx_tabrej_king_ | edit de cinema | 360×640 | 24,9 s | FORTE (mediana 100%) | PROFUNDO |
| V012 | Vikings (Ragnar) | @ragnar.mix | edit de série | 1080×1920 | 25,9 s | FORTE (mediana 100%) | MÉDIO |
| V013 | Solo Leveling (manhwa) | @eren_44.fx | manga/manhwa animation | 1080×1920 | 39,7 s | FORTE c/ ressalva (mediana 100%, mín. 31%) | PROFUNDO |
| V014 | Wuthering Waves | @noxuire_ | edit de game | 1080×1920 60 fps | 17,6 s | FORTE (cropdetect integral) | PROFUNDO |
| V015 | Spy x Family (Anya) | @vyling.c | AMV de anime | 720×1280 | 24,8 s | FORTE (mediana 100%) | MÉDIO |

Quadros gerados e inspecionados na frente: **972 thumbs** (V011 186 + V012 194 + V013 265 + V014 141 + V015 186), mais 10 crops de detalhe, capturas das 5 passagens integrais muted (todas ended=true) e contatos rápidos de triagem dos candidatos.

## Achados de busca (o que a frente aprendeu)
- **Edit de anime/game exporta quadrado ou 4:5**, não 9:16: foi o descarte mais comum (Madara, Junko, Blue Lock 4:5, Evangelion 4:5/1:1, Raiden 1:1, Peaky Blinders 1:1, Homelander 1:1, Anya @gl0w.vsp 1:1, Lookism @j4eha_ 4:5).
- **"Rotate your phone" é o gênero dominante** em edit de filme/série/game "vertical": horizontal girado 90° dentro do canvas 9:16, área ativa medindo 100% mas cabeças e texto deitados. Só o contato visual revela; a medição sozinha aprovaria. Descartados por isso: Breaking Bad @gnmseditz, Elden Ring @elatovisuals e @xeroxxamv, Dune @siva_tyson_, Violet Evergarden @pomgo_o, Wuthering Waves Zani @nikoaed.
- **YouTube ytsearch não filtra Shorts**: retorna horizontais 1920×1080 mesmo com "#shorts"; `--match-filter "height>width"` em ytsearch retornou zero. A rota produtiva foi busca web → Instagram/TikTok → yt-dlp público sem login.
- **Onde o 9:16 de verdade mora:** retrato de personagem (rosto/corpo na coluna), webtoon/manhwa (fonte já vertical) e edit gacha (vitrine em pé). Foi assim que as 5 fecharam.

## Buscas realizadas
YouTube (ytsearch, com "#shorts"): Attack on Titan, Berserk, Genshin Impact, Batman, Breaking Bad, Demon Slayer, Arcane, Elden Ring, Levi, Guts, Walter White, Furina, Jinx, Tanjiro, Malenia. Web (TikTok/Instagram/Shorts): AoT Levi, Berserk manga, Breaking Bad, Genshin Furina, Batman, Demon Slayer, John Wick, Elden Ring Malenia, Vinland Saga, Solo Leveling, Naruto, Joker, manga animation, Bleach, anime edit phonk, Hunter x Hunter, vertical anime AMV, Evangelion, Arcane Jinx, Spider-Verse, Peaky Blinders, Homelander/The Boys, Dune, Raiden Shogun, Wednesday, Maomao/Apothecary Diaries, Dandadan, Vikings Ragnar, Squid Game, Violet Evergarden, Honkai Star Rail Kafka, Lookism, God of War Kratos, Wuthering Waves, Studio Ghibli/Spirited Away, Spy x Family Anya.

## Candidatos descartados (com motivo)
### Horizontal / fora de 9:16
- Levi/AoT (YT Sh9W6cwPug4, vrbu8EhUtHY, HDRqUGw05gU) 1920×1080; Berserk YT (6kGO613syAw, Lsm9E24JwDo) horizontais e btpRmCl2Des 960×720; Batman TikTok @pentag0needits 1920×1080; Genshin TikTok @wandererrr.__ 1440×1080; Breaking Bad IG @kruassan24 1916×1078; Joker IG @subhra.3k28 1920×1080 e @mohitxedits0 360×400; Eren/AoT TikTok @mixphax 1920×1080; Dune IG @jaxsonderr 1920×960/61 s; Vinland YT E5ztpkFearI 1080×1080 e lVp_pxF8oGI privado (sem contorno); Maomao IG @amelie 764×576; Kafka IG @ethandemel2 1920×1080 e @ryoaep 1440×1080; Spirited Away IG @zorrplayy 1916×1080.
### Quadrado / 4:5 / 3:4 (editors de anime)
- Berserk eye trend @luump___ 1080×1080; Madara/Naruto TikTok @hex._01 720×720; Junko/Danganronpa TikTok @yoru_hotome 720×720; Blue Lock mangá TikTok @eyhurtie 720×900; HxH @kongxv_nick 616×718/72,6 s, @hunterxhunterwept 360×360, @hunterxhunterhold 576×720; Evangelion @makoto.gif 1080×1350, @vorzx.am 1080×1080; Peaky Blinders @faruk__edz 360×360, @_thermi 720×720; Homelander @_karan.editz 360×360; Raiden @cozyysky 720×720, YT Bfy79ufgbuA 1080×1440; Vikings @se7en 1080×1080; Kafka @hoshireii_ 360×360, @arzuna19 1080×1200; Lookism @j4eha_ 1080×1350; Anya @gl0w.vsp 360×360.
### Faixa/letterbox em canvas 9:16 (área ativa medida)
- Levi/AoT IG @eren_bigsimp: 360×640, altura ativa mediana **43%**; ainda repost (crédito @levioliipop).
- Breaking Bad IG @sywax_edits: 1440×2560, altura ativa mediana **32%**; @eagle_stan_reel: 1080×1920, mediana **62%**.
- Demon Slayer IG @monuxstudio: conteúdo quadrado centrado com preto em cima/embaixo — e obra já no corpus (M165). Idem @sun__editx, descartado por duplicação.
- Violet Evergarden IG @_esen_ov_: 1080×1920 mas conteúdo quadrado centrado (contato).
- Lookism IG @anixmo_edits: 1080×1920 mas conteúdo quadrado centrado com preto em cima/embaixo (contato).
- God of War IG @myst.aep: 720×1280/60 s, ação numa faixa central com preto em cima/embaixo (contato).
### Horizontal girado 90° no canvas (área ativa 100% enganosa)
- Breaking Bad @gnmseditz (1080×1920, "SAY MY NAME" deitado); Elden Ring @elatovisuals e @xeroxxamv (fan art/Malenia deitadas); Dune @siva_tyson_; Violet Evergarden @pomgo_o (720×1280, rostos deitados); Wuthering Waves Zani @nikoaed (1080×1920, texto e personagem deitados).
- John Wick IG @hinde_movie_clips_: 360×640/58,6 s, área ativa 100% só pelas barras com texto "1%"; ação em faixa central ~50%; agregador.
### Curto/fraco ou preterido
- Genshin Furina TikTok @phu5735: 1080×1920 mas 5,2 s, personagem pequena sobre fundo cinza.
- **Berserk (mangá) @im_gutz**: 1080×1920/9,0 s, área ativa mediana **71%** (painéis retrato centrados, preto em cima/embaixo) — seria o único FRACO da frente; preterido quando Solo Leveling (manhwa forte) e Anya (anime forte) fecharam a variedade sem precisar afrouxar.
- Solo Leveling @solochahaein: 360×640/9,6 s forte, mas repost de edits antigos declarado na legenda; preterido pelo @eren_44.fx.

## Arquivos escritos
- `lote-v1/V011–V015/ANALISE-V0XX.md` + `NOTA-INVENTARIO-V0XX.md` (com resumido/métricas/áudio/player/log do pipeline e da passagem integral em cada pasta).
- Fichas: `estilos/STYLE-V011–V015-*.md`, `tecnicas/TECH-V011–V015-*.md`, `principios/PRINCIPIO-V011–V015-*.md`, ligadas das análises com caminho relativo.
- Este arquivo: `lote-v1/trocas-V011-V015.md`.
- Evidências e inventários integrais: `~/workspace/motor-validacao/etapa-vertical-v1/{V011–V015,evidencias/V011–V015,frente-C/}`.
