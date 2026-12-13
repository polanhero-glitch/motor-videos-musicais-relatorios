# Inventário de fontes — Frente A, Experimento 2 (núcleo tipográfico)

Gerado em 2026-12-13T06:39:22+00:00 por `scripts/inventario.py` (somente leitura fora da pasta isolada; nada instalado/baixado).

## Varredura

- Raízes: ~/workspace, /usr/share/fonts, /usr/local/share/fonts, ~/.fonts, ~/.local/share/fonts (workspace inteiro inclui biblioteca MPB, `~/workspace/tools`, venvs e node_modules).
- Arquivos de fonte: **2074** — formatos (tag sfnt): {'\x00\x01\x00\x00': 2018, 'wOF2': 46, 'wOFF': 6, 'ttcf': 4} (`\x00\x01\x00\x00`=TrueType, wOF2/wOFF, ttcf=coleção).
- **Fontes variáveis (tabela `fvar`): 55 arquivos.** O plano §6.3 dizia "nenhuma fonte variável instalada" — verdade só para `/usr/share/fonts` (varredura do sistema); no workspace há variáveis na biblioteca do MPB, no Blender, na Vila e em node_modules. Logo **não é preciso pedir/baixar fonte variável** para começar o E6 (ver ressalvas de licença/cobertura abaixo).
- Candidatas detalhadas: 180 — critério: todas variaveis (fvar) em qualquer raiz + biblioteca de fontes MPB + Noto/DejaVu/Liberation Regular/Bold do sistema (plano §7.3) + Inter.woff2 do Blender + Poppins 400/700.
- Cobertura do corpus: 82/180 candidatas cobrem os 60 codepoints do corpus (NFC + combinantes U+0301/0302/0303/0308/0327, sem espaço; `dados/corpus.json`). Cobertura é presença no cmap — **não** prova shaping/posicionamento de marca (isso é fase 1/E2).
- Licença: só registrada com evidência (arquivo OFL/licença vizinho com conteúdo de fonte, name ID 13, ou copyright do pacote Debian). Sem evidência = "licença não confirmada", nunca presumida pelo nome.

## Fontes variáveis com cobertura PT completa do corpus (candidatas diretas ao E6)

| Fonte (nome interno) | Versão | Eixos | Features-chave | Licença | Arquivo |
|---|---|---|---|---|---|
| Ballet | Version 1.100 | opsz 16–72 (def 16) | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/ballet/Ballet[opsz].ttf` |
| Bodoni Moda | Version 2.005 | wght 400–900 (def 400); opsz 6–96 (def 11) | ccmp,dlig,liga,kern,mark | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/bodonimoda/BodoniModa-Italic[opsz,wght].ttf` |
| Bodoni Moda | Version 2.005 | wght 400–900 (def 400); opsz 6–96 (def 11) | ccmp,dlig,liga,kern,mark | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/bodonimoda/BodoniModa[opsz,wght].ttf` |
| Bricolage Grotesque 96pt ExtraBold | Version 1.001;gftools[0.9.33.dev8+g029e19f] | opsz 12–96 (def 96); wght 200–800 (def 800); wdth 75–100 (def 100) | ccmp,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/bricolagegrotesque/BricolageGrotesque[opsz,wdth,wght].ttf` |
| Caveat | Version 2.000 | wght 400–700 (def 400) | dlig,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/caveat/Caveat[wght].ttf` |
| Cinzel | Version 2.000 | wght 400–900 (def 400) | dlig,kern,mark | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/cinzel/Cinzel[wght].ttf` |
| Cormorant Garamond Light | Version 4.001 | wght 300–700 (def 300) | ccmp,dlig,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/cormorantgaramond/CormorantGaramond-Italic[wght].ttf` |
| Cormorant Garamond Light | Version 4.001 | wght 300–700 (def 300) | ccmp,dlig,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/cormorantgaramond/CormorantGaramond[wght].ttf` |
| EB Garamond | Version 1.003 | wght 400–800 (def 400) | dlig,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/ebgaramond/EBGaramond-Italic[wght].ttf` |
| EB Garamond | Version 1.003 | wght 400–800 (def 400) | dlig,liga,kern,mark | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/ebgaramond/EBGaramond[wght].ttf` |
| Fraunces | Version 1.000;[b76b70a41] | opsz 9–144 (def 9); wght 100–900 (def 900); SOFT 0–100 (def 0); WONK 0–1 (def 1) | liga,kern | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/fraunces/Fraunces-Italic[SOFT,WONK,opsz,wght].ttf` |
| Fraunces | Version 1.000;[b76b70a41] | opsz 9–144 (def 9); wght 100–900 (def 900); SOFT 0–100 (def 0); WONK 0–1 (def 1) | liga,kern | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/fraunces/Fraunces[SOFT,WONK,opsz,wght].ttf` |
| Montserrat Thin | Version 9.000 | wght 100–900 (def 100) | ccmp,dlig,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/montserrat/Montserrat-Italic[wght].ttf` |
| Montserrat Thin | Version 9.000 | wght 100–900 (def 100) | ccmp,dlig,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/montserrat/Montserrat[wght].ttf` |
| Nunito ExtraLight | Version 3.602 | wght 200–1000 (def 200) | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/nunito/Nunito-Italic[wght].ttf` |
| Nunito ExtraLight | Version 3.602 | wght 200–1000 (def 200) | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/nunito/Nunito[wght].ttf` |
| Oswald | Version 4.103;gftools[0.9.33.dev8+g029e19f] | wght 200–700 (def 400) | ccmp,dlig,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/oswald/Oswald[wght].ttf` |
| Playfair Display | Version 1.203 | wght 400–900 (def 400) | ccmp,dlig,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/playfairdisplay/PlayfairDisplay-Italic[wght].ttf` |
| Playfair Display | Version 1.203 | wght 400–900 (def 400) | ccmp,dlig,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/playfairdisplay/PlayfairDisplay[wght].ttf` |
| Sansita Swashed Light | Version 1.003 | wght 300–900 (def 300) | ccmp,dlig,liga,kern,mark | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/sansitaswashed/SansitaSwashed[wght].ttf` |
| Inter Variable | Version 4.001;git-9221beed3 | opsz 14–32 (def 14); wght 100–900 (def 400) | ccmp,dlig,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/tools/blender/blender-4.5.17-linux-x64/4.5/datafiles/fonts/Inter.woff2` |
| Noto Sans Khmer | Version 2.004 | wght 100–900 (def 400); wdth 62.5–100 (def 100) | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/tools/blender/blender-4.5.17-linux-x64/4.5/datafiles/fonts/NotoSansKhmer-VariableFont_wdth,wght.woff2` |
| Baloo 2 | Version 1.700 | wght 400–800 (def 400) | liga,kern | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/vila-vice-versa/extraido/Vila da garoa/editor/fontes/Baloo2.ttf` |
| Nunito ExtraLight | Version 3.602 | wght 200–1000 (def 200) | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/vila-vice-versa/extraido/Vila da garoa/editor/fontes/Nunito.ttf` |

Destaques: **Montserrat/Nunito/Oswald [wght]** (sans, `liga`+`kern`+`mark`), **Fraunces [SOFT,WONK,opsz,wght]** e **Bodoni Moda [opsz,wght]** (serifada/display citada no plano), **Caveat [wght]** (manuscrita, p/ T-TIP-14), **Bricolage Grotesque [opsz,wdth,wght]** (única com `wdth` latino; sem `liga`), **Inter Variable** do Blender (opsz+wght, cobertura completa, mas **sem `liga`** — só `dlig`; woff2). Atenção: defaults de eixo incomuns em algumas (Montserrat def wght=100, Fraunces def wght=900/WONK=1, Bricolage def no máximo) — registrar coordenadas explicitamente na prova, não confiar no default.

## Fontes variáveis sem cobertura PT completa (não servem ao corpus sozinhas)

| Fonte | Cobertura | Faltantes (ex.) | Licença | Arquivo |
|---|---|---|---|---|
| Libre Caslon Text | 55/60 | U+0301 '́', U+0302 '̂', U+0303 '̃', U+0308 '̈' | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/librecaslontext/LibreCaslonText-Italic[wght].ttf` |
| Libre Caslon Text | 55/60 | U+0301 '́', U+0302 '̂', U+0303 '̃', U+0308 '̈' | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/librecaslontext/LibreCaslonText[wght].ttf` |
| Readex Pro | 58/60 | U+0302 '̂', U+0327 '̧' | licença não confirmada | `~/workspace/rea/node_modules/@vitest/istanbul-lib-report/dist/reports/html/assets/readex-pro.woff2` |
| Inter Variable | 0/60 | U+0021 '!', U+0027 "'", U+002E '.', U+0041 'A' | licença não confirmada | `~/workspace/rea/node_modules/vitepress/dist/client/theme-default/fonts/inter-italic-cyrillic-ext.woff2` |
| Inter Variable | 1/60 | U+0021 '!', U+0027 "'", U+002E '.', U+0041 'A' | licença não confirmada | `~/workspace/rea/node_modules/vitepress/dist/client/theme-default/fonts/inter-italic-cyrillic.woff2` |
| Inter Variable | 0/60 | U+0021 '!', U+0027 "'", U+002E '.', U+0041 'A' | licença não confirmada | `~/workspace/rea/node_modules/vitepress/dist/client/theme-default/fonts/inter-italic-greek-ext.woff2` |
| Inter Variable | 0/60 | U+0021 '!', U+0027 "'", U+002E '.', U+0041 'A' | licença não confirmada | `~/workspace/rea/node_modules/vitepress/dist/client/theme-default/fonts/inter-italic-greek.woff2` |
| Inter Variable | 1/60 | U+0021 '!', U+0027 "'", U+002E '.', U+0041 'A' | licença não confirmada | `~/workspace/rea/node_modules/vitepress/dist/client/theme-default/fonts/inter-italic-latin-ext.woff2` |
| Inter Variable | 56/60 | U+0301 '́', U+0302 '̂', U+0303 '̃', U+0327 '̧' | licença não confirmada | `~/workspace/rea/node_modules/vitepress/dist/client/theme-default/fonts/inter-italic-latin.woff2` |
| Inter Variable | 3/60 | U+0021 '!', U+0027 "'", U+002E '.', U+0041 'A' | licença não confirmada | `~/workspace/rea/node_modules/vitepress/dist/client/theme-default/fonts/inter-italic-vietnamese.woff2` |
| Inter Variable | 0/60 | U+0021 '!', U+0027 "'", U+002E '.', U+0041 'A' | licença não confirmada | `~/workspace/rea/node_modules/vitepress/dist/client/theme-default/fonts/inter-roman-cyrillic-ext.woff2` |
| Inter Variable | 1/60 | U+0021 '!', U+0027 "'", U+002E '.', U+0041 'A' | licença não confirmada | `~/workspace/rea/node_modules/vitepress/dist/client/theme-default/fonts/inter-roman-cyrillic.woff2` |
| Inter Variable | 0/60 | U+0021 '!', U+0027 "'", U+002E '.', U+0041 'A' | licença não confirmada | `~/workspace/rea/node_modules/vitepress/dist/client/theme-default/fonts/inter-roman-greek-ext.woff2` |
| Inter Variable | 0/60 | U+0021 '!', U+0027 "'", U+002E '.', U+0041 'A' | licença não confirmada | `~/workspace/rea/node_modules/vitepress/dist/client/theme-default/fonts/inter-roman-greek.woff2` |
| Inter Variable | 1/60 | U+0021 '!', U+0027 "'", U+002E '.', U+0041 'A' | licença não confirmada | `~/workspace/rea/node_modules/vitepress/dist/client/theme-default/fonts/inter-roman-latin-ext.woff2` |
| Inter Variable | 56/60 | U+0301 '́', U+0302 '̂', U+0303 '̃', U+0327 '̧' | licença não confirmada | `~/workspace/rea/node_modules/vitepress/dist/client/theme-default/fonts/inter-roman-latin.woff2` |
| Inter Variable | 3/60 | U+0021 '!', U+0027 "'", U+002E '.', U+0041 'A' | licença não confirmada | `~/workspace/rea/node_modules/vitepress/dist/client/theme-default/fonts/inter-roman-vietnamese.woff2` |
| Noto Emoji | 0/60 | U+0021 '!', U+0027 "'", U+002E '.', U+0041 'A' | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/tools/blender/blender-4.5.17-linux-x64/4.5/datafiles/fonts/NotoEmoji-VariableFont_wght.woff2` |
| Noto Sans Arabic | 2/60 | U+0027 "'", U+0041 'A', U+0044 'D', U+0045 'E' | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/tools/blender/blender-4.5.17-linux-x64/4.5/datafiles/fonts/NotoSansArabic-VariableFont_wdth,wght.woff2` |
| Noto Sans Armenian | 1/60 | U+0021 '!', U+0027 "'", U+002E '.', U+0041 'A' | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/tools/blender/blender-4.5.17-linux-x64/4.5/datafiles/fonts/NotoSansArmenian-VariableFont_wdth,wght.woff2` |
| Noto Sans Bengali | 5/60 | U+0041 'A', U+0044 'D', U+0045 'E', U+0049 'I' | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/tools/blender/blender-4.5.17-linux-x64/4.5/datafiles/fonts/NotoSansBengali-VariableFont_wdth,wght.woff2` |
| Noto Sans Georgian | 3/60 | U+0021 '!', U+0027 "'", U+002E '.', U+0041 'A' | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/tools/blender/blender-4.5.17-linux-x64/4.5/datafiles/fonts/NotoSansGeorgian-VariableFont_wdth,wght.woff2` |
| Noto Sans Gurmukhi | 5/60 | U+0041 'A', U+0044 'D', U+0045 'E', U+0049 'I' | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/tools/blender/blender-4.5.17-linux-x64/4.5/datafiles/fonts/NotoSansGurmukhi-VariableFont_wdth,wght.woff2` |
| Noto Sans Kannada | 5/60 | U+0041 'A', U+0044 'D', U+0045 'E', U+0049 'I' | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/tools/blender/blender-4.5.17-linux-x64/4.5/datafiles/fonts/NotoSansKannada-VariableFont_wdth,wght.woff2` |
| Noto Sans Malayalam | 5/60 | U+0041 'A', U+0044 'D', U+0045 'E', U+0049 'I' | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/tools/blender/blender-4.5.17-linux-x64/4.5/datafiles/fonts/NotoSansMalayalam-VariableFont_wdth,wght.woff2` |
| Noto Sans Symbols | 28/60 | U+0021 '!', U+0027 "'", U+002E '.', U+00C0 'À' | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/tools/blender/blender-4.5.17-linux-x64/4.5/datafiles/fonts/NotoSansSymbols-VariableFont_wght.woff2` |
| Noto Sans Tamil | 5/60 | U+0041 'A', U+0044 'D', U+0045 'E', U+0049 'I' | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/tools/blender/blender-4.5.17-linux-x64/4.5/datafiles/fonts/NotoSansTamil-VariableFont_wdth,wght.woff2` |
| Noto Sans Telugu | 5/60 | U+0041 'A', U+0044 'D', U+0045 'E', U+0049 'I' | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/tools/blender/blender-4.5.17-linux-x64/4.5/datafiles/fonts/NotoSansTelugu-VariableFont_wdth,wght.woff2` |
| Noto Sans Thai | 1/60 | U+0021 '!', U+0027 "'", U+002E '.', U+0041 'A' | SIL OFL 1.1 (evidência em fontes.json) | `~/workspace/tools/blender/blender-4.5.17-linux-x64/4.5/datafiles/fonts/NotoSansThai-VariableFont_wdth,wght.woff2` |
| Inter | 4/60 | U+0021 '!', U+0027 "'", U+002E '.', U+0044 'D' | licença não confirmada | `~/workspace/vulto-clone/upstream-aliasmode/web/fonts/inter-latin-ext.woff2` |
| Inter | 58/60 | U+0302 '̂', U+0327 '̧' | licença não confirmada | `~/workspace/vulto-clone/upstream-aliasmode/web/fonts/inter-latin.woff2` |

Inclui subsets Inter de node_modules (latin sem combinantes U+0301/0302/0303/0327; demais subsets sem latino), Noto variáveis de outros scripts do Blender, Libre Caslon Text (sem combinantes) e Readex Pro. Os subsets Inter do `rea/node_modules` e o Readex Pro estão com **licença não confirmada** — não usar sem registrar licença (E7).

## Candidatas estáticas do plano §7.3 (sistema) + Poppins

| Fonte | Versão | Cobertura | Features-chave | Licença | SHA-256 (início) | Arquivo |
|---|---|---|---|---|---|---|
| Poppins Regular | 4.004 | 55/60 | — | SIL OFL 1.1 (evidência em fontes.json) | `707fdc5c8bab57a9…` | `~/workspace/tools/gatuno-render/node_modules/@expo-google-fonts/poppins/400Regular/Poppins_400Regular.ttf` |
| Poppins Italic | 4.004 | 55/60 | — | SIL OFL 1.1 (evidência em fontes.json) | `3225cec6a0183104…` | `~/workspace/tools/gatuno-render/node_modules/@expo-google-fonts/poppins/400Regular_Italic/Poppins_400Regular_Italic.ttf` |
| Poppins Bold | 4.004 | 55/60 | — | SIL OFL 1.1 (evidência em fontes.json) | `7219547ee25334cb…` | `~/workspace/tools/gatuno-render/node_modules/@expo-google-fonts/poppins/700Bold/Poppins_700Bold.ttf` |
| Poppins Bold Italic | 4.004 | 55/60 | — | SIL OFL 1.1 (evidência em fontes.json) | `9d4d9f3c2c289eae…` | `~/workspace/tools/gatuno-render/node_modules/@expo-google-fonts/poppins/700Bold_Italic/Poppins_700Bold_Italic.ttf` |
| DejaVu Sans Bold | Version 2.37 | 60/60 | ccmp,dlig,liga,kern,mark,mkmk | com evidência (ver fontes.json) | `5c1247acef7f2b85…` | `/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf` |
| DejaVu Sans Book | Version 2.37 | 60/60 | ccmp,dlig,liga,kern,mark,mkmk | com evidência (ver fontes.json) | `ae7b7855e115a596…` | `/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf` |
| Liberation Sans Bold | Version 2.1.5 | 60/60 | ccmp,dlig,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `3973aa5054fb467d…` | `/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf` |
| Liberation Sans Bold Italic | Version 2.1.5 | 60/60 | ccmp,dlig,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `c80fa7f2ffa0e01d…` | `/usr/share/fonts/truetype/liberation/LiberationSans-BoldItalic.ttf` |
| Liberation Sans Regular | Version 2.1.5 | 60/60 | ccmp,dlig,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `4659bc0c58c5028d…` | `/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf` |
| Liberation Serif Bold | Version 2.1.5 | 60/60 | ccmp,dlig,kern,mark | SIL OFL 1.1 (evidência em fontes.json) | `9e66c25e20868756…` | `/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf` |
| Liberation Serif Bold Italic | Version 2.1.5 | 60/60 | ccmp,dlig,kern,mark | SIL OFL 1.1 (evidência em fontes.json) | `379010e87421a883…` | `/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf` |
| Liberation Serif Regular | Version 2.1.5 | 60/60 | ccmp,dlig,kern,mark | SIL OFL 1.1 (evidência em fontes.json) | `705903ae1382f015…` | `/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf` |
| Noto Sans Bold | Version 2.004; ttfautohint (v1.8.3) -l 8 -r 50 -G 200 -x 14 -D latn -f none -a qsq -X "" | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `e83493c945848ecd…` | `/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf` |
| Noto Sans Bold Italic | Version 2.004; ttfautohint (v1.8.3) -l 8 -r 50 -G 200 -x 14 -D latn -f none -a qsq -X "" | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `4315b26e5afb62f7…` | `/usr/share/fonts/truetype/noto/NotoSans-BoldItalic.ttf` |
| Noto Sans Regular | Version 2.004; ttfautohint (v1.8.3) -l 8 -r 50 -G 200 -x 14 -D latn -f none -a qsq -X "" | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `89c3c497f618fdaa…` | `/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf` |
| Noto Serif Bold | Version 2.004; ttfautohint (v1.8.3) -l 8 -r 50 -G 200 -x 14 -D latn -f none -a qsq -X "" | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `0af0ff2be8f84910…` | `/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf` |
| Noto Serif Bold Italic | Version 2.004; ttfautohint (v1.8.3) -l 8 -r 50 -G 200 -x 14 -D latn -f none -a qsq -X "" | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `78a6d685e5690b7d…` | `/usr/share/fonts/truetype/noto/NotoSerif-BoldItalic.ttf` |
| Noto Serif Regular | Version 2.004; ttfautohint (v1.8.3) -l 8 -r 50 -G 200 -x 14 -D latn -f none -a qsq -X "" | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) | `9d7583b7dc9e812a…` | `/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf` |

Confirma o plano: Noto Sans/Serif e DejaVu com `liga`; Liberation **sem `liga`** (só `dlig`) — controle de ausência de ligadura.

## Biblioteca de fontes do MPB (estáticas, detalhe completo em fontes.json)

107 arquivos estáticos detalhados; 44 com cobertura completa do corpus. Tabela resumida (nome, cobertura, features, licença); caminho/hash/tabelas completos em `fontes.json`.

| Fonte | Cobertura | Features-chave | Licença |
|---|---|---|---|
| Abril Fatface (AbrilFatface-Regular.ttf) | 55/60 | dlig,liga,kern | SIL OFL 1.1 (evidência em fontes.json) |
| Alfa Slab One (AlfaSlabOne-Regular.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Anton (Anton-Regular.ttf) | 60/60 | ccmp,dlig,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Architects Daughter (ArchitectsDaughter-Regular.ttf) | 55/60 | — | SIL OFL 1.1 (evidência em fontes.json) |
| Archivo Black (ArchivoBlack-Regular.ttf) | 55/60 | liga,kern,mark | SIL OFL 1.1 (evidência em fontes.json) |
| Bagel Fat One (BagelFatOne-Regular.ttf) | 59/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Barlow Condensed (BarlowCondensed-Black.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Barlow Condensed (BarlowCondensed-BlackItalic.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Barlow Condensed (BarlowCondensed-Bold.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Barlow Condensed (BarlowCondensed-BoldItalic.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Barlow Condensed (BarlowCondensed-ExtraBold.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Barlow Condensed (BarlowCondensed-ExtraBoldItalic.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Barlow Condensed (BarlowCondensed-ExtraLight.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Barlow Condensed (BarlowCondensed-ExtraLightItalic.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Barlow Condensed (BarlowCondensed-Italic.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Barlow Condensed (BarlowCondensed-Light.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Barlow Condensed (BarlowCondensed-LightItalic.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Barlow Condensed (BarlowCondensed-Medium.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Barlow Condensed (BarlowCondensed-MediumItalic.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Barlow Condensed (BarlowCondensed-Regular.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Barlow Condensed (BarlowCondensed-SemiBold.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Barlow Condensed (BarlowCondensed-SemiBoldItalic.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Barlow Condensed (BarlowCondensed-Thin.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Barlow Condensed (BarlowCondensed-ThinItalic.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Bebas Neue (BebasNeue-Regular.ttf) | 60/60 | ccmp,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Berkshire Swash (BerkshireSwash-Regular.ttf) | 55/60 | liga,kern | SIL OFL 1.1 (evidência em fontes.json) |
| Boogaloo (Boogaloo-Regular.ttf) | 55/60 | kern | SIL OFL 1.1 (evidência em fontes.json) |
| Bowlby One (BowlbyOne-Regular.ttf) | 55/60 | kern | SIL OFL 1.1 (evidência em fontes.json) |
| Bungee Inline (BungeeInline-Regular.ttf) | 60/60 | liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Bungee Shade (BungeeShade-Regular.ttf) | 60/60 | liga,kern | SIL OFL 1.1 (evidência em fontes.json) |
| Caprasimo (Caprasimo-Regular.ttf) | 60/60 | kern | SIL OFL 1.1 (evidência em fontes.json) |
| Chewy (Chewy-Regular.ttf) | 55/60 | — | com evidência (ver fontes.json) |
| Chicle (Chicle-Regular.ttf) | 55/60 | kern | SIL OFL 1.1 (evidência em fontes.json) |
| Cinzel Decorative (CinzelDecorative-Black.ttf) | 55/60 | kern | SIL OFL 1.1 (evidência em fontes.json) |
| Cinzel Decorative (CinzelDecorative-Bold.ttf) | 55/60 | kern | SIL OFL 1.1 (evidência em fontes.json) |
| Cinzel Decorative (CinzelDecorative-Regular.ttf) | 55/60 | kern | SIL OFL 1.1 (evidência em fontes.json) |
| Courgette (Courgette-Regular.ttf) | 55/60 | — | SIL OFL 1.1 (evidência em fontes.json) |
| Courier Prime (CourierPrime-Bold.ttf) | 55/60 | — | SIL OFL 1.1 (evidência em fontes.json) |
| Courier Prime (CourierPrime-BoldItalic.ttf) | 55/60 | ccmp,liga | SIL OFL 1.1 (evidência em fontes.json) |
| Courier Prime (CourierPrime-Italic.ttf) | 55/60 | ccmp,liga | SIL OFL 1.1 (evidência em fontes.json) |
| Courier Prime (CourierPrime-Regular.ttf) | 55/60 | — | SIL OFL 1.1 (evidência em fontes.json) |
| Dela Gothic One (DelaGothicOne-Regular.ttf) | 60/60 | ccmp,dlig,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| DM Serif Display (DMSerifDisplay-Italic.ttf) | 60/60 | ccmp,dlig,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| DM Serif Display (DMSerifDisplay-Regular.ttf) | 60/60 | ccmp,dlig,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Ewert (Ewert-Regular.ttf) | 55/60 | — | SIL OFL 1.1 (evidência em fontes.json) |
| Fascinate (Fascinate-Regular.ttf) | 55/60 | liga,kern | SIL OFL 1.1 (evidência em fontes.json) |
| Fredericka the Great (FrederickatheGreat-Regular.ttf) | 55/60 | — | SIL OFL 1.1 (evidência em fontes.json) |
| Fugaz One (FugazOne-Regular.ttf) | 55/60 | kern | SIL OFL 1.1 (evidência em fontes.json) |
| Gloock (Gloock-Regular.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Gochi Hand (GochiHand-Regular.ttf) | 55/60 | liga | SIL OFL 1.1 (evidência em fontes.json) |
| Grand Hotel (GrandHotel-Regular.ttf) | 55/60 | liga,kern | SIL OFL 1.1 (evidência em fontes.json) |
| Great Vibes (GreatVibes-Regular.ttf) | 60/60 | ccmp,dlig,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Holtwood One SC (HoltwoodOneSC-Regular.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Homemade Apple (HomemadeApple-Regular.ttf) | 55/60 | — | com evidência (ver fontes.json) |
| Imperial Script (ImperialScript-Regular.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Instrument Serif (InstrumentSerif-Italic.ttf) | 60/60 | ccmp,dlig,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Instrument Serif (InstrumentSerif-Regular.ttf) | 60/60 | ccmp,dlig,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Italiana (Italiana-Regular.ttf) | 55/60 | kern | SIL OFL 1.1 (evidência em fontes.json) |
| Kaushan Script (KaushanScript-Regular.ttf) | 55/60 | liga,kern | SIL OFL 1.1 (evidência em fontes.json) |
| La Belle Aurore (LaBelleAurore.ttf) | 55/60 | — | SIL OFL 1.1 (evidência em fontes.json) |
| Lilita One (LilitaOne-Regular.ttf) | 55/60 | kern | SIL OFL 1.1 (evidência em fontes.json) |
| Limelight (Limelight-Regular.ttf) | 55/60 | — | SIL OFL 1.1 (evidência em fontes.json) |
| Londrina Solid (LondrinaSolid-Black.ttf) | 55/60 | kern | SIL OFL 1.1 (evidência em fontes.json) |
| Londrina Solid (LondrinaSolid-Light.ttf) | 55/60 | kern | SIL OFL 1.1 (evidência em fontes.json) |
| Londrina Solid (LondrinaSolid-Regular.ttf) | 55/60 | kern | SIL OFL 1.1 (evidência em fontes.json) |
| Londrina Solid (LondrinaSolid-Thin.ttf) | 55/60 | kern | SIL OFL 1.1 (evidência em fontes.json) |
| Luckiest Guy (LuckiestGuy-Regular.ttf) | 55/60 | liga,kern | com evidência (ver fontes.json) |
| Modak (Modak-Regular.ttf) | 55/60 | liga,kern | SIL OFL 1.1 (evidência em fontes.json) |
| Monoton (Monoton-Regular.ttf) | 55/60 | kern | SIL OFL 1.1 (evidência em fontes.json) |
| Monsieur La Doulaise (MonsieurLaDoulaise-Regular.ttf) | 55/60 | kern | SIL OFL 1.1 (evidência em fontes.json) |
| Mrs Saint Delafield (MrsSaintDelafield-Regular.ttf) | 55/60 | kern | SIL OFL 1.1 (evidência em fontes.json) |
| Nosifer (Nosifer-Regular.ttf) | 55/60 | — | SIL OFL 1.1 (evidência em fontes.json) |
| Pacifico (Pacifico-Regular.ttf) | 60/60 | ccmp,dlig,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Permanent Marker (PermanentMarker-Regular.ttf) | 55/60 | — | com evidência (ver fontes.json) |
| Pinyon Script (PinyonScript-Regular.ttf) | 60/60 | ccmp,dlig,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Pirata One (PirataOne-Regular.ttf) | 55/60 | kern | SIL OFL 1.1 (evidência em fontes.json) |
| Playball (Playball-Regular.ttf) | 60/60 | ccmp,dlig,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Rampart One (RampartOne-Regular.ttf) | 60/60 | ccmp,dlig,liga | SIL OFL 1.1 (evidência em fontes.json) |
| Reenie Beanie (ReenieBeanie.ttf) | 55/60 | — | SIL OFL 1.1 (evidência em fontes.json) |
| Righteous (Righteous-Regular.ttf) | 55/60 | — | SIL OFL 1.1 (evidência em fontes.json) |
| Rock Salt (RockSalt-Regular.ttf) | 55/60 | kern | com evidência (ver fontes.json) |
| Rozha One (RozhaOne-Regular.ttf) | 55/60 | liga | SIL OFL 1.1 (evidência em fontes.json) |
| Rubik Glitch (RubikGlitch-Regular.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Rubik Mono One (RubikMonoOne-Regular.ttf) | 60/60 | ccmp,dlig,liga,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Rubik Wet Paint (RubikWetPaint-Regular.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Rye (Rye-Regular.ttf) | 55/60 | — | SIL OFL 1.1 (evidência em fontes.json) |
| Saira Stencil One (SairaStencilOne-Regular.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Sancreek (Sancreek-Regular.ttf) | 60/60 | ccmp,liga,kern,mark,mkmk | SIL OFL 1.1 (evidência em fontes.json) |
| Satisfy (Satisfy-Regular.ttf) | 55/60 | — | com evidência (ver fontes.json) |
| Shrikhand (Shrikhand-Regular.ttf) | 55/60 | liga,kern | SIL OFL 1.1 (evidência em fontes.json) |
| Special Elite (SpecialElite-Regular.ttf) | 55/60 | liga,kern | com evidência (ver fontes.json) |
| Titan One (TitanOne-Regular.ttf) | 55/60 | kern | SIL OFL 1.1 (evidência em fontes.json) |
| Ultra (Ultra-Regular.ttf) | 55/60 | — | com evidência (ver fontes.json) |
| UnifrakturMaguntia (UnifrakturMaguntia-Book.ttf) | 60/60 | liga | SIL OFL 1.1 (evidência em fontes.json) |
| Yellowtail (Yellowtail-Regular.ttf) | 55/60 | — | licença não confirmada |
| Yesteryear (Yesteryear-Regular.ttf) | 55/60 | liga,kern | SIL OFL 1.1 (evidência em fontes.json) |
| Young Serif (YoungSerif-Regular.ttf) | 60/60 | ccmp,dlig,liga,kern,mark | SIL OFL 1.1 (evidência em fontes.json) |
| Zilla Slab (ZillaSlab-Bold.ttf) | 55/60 | liga,kern | SIL OFL 1.1 (evidência em fontes.json) |
| Zilla Slab (ZillaSlab-BoldItalic.ttf) | 55/60 | liga,kern | SIL OFL 1.1 (evidência em fontes.json) |
| Zilla Slab (ZillaSlab-Italic.ttf) | 55/60 | liga,kern | SIL OFL 1.1 (evidência em fontes.json) |
| Zilla Slab Light (ZillaSlab-Light.ttf) | 55/60 | liga,kern | SIL OFL 1.1 (evidência em fontes.json) |
| Zilla Slab Light (ZillaSlab-LightItalic.ttf) | 55/60 | liga,kern | SIL OFL 1.1 (evidência em fontes.json) |
| Zilla Slab Medium (ZillaSlab-Medium.ttf) | 55/60 | liga,kern | SIL OFL 1.1 (evidência em fontes.json) |
| Zilla Slab Medium (ZillaSlab-MediumItalic.ttf) | 55/60 | liga,kern | SIL OFL 1.1 (evidência em fontes.json) |
| Zilla Slab (ZillaSlab-Regular.ttf) | 55/60 | liga,kern | SIL OFL 1.1 (evidência em fontes.json) |
| Zilla Slab SemiBold (ZillaSlab-SemiBold.ttf) | 55/60 | liga,kern | SIL OFL 1.1 (evidência em fontes.json) |
| Zilla Slab SemiBold (ZillaSlab-SemiBoldItalic.ttf) | 55/60 | liga,kern | SIL OFL 1.1 (evidência em fontes.json) |

## Notas

- Tabelas OpenType completas (GSUB/GPOS/fvar/gvar/HVAR etc.), glifos nomeados de ligadura (fi/fl/ffi), eixos, instâncias, hash SHA-256 integral, nome interno e evidência de licença de cada candidata: `inventario/fontes.json`. Inventário resumido de **todos** os arquivos varridos (caminho/bytes/SHA-256/formato/variável): campo `inventario_completo_resumo` do mesmo JSON.
- `gvar`/`HVAR` presentes nas variáveis TrueType da biblioteca MPB (conferir por fonte em fontes.json); Inter/Noto do Blender são woff2 (HarfBuzz/FreeType leem woff2? FreeType não abre woff2 diretamente — rota A precisaria descomprimir/converter ou usar outra cópia; Montserrat etc. em TTF não têm esse problema).
- Nenhum pedido de fonte variável foi gerado: já existem variáveis licenciadas (OFL com evidência) com cobertura PT completa no workspace.
