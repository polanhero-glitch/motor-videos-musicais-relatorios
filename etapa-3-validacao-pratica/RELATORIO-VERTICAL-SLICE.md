# RELATÓRIO — Etapa 3 (vertical slice) do motor de vídeos musicais

Data: 2026-12-13. Plano prévio: `PLANO-ETAPA-3.md` (escrito antes de codificar).
Reprodução: `README.md`. Publicação no GitHub é outra frente; aqui está tudo
executável e verificável localmente em `~/workspace/motor-validacao/etapa-3/`.

## A cena

10,0 s · 1080×1920 · 30 fps · 300 frames · MP4 offline (H.264 + AAC).
Frase original inventada para a prova: **“meu coração, não esquece a manhã de
açúcar e café!”** — poster de edit musical: eyebrow `MANHÃ DE AÇÚCAR`, arco com
“pôr do sol sobre o mar” (vídeo sintético mascarado), palavra-herói `coração`
(Fraunces variável preenchida pelo mar animado), frase em Montserrat variável
entrando palavra a palavra nos onsets, assinatura Caveat `não esquece!`,
transição de estado dia (creme) → noite (verde-petróleo, lua, estrelas) e
repouso tipográfico final. Frames-chave conferidos visualmente (clipping e
legibilidade OK; costura da máscara do arco e halo da sombra corrigidos antes
do render final).

**Honestidade de mídia/áudio:** arco e preenchimento do herói são **mídia
sintética gerada por código, declarada** (não é foto/vídeo real); a trilha é
**instrumental original sintetizada por código** (acordes Am–F–C–G, baixo,
arpejo e percussão via NumPy; sem samples, sem voz, sem obra de terceiros).
Sem voz, a sincronia valida **batida/onset instrumental, não sílaba vocal**.

## Como foi construído (reuso Exp2)

- Helper C `codigo/glyphid_var.c`: derivado literal do `glyphid.c` do
  complemento glyph-ID (shaping do run completo HarfBuzz 8.3, scale=size×64;
  raster por glyph ID FreeType 2.13.2, outline traduzido pela fração subpixel;
  alpha-over float32) + `apply_coords` do `hb_var.c` (mesmas coordenadas em
  `hb_font_set_variations` e `FT_Set_Var_Design_Coordinates`). Adaptação: campo
  de coordenadas variáveis nos modos shape/bitmaps e cache de faces por coords.
- `hb_shape_seguro` (Python) é a única porta de shaping: valida .notdef =
  falha explícita, clusters monotônicos, conta chamadas. **6 chamadas de
  shaping no render inteiro** (1 por run, antes dos frames) — animação só
  desloca/esmaece bitmaps por glyph ID agrupados; nenhum re-shaping.
- Timeline determinística `render(t)` (`codigo/cena.py`, NumPy+Pillow), pipe
  rawvideo direto ao FFmpeg (0 bytes temporários em disco).
- Fontes variáveis já no workspace (biblioteca MPB), SIL OFL 1.1 com OFL.txt
  ao lado, SHA-256 conferidos nesta etapa: Montserrat[wght]
  `0f7b311b2f3279e4eef9b2f968bcdbab6e28f4daeb1f049f4f278a902bcd82f7`,
  Fraunces[SOFT,WONK,opsz,wght]
  `177ff6c0f14e5550a3c624247cd1189611d4eb65d000b14944c63d967958abbb`,
  Caveat[wght] `0bdb6b660482d31531b3945849fba5916b3ef8695da7024a9e6b9ee3c4157988`.
  Nada instalado/baixado.

## Sincronia (medida)

Detector sobre o WAV final: envelope de energia 5 ms, derivada positiva do log,
limiar mediana+8·MAD, distância mínima 180 ms (`codigo/detectar_onsets.py`).
41 onsets detectados (inclui arpejo); contra a verdade de construção (tempos de
bumbo/caixa/baixo, usada só para avaliar): **erro médio 12,2 ms, máximo 25 ms**
(< 1 frame = 33 ms). 6 eventos de animação amarrados a onsets detectados
(distância 0,0 s por construção a partir do detector): arco 0,015 s · herói
1,245 s · frase palavra a palavra 3,755 s (passo 0,3125 s = colcheia a 96 BPM) ·
transição + pulso de displacement 6,265 s · assinatura 7,520 s.
`config/eventos.json` é editável (override manual) — verificado: deslocar
`heroi_entra` +0,8 s muda 106.660 px do frame t=1,6 s.

## Métricas medidas (`metricas/render.json`, `metricas/verificacao.json`)

| Métrica | Valor |
|---|---|
| Render+encode total | 135,1 s para 10 s de vídeo (13,5× tempo real) |
| FPS médio de render | 2,44 fps · 409,6 ms/frame (min 171 · max 668) |
| CPU do processo | 125,4 s · Pico RAM 282,6 MB (filhos/FFmpeg 581,4 MB) |
| Espaço temporário | 0 bytes (pipe) |
| MP4 | 5.474.610 bytes · SHA-256 `8b1a9be102a27e66742b64979dd2672cc86a037e36f3e1ed78e2c3b0fceb248b` |
| ffprobe | h264 1080×1920 30/1 fps 300 frames, vídeo 4.210.092 bit/s; aac 159.512 bit/s; duração 10,000 s; formato 4.379.688 bit/s |
| Reprodutibilidade | 2ª passagem completa: **300/300 frames-fonte com SHA-256 idêntico** (124,7 s) |
| Seek fora de ordem | 10 frames isolados embaralhados: **hash idêntico** ao sequencial |
| Repouso × controle estático | **diff 0 px, max diff 0** na máscara alfa do texto (t=9,5 s) |
| Margens (tinta) | repouso esq 106/dir 103/topo 171/base 42 px; wght máximo: herói 126/122, frase 104/101 px (≥40 exigido) |
| Layout fixo | shaping herói 786,6 px (wght420) → 879,5 px (wght880) vs layout congelado 833,1 px; frase 848,4→912,4 vs 877,9 px — origens não se movem, só a rasterização |
| Efeitos independentes (t=6,6 s) | desligar muda: sombra 287.650 px · displacement 23.996 px · grão-blend 1.993.266 px · vinheta 2.049.086 px |
| Bitmaps glyph-ID | 1.822 pedidos em 165 batches (cache por glyph/frac/coords) |

## Tabela requisito → evidência → resultado → limitação

| Requisito | Evidência | Resultado | Limitação |
|---|---|---|---|
| Cena 8–12 s 1080×1920 30 fps MP4 offline | ffprobe + framemd5 (300 frames) | ✅ aprovado | — |
| Frase PT acentos/cedilha/pontuação, shaping run completo | `dados/shaping.json`; glyph names Atilde/Ccedilla/Uacute/aacute/atilde/ccedilla/comma/eacute/exclam/uacute; 6 shapings | ✅ aprovado | LTR latino apenas |
| Animação 2 granularidades sem reshaping ingênuo | palavra (frase/eyebrow) + cluster (herói/assinatura); contador shaping=6 | ✅ aprovado | dy inteiro + alfa; sem rotação/escala de tile |
| Fonte variável, eixo animado, sem reflow | wght herói 420→880→650, frase 350→820→600; layout fixo medido acima | ✅ aprovado | wght quantizado em passos de 10 (cache) |
| Camada foto/vídeo com recorte/máscara | arco mascarado (SDF) com vídeo sintético | ⚠️ limitado | **sintético declarado; não prova foto/vídeo real** nem recorte de pessoa/objeto |
| Textura/vídeo preenchendo forma tipográfica | mar animado dentro de `coração` | ✅ aprovado (sintético) | idem acima |
| ≥2 efeitos combinados, controles independentes | sombra+blur, displacement, grão overlay, vinheta em `config/cena.json`; diffs medidos | ✅ aprovado | displacement só na textura do herói |
| Transição entre dois estados | dia→noite 6,265–7,515 s (fundo, sol→lua, cores) | ✅ aprovado | crossfade paramétrico, não morph de layout |
| Timeline determinística render(t) | reprodutibilidade 300/300 + seek 10/10 | ✅ aprovado | determinismo nesta máquina/versões |
| Áudio legal + sincronia real ≥3 eventos | síntese própria; detector registrado; 6 eventos em onsets; override verificado | ✅ aprovado | **sem voz: não valida sílaba vocal** |
| Métricas/logs/exit codes/falha explícita | `metricas/`, `logs/`; verificar exit 0; .notdef/helper falham alto | ✅ aprovado | — |
| Qualidade visual representativa | frames-chave inspecionados e corrigidos | ✅ aprovado (julgamento visual) | gosto é do Angelo; sem teste com público |

Não testado: foto/vídeo real e recorte fotográfico, voz/sílaba, vídeo longo,
outras fontes/scripts, GPU, prévia em tempo real, publicação no GitHub.

## Decisões que a prova permite / bloqueios para vídeos longos

Permite decidir: a rota HarfBuzz glyph-ID + FreeType variável + NumPy/Pillow +
pipe FFmpeg sustenta uma cena musical completa e determinística nesta VM, com
repouso exato e seek livre — base viável para o motor, sem congelar arquitetura.
Bloqueios/medidas para 40 s+: a 2,44 fps de render, 40 s ≈ 9 min e 60 s ≈
13,5 min só de render nesta VM (extrapolação linear, não medida); otimizações
óbvias antes de escalar (cache de camadas estáticas, crops menores, textura em
resolução reduzida, paralelismo por frames — o seek determinístico permite
renderizar fora de ordem/em paralelo). Foto/vídeo real, recorte, voz e sílaba
continuam provas separadas.

## Publicação e binários (nota acrescentada em 2026-12-13, só esta nota)

Os entregáveis textuais desta etapa (plano, este relatório, README,
código-fonte, configs, logs, métricas brutas, manifests e `SHA256SUMS.txt`)
são publicados em `etapa-3-validacao-pratica/` no repositório
`polanhero-glitch/motor-videos-musicais-relatorios`. Os binários **não**
sobem pelo conector textual (nenhum Base64): MP4
`video/etapa3_vertical_slice.mp4` (5.474.610 bytes, SHA-256
`8b1a9be102a27e66742b64979dd2672cc86a037e36f3e1ed78e2c3b0fceb248b`), 5 frames-chave PNG, `audio/trilha.wav` e o helper compilado
`codigo/glyphid_var` permanecem locais, com hashes em `SHA256SUMS.txt`.
MP4/frames devem ir por Actions Artifact — rota ainda a executar, sem URL
pública do MP4 até aqui; `WORKFLOW-ARTIFACT-ETAPA-3.proposta.yml` é apenas
proposta documentada (não criada em `.github/workflows/` pelo conector, que
retorna 403 para isso). A inspeção visual independente do MP4/frames só
estará completa quando o revisor baixar os bytes e conferir o SHA-256.
