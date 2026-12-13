# Relatório — Experimento 1: Capacidade real do ambiente gráfico

**Motor de criação e renderização de vídeos musicais — Etapa 2, Experimento 1.**
Executado em 2026-12-13 na VM atual, conforme `PLANO-ETAPA-2-VALIDACAO-PRATICA.md`.
Instrumentos descartáveis isolados em `~/workspace/motor-validacao/experimento-1/`
(frentes `browser/` e `cpu/`); nenhum projeto existente foi alterado, nenhuma
dependência foi instalada, nenhuma rede foi usada pelo experimento.

Evidências em texto (resumos das frentes, medições JSON/CSV, logs, scripts,
hashes) em [`evidencias/experimento-1/`](evidencias/experimento-1/).
Frames PNG e vídeos de teste são binários: o canal de publicação usado
(snapshot via conector GitHub) só aceita arquivos UTF-8, portanto os binários
**não** foram publicados neste commit. Eles estão preservados localmente em
`~/workspace/motor-validacao/experimento-1/{browser/pngs,cpu/pngs,cpu/frames_s,cpu/video}`
e inventariados com SHA-256 em
[`evidencias/experimento-1/binarios-sha256.txt`](evidencias/experimento-1/binarios-sha256.txt),
para conferência de integridade e publicação futura por canal que aceite binário.

## Limiares registrados antes das medições

Propostas do plano (§10), ainda dependentes de aprovação definitiva de Angelo:
inicialização 3/3 a frio; cor da cartela ±2/255 por canal; geometria ±1 px;
sequência S de 90 frames com marcador exato em 100% dos frames; hash idêntico
entre repetição/fora de ordem; execução longa proposta de 900 frames em L2 com
pico de memória ≤75% da RAM; offset áudio/vídeo ±1 frame. **Orçamento de tempo
não foi aprovado** — portanto não há veredito de velocidade contra orçamento;
lentidão sozinha não reprova caminho, conforme decisão de liberdade criativa
máxima acima de velocidade.

Ressalva de medição: as duas frentes rodaram na mesma VM compartilhada
(4 vCPUs, 7,8 GiB RAM, pouca folga, swap em uso). Tempos de parede são limite
superior sob contenção, não desempenho isolado garantido.

## Ambiente medido

Ubuntu 24.04.5, 4 vCPUs AMD EPYC, 7,8 GiB RAM, sem GPU. Chrome for Testing
158.0.8127.107 (hash do binário registrado nas evidências), Node v24.22.1,
FFmpeg 8.1.2, Python 3.12.3. Venv do projeto: Pillow 13.0.0, NumPy 2.5.5,
OpenCV 5.1.0, SciPy 1.18.1. Sistema: Pillow 10.2.0, NumPy 1.26.4, sem OpenCV.
Cairo 1.18.0/Pango 1.52.1/HarfBuzz 8.3.0/FreeType presentes como bibliotecas do
sistema, **sem bindings Python utilizáveis** (cairo/gi/pangocffi/cairocffi
ausentes nos dois Pythons). CanvasKit/Skia, libvips e resvg ausentes:
**não testados — dependência ausente**, sem instalação.

`--no-sandbox` foi necessário para o Chrome headless (processo como uid=0; erro
literal em `evidencias/experimento-1/browser/logs/nosandbox-stderr.txt`), só com
conteúdo local do experimento e perfil descartável. Não havia cliente CDP
instalado; foi implementado CDP mínimo via WebSocket nativo do Node 24.

## Achado central: backend efetivo

Em **todos** os conjuntos de flags testados (F0 headless sem flag gráfica,
F1 SwiftShader OpenGL ES, F2 SwiftShader WebGL com opt-in, F3 `--disable-gpu`),
o backend efetivo foi o mesmo: **WebGL 1/2 sobre ANGLE/Vulkan SwiftShader**
(`ANGLE (Google, Vulkan 1.3.0 (SwiftShader Device (Subzero)), SwiftShader driver)`,
limite de textura 8192, leitura de pixel correta). A flag insegura
`--enable-unsafe-swiftshader` **não é necessária** nesta VM: hashes da cartela e
dos frames idênticos entre F0 e F2. Conjunto principal recomendado: **F0**.

**WebGPU** só existe com `--enable-unsafe-webgpu`: adapter SwiftShader com
`isFallbackAdapter: true` (software, não GPU), device e render 1080×1920 com
leitura corretos em teste de fumaça; sem a flag, `requestAdapter()` retorna
`null`. Não foi medido em sequência. OffscreenCanvas em worker (inclusive
WebGL2 dentro) e SVG funcionam em todos os conjuntos.

Inicialização típica do Chrome: 0,77–1,38 s; 3/3 inicializações a frio do F0 e
15/15 na sessão sem crash/OOM. Memória PSS da árvore do Chrome ~450–540 MiB.

## Correção visual (cartela L0, 1080×1920)

- Navegador (DOM/CSS, SVG, Canvas 2D, WebGL2): 19/19 amostras de cor dentro de
  ±2/255 nos quatro caminhos (pior delta 1; WebGL 0); marcador correto; texto
  PT-BR com acentos idêntico em pixels escuros nos quatro. Screenshot CDP
  `fromSurface` ligado/desligado: 0 px divergentes; screenshot × leitura
  direta: 0 px divergentes. Entre caminhos há divergência de pixel por
  antialiasing/arredondamento de gradiente (DOM 1,56%, SVG 0,90%, WebGL 5,31%
  dos pixels, delta médio 0,08): cor correta em todos, identidade de pixel
  entre caminhos não existe.
- CPU (Pillow, OpenCV, FFmpeg): erro de cor 0 nos retângulos/círculo e ≤1 em
  gradiente/xadrez alpha nos três caminhos; marcador correto; acentos corretos
  nos três. Desenho da cartela: Pillow 0,013 s, OpenCV 0,034 s, FFmpeg 1,35 s
  (expressão por pixel; sem diagonal nativa).

## Captura determinística (sequência S, 90 frames, render(t) explícito)

Marcador de frame exato em 90/90 e zero frame preto/repetido/atrasado em todos
os caminhos medidos. Repetição em processo novo: **hashes 90/90 idênticos**
(Canvas 2D, WebGL, Pillow/NumPy); fora de ordem: idênticos nos subconjuntos
testados (9/9 navegador; embaralhado CPU 90/90).

Tempos medianos por frame (sob contenção da VM compartilhada):

| Caminho | Desenho | Captura/transferência | Total medido |
|---|---|---|---|
| Canvas 2D (CDP PNG) | 14,6 ms | restante PNG+CDP/base64 | 83,5 ms |
| WebGL2 fundo em textura (CDP PNG) | — | PNG+CDP | 215,9 ms |
| WebGL2 procedural por pixel | — | PNG+CDP | 1.859 ms |
| Pillow/NumPy L1 | 11,1 ms | PNG 56,0 ms | ~67 ms |

O gargalo dominante é a **captura PNG** (5× o desenho no CPU; transferência
CDP/base64 no navegador), não o desenho. Pipeline PNG/CDP não escala para
efeitos com grain (PNG de 1,8–2,2 MB/frame em L2). Captura crua/WebCodecs não
foi medida neste experimento e é a otimização óbvia seguinte.

## Carga L2 (blur + glow + vinheta + grain, 30 frames)

| Caminho | s/frame mediano |
|---|---|
| Canvas 2D | 0,313 |
| WebGL2 textura | 0,604 |
| WebGL2 procedural | 2,141 |
| Pillow/NumPy cheia | 0,309 |
| Pillow blur 1/2 / 1/4 | 0,233 / 0,220 |
| OpenCV cheia | 0,229 |
| FFmpeg combinado tipo-L2 | 0,275 (pipeline, inclui fonte) |

Marcador 30/30 em todos. Reduzir a resolução do blur quase não acelera no CPU
(dominação da álgebra em tela cheia); erro visual do blur reduzido desprezível
(médio ≤0,022, máx ≤2). L2 roda a ~7–9× o tempo real nesta VM: **render offline
viável, prévia em tempo real em resolução cheia não** — sem eliminar o efeito:
pré-render, cache, ROI, resolução de passe e GPU futura são as alternativas
registradas. Memória: RSS pico CPU L2 317 MB; sequência L1 65,7 MB.

Estabilidade CPU: 300 frames L2 sem vazamento (RSS 87→72,5 MB); os 900 frames
propostos não foram executados por contenção de RAM/CPU da VM compartilhada
(mediana degradou 0,296→0,846 s/frame sob disputa) — registrado como limitação,
não como aprovação do limiar de execução longa.

## Integração FFmpeg (C14) e compositor parcial (C12)

Sequência S codificada H.264 libx264 medium/CRF18/yuv420p/bt709 declarado
(com `setparams`; sem ele primárias/transfer saíam `unknown`), AAC 128k,
cliques de fronteira em 0,5 s e 2,5 s. As três vias de entrada (pipe cru,
pipe PNG, arquivos PNG) e a repetição geraram **MP4 byte-idêntico**
(150.583 bytes, SHA-256 registrado nas evidências). ffprobe: 90 frames exatos,
3,000 s, 30 fps constantes, 1080×1920. Marcador decodificado 90/90; erro médio
absoluto vs fonte ≈1,31, PSNR ≈39,8 dB (perda de codificação quantificada).
Offset áudio/vídeo líquido ≈ −0,125 ms, muito abaixo de 1 frame. Encode
≈0,097 s/frame; RSS pico do FFmpeg 556 MB.

C12: filtros `gblur`, `overlay`, `blend`, `displace`, `drawtext` com acentos,
`vignette`+`noise` todos funcionaram; combinado tipo-L2 a 0,275 s/frame, mesma
ordem do CPU — FFmpeg serve como compositor parcial e codificador, não como
motor de cena.

## Falha alta

Detectável, não silenciosa: imagem inexistente gera `onerror`/`naturalWidth=0`
e `Network.loadingFailed` via CDP; fonte inexistente rejeita `FontFace.load()`
e `document.fonts.check` retorna falso. Barreira de prontidão de assets é
implementável com erro claro.

## Vereditos por caminho

| Caminho | Veredito | Base |
|---|---|---|
| Canvas 2D (Chrome F0) | **Aprovado** nesta VM | correção, marcador, hash, 3/3 init |
| Pillow/NumPy (venv) | **Aprovado** | correção, marcador, hash, memória baixa |
| OpenCV (venv) | **Aprovado** no escopo testado | L0/L2 corretos, mais rápido em L2 |
| FFmpeg codificador/mux | **Aprovado** nas 3 vias | frames exatos, byte-idêntico, offset ~0 |
| FFmpeg compositor parcial | **Condicional** (por filtro/receita) | funciona, sem vantagem decisiva |
| DOM/CSS e SVG | **Condicional** | cartela correta; sequência/carga não medidas |
| WebGL2 fundo em textura (SwiftShader) | **Condicional** | correto, ~2,6× mais lento que Canvas 2D sem GPU |
| WebGL2 procedural por pixel | **Reprovado em desempenho** nesta VM | 1,86 s/frame L1; funcionalidade preservável via textura/pré-render/GPU |
| WebGPU (SwiftShader) | **Condicional / não medido em sequência** | exige flag insegura, adapter fallback CPU |
| OffscreenCanvas worker | **Funciona** (fumaça) | sequência não medida |
| CanvasKit/Skia, libvips, resvg, Cairo/Pango bindings | **Não testado — dependência ausente** | instalação exige aprovação |
| PixiJS/Three.js/GSAP/Remotion etc. | **Não testado** (fora do escopo) | dependem dos caminhos-base acima |

Hipóteses do plano: H1 parcialmente refutada (WebGL funciona sem opt-in
inseguro nesta VM; WebGPU confirma o previsto, só software atrás de flag);
H2 não confirmada nos conjuntos testados (backend estável e nomeado); H3 não
confirmada (screenshot e leitura direta idênticos aqui); H4 confirmada (passes
em software perdem para CPU direta; captura PNG domina); H5 confirmada
(determinismo com `render(t)` explícito e assets resolvidos); H6 confirmada
(FFmpeg íntegro quando alimentado com parâmetros declarados; erro provável é
de fronteira, ex. cor `unknown` sem `setparams`).

## Limitações e alternativas

- Tempos sob contenção de VM compartilhada; repetir blocos-chave sem disputa
  antes de fechar orçamento de tempo.
- Captura medida é PNG (CDP/base64 no navegador, codificação PNG no CPU):
  gargalo dominante. Próxima medição recomendada: captura crua/pipe e
  WebCodecs, sem mudar a cena.
- Cena sintética representativa, não edit real; DOM/SVG e OffscreenCanvas sem
  sequência/carga medidas; WebGPU sem sequência; execução longa de 900 frames
  não executada; CPU% por processo não instrumentada no navegador.
- Nada aqui mede GPU real. A evidência atual **não demonstra necessidade de
  GPU** para L1/L2 offline; demonstra que prévia em tempo real cheia e shader
  procedural por pixel não cabem nesta VM — decisão de orçamento/GPU é de Angelo.
- Binários de evidência (PNG/MP4/WAV) preservados localmente com hashes;
  publicação deles exige canal com suporte a binário.

## Decisão habilitada

Com este mapa, o Experimento 2 (núcleo tipográfico, eliminatório) pode ser
desenhado sobre caminhos reais: Canvas 2D e/ou CPU Pillow/OpenCV como base
medida, WebGL-textura condicional para efeitos, FFmpeg como codificador
aprovado. Nenhuma arquitetura A/B/C/D foi escolhida neste experimento.

**Portão:** Experimento 1 encerrado. Experimento 2 não iniciado; aguarda
revisão e autorização de Angelo.
