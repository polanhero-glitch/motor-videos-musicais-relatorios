# Trocas e busca — frente A (V001–V005), MPB/samba/bossa/pagode vertical

Data de coleta/popularidade: 2026-12-14. Régua: só 9:16 de verdade (arquivo e composição), sem letterbox/faixa, crop de horizontal, quadrado/retrato fora de 9:16, slideshow/foto com legenda simples, repost/agregador/template. Duração preferida 8–60 s, evitando >90 s. Sem duplicar obra/editor do corpus M001–M250 nem dos 19 extras (grep antes de fechar cada escolha). Nada publicado no GitHub por esta frente.

## Buscas realizadas
- Web (TikTok/Instagram/YouTube Shorts/Facebook) por combinações de edit MPB, tipografia, lyric, colagem vertical, kinetic typography, velocity/fancam, mograph, stop motion/papercut, animação ilustrada, letra manuscrita em papel e visualizer/lyric oficial, variando artistas: Cartola, Clara Nunes, Beth Carvalho, Alcione, Zeca Pagodinho, Fundo de Quintal, Martinho da Vila, Paulinho da Viola, João Nogueira, Jorge Ben, Tim Maia, Chico, Caetano, Gil, Djavan, Gal, Elis, Rita Lee, Marisa Monte, Milton, Lenine, Tom Jobim/bossa, pagode (Revelação, Thiaguinho, Ferrugem, Exaltasamba, Sorriso Maroto, Pixote, Menos é Mais, Péricles) e nova MPB (Liniker, Silva, Rubel, Anavitória, Marina Sena, Duda Beat, Lagum, Gilsons, Tim Bernardes).
- `ytsearch` no YouTube com sondagem de dimensões (sem `--flat-playlist` para obter width/height) em consultas de edit/letra/shorts por artista e gênero: quase tudo horizontal, 4:3 ou quadrado; verticais encontrados eram slideshow de IA com legenda miúda, cover com legenda ou performance oficial em tela dividida.
- Listagens de perfis TikTok via yt-dlp de editores/contas de letra e leitura de assinaturas nos quadros para achar fonte original (ex.: repost da Rádio Black levou ao original de Endrigo Almada).
- Triagem: 95 candidatos baixados com metadados e 73 contatos rápidos de 8 instantes gerados na frente; candidatos sérios medidos com ffprobe + area_ativa.py e inspecionados visualmente antes da escolha.

## Escolhidos
| ID | Obra/artista | Editor | Categoria | Resolução | Duração | Vertical | Nível |
|---|---|---|---|---|---|---|---|
| V001 | "Até que durou" — Menos é Mais / Péricles | @raposokunamv | lyric/kinetic typography (código) | 1076×1914 | 15,04 s | FRACO justificado | MÉDIO |
| V002 | "Mais Ninguém" — Banda do Mar | @riusto | lyric manuscrito em papel | 720×1280 | 25,52 s | FRACO justificado | MÉDIO |
| V003 | "Mina do Condomínio" — Seu Jorge | @ilustrandomusicas_ | animação narrativa/fan edit | 1080×1920 | 73,00 s | FORTE | PROFUNDO |
| V004 | "Não Deixe o Samba Morrer" — Alcione | @endrigoalmada | curta narrativo animado | 1440×2560 | 61,18 s | FORTE | PROFUNDO |
| V005 | "Meu Velho" — Altemar Dutra | @miller.iapro | clipe narrativo/fan edit | 1080×1920 | 72,07 s | FORTE | PROFUNDO |

## Descartados notáveis (motivo)
- **Horizontal/4:3/quadrado apesar de qualidade**: tipografia e colagem MPB fortes de @cattsmila, @lizzadelrey, @wipsanyz (horizontais), @adriel.mograph (quadrado 1:1), @sambaedit1 e kinetic typography de YouTube (Zeca Pagodinho, Toquinho, Lagum etc., 16:9); Ferrugem "Amar ou Odiar" oficial 1080×770; Patrick Maia "Melô do Quintal" papercollage 1916×1080; stop motion papercut de Zeca Pagodinho "Vacilão" 1620×1080.
- **Letterbox/faixa em canvas 9:16**: Lulu Santos @songs._ana, pagode tipográfico @guiimkl_ (qualidade alta, faixa central), @lyricssyxz, @dricahreal, "Quando a Chuva Passar" @sopagodin219 e "Pagode do Gago" @roteiroperfeitoofc (1080×1920 com área ativa 84% e cropdetect 1080:1620:0:150 — barras pretas reais).
- **Slideshow/foto com legenda simples**: Tribalistas @so.letrando, Ney/Cazuza @mundomusica.letras, Roupa Nova @star_music7, Martinho/Roupa Nova @iss_ccr, pagode de @feitodesamba/@editsdaje26/@pagodedointruntos e AI Shorts Brasil em série (Gil, Clara Nunes, Beth Carvalho, Clementina — ilustração de IA com tarja miúda; "Disritmia" vertical forte foi preterida pelo padrão template do canal).
- **Estático**: colagens verticais de @treceses (Milton Nascimento e samba) idênticas nos 8 instantes; lettering estático de cartazista.
- **Duração excessiva**: @ilustrandomusicas_ "Era Óbvio"/"Totalmente Seu" (93,0 s), "Sinais de Fogo" (90,5 s e obra já no corpus), Fundo de Quintal @pagode.90s (175 s), Roteiro Perfeito Exaltasamba (166 s) e Fundo de Quintal (97 s), AI Shorts "Sonho Meu" (213 s).
- **Agregador/repost/template**: @portal_mpb (repost de @_mpbraiz_), @skurtbrasil, @mundo__mpb, @mpb.brazil, contas de status e templates CapCut declarados; Rádio Black era repost — usado só para achar o original V004.
- **Duplicação de obra/editor**: editores fortes já no corpus (@predossousa, @paocosmico, @igmpbsom, @venus00h, @danrattess, @rafadasartes, @jh0naat4_ etc.) e obras já usadas ("Sinais de Fogo", "Garota de Ipanema", "Ainda Bem", "Samurai" etc.) foram evitados mesmo quando verticais.

## Resultado vertical da frente
5/5 dentro da régua, sem afrouxar: **3 fortes** (animação narrativa V003 e curtas narrativos V004/V005, todos usando a altura com arquitetura/perspectiva) e **2 fracos justificados** (tipografia-código V001 e lyric em papel V002, arquivo 9:16 sem letterbox, mas ação concentrada). O achado central é de escassez: MPB/samba/bossa/pagode autoral em 9:16 real é raro; a tipografia brasileira forte mora em horizontal/quadrado/faixa, e o vertical nativo forte apareceu sobretudo em animação narrativa (inclusive com IA declarada), não em lyric/kinetic clássico. Durações de V003–V005 (61–73 s) ficaram acima da preferida e foram registradas sem inflar.
