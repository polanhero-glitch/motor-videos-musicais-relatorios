# Experimento 1 — Frente Navegador (capacidade real do ambiente gráfico)

Motor de vídeos musicais de Angelo. Resolução de teste: **1080×1920**, DPR 1.
Nada foi instalado, nenhum projeto existente foi alterado, nenhuma rede foi usada
(páginas `file://` locais, perfil descartável em `/tmp`, um Chrome por vez).
Todos os números abaixo foram **medidos** nesta VM; extrapolações estão rotuladas como estimativa.

## 1. Manifesto do ambiente

| Item | Valor medido |
|---|---|
| Chrome | Google Chrome for Testing **158.0.8127.107** (`--version` executado; CDP `Browser.getVersion`: product `Chrome/158.0.8127.107`, revision `@03768130ff041b65ae5b9ec12e4f1902756ffb44`, protocolo 1.3, V8 15.8.62.84) |
| Binário | `~/workspace/tools/mpb-tools/browsers/chrome/linux-158.0.8127.107/chrome-linux64/chrome`, 309.214.536 bytes, SHA-256 `eb4d6471bafd4eef111ec65b930be80dbd9543d10fd9bfcc7909914a61ab5058` |
| SO | Ubuntu 24.04.5 LTS, kernel 7.0.0-56-generic x86_64 |
| CPU | AMD EPYC 9D25 (4 vCPUs visíveis), **sem GPU** |
| RAM | 7,8 GiB total; disponível oscilou entre ~0,2 e ~1,2 GiB durante os testes (outros processos da VM); swap de 1 GiB com uso entre 332 e 512 MiB ao longo da sessão |
| Node | v24.22.1 |
| Cliente CDP | **Não havia** cliente CDP/ws em `~/workspace/tools/mpb-tools/node_modules` (só pacotes de `request`/7zip). Implementei CDP mínimo próprio sobre o **WebSocket nativo do Node 24** (`scripts/lib.mjs`), sem instalar nada |
| Fonte do sistema | DejaVu Sans (`document.fonts.check` = true), declarada como `"DejaVu Sans", sans-serif` |

### Flags base (todas registradas nos logs)

```
--headless --no-sandbox --disable-setuid-sandbox --disable-dev-shm-usage
--no-first-run --no-default-browser-check --disable-extensions
--disable-background-networking --disable-component-update --disable-sync
--mute-audio --hide-scrollbars --force-device-scale-factor=1
--window-size=1080,1920 --remote-debugging-port=0 --user-data-dir=<descartável>
```

`--no-sandbox` foi necessário e justificado: o processo roda como **root (uid=0)** e,
sem a flag, o Chrome recusa iniciar com o erro literal
`Running as root without --no-sandbox is not supported. See https://crbug.com/638180.`
(`logs/nosandbox-stderr.txt`, exit=1). Mitigação: só conteúdo local próprio,
perfil descartável, sem rede.

## 2. Matriz de flags (F0–F4) — backend efetivo

Sonda por conjunto: WebGL1/WebGL2 (vendor/renderer via `WEBGL_debug_renderer_info`,
versão, limites, leitura de pixel), WebGPU, Canvas2D, OffscreenCanvas em worker, SVG.
Detalhes completos em `data/matrix.json`; stderr completo em `logs/matrix-*.log`.

| Conjunto | Flags gráficas | Init até página pronta | RSS árvore (pico) | PSS árvore (pico) | WebGL2 | WebGPU |
|---|---|---|---|---|---|---|
| F0 | (nenhuma) | 4.244 ms¹ | 1.173 MiB | —² | ✅ SwiftShader | ❌ adapter `null` |
| F1 | `--use-gl=angle --use-angle=swiftshader` | 1.375 ms | 1.247 MiB | 543 MiB | ✅ SwiftShader | ❌ adapter `null` |
| F2 | `--use-gl=angle --use-angle=swiftshader-webgl --enable-unsafe-swiftshader` | 1.115 ms | 1.169 MiB | 450 MiB | ✅ SwiftShader | ❌ adapter `null` |
| F3 | `--disable-gpu` | 1.257 ms | 1.181 MiB | 459 MiB | ✅ SwiftShader | ❌ adapter `null` |
| F4a | `--enable-unsafe-webgpu` | 1.196 ms | 1.203 MiB | 454 MiB | ✅ SwiftShader | ✅ SwiftShader (fallback) |
| F4b | `--enable-unsafe-webgpu --use-vulkan=swiftshader` | 1.070 ms | 1.204 MiB | 465 MiB | ✅ SwiftShader | ✅ SwiftShader (fallback) |
| F4c | F4b + `--enable-features=Vulkan` | 1.117 ms | 1.208 MiB | 475 MiB | ✅ SwiftShader | ✅ SwiftShader (fallback) |

¹ Primeira inicialização da sessão (perfil novo + cache frio + RAM pressionada);
nas repetições F0 o init ficou entre 767 e 1.133 ms.
² PSS só foi instrumentado a partir do F1; RSS somado conta páginas compartilhadas
em dobro entre os ~11 processos — o PSS (~450–540 MiB) é a medida honesta de memória.

**Achado central da matriz:** em todos os conjuntos, inclusive F0 (sem flag gráfica)
e F3 (`--disable-gpu`), o backend efetivo é o mesmo:

- WebGL1: `WebGL 1.0 (OpenGL ES 2.0 Chromium)`, 35 extensões
- WebGL2: `WebGL 2.0 (OpenGL ES 3.0 Chromium)`, GLSL ES 3.00, 30 extensões
- Renderer não-mascarado (ambos): `ANGLE (Google, Vulkan 1.3.0 (SwiftShader Device (Subzero) (0x0000C0DE)), SwiftShader driver)`
- Limites: `MAX_TEXTURE_SIZE` 8192, `MAX_VIEWPORT_DIMS` 8192×8192, drawing buffer 1080×1920, leitura de pixel correta `[255,0,0,255]`
- `SystemInfo.getInfo`: `displayType: ANGLE_SWIFTSHADER`, driver SwANGLE 5.0.0

Ou seja: **nesta VM o SwiftShader já é o caminho padrão**; as flags F1/F2 não mudam
backend nem pixels (ver §5: hashes L0 e de frames idênticos F0×F2). A flag insegura
`--enable-unsafe-swiftshader` **não é necessária** aqui. Condição registrada: as flags
inseguras foram usadas só com conteúdo local próprio, perfil descartável e sem rede.

**WebGPU:** sem `--enable-unsafe-webgpu`, `navigator.gpu` existe mas
`requestAdapter()` retorna `null` (com warning de console literal `No available adapters.`).
Com a flag (F4a basta; F4b/F4c equivalentes): adapter
`{vendor: "google", architecture: "swiftshader", isFallbackAdapter: true}` em ~5 ms,
`maxTextureDimension2D` 8192, device criado, render 1080×1920 + cópia + leitura de
pixel corretos `[255,0,0,255]`. É fallback de CPU atrás de flag insegura — capacidade
provada, mas não é caminho de produção sem decisão explícita sobre a flag.

**Canvas2D:** buffer real 1080×1920, leitura correta, `ctx.filter` suportado.
**OffscreenCanvas em worker:** ✅ em todos os conjuntos — desenha 1080×1920 com texto,
`convertToBlob` PNG de 62.251 bytes, e WebGL2 também existe dentro do worker.
**SVG:** ✅, `getBBox` do texto PT: x=60, largura 883,84 px a 64 px de fonte.
**DPR:** 1; `innerWidth×innerHeight` = 1080×1920.

**Conjunto principal escolhido para L0/S/L2: F0** (mesmo backend, nenhuma flag insegura).

## 3. Cartela L0 (DOM/CSS × SVG × Canvas2D × WebGL2)

Mesma cartela nos 4 caminhos: 6 retângulos de cores conhecidas
(`#FF0000 #00FF00 #0000FF #808080 #000 #FFF`), gradiente horizontal preto→branco,
círculo laranja, linhas de 1 px (H e V), xadrez alpha 50% vermelho sobre fundo
claro e escuro, texto PT **"Chove chuva, coração, açaí"** (DejaVu Sans 64 px) e
marcador binário de frame (valor 42; 16 células: sync + 8 bits + paridade + cauda).
No WebGL2 a cena é shader procedural e o texto entra como textura gerada de Canvas2D
(híbrido declarado — WebGL não tem texto nativo).
Captura por CDP `Page.captureScreenshot` (`fromSurface` true **e** false) e, para
canvas/WebGL, leitura direta `toDataURL` + `readPixels`/`getImageData`.
19 amostras de cor conferidas automaticamente contra o esperado.

| Caminho | Amostras dentro de ±2/255 | Pior delta | Marcador | Texto (px escuros / bbox) | Screenshot | Leitura direta |
|---|---|---|---|---|---|---|
| DOM/CSS | **19/19** | 1 | 42 ✅ | 10.179 / x 64–941, y 1184–1246 | 95 ms | — |
| SVG | **19/19** | 1 | 42 ✅ | 10.179 / x 64–941, y 1189–1251 | 112 ms | — |
| Canvas2D | **19/19** | 1 | 42 ✅ | 10.179 / x 64–941, y 1189–1251 | 89 ms | 19 ms, **0 px divergentes** do screenshot |
| WebGL2 | **19/19** | **0** | 42 ✅ | 10.179 / x 64–941, y 1189–1251 | 203 ms | 47 ms, **0 px divergentes** do screenshot |

- `fromSurface` true × false: **0 pixels divergentes** nos 4 caminhos.
- Screenshot × leitura direta: **0 pixels divergentes** (Canvas2D e WebGL2) — o que
  se lê do canvas é exatamente o que a captura de superfície entrega.
- Divergência entre caminhos (vs. Canvas2D, 2.073.600 px): DOM 1,56% dos pixels
  (delta médio 1,13 — antialiasing do círculo e posicionamento do texto 5 px acima),
  SVG 0,90% (delta médio 0,01), WebGL2 5,31% (delta médio **0,08** — quase tudo é o
  gradiente arredondando 1 nível diferente; cor das regiões exata, pior delta 0 nas amostras).
  Conclusão: **cor correta em todos os caminhos; identidade de pixel entre caminhos, não** —
  o motor precisa fixar um caminho por cena, não misturar esperando o mesmo pixel.
- PNGs em `pngs/main-l0-*.png` (e `pngs/f2-l0-*.png`, idênticos pixel a pixel aos F0).

Transparência de instrumento: a primeira rodada teve dois defeitos **meus** (texto
WebGL de cabeça para baixo por flip de textura; fase do xadrez DOM invertida).
Corrigidos e a fase principal foi rerodada; os números acima são da rodada corrigida
(a rodada com defeitos ficou guardada em `data/main-run1-com-defeitos.json`).

## 4. Sequência S — 90 frames (3 s a 30 fps), cena L1

Cena L1: fundo gradiente + "foto sintética" (40 círculos translúcidos semeados,
idênticos nos caminhos), retângulo e círculo movendo em função de `t`, palavra
trocando em instantes declarados (CHOVE→CHUVA→CORAÇÃO→AÇAÍ nos frames 23/45/68),
barra de progresso e marcador binário do índice. `render(t)` explícito, sem relógio
de parede. Marcador decodificado frame a frame no Node (decodificador PNG próprio).
Dois desenhos de WebGL foram medidos: **procedural** (shader calcula tudo por pixel,
incl. loop de 40 círculos) e **textura** (fundo pré-renderizado 1× como textura,
composição por frame — arquitetura realista de motor).

Tempos por frame (mediana; mín–máx do total). "Captura" = `toDataURL` PNG;
"transferência" = retorno base64 via CDP até o Node.

| Caminho | Preparação (warmup) | Desenho | Captura/leitura | Transferência | **Total/frame** | Marcador | PNG/frame |
|---|---|---|---|---|---|---|---|
| Canvas2D L1 | 127 ms | 14,6 ms | 28,4 ms | 39,3 ms | **83,5 ms** (78–135) = 0,084 s/f | **90/90** | ~423 KB |
| WebGL2 textura L1 | 637 ms | 0,2 ms¹ | 157,5 ms | 55,1 ms | **215,9 ms** (172–300) = 0,216 s/f | **90/90** | ~423 KB |
| WebGL2 procedural L1 | 1.739 ms | 0,3 ms¹ | 1.834 ms | 13,9 ms | **1.859 ms** (1.618–2.348) = 1,86 s/f | **90/90** | ~128 KB |

¹ No WebGL o "desenho" é só submissão: `gl.finish()` retorna antes da rasterização
em SwiftShader e o custo real aparece sincronizado na captura/leitura. O número
honesto é o total. No Canvas2D o desenho já inclui uma leitura de 1 px para forçar raster.

- **Zero frames pretos, repetidos ou atrasados** nos três caminhos: marcador
  correto 90/90, 90 hashes de pixel distintos em cada sequência, luminância média
  sempre alta.
- **Determinismo (processo novo):** repetição integral da sequência em outro
  processo Chrome: Canvas2D **90/90 hashes de pixel idênticos** (e 90/90 hashes de
  PNG idênticos); WebGL2 procedural **90/90 idênticos** (pixel e PNG).
- **Fora de ordem:** subconjunto embaralhado [45,0,89,23,44,1,68,22,67] (inclui as
  trocas de palavra) renderizado depois da sequência: **9/9 idênticos** nos dois
  caminhos — `render(t)` não carrega estado entre frames.
- **F0 × F2:** L0 idêntico pixel a pixel nos 4 caminhos e frames [0,1,44,45,89]
  idênticos em Canvas2D e WebGL2 — a flag insegura não muda o resultado nesta VM.
- Decodificar o PNG no Node (instrumento de conferência) custou mediana de
  54–62 ms/frame — custo do meu pipeline de medição, não necessariamente do motor.
- Memória na sessão principal: RSS árvore pico 1.390 MiB, **PSS pico 522 MiB**,
  12 processos, `MemAvailable` mínimo 354 MiB, swap não cresceu durante a sessão
  (480→451 MiB). Sem OOM, sem abort.

**Leitura de desempenho:** o desenho Canvas2D da cena L1 (14,6 ms) cabe no orçamento
de 33 ms/frame de 30 fps; o que estoura é **captura+transferência PNG via CDP**
(total 83,5 ms). WebGL em SwiftShader (CPU) é **mais lento que Canvas2D** nesta VM
em qualquer desenho (2,6× no desenho realista com textura; 22× no procedural) —
sem GPU, shader por pixel é o caminho caro. *Estimativa rotulada:* a 83,5 ms/frame,
um vídeo de 60 s (1.800 frames) levaria ~2,5 min só de render+captura Canvas2D L1
neste pipeline; WebGL-textura ~6,5 min; WebGL procedural ~56 min.

## 5. Carga L2 simplificada — 30 frames

L1 + blur + glow + vinheta + grain semeado (seed = frame). Canvas2D: `ctx.filter
blur(6px)` sobre cópia, `shadowBlur` 60 no glow, gradiente radial de vinheta, tile
de grain 270×480 ampliado. WebGL: passe de cena para FBO + passe de pós
(blur 5 taps, vinheta, grain por hash no shader). Marcador desenhado por cima dos
efeitos nos dois (instrumento de medição).

| Caminho | Warmup | Desenho med. | Captura med. | Transferência med. | **Total/frame med.** (mín–máx) | Marcador | PNG/frame |
|---|---|---|---|---|---|---|---|
| Canvas2D L2 | 446 ms | 70,7 ms | 76,9 ms | 163,9 ms | **313 ms** (301–346) = 0,31 s/f | **30/30** | ~1.806 KB |
| WebGL2 textura L2 | 737 ms | 0,3 ms¹ | 400 ms | 197,7 ms | **604 ms** (539–727) = 0,60 s/f | **30/30** | ~2.171 KB |
| WebGL2 procedural L2 | 2.326 ms | 0,4 ms¹ | 2.013 ms | 124,6 ms | **2.141 ms** (1.944–2.347) = 2,14 s/f | **30/30** | ~1.373 KB |

- O grain destrói a compressão PNG (423 KB → 1,8–2,2 MB/frame) e a transferência
  vira o maior custo no Canvas2D L2. Pipeline por PNG/CDP não escala para cena com
  grain — o motor vai precisar de saída em vídeo/raw, não PNG por frame.
- *Estimativa rotulada:* 60 s a 30 fps em Canvas2D L2 neste pipeline ≈ 9,4 min;
  WebGL-textura L2 ≈ 18 min.

## 6. Falha alta (fonte/imagem inexistentes)

Comportamento **detectável, não silencioso**, nos três casos:

| Recurso | Resultado literal |
|---|---|
| `<img src=file:///tmp/exp1-nao-existe-imagem-xyz.png>` | evento `onerror`, `naturalWidth=0`; CDP `Network.loadingFailed` `net::ERR_FILE_NOT_FOUND` + `Log.entryAdded` nível error |
| `FontFace` com `.woff2` inexistente | `load()` rejeita com `"A network error occurred."`, `document.fonts.check(...)` = false; mesmos eventos CDP de rede |
| `fetch(file://…json)` | rejeita `"Failed to fetch"` (CORS de `file://`, registrado no log) |

Ou seja: dá para o motor **falhar alto** checando `onerror`/`naturalWidth`,
`FontFace.load()`/`document.fonts.check` e os eventos `Network.loadingFailed`/`Log`
via CDP. O risco silencioso seria não checar — o navegador não lança exceção sozinho
no caso da imagem.

## 7. Estabilidade curta

Inicialização a frio do conjunto principal (F0, perfil descartável novo) **3/3 com
sucesso**: página pronta em 961 / 767 / 876 ms, renderer SwiftShader confirmado nas
três, PSS pico 387–398 MiB por inicialização. Somando matriz (7 conjuntos), fase
principal, variante textura, repetição, F2 e estabilidade: **15 inicializações de
Chrome na sessão, 15 sucessos, nenhum crash, nenhum OOM** (swap máximo observado
512 MiB de 1 GiB; nunca houve crescimento sustentado durante uma sessão — o swap
subiu entre sessões por pressão de outros processos da VM).

## 8. Veredito por caminho (contra os limiares propostos do plano)

Limiares: inicialização 3/3, cor ±2/255, marcador 100%, hash idêntico em repetição.

| Caminho | Init | Cor ±2 | Marcador | Hash idêntico | Tempo L1 | Veredito |
|---|---|---|---|---|---|---|
| Canvas2D (F0) | 3/3 ✅ | 19/19 ✅ | 90/90 + 30/30 ✅ | 90/90 + 9/9 fora de ordem ✅ | 0,084 s/f | **Aprovado** (nesta VM) |
| DOM/CSS (F0) | 3/3 ✅ | 19/19 ✅ | L0 ✅ (sequência não testada) | L0 idêntico F0×F2 ✅ | screenshot 95 ms | **Condicional** — correto na cartela; sequência/captura por frame não medida |
| SVG (F0) | 3/3 ✅ | 19/19 ✅ | L0 ✅ (sequência não testada) | L0 idêntico F0×F2 ✅ | screenshot 112 ms | **Condicional** — idem DOM |
| WebGL2 textura (F0) | 3/3 ✅ | 19/19 ✅ | 90/90 + 30/30 ✅ | não repetido² | 0,216 s/f | **Condicional** — correto e determinístico no desenho procedural; 2,6× mais lento que Canvas2D sem GPU |
| WebGL2 procedural (F0) | 3/3 ✅ | 19/19, pior delta 0 ✅ | 90/90 + 30/30 ✅ | 90/90 + 9/9 ✅ | 1,86 s/f | **Reprovado em desempenho** nesta VM (correto, mas shader por pixel em CPU não serve para o motor aqui) |
| WebGPU (F4a) | adapter+device ✅ | leitura de pixel ✅ | — | — | não medido em sequência | **Condicional / não testado em sequência** — só atrás de `--enable-unsafe-webgpu`, fallback de CPU |
| OffscreenCanvas worker | ✅ todos os conjuntos | PNG gerado ✅ | — | — | — | **Condicional** — capacidade provada, sequência não medida |

² A repetição integral foi feita no WebGL procedural (mesmo contexto/shader de
composição); a variante textura compartilha o caminho de captura, mas o hash dela
não foi repetido em processo novo — registrado como lacuna, não como aprovação.

## 9. Hipóteses H1–H5 relacionadas

*(O texto literal das hipóteses do plano não veio na tarefa; mapeio pelos limiares
citados — o agente pai deve confirmar a correspondência.)*

- **H1 (o navegador headless renderiza 1080×1920 com cor correta):** sustentada —
  19/19 amostras em ±2/255 nos 4 caminhos, pior delta 1 (0 no WebGL).
- **H2 (render(t) explícito é determinístico e sem estado):** sustentada forte —
  90/90 hashes idênticos em processo novo e 9/9 fora de ordem, Canvas2D e WebGL2.
- **H3 (desempenho viável na VM sem GPU):** sustentada só para Canvas2D
  (0,084 s/f L1; 0,31 s/f L2 neste pipeline de captura). WebGL/SwiftShader é mais
  lento que Canvas2D aqui; shader procedural por pixel é inviável (1,86 s/f).
- **H4 (WebGPU disponível):** só com flag insegura e como fallback de CPU
  (SwiftShader); sem a flag, adapter `null`. Não é base segura de arquitetura hoje.
- **H5 (falhas de recurso são detectáveis / ambiente estável):** sustentada —
  imagem/fonte inexistentes geram erro detectável por API e por CDP; 15/15
  inicializações sem crash/OOM, PSS ~0,5 GiB por Chrome.

## 10. Limitações e lacunas honestas

1. **Captura medida é PNG via CDP/base64** (`toDataURL` + retorno de `Runtime.evaluate`).
   É o gargalo dominante (transferência 39–198 ms/frame conforme o PNG). Caminhos de
   saída sem sair do navegador (WebCodecs, MediaRecorder, `captureStream`) ou raw
   `readPixels` em binário **não foram medidos** e podem mudar o quadro de desempenho.
2. **CPU por processo não foi instrumentada** (só RSS/PSS e tempos); o load average
   observado durante o WebGL procedural foi 5,0 em 4 vCPUs, mas não há série de CPU%.
3. **RAM da VM compartilhada e oscilante**: tempos variaram entre rodadas
   (Canvas2D L1 total mediano 83,5 ms na rodada principal; 126,5 ms na rodada com
   defeitos, sob mais pressão). Medianas são desta sessão, não garantia.
4. Cena L1/L2 é sintética e simples (sem foto real grande, sem vídeo, sem fontes
   customizadas além da do sistema, sem máscaras/blend modes complexos). L2 WebGL
   usa blur 5-tap aproximado; L2 Canvas usa grain em tile ampliado.
5. DOM/SVG/OffscreenCanvas/WebGPU não rodaram a sequência de 90 frames — só cartela/sonda.
6. Tudo em SwiftShader/CPU: com GPU real o ranking Canvas2D×WebGL pode inverter;
   nada aqui mede GPU.
7. `--no-sandbox` é condição deste ambiente root; num ambiente de produção do motor
   isso precisa ser revisto (usuário não-root + sandbox ligado).

## 11. Arquivos entregues (nesta pasta)

- `RESUMO-BROWSER.md` — este resumo
- `scripts/lib.mjs` — lançamento do Chrome, CDP mínimo (WebSocket nativo), monitor de memória
- `scripts/page.html` — cartela L0, cenas L1/L2, marcador, sonda, teste de falha
- `scripts/png.mjs` — decodificador PNG + decodificador do marcador (sem dependências)
- `scripts/01-matrix.mjs` — matriz F0–F4c · `scripts/02-main.mjs` — fases main/webgltex/repeat/f2check/stability
- `data/manifesto.json`, `data/matrix.json`, `data/main.json`, `data/webgltex.json`,
  `data/repeat.json`, `data/f2check.json`, `data/stability.json`
- `data/seq-*.csv` — medições frame a frame (tempos, hashes SHA-256 de PNG e de pixels, marcador)
- `pngs/main-l0-*.png`, `pngs/f2-l0-*.png`, `pngs/main-*-frame{00,45,89}.png` — evidência visual
- `logs/*.log` — flags + stderr completo de cada inicialização; `logs/nosandbox-stderr.txt`
