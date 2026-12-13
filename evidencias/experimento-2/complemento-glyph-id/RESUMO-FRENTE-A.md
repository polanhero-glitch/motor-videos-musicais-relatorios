# Frente A — prova glyph-ID end-to-end (complemento do Experimento 2)

Resposta à seção 3 do parecer: shaping do run completo (HarfBuzz 8.3) é a única fonte de glyph IDs/clusters/advances/offsets; cada glyph ID é rasterizado direto via FreeType 2.13.2 (helper C `scripts/glyphid.c`: `FT_Load_Glyph`+`FT_Render_Glyph`, outline traduzido pela fração subpixel da origem em 1/64px), sem `ImageDraw.text` e sem re-shaping de substring. Agrupamento por cluster/sílaba/palavra só define deslocamento comum dos bitmaps. Composição alpha-over em float32 (`cov=1-(1-cov)(1-a·α)`), quantização `rint(255·cov)`. Controle = run inteiro pelo mesmo caminho glyph-ID em sequência (Python) + render sequencial independente no helper C.

**Repouso agrupado por cluster idêntico ao controle em 36/36 casos (diff 0px, hash igual); tile pré-composto por cluster idêntico em 36/36; controle C idêntico em 36/36.**

## Nove textos Noto Sans da Frente C (100px, mesma geometria: W=int(total)+80, H=300, ox=40, baseline=177)

| id | texto | fonte | hash controle | hash glyph-ID agrupado | px dif. | max dif. | tile px | RAQM px dif. (max) |
|---|---|---|---|---|---:|---:|---:|---:|
| nove_c00 | coração | Noto Sans Regular 100px | `2281968a2d407d0a…` | `2281968a2d407d0a…` | 0 | 0 | 0 | 2456 (186) |
| nove_c00_nfd | coração | Noto Sans Regular 100px | `2281968a2d407d0a…` | `2281968a2d407d0a…` | 0 | 0 | 0 | 2456 (186) |
| nove_c01 | manhã | Noto Sans Regular 100px | `72c809d06c8120af…` | `72c809d06c8120af…` | 0 | 0 | 0 | 1961 (255) |
| nove_c02 | açaí | Noto Sans Regular 100px | `db5ed7c996851ecb…` | `db5ed7c996851ecb…` | 0 | 0 | 0 | 1292 (183) |
| nove_c09 | saudade | Noto Sans Regular 100px | `eb150ad468e2f1e4…` | `eb150ad468e2f1e4…` | 0 | 0 | 0 | 2477 (255) |
| nove_c31 | filho | Noto Sans Regular 100px | `4a7446b0db6418f8…` | `4a7446b0db6418f8…` | 0 | 0 | 0 | 907 (255) |
| nove_c33 | ofício | Noto Sans Regular 100px | `befcfab4e5be5cdc…` | `befcfab4e5be5cdc…` | 0 | 0 | 0 | 1677 (195) |
| nove_c25 | AVENIDA | Noto Sans Regular 100px | `0f12315960ca1fa5…` | `0f12315960ca1fa5…` | 0 | 0 | 0 | 3137 (211) |
| nove_c15 | meu coração não aguenta | Noto Sans Regular 100px | `0f3818c568fd8894…` | `0f3818c568fd8894…` | 0 | 0 | 0 | 7485 (202) |

Hashes completos em `dados/resultados.json`/`dados/casos.csv`. Hash RAQM reproduz o hash de controle da Frente C em 9/9 (geometria conferida); hash glyph-ID subpixel igual ao da Frente C em 0/9 — a diferença para o RAQM está quantificada na coluna RAQM e diagnosticada abaixo, sem tolerância escondida.

## Casos extras: ligadura, NFC/NFD, marcas, kerning, frase longa, Caveat

| id | texto | fonte | hash controle | hash glyph-ID agrupado | px dif. | max dif. | tile px | RAQM px dif. (max) |
|---|---|---|---|---|---:|---:|---:|---:|
| liga_ffi | ffi | Noto Sans Regular 100px | `ff5b4a5c86a254e9…` | `ff5b4a5c86a254e9…` | 0 | 0 | 0 | 363 (128) |
| liga_fl | fl | Noto Sans Regular 100px | `f674b43096879259…` | `f674b43096879259…` | 0 | 0 | 0 | 162 (255) |
| liga_aflicao | aflição | Noto Sans Regular 100px | `63854990739b6d81…` | `63854990739b6d81…` | 0 | 0 | 0 | 2220 (255) |
| liga_flor | flor | Noto Sans Regular 100px | `bed344cc1fbc243f…` | `bed344cc1fbc243f…` | 0 | 0 | 0 | 732 (255) |
| nfd_manha | manhã | Noto Sans Regular 100px | `72c809d06c8120af…` | `72c809d06c8120af…` | 0 | 0 | 0 | 1961 (255) |
| nfd_acai | açaí | Noto Sans Regular 100px | `db5ed7c996851ecb…` | `db5ed7c996851ecb…` | 0 | 0 | 0 | 1292 (183) |
| cobertura_nfc | ÁÉÎÕÜ ÇÃÕ ÀÈÌÒÙ | Noto Sans Regular 100px | `23f492281977df59…` | `23f492281977df59…` | 0 | 0 | 0 | 6858 (255) |
| cobertura_nfd | ÁÉÎÕÜ ÇÃÕ ÀÈÌÒÙ | Noto Sans Regular 100px | `23f492281977df59…` | `23f492281977df59…` | 0 | 0 | 0 | 6858 (255) |
| marca_dupla | á̃ | Noto Sans Regular 100px | `816a0bb646e17ac1…` | `816a0bb646e17ac1…` | 0 | 0 | 0 | 542 (172) |
| marca_pos_ligadura | fí | Noto Sans Regular 100px | `449f0cbad4a76e72…` | `449f0cbad4a76e72…` | 0 | 0 | 0 | 353 (164) |
| marca_maiuscula | Ã | Noto Sans Regular 100px | `ea33fe744bc08005…` | `ea33fe744bc08005…` | 0 | 0 | 0 | 525 (205) |
| marca_linguica | lingüiça | Noto Sans Regular 100px | `9f6ac6c074d6377b…` | `9f6ac6c074d6377b…` | 0 | 0 | 0 | 2604 (255) |
| kern_AV | AV | Noto Sans Regular 100px | `0b6e24aa03c7e6e5…` | `0b6e24aa03c7e6e5…` | 0 | 0 | 0 | 747 (151) |
| kern_To | To | Noto Sans Regular 100px | `db871e0e8c95fee4…` | `db871e0e8c95fee4…` | 0 | 0 | 0 | 556 (167) |
| kern_Va | Va | Noto Sans Regular 100px | `1eba6c42ed2ec639…` | `1eba6c42ed2ec639…` | 0 | 0 | 0 | 703 (151) |
| kern_Yo | Yo | Noto Sans Regular 100px | `91121663fa257828…` | `91121663fa257828…` | 0 | 0 | 0 | 693 (164) |
| kern_rponto | r. | Noto Sans Regular 100px | `b2be6579da447341…` | `b2be6579da447341…` | 0 | 0 | 0 | 173 (235) |
| kern_To_circ | Tô | Noto Sans Regular 100px | `8a16e6e47526be3f…` | `8a16e6e47526be3f…` | 0 | 0 | 0 | 689 (167) |
| kern_Tom | Tom | Noto Sans Regular 100px | `963c68e1d2b20ca6…` | `963c68e1d2b20ca6…` | 0 | 0 | 0 | 1031 (167) |
| kern_Valsa | Valsa | Noto Sans Regular 100px | `5aaeb21bc003a096…` | `5aaeb21bc003a096…` | 0 | 0 | 0 | 1576 (255) |
| frase_longa | meu coração não aguenta a manhã de açúcar e café você também vai voltar | Noto Sans Regular 100px | `ad62a66ee9ccad00…` | `ad62a66ee9ccad00…` | 0 | 0 | 0 | 21501 (255) |
| frase_manha | a manhã de açúcar e café | Noto Sans Regular 100px | `aeda4b56633a460c…` | `aeda4b56633a460c…` | 0 | 0 | 0 | 7355 (255) |
| frase_voltar | você também vai voltar | Noto Sans Regular 100px | `e2fb5be6b9737305…` | `e2fb5be6b9737305…` | 0 | 0 | 0 | 6768 (255) |
| caveat_coracao | coração | Caveat Regular (wght default 400) 140px | `478292639516b76b…` | `478292639516b76b…` | 0 | 0 | 0 | 2344 (121) |
| caveat_coracao_aflicao | coração aflição | Caveat Regular (wght default 400) 140px | `16e15aecd3fec2e2…` | `16e15aecd3fec2e2…` | 0 | 0 | 0 | 4287 (124) |
| caveat_ligaduras | aflição fi ffi fl | Caveat Regular (wght default 400) 140px | `7037111df39c82c4…` | `7037111df39c82c4…` | 0 | 0 | 0 | 4399 (124) |
| caveat_coracao_nfd | coração | Caveat Regular (wght default 400) 140px | `478292639516b76b…` | `478292639516b76b…` | 0 | 0 | 0 | 2344 (121) |

## Caveat (feature contextual `calt`)

- Run inteiro `coração` 140px: glyphs ['c', 'o', 'r.ss01', 'a.ss01', 'ccedilla', 'atilde', 'o'] (ids [233, 311, 405, 388, 236, 229, 311]), total 365.984375px; agrupado por cluster diff 0px — os glyphs contextuais (`r.ss01`/`a.ss01`) são preservados porque o desenho usa os IDs do shaping inteiro.
- Ingênuo por codepoint (E8 extra): ['c', 'o', 'r', 'a', 'ccedilla', 'atilde', 'o'], largura 371.03125px vs 365.984375px do run.
- Vs E11/`hb_var` (origem inteira `lround`, composição truncada): subpixel diff 2344px (max 121); variante inteira desta prova vs E11 diff 0px (max 0) — resíduo é a quantização/composição, não shaping.

## Animação stagger (bitmaps glyph-ID deslocados; repouso final = controle)

- `frase_cluster`: 23 unidades ['m', 'e', 'u', ' ', 'c', 'o', 'r', 'a', 'ç', 'ã', 'o', ' ', 'n', 'ã', 'o', ' ', 'a', 'g', 'u', 'e', 'n', 't', 'a'], 45 frames 1306×360 @30fps, MP4 `frames/stagger_frase_cluster.mp4` sha256 `2ee4fa46be6bda3c…`, hash alfa final `0c89e66706c58e89…` = controle: True (diff 0px). Frames em `frames/anim_frase_cluster/`.
- `frase_silaba`: 8 unidades ['meu ', 'co', 'ra', 'ção ', 'não ', 'a', 'guen', 'ta'], 45 frames 1306×360 @30fps, MP4 `frames/stagger_frase_silaba.mp4` sha256 `c9d664fa5aba1c93…`, hash alfa final `0c89e66706c58e89…` = controle: True (diff 0px). Frames em `frames/anim_frase_silaba/`.
- `frase_palavra`: 4 unidades ['meu ', 'coração ', 'não ', 'aguenta'], 45 frames 1306×360 @30fps, MP4 `frames/stagger_frase_palavra.mp4` sha256 `ab60cd223452349f…`, hash alfa final `0c89e66706c58e89…` = controle: True (diff 0px). Frames em `frames/anim_frase_palavra/`.
- `caveat_cluster`: 7 unidades ['c', 'o', 'r', 'a', 'ç', 'ã', 'o'], 45 frames 900×320 @30fps, MP4 `frames/stagger_caveat_cluster.mp4` sha256 `176d3871b6eb6ba6…`, hash alfa final `478292639516b76b…` = controle: True (diff 0px). Frames em `frames/anim_caveat_cluster/`.
- Prova de não re-shaping: chamadas batch de shaping antes/depois da animação = 1/1 (re-shaping: False); cada texto shaped 1×; animação só aplica dy inteiro + alfa aos bitmaps em cache. Sem rotação/escala nesta prova (translação pura não reamostra).

## E8 ampliada (universo Frente B: 76 itens Noto Sans 100px; ingênuo = codepoint/grafema isolado, kern=0,liga=0)

- codepoint: régua antiga (largura>0,01px ou contagem) detecta 56/76; ampliada (+ glyph IDs, clusters, advances/offsets, posições absolutas, hash/bitmap) detecta 56/76. Novos só pela ampliada: []. Por sinal: {'largura': 30, 'contagem_glifos': 37, 'sequencia_glyph_ids': 37, 'sequencia_clusters': 37, 'advances_offsets': 56, 'posicoes_absolutas': 56, 'bitmap_repouso': 51}. Não detectados por nenhuma (ingênuo idêntico em todas as assinaturas): 20 casos — separação inofensiva naqueles textos, não erro escondido.
- grapheme: régua antiga (largura>0,01px ou contagem) detecta 36/76; ampliada (+ glyph IDs, clusters, advances/offsets, posições absolutas, hash/bitmap) detecta 36/76. Novos só pela ampliada: []. Por sinal: {'largura': 30, 'contagem_glifos': 7, 'sequencia_glyph_ids': 7, 'sequencia_clusters': 7, 'advances_offsets': 36, 'posicoes_absolutas': 36, 'bitmap_repouso': 30}. Não detectados por nenhuma (ingênuo idêntico em todas as assinaturas): 40 casos — separação inofensiva naqueles textos, não erro escondido.
- Sinal bitmap isolado NÃO basta: ligaduras `fi/fl/filho/flor/aflição` (+`aflição` NFD por grafema) têm bitmap ingênuo idêntico ao correto nesta fonte/tamanho (a ligadura rasteriza igual a f+i/f+l compostos) — quem detecta é sequência de glyph IDs/clusters/advances. A régua ampliada é superconjunto estrito da antiga; neste universo ela não acrescenta casos, mas fecha a classe de erro que largura/contagem e bitmap, sozinhos, deixariam passar (ex.: Caveat `calt` acima, onde glyph IDs mudam).

## Divergências AA/hinting/baseline/escala (medidas, sem tolerância)

- Baseline: Noto 100px FT ascender 107.0px = Pillow 107px; Caveat 140px FT 135.0px vs Pillow 135px (baseline E11=210 mantida; coords FT wght=400.00). Escala: HB `size*64`, advances/offsets em 1/64px, fração subpixel via `FT_Outline_Translate`.
- Sonda nove_c00 (coração, Noto Sans Regular): px dif. vs RAQM — nohint_subpixel=2456 (max 186), nohint_inteiro=2216 (max 180), hint_subpixel=1656 (max 128), hint_inteiro=0 (max 0).
- Sonda nove_c25 (AVENIDA, Noto Sans Regular): px dif. vs RAQM — nohint_subpixel=3137 (max 211), nohint_inteiro=1993 (max 230), hint_subpixel=2361 (max 128), hint_inteiro=0 (max 0).
- Sonda nove_c31 (filho, Noto Sans Regular): px dif. vs RAQM — nohint_subpixel=907 (max 255), nohint_inteiro=726 (max 255), hint_subpixel=519 (max 52), hint_inteiro=0 (max 0).
- Sonda marca_dupla (á̃, Noto Sans Regular): px dif. vs RAQM — nohint_subpixel=542 (max 172), nohint_inteiro=545 (max 163), hint_subpixel=105 (max 25), hint_inteiro=0 (max 0).
- Sonda caveat_coracao (coração, Caveat Regular (wght default 400)): px dif. vs RAQM — nohint_subpixel=2344 (max 121), nohint_inteiro=0 (max 0), hint_subpixel=2344 (max 121), hint_inteiro=0 (max 0).
- Diagnóstico fechado: glyph-ID com `FT_LOAD_DEFAULT` (hinting) + origem arredondada p/ pixel inteiro reproduz o RAQM/Pillow exatamente em 36/36 casos (diff 0px) e o hash da Frente C em 9/9. Ou seja: a divergência RAQM × glyph-ID subpixel `nohint` é integralmente hinting + arredondamento da origem fracionária, não shaping (glyph IDs/advances idênticos). Há portanto duas rotas glyph-ID exatas: (a) subpixel `nohint` — posições fiéis ao shaping em 1/64px, referência interna desta prova; (b) hinting + origem inteira — byte-idêntica ao controle estático RAQM/Frente C anterior. O motor deve fixar UMA delas para controle e animação; misturar RAQM substring com glyph-ID é o que quebra a equivalência.

## Limitações

- Exactidão provada dentro do corpus/fontes/tamanhos testados (Noto Sans 100px, Caveat 140px wght default), LTR Latin/PT; não generaliza para toda fonte/feature/eixo variável.
- Stagger provado com translação inteira + alfa; rotação/escala/deformação de tile reamostram e precisam da política já medida na Frente C (identidade sem reamostragem no repouso).
- Tile pré-composto por cluster foi exato nos 36 casos medidos; em princípio pode diferir do sequencial por arredondamento float→uint8 onde clusters se sobrepõem com alfa parcial; a rota recomendada é bitmap por glyph ID agrupado por cluster (atlas de glyphs + transform por cluster), que foi exata em todos os casos. Se um dia o repouso glyph-ID não for exato (ex.: hinting dependente de posição), a estratégia é atlas por (glyph ID, fração subpixel, eixo) ou tile de run inteiro com máscara por cluster — nunca voltar à substring re-shaped.
- MP4 é evidência de sequência (H.264 com perda); a prova de repouso é sobre os frames-fonte/alfa, não sobre o MP4 decodificado.

## Arquivos

- `scripts/glyphid.c` + `scripts/glyphid` (compilar: `gcc -O2 -o scripts/glyphid scripts/glyphid.c $(pkg-config --cflags --libs harfbuzz freetype2) -lm`), `scripts/frente_a.py`.
- `dados/resultados.json`, `dados/casos.csv`, `dados/shaping_casos.json`, `dados/animacao.json`, `dados/e8_ampliada.json`, `dados/e8_ampliada.csv`, `dados/controle_c_*.pgm`, `dados/manifest_sha256.json`.
- `frames/prancha_repouso_glyphid.png`, `frames/anim_*/frame_*.png`, `frames/stagger_*.mp4`; `logs/`.
