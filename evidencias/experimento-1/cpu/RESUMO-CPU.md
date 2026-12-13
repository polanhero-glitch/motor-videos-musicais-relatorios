# Experimento 1 — Frente CPU/FFmpeg (capacidade real do ambiente)

Data: 2026-12-13. Tudo em 1080×1920. Nada instalado, nenhuma rede, nenhum projeto
existente alterado. Instrumentos descartáveis nesta pasta (`scripts/`).
**Aviso de medição:** a VM estava compartilhada com outras frentes em paralelo
(RAM disponível oscilou ~0,5–1,2 GiB de 7,8 GiB; swap em uso 311–495 MiB).
Tempos de parede têm contenção; medianas são mais confiáveis que máximos, e os
tempos absolutos devem ser lidos como limite superior, não como capacidade isolada.

## 1. Manifesto (executado, não presumido)

| Item | Medido |
|---|---|
| SO / kernel | Ubuntu 24.04.5 LTS, Linux 7.0.0-56-generic x86_64 (KVM) |
| CPU | 4 vCPUs AMD EPYC 9D25 (AVX-512 disponível) |
| RAM / disco | 7,8 GiB total; disco 150G, 117G livres |
| Python (venv `~/workspace/tools/mpb-tools/venv`) | 3.12.3 |
| Pillow (venv) | **13.0.0** (freetype2, raqm, littlecms2, webp = True) |
| NumPy (venv) | **2.5.5** |
| OpenCV (venv) | **5.1.0** |
| SciPy (venv) | 1.18.1 |
| Python sistema | 3.12.3, Pillow 10.2.0, NumPy 1.26.4, SciPy 1.11.4, **sem cv2** |
| FFmpeg / ffprobe | 8.1.2 (libx264, libfreetype, libharfbuzz, librsvg, libass habilitados no build) |
| pkg-config | cairo 1.18.0, pango/pangocairo 1.52.1, harfbuzz 8.3.0, freetype2 26.1.20, fontconfig 2.15.0 |
| Bindings Python | **cairo, gi, pangocffi, cairocffi: AUSENTES** nos dois Pythons (ModuleNotFoundError). Bibliotecas C existem (libcairo/libpango/libpangocairo .so), mas sem binding utilizável sem instalar |
| Não testado (ausente, sem instalar) | CanvasKit/skia, libvips/pyvips, resvg (sem CLI; librsvg-2.so.2 existe mas sem pkg-config nem binding), Cairo/Pango via Python |
| Fonte declarada | `/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf` |

Detalhe completo: `medicoes/manifesto.json`.

## 2. Cartela L0 (retângulos, gradiente, círculo, linhas 1px, xadrez alpha128, texto PT, marcador 0xA5C3)

| Caminho | Erro máx. de cor nas regiões | Marcador | Texto "Chove chuva, coração, açaí" | Desenho | PNG |
|---|---|---|---|---|---|
| Pillow/NumPy | **0** nos 6 retângulos e círculo; ≤1 no gradiente (amostragem de borda); xadrez alpha exato (255,128,255)/(127,0,127) | 0xA5C3 ✓ | correto, acentos ok (14.528 px claros na bbox) | 0,013 s | 0,131 s |
| OpenCV | idem (0 / ≤1 / alpha exato via NumPy) | ✓ | Hershey renderizou acentos corretamente (conferido visualmente); sem a 2ª linha de teste | 0,034 s | 0,055 s |
| FFmpeg (color+drawbox+gradients+overlay+geq+drawtext) | idem (0 / ≤1 / alpha exato) | ✓ | drawtext com acentos correto (14.560 px) | 1,35 s total (incl. startup; geq por pixel p/ círculo/anel/xadrez) | incluso |

- Linha 1px horizontal: 954 px brancos (Pillow/OpenCV; interseções com linha
  vertical/diagonal) e 960 (FFmpeg, sem diagonal — sem filtro nativo simples p/ diagonal).
- Hashes RGB dos três caminhos **diferem** (esperado: antialiasing de texto/círculo
  difere), mas todas as regiões de cor conhecida batem dentro de ±1/255.
- Veredito vs limiar proposto cor ±2/255: **PASSA nos três caminhos**.
- PNGs: `pngs/l0_pillow.png`, `pngs/l0_opencv.png`, `pngs/l0_ffmpeg.png`; dados: `medicoes/l0.json`.

## 3. Sequência S — L1, 90 frames (gradiente, forma em função de t, palavra CHOVE/CHUVA/CORAÇÃO, marcador = nº do frame)

| Etapa | Mediana s/frame | Mín | Máx | Total |
|---|---|---|---|---|
| Preparação (base+fontes, 1×) | — | — | — | 0,008 s |
| Desenho Pillow/NumPy | **0,0111** | 0,0106 | 0,0212 | 1,05 s |
| Codificação PNG (memória) | **0,0560** | 0,0530 | 0,0827 | 5,10 s |
| Escrita em disco | 0,0004 | 0,0003 | 0,0006 | 0,04 s |

- Marcador conferido automaticamente: **90/90**.
- Repetição em **processo novo, frames fora de ordem** (embaralhados, seed 42):
  hashes RGB **90/90 idênticos** → render determinístico e independente de ordem.
- RSS pico 65,7 MB; RSS estável ~65,7 MB ao longo da sequência.
- Leitura: desenho L1 é barato (~11 ms); **PNG é o gargalo** (5× o desenho).
  Para preview/pipe, rawvideo evita esse custo. Frames: `frames_s/` (90 PNGs, 3,6 MB).

## 4. Carga L2 — L1 + blur gaussiano (raio/sigma 10) + glow (blur+screen 0,35) + vinheta + grain semeado (σ8), 30 frames

| Caminho | Mediana s/frame | Mín | Máx | Erro vs Pillow cheia (médio / máx / %px >8) |
|---|---|---|---|---|
| Pillow cheia | **0,309** | 0,251 | 0,909 | — (referência) |
| Pillow blur 1/2 res | 0,233 | 0,206 | 1,100 | 0,008 / 1 / 0% |
| Pillow blur 1/4 res | 0,220 | 0,176 | 0,570 | 0,022 / 2 / 0% |
| OpenCV cheia | **0,229** | 0,184 | 0,805 | 0,019 / 3 / 0% |

- Marcador (redesenhado após os efeitos): 30/30. RSS pico do processo: 316,9 MB.
- **Blur em resolução reduzida quase não acelera** (0,309→0,220 s): quem domina é
  a álgebra NumPy float32 em tela cheia (screen+vinheta+grain), não o blur.
  O erro visual da redução é desprezível neste desenho (glow com peso 0,35).
- OpenCV ≈ Pillow 1/4 em tempo, com erro máx. 3/255 vs Pillow (kernel de blur difere).
- L2 ≈ 0,23–0,31 s/frame ⇒ ~7–9× tempo real a 30 fps nesta VM compartilhada
  (sem contar encode). Preview em tempo real de L2 cheio em CPU: **não** nesta máquina;
  render offline: viável (1 min de vídeo ≈ 7–9 min de render L2, fora encode).

## 5. Integração FFmpeg (C14) — mesma sequência S, 3 vias

Config declarada: libx264 **preset medium, CRF 18, yuv420p, threads=4**;
conversão `scale=in_color_matrix=bt709:out_color_matrix=bt709:in_range=full:out_range=limited`
+ `setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709`;
áudio AAC 128k/48kHz a partir de WAV com cliques (burst 2 kHz/5 ms) em 0,5 s e 2,5 s.
(Nota: sem `setparams`, primaries/transfer saíam `unknown` apesar das flags de saída;
com `setparams` o ffprobe mostra bt709/bt709/bt709/tv.)

| Via | Tempo total (90 frames) | Arquivo | SHA-256 |
|---|---|---|---|
| (a) pipe rawvideo RGB24 | 11,7 s (produção+pipe 10,1 s, bloqueado pelo encoder; desenho puro medido = 0,011 s/frame) | 150.583 B | ffa98e03… |
| (b) pipe PNG (image2pipe) | 8,8 s (alimentação 1,1 s) | 150.583 B | ffa98e03… (idêntico) |
| (c) PNGs em disco | 8,7 s | 150.583 B | ffa98e03… (idêntico) |
| (c) repetido idêntico | 10,1 s | 150.583 B | ffa98e03… (idêntico) |
| (c) re-encode p/ medir memória | 9,8 s | idêntico | RSS pico do ffmpeg **556 MB** |

- **As 3 vias produzem arquivo byte-idêntico**, e a repetição também (hash idêntico ✓).
- ffprobe (todas): h264 1080×1920, yuv420p, 30/1 fps, **90 frames exatos** (count_frames),
  duração 3,000 s; AAC 48 kHz, início 0, duração 3,000 s.
- Decodificação: marcador lido em **90/90 frames**; frames 0/45/89 vs fonte:
  MAE ≈ 1,31/255, erro máx. 169–189 (bordas de texto/marcador, chroma 4:2:0),
  PSNR ≈ 39,8 dB.
- Áudio/vídeo: picos dos cliques decodificados em 0,502375 s e 2,502375 s.
  O pico do burst fonte fica +2,5 ms após o início declarado ⇒ offset líquido
  ≈ **−0,125 ms**, muito abaixo de 1 frame (33,3 ms) ✓. Áudio decodificado tem
  144.384 amostras (3,008 s, padding AAC); container declara 3,000 s.
- Encode medium/CRF18 ≈ 8,7 s/90 frames ≈ 0,097 s/frame sob contenção
  (mais rápido que o L2; o gargalo do pipeline completo é o desenho L2, não o x264).
- Vídeos: `video/s_rawpipe.mp4`, `video/s_pngpipe.mp4`, `video/s_pngfiles.mp4`,
  `video/s_pngfiles_repeat.mp4`, `video/cliques.wav`. Logs/ffprobe em `logs/`.

## 6. FFmpeg como compositor parcial (C12) — 30 frames cada, 1080×1920

Tempos incluem geração da fonte `gradients` (~31 ms/frame sozinha; `color` ~3 ms/frame)
e startup. Todos rc=0, nenhum erro.

| Filtro/composição | s/frame (pipeline) |
|---|---|
| gblur σ10 | 0,116 |
| overlay (caixa movendo, alpha 0,8) | 0,067 |
| blend screen 0,5 | 0,156 |
| displace (mapas x/y) | 0,180 |
| drawtext com acentos | 0,099 |
| vignette+noise | 0,113 |
| **Combinado** (split+gblur+blend screen+overlay+drawtext+vignette+noise) | **0,275** |

- Combinado conferido: framemd5 com 30 frames (`logs/c12_combinado.framemd5`),
  frame de exemplo em `pngs/c12_combinado_frame0.png` (texto com acentos correto).
- Leitura: FFmpeg compõe efeitos tipo-L2 a ~0,27 s/frame de pipeline — mesma ordem
  de grandeza do L2 Pillow (0,31), sem vantagem decisiva e com expressividade menor
  (sem círculo/diagonal nativos; geq é lento: L0 completo levou 1,35 s/1 frame).
  Serve como compositor parcial/efeitos, não como motor de cena principal.

## 7. Estabilidade — L2 Pillow, 300 frames (sem encode PNG, com SHA-256 do RGB)

- **300 frames feitos; 900 não**: durante a execução a RAM disponível caiu a
  ~0,49 GiB e a contenção de CPU degradou a mediana de 0,296 s/frame (primeiros 30)
  para 0,846 s/frame (últimos 30), com máx. 3,31 s — degradação atribuível à VM
  compartilhada (tempo de usuário 84 s vs parede 242 s), não a vazamento do processo.
- RSS do processo estável: 87,0 MB no início → 72,5 MB no fim (pico 234,9 MB).
  **Sem crescimento de memória** ao longo de 300 frames.
- Mediana geral 0,788 s/frame sob contenção (vs 0,309 s/frame no teste L2 de 30).

## 8. Vereditos contra os limiares propostos

| Limiar | Resultado |
|---|---|
| Cor ±2/255 (L0) | **PASSA** — erro 0 nas cores, ≤1 gradiente/alpha, 3 caminhos |
| Marcador 100% | **PASSA** — L0 3/3, S 90/90, L2 30/30, decodificado H.264 90/90 |
| Hash idêntico (repetição) | **PASSA** — S fora de ordem 90/90; MP4 idêntico entre 3 vias e repetição |
| Contagem de frames exata | **PASSA** — 90/90, 3,000 s, 30 fps (ffprobe count_frames) |
| Offset A/V ±1 frame | **PASSA** — ≈ −0,125 ms líquido |

## 9. Hipóteses relacionadas (leitura desta frente)

- **H4 (determinismo/reprodutibilidade em CPU):** sustentada nesta frente —
  mesmo frame fora de ordem e em processo novo gera hash idêntico; encode x264
  com threads fixadas gera arquivo byte-idêntico entre vias de entrada e repetições.
- **H6 (viabilidade de desempenho em CPU sem GPU):** sustentada para render offline
  e para L1 com folga (11 ms/frame desenho; PNG 56 ms é evitável via pipe raw);
  **não** sustentada para preview em tempo real de L2 cheio a 1080×1920 nesta VM
  (0,23–0,31 s/frame + encode ~0,10 s/frame). Reduzir só o blur não resolve;
  o custo está na álgebra float em tela cheia — otimização teria de atacar isso
  (uint8/LUT, regiões, menos passes) ou aceitar preview em resolução menor.

## 10. Limitações e não-testado

- Tempos sob contenção de outras frentes; sem isolamento de CPU. Re-medir em VM
  livre antes de fechar orçamento de desempenho.
- Cena sintética simples; não mede texto complexo (shaping/quebra), imagens reais
  grandes, máscaras, nem I/O de assets.
- Cairo/Pango: libs C presentes, **bindings Python ausentes** — não testado.
  CanvasKit, libvips, resvg: ausentes — não testado. Nada foi instalado.
- OpenCV só existe no venv; Python do sistema não tem cv2.
- L2: um único raio de blur e um desenho de glow; erro de blur reduzido pode
  crescer com glow mais forte/bordas duras.
- Áudio: cliques sintéticos; não mede lip-sync nem AAC com música real.

## Artefatos

- Scripts: `scripts/exp1_cpu.py`, `scripts/ffmpeg_l0.py`,
  `scripts/ffmpeg_integracao.py`, `scripts/ffmpeg_c12.py`
- Medições: `medicoes/*.json`, `medicoes/resumo.csv`, `medicoes/hashes.txt`
- Imagens: `pngs/l0_*.png`, `pngs/c12_combinado_frame0.png`, `frames_s/` (90), `frames_l2/` (amostras)
- Vídeos: `video/s_*.mp4` (3 s), `video/cliques.wav`
- Logs: `logs/` (ffmpeg, ffprobe JSON, framemd5, filtergraphs)
