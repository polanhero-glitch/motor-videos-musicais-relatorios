# Trocas e descartes — frente V006–V010 (rap/funk/pop/sertanejo e performance/dança, brasileiros)

## Buscas realizadas (2026-12-14)
- Web (browser.search): "TikTok edit tipografia Matuê trap", "Instagram reel edit funk Anitta tipografia", "TikTok edit sertanejo Marília Mendonça tipografia", "site:instagram.com reel edit tipografia funk MC / Luísa Sonza Gloria Groove Jão / Ana Castela sertanejo", "site:tiktok.com edit tipografia Djonga BK Filipe Ret", "site:instagram.com/reel tipografia Jão / passinho dança funk / Djonga BK Filipe Ret", "tipografia sertanejo Henrique Juliano Gusttavo Lima Jorge e Mateus", "tipografia rap Matuê Veigh Teto", "tipografia pop Anitta Luísa Sonza Lexa", "'tipografia' funk edit 'amei editar'", "MC Lan/GW/Kevin tipografia", "site:tiktok.com tipografia funk big bunda/mandelão".
- YouTube via yt-dlp (`ytsearch12:`, com --no-check-certificates): Matuê/Djonga/MC Poze/Anitta/Marília Mendonça/Ana Castela/Luísa Sonza/Gloria Groove/Jão/BK + "edit tipografia", funk/sertanejo tipografia, passinho/dancinha/coreografia funk, Anitta/Gloria Groove/Ludmilla/Pedro Sampaio dança.
- Downloads públicos sem login (yt-dlp) de ~35 candidatos sérios em `~/workspace/motor-validacao/etapa-vertical-v1/frente-B/candidatos/`, com ffprobe + area_ativa.py nos verticais e contato 1 fps nos sérios. Sem contornar login/DRM/paywall/bot-check: 2 TikToks barrados foram descartados (abaixo).
- Duplicação: grep de obra/editor nos títulos de `lote-*/M*/ANALISE-M*.md` e `extras-usuario-19/ANALISE-*.md` antes de fechar cada escolha; editores já no corpus (ex.: @sasa.03h M235, @losde_edit M184) foram evitados.

## Achado estrutural da frente
A "tipografia" brasileira de status/TikTok mora, na maioria dos casos baixados, numa **faixa horizontal dentro de canvas 9:16** (letterbox preto em cima/embaixo) ou em arquivo horizontal/4:3 — exatamente o que a régua eliminatória rejeita. Os verticais fortes encontrados são sobretudo footage de celular concebida em pé (paisagem, plateia, palco, objeto, corpo inteiro), com a letra miúda ou em zona própria. Isso é registrado sem afrouxar o critério: 4 fortes + 1 fraco justificado (V007).

## Candidatos descartados (motivo)
| Candidato | Arquivo/medição | Motivo |
|---|---|---|
| @cattsmila — MC Lan "Open The Tcheka" kinetic (DFdZ7BVP9Kg) | 720×1280, altura ativa mediana 38% (y 0,31–0,69), cropdetect 720:480:0:400 | Faixa horizontal em canvas 9:16 — rejeitado pela régua, apesar de ser o funk cinético mais popular da busca |
| @victhurfelix — funk palavra a palavra (DD0SABFS8Gz) | 360×640, altura ativa mediana 9%, máx. 43% | Tipografia numa faixa pequena da altura — rejeitado |
| @fc_anafcastelab — Ana Castela tipografia (DaiCJC4I_wk) | 360×640, altura ativa ~45% (y 0,25–0,71) | Letterbox com rosto em faixa — rejeitado |
| @adrianznx.s Matuê (1916×1080), @fantasmeditorbr Matuê 333 (1280×720), @kairo.tipo Matuê (1440×1080), @ryan_lyricss (480×360), @rdlyrics__ MC Poze (480×360), @mwsofis Marília (480×360), @victhurfelix funk (768×576), @vixz.wy22 Neymar/funk (960×720), @theustrack MC Kevin (1440×1080), @hugogloss Luísa Sonza (1916×1078) | horizontal ou 4:3 | Fora de 9:16 — rejeitados sem exceção |
| YouTube "tipografia/status" (Matuê 333, Djonga Leal, Djonga/BK, BK, MC Poze, Anitta Ritmo Perfeito/Terremoto/Girl From Rio, Luísa Sonza Toma, Jão Idiota, Bin–Marília) | 1920×1080 / 1280×720 / 720×480 etc. | Arquivo horizontal (conteúdo de status dentro de canvas largo) — rejeitados pela régua |
| @musicasqeuamo — sertanejo tipografia (DNQckCkNnHR) | 720×1280 | Repost/agregador com crédito a terceiro na legenda (@santoszzlk7/ttk) — rejeitado |
| @anacastelacantora — spoiler DVD (DN_dda3j7UU) | 912×1622, 75,0 s | Foto estática com letra manuscrita acumulando (slideshow/foto com legenda) + duração longa — rejeitado |
| @luisasonza — Viver Sertanejo (Ddg-1pSxlfW) | 1080×1920, 75,5 s | Performance oficial longa; fora da duração preferida e menos edit que as escolhidas — reserva, não escolhida |
| @elysiumen — Jão "Por Você" (DeCNXz7sE6W) | 720×1280, 47,2 s | Close de rosto com legenda miúda, provável crop de clipe horizontal — rejeitado por não demonstrar composição vertical concebida |
| @rells_funkstatus — MC Kako (TikTok 7209066612077382918) | 1080×1920, 55,4 s | Vertical, mas close repetitivo com letra miúda e watermark; inferior a V007/V010 no mesmo território funk/performance — não escolhida |
| @nv.train passinho (DbrVETeuYKf) e @gemeos_dos_passinhos_oficial (DgBg4n8RtfL) | 1080×1920, 15,0 s | Dança vertical forte, mas sem interface/letra; V010 cobre dança com mais informação visual — reservas |
| TikTok @paiv4natta01 (MC Paiva tipografia) | — | Barrado: exige login ("Log in for access") — descartado sem contorno |
| TikTok @hitmodahora (MC Lele JP tipografia) | — | Barrado: IP bloqueado pela plataforma — descartado sem contorno |

## Escolhidos
| ID | Obra/artista | Editor/uploader | Categoria | Resolução | Duração | Vertical | Nível |
|---|---|---|---|---|---|---|---|
| V006 | trecho rap "louco pra sempre…" (artista não identificado; #filiperet) | @thzin.ps | rap / lyric montage paisagem | 1080×1920 | 17,07 s | FORTE (100% mediana) | MÉDIO |
| V007 | Matuê — "A Morte do Autotune" ao vivo | @rapboxoficial | trap / performance + lyric | 1080×1920 | 38,90 s | FRACO justificado (71,2%) | MÉDIO |
| V008 | Jão — "Acontece" na TV-objeto | @tvdomcqueen | pop / tipografia em objeto físico | 1080×1920 | 61,63 s | FORTE (100%) | PROFUNDO |
| V009 | sertanejo "Última Saudade" (tags Henrique & Juliano/Gusttavo Lima) | @musical.typography | sertanejo / lyric sobre plateia | 1080×1920 | 22,64 s | FORTE (100%) | MÉDIO |
| V010 | MC Livinho — "Se Saudade Sentir" tutorial | @mclivinho | funk / dança-performance tutorial | 1080×1920 | 36,27 s | FORTE (100%) | PROFUNDO |

## Resultado vertical da frente
5 referências dentro da régua: 4 fortes (altura ativa mediana de 100%) e 1 fraco declarado (V007, 71,2%, zona escura de legenda). Variedade de gênero: rap, trap, pop, sertanejo e funk/dança — nenhum gênero repetido como categoria principal. Total de thumbs gerados e inspecionados na frente: 165 + 275 + 389 + 193 + 261 = **1.283** (contato 1 fps + 4 fps 100% + 3 janelas 8 fps + 12 fps + 2 crops por referência), além das passagens integrais muted com ended=true nas cinco.
