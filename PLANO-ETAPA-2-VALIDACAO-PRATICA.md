# Plano da Etapa 2 — Validação prática do motor audiovisual

**Motor de criação e renderização de vídeos musicais de Angelo — foco em edits de MPB para TikTok.**
**Estado: somente planejamento. Nenhum código, protótipo, aplicação, componente, teste executável ou instalação foi feito nesta etapa. Nenhum experimento foi iniciado. Este plano aguarda aprovação explícita de Angelo.**

## Resumo executivo

A Etapa 1 (investigação documental) e a matriz consolidada de 85 riscos estão encerradas e preservadas como referência técnica. A Etapa 2 aqui planejada deixa de acumular pesquisa e passa a produzir evidência prática, em cinco experimentos progressivos: (1) capacidade real do ambiente gráfico; (2) núcleo tipográfico, eliminatório; (3) composição audiovisual e efeitos combinados; (4) sincronização musical com música real; (5) cena audiovisual representativa renderizada em vídeo. Cada experimento tem objetivo, hipótese, tecnologias, dependências, procedimento, assets, evidências, métricas, critérios de aprovação e reprovação, alternativa em caso de falha, riscos da matriz que reduz e decisão que habilita. Nenhuma arquitetura (propostas A/B/C/D) é escolhida neste plano: os experimentos geram a evidência para decidir shaping, composição, organização de efeitos, controle de animação, integração de áudio, render final e tratamento de efeitos pesados. Núcleo próprio não obriga implementar tudo do zero; bibliotecas especializadas são permitidas desde que preservem liberdade criativa e controle, sem coleção fechada de presets.

## Decisões já aprovadas por Angelo

- Ambiente inicial: VM atual, com possibilidade de máquina com GPU caso os testes demonstrem necessidade.
- Prioridade principal: liberdade criativa máxima, mesmo com renderizações mais demoradas; velocidade não passa acima de liberdade criativa e qualidade visual.
- Liberdade visual aberta: sem presets, templates ou efeitos predefinidos como limite.
- Formato inicial: 1080 × 1920, 30 fps.
- Objetivo: motor próprio de criação e renderização de vídeos musicais, sofisticado e profissional.
- Limitação de hardware não autoriza eliminar funcionalidades: alternativas de execução, preparação externa, cache, pré-renderização, CPU e GPU devem ser investigadas e medidas.

## Organização, ordem e dependências dos cinco experimentos

Ordem lógica: Experimento 1 (ambiente) primeiro, porque todo caminho de navegador/rasterização é condicional ao backend real; Experimento 2 (tipografia eliminatória) em seguida, podendo preparar assets em paralelo; Experimento 3 (composição/efeitos) sobre os caminhos sobreviventes de 1 e o núcleo de 2; Experimento 4 (sincronia) pode avançar em paralelo à preparação de 3, pois produz o dado musical, mas sua prova visual usa o núcleo tipográfico; Experimento 5 (cena representativa) só depois de 1–4, sem ressuscitar mecanismo reprovado. Portões de aprovação de Angelo: abertura (corpus, limiares propostos, permissões de download/instalação futura), núcleo tipográfico e sincronia, vocabulário e lugar dos efeitos pesados, e escolha de arquitetura após o Experimento 5. O detalhamento de dependências, paralelismo, cronograma lógico por entregáveis (sem prazos inventados), rastreabilidade dos 85 riscos, estratégias alternativas para a VM, critérios de escolha de arquitetura, recursos/assets e decisões pendentes está na parte de consolidação deste documento, após as especificações dos experimentos.

Regras de medição válidas para todos: tempos de preparação, processamento, captura e codificação registrados separadamente; memória, CPU, estabilidade, qualidade visual e reprodutibilidade medidos; nenhuma meta de desempenho inventada — limiares numéricos são propostas a aprovar antes de executar; presença de biblioteca ou executável não é prova de funcionamento; falha de tecnologia é investigada com causa e alternativas, sem simplificação escondida.


---

# Experimento 1 — Capacidade real do ambiente gráfico

**Etapa 2 do motor de criação e renderização de vídeos musicais — frente de
especificação.** Este documento especifica um experimento futuro. **Nada aqui
foi executado nesta frente:** nenhum código, protótipo, instalação, browser,
render ou benchmark foi rodado; nenhum projeto existente foi modificado. A
única inspeção feita foi somente-leitura (presença/versões declaradas em
caminho e listagens), registrada na seção 4 com data. Presença de
biblioteca/executável **não é prova** de funcionamento, backend, qualidade ou
desempenho.

Decisões aprovadas que governam esta especificação:

- VM atual é o ambiente inicial; GPU só entra se os testes demonstrarem
  necessidade (este experimento é parte dessa demonstração, não a presume).
- Liberdade criativa máxima acima de velocidade; **sem presets** — logo,
  lentidão sozinha não reprova uma tecnologia; ela é medida e reportada, e só
  vira reprovação contra um orçamento explicitamente aprovado.
- Saída de referência: **1080×1920, 30 fps**.
- Limitação de hardware **não elimina funcionalidade**: se um caminho falhar
  ou for lento nesta VM, a conclusão registrada é sobre *onde/como* ele roda
  (CPU direta, pré-render, resolução de passe menor, GPU futura), nunca
  “o efeito sai do motor”.

Fontes internas lidas: `ESTUDO_TECNOLOGIAS.md` [TEC],
`ANALISE_DESEMPENHO_E_RENDERIZACAO.md` [DES], `PROPOSTAS_ARQUITETURAIS.md`
[ARQ] e as seções de renderização/ambiente de
`MATRIZ-CONSOLIDADA-DE-RISCOS-E-PLANO-DE-VALIDACAO.md` [MATRIZ] (riscos
REN-01…REN-15, OPE-01…OPE-14, testes T-REN-*/T-OPE-*, critérios de
desempenho e inventário de dependências/ambiente).

---

## 1. Objetivo

Responder, com evidência medida nesta VM e não com documentação de
biblioteca, a cinco perguntas que hoje bloqueiam a escolha de rasterizador
([TEC] §1.6, §10; [MATRIZ] REN-01):

1. **O que realmente inicializa** em modo headless sem GPU — Chrome for
   Testing, DOM/CSS/SVG, Canvas 2D, WebGL, WebGPU, CanvasKit/Skia e
   alternativas CPU — e com **qual backend efetivo** (não o pedido, o que
   rodou de fato)?
2. **A captura de frame é íntegra e determinística?** Frame correto, na
   ordem certa, sem preto/buffer limpo/atraso de fonte, imagem ou vídeo,
   reproduzível entre execuções e fora de ordem.
3. **Quanto custa**, separado por etapa (preparação, processamento,
   captura/leitura, transferência, codificação), uma cena representativa a
   1080×1920 em cada caminho — em tempo, CPU, memória e estabilidade?
4. **A qualidade visual** de cada caminho (cor, alpha, antialiasing,
   reamostragem, gradiente, texto) é equivalente onde precisa ser, e onde
   diverge, a divergência é conhecida, registrada e aceitável?
5. **A integração com FFmpeg** (frames → vídeo 1080×1920/30 fps com áudio)
   funciona sem perda silenciosa de frame, cor ou sincronia, e a que custo?

O experimento **não** decide a arquitetura final (propostas A–D de [ARQ]
§9), não valida tipografia protagonista (teste de eliminação de [ARQ] §8.5
é experimento próprio), não valida sincronia musical nem vocabulário de
efeitos completo. Ele produz o **mapa de capacidade do ambiente** sobre o
qual esses experimentos seguintes podem ser desenhados sem premissa falsa.

## 2. Hipótese técnica

Hipóteses a confirmar ou refutar, formuladas antes da execução (resultado
contrário é resultado válido e deve ser reportado como tal):

- **H1 (disponibilidade).** O Chrome for Testing presente no projeto
  inicializa headless e oferece DOM/CSS/SVG e Canvas 2D funcionais a
  1080×1920; WebGL só cria contexto com opt-in explícito de renderização em
  software (SwiftShader), porque o fallback automático foi descontinuado
  nas versões recentes do Chromium ([DES] §7.2; documentação oficial do
  Chromium citada na seção 13). WebGPU, se existir, existirá via adapter de
  software (SwiftShader/Vulkan) atrás de flags, não como suporte padrão de
  Linux sem GPU.
- **H2 (backend efetivo ≠ backend pedido).** Sem registro explícito, pelo
  menos um caminho executará em backend diferente do presumido (fallback
  silencioso, superfície CPU vs. WebGL, captura via compositor vs. leitura
  direta), com custo e/ou pixel diferentes ([MATRIZ] REN-03, REN-04).
- **H3 (captura é o ponto frágil, não o desenho).** Desenhar a cena será
  mais fácil que capturar o frame certo: pelo menos um método de captura
  (screenshot do compositor, leitura de canvas WebGL/WebGPU, tempo virtual)
  produzirá frame preto, limpo, repetido ou atrasado em alguma condição,
  enquanto leitura explícita sincronizada com o desenho produzirá o frame
  correto ([DES] §7.2, §7.4.4; REN-05).
- **H4 (custo é passes × área, e emulação paga overhead).** Para passe único
  simples, WebGL/WebGPU em SwiftShader pode ser competitivo; para cadeia de
  vários passes em tela cheia, perderá para rasterização CPU direta
  (Canvas 2D/Skia CPU/FFmpeg/NumPy) no mesmo efeito e qualidade, por pagar
  tradução de API, compilação JIT de shader, cópias de textura e leitura de
  volta sobre a mesma CPU ([DES] §7.1–7.2; REN-02, REN-06).
- **H5 (determinismo é disciplina, não propriedade da API).** Com tempo
  como entrada explícita, assets resolvidos antes da captura e aleatoriedade
  semeada por identidade, todos os caminhos aprovados produzirão hash
  idêntico entre execuções e fora de ordem; qualquer caminho que depender de
  relógio de parede, animação CSS/SMIL própria, `requestAnimationFrame`
  como fonte de verdade ou vídeo “tocando” divergirá ([DES] §7.4; OPE-01,
  OPE-02).
- **H6 (FFmpeg não é o gargalo nem a fonte de erro — se alimentado certo).**
  Alimentado com frames íntegros e parâmetros declarados, o FFmpeg
  codificará 1080×1920/30 fps de forma reproduzível; os erros prováveis
  estarão na fronteira (formato de pixel, faixa/espaço de cor, contagem de
  frames, origem de tempo do áudio), não no codec ([TEC] §5.8; REN-13).

## 3. Tecnologias e caminhos sob teste

Cada caminho é testado **isoladamente** nas mesmas cenas (seção 6). “Caminho”
= tecnologia + superfície/backend + método de captura; trocar qualquer um
dos três é outro caminho e ganha linha própria nos resultados.

| # | Caminho | Variantes obrigatórias | O que ele representa |
|---|---|---|---|
| C1 | Chrome headless — DOM/CSS | captura via CDP `Page.captureScreenshot` (`fromSurface` ligado e desligado, se ambos existirem) | Proposta B (Remotion) e parte da A; layout/shaping do navegador |
| C2 | Chrome headless — SVG inline | idem C1; com e sem filtros SVG (`feGaussianBlur`, `feDisplacementMap`) | Cena declarativa, máscara/filtro vetorial ([TEC] §5.1) |
| C3 | Canvas 2D | canvas no DOM e `OffscreenCanvas` (worker, se disponível); `willReadFrequently` ligado/desligado; captura por leitura direta vs. screenshot | Raster CPU honesto dentro do navegador ([TEC] §5.2) |
| C4 | WebGL 1 e WebGL 2 | matriz de flags da seção 7.2; `preserveDrawingBuffer` ligado/desligado; captura por `readPixels` síncrono, por exportação do canvas e por screenshot | Efeitos shader; Proposta C ([TEC] §5.3, §5.6) |
| C5 | WebGPU (se disponível) | adapter padrão e adapter de software forçado, se a API/flags permitirem; captura por cópia de textura para buffer com leitura mapeada vs. screenshot do canvas | Compute/render moderno; evolução futura ([TEC] §5.4) |
| C6 | SwiftShader como variável | como driver OpenGL ES (`--use-gl=angle --use-angle=swiftshader`), como fallback WebGL (`--use-angle=swiftshader-webgl` + `--enable-unsafe-swiftshader`) e como Vulkan (`--use-vulkan=swiftshader`, se suportado) | Distinguir “WebGL lento” de “qual SwiftShader rodou” (REN-04) |
| C7 | CanvasKit/Skia WASM | `MakeSWCanvasSurface` (CPU) e `MakeCanvasSurface` (WebGL2); dentro do Chrome e, se viável sem instalação nova aprovada, em Node | Skia + shaping de parágrafo sem DOM ([TEC] §5.11) — **dependência ausente hoje, ver seção 5** |
| C8 | Skia nativo / bindings | só se já presente ou após aprovação de instalação | Alternativa à C7 sem WASM |
| C9 | CPU sem navegador — Pillow/NumPy/SciPy | ambiente Python declarado (sistema × venv, seção 4) | Proposta D; referência de custo CPU direta |
| C10 | CPU sem navegador — OpenCV | apenas no venv onde consta presente | Warp/máscara/blur nativos ([TEC] §5.10) |
| C11 | CPU sem navegador — Cairo/Pango/HarfBuzz do sistema | via biblioteca do sistema, se houver binding utilizável sem instalação nova; senão registrar ausência de binding como resultado | Texto com shaping fora do navegador |
| C12 | FFmpeg como raster/compositor parcial | filtros declarados (ex.: `gblur`, `displace`, `overlay`, `blend`, `drawtext`/`ass`, SVG via `librsvg` se o build o expuser) | Quanto da composição pode morar no FFmpeg ([TEC] §5.8) |
| C13 | libvips / resvg | **ausentes hoje**; só entram após aprovação explícita de instalação (seção 5) | Preparação de imagem / SVG estático em CPU ([TEC] §5.9, §5.12) |
| C14 | FFmpeg como codificador/mux (todos os caminhos) | entrada por pipe de frames crus, por pipe de imagens PNG e por arquivos de frame; ver seção 7.6 | Entrega comum; isola erro de captura de erro de codificação |

Fora do escopo deste experimento (registrar como não testado, não como
reprovado): PixiJS, Three.js, GSAP, Remotion, Motion Canvas, Lottie, Manim,
Blender, Natron e demais bibliotecas citadas em [TEC] que não estão
instaladas. Elas dependem dos caminhos C1–C14; se o caminho-base falhar, a
biblioteca sobre ele está condicionada, e se o caminho-base passar, a
biblioteca ainda precisa de experimento próprio (custo dela, não do
ambiente). Nenhuma conclusão deste experimento deve ser enunciada como
“PixiJS/Remotion funciona/não funciona”.

## 4. Estado do ambiente conhecido (somente-leitura, 2026-12-13)

Inspeção desta frente, sem executar browser/render/benchmark, cruzada com o
inventário da [MATRIZ] §7. Serve para desenhar o experimento; **deve ser
refeita e congelada no início da execução** (Fase 0), porque RAM livre e
versões mudam.

| Item | Estado conhecido | Natureza da evidência |
|---|---|---|
| SO / kernel | Ubuntu 24.04.5 LTS, kernel 7.0.0-56-generic x86_64 | arquivo do sistema |
| CPU | 4 vCPUs visíveis (`nproc`) | contagem do sistema |
| RAM | 7,8 GiB total; folga pequena e variável no instante da checagem (swap de 1,0 GiB parcialmente usado) | instantâneo — **não é capacidade garantida** |
| GPU | nenhum `/dev/dri`, nenhum dispositivo gráfico listado | ausência confirmada no escopo |
| Chrome no PATH | ausente | busca no PATH/`/usr/bin` |
| Chrome for Testing | presente fora do PATH em `~/workspace/tools/mpb-tools/browsers/chrome/linux-158.0.8127.107/chrome-linux64/chrome` (versão lida do caminho; binário **não executado** nesta frente) | presença de arquivo |
| Bibliotecas gráficas junto ao Chrome | `libEGL.so`, `libGLESv2.so`, `libvk_swiftshader.so`, `libvulkan.so.1`, `vk_swiftshader_icd.json` presentes | presença — **não prova backend selecionado nem contexto criado** |
| Node / npm | v24.22.1 / 10.9.4 (inventário [MATRIZ]) | versão declarada |
| Bibliotecas JS (PixiJS, Three.js, GSAP, Remotion, CanvasKit-WASM etc.) | ausentes em `~/workspace/tools/mpb-tools/node_modules` (só ferramentas de download/arquivo) | listagem |
| FFmpeg/ffprobe | 8.1.2 em `/usr/bin`; encoders `libx264`, `libx265`, VP9/AV1 e filtros de composição listados no inventário; `libplacebo` desabilitado no build; filtro `frei0r` sem plugins | versão/listagem — não prova filtro correto nem rápido |
| Python | 3.12.3; **três ambientes distintos** (sistema, venv `mpb-tools`, venv `rembg`) com versões divergentes de NumPy/Pillow/SciPy | inventário [MATRIZ] §7.2.4 |
| OpenCV | presente só no venv `mpb-tools` (5.1.0); ausente no Python do sistema | presença com escopo |
| Skia/CanvasKit, libvips, resvg, Blender, Natron | ausentes no escopo checado | ausência |
| HarfBuzz / FreeType / Cairo / Pango / Fontconfig do sistema | presentes (8.3.0 / 26.1.20 / 1.18.0 / 1.52.1 / 2.15.0 por `pkg-config`); sem binding Python de HarfBuzz localizado | biblioteca presente ≠ utilizável pelo motor |
| Fontes | ~1.984 entradas do sistema; biblioteca do projeto MPB com dezenas de famílias e arquivos variáveis (inventário [MATRIZ]) | presença — licença/versão por fonte ainda não auditadas |

Consequência direta para o desenho: o experimento precisa declarar, para
cada caminho, **executável exato, ambiente exato e flags exatas**; “Chrome”,
“Python” e “FFmpeg” sem caminho/versão são termos proibidos nos resultados.

## 5. Dependências e pré-condições

### 5.1 Já presentes (usar sem instalar)

Chrome for Testing 158 (caminho acima), Node 24, FFmpeg 8.1.2, Python 3.12
(sistema e venvs), NumPy/Pillow/SciPy, OpenCV (venv), bibliotecas de texto
do sistema, fontes do sistema e do projeto. Uso de qualquer um exige
registrar caminho, versão e hash quando aplicável (manifesto, Fase 0).

### 5.2 Ausentes — instalação só com aprovação explícita prévia

CanvasKit-WASM (C7), Skia nativo/bindings (C8), libvips e resvg (C13),
binding de Cairo/Pango/HarfBuzz se não houver um utilizável (C11), qualquer
biblioteca JS de automação de browser (Puppeteer/Playwright ou cliente CDP)
se a captura não for feita por CDP direto, e qualquer pacote de medição.
Para cada instalação cogitada, **antes** de instalar, registrar em ficha:
nome, versão exata, fonte oficial, licença e compatibilidade com o uso
(OPE-03), tamanho, hash esperado/obtido e proveniência (OPE-13), o que ela
habilita neste experimento e plano de remoção. Sem ficha aprovada, o caminho
correspondente é reportado como **“não testado — dependência ausente”**,
nunca como reprovado e nunca substituído silenciosamente por outra peça.

### 5.3 Pré-condições de execução

- Autorização explícita de Angelo para executar o experimento (esta frente é
  só especificação) e, separadamente, para cada instalação da seção 5.2 e
  para o uso de flags que reduzem garantias de segurança
  (`--enable-unsafe-swiftshader`, `--enable-unsafe-webgpu` e equivalentes):
  essas flags só podem rodar com conteúdo local e confiável do próprio
  experimento, perfil de browser descartável e sem rede — é a recomendação
  da documentação oficial do Chromium para o opt-in de SwiftShader.
- Orçamento de disco e de tempo de máquina para a execução, e janela em que
  a VM não esteja disputada por outro render (CPU compartilhada contamina
  medição — [MATRIZ] OPE-12).
- Limiares da seção 10 aprovados **antes** de executar; limiar definido
  depois de ver o número não é critério, é racionalização.
- Assets de teste gerados localmente e congelados por hash (seção 6); nenhum
  download de asset/fonte/modelo durante a medição.

## 6. Assets e cenas de prova necessários

Todas as cenas a **1080×1920**, tempo como entrada explícita `t` (segundos)
e índice de frame derivado a 30 fps, aleatoriedade semeada por
`seed + id do elemento + frame` ([DES] §7.4). Cada cena existe em
especificação única (valores declarados) e é implementada por caminho; a
implementação por caminho é trabalho da execução, não desta frente, e deve
ser mínima — o objeto medido é o ambiente, não um motor.

### 6.1 Cartela de correção (cena L0 — verdade conhecida)

Quadro estático com valores calculáveis à mão, para detectar erro sem
depender de “parece certo”:

- Retângulos de cor sólida conhecida (primárias, cinzas em degraus,
  preto/branco puros) em posições e tamanhos declarados.
- Gradiente horizontal e vertical suaves (banding, gama, faixa de cor).
- Xadrez de alpha sobre fundo claro, escuro e saturado (premultiplicação,
  franja — COM-07).
- Círculo, diagonal fina e linhas de 1 px (antialiasing, reamostragem).
- Texto PT-BR com acentos e cedilha em tamanhos declarados, com uma fonte
  do projeto congelada por hash (detecção de fonte atrasada/substituída —
  OPE-04; **não** é o teste tipográfico completo).
- Marcador de identidade do frame: índice do frame codificado em pixels
  (ex.: barra binária em região declarada) + cor de fundo derivada do
  índice, para detectar frame preto, repetido, atrasado, adiantado ou fora
  de ordem por leitura automática, sem inspeção visual.
- Foto real do projeto (recorte declarado) e textura, para reamostragem e
  cor de material real.

### 6.2 Escada de carga (cenas L1–L5 — custo por tipo de trabalho)

Mesma composição-base, acrescentando um tipo de trabalho por degrau, para
atribuir custo ao passe e não à cena inteira ([DES] §7.3):

- **L1 — Composição simples:** fundo fotográfico em tela cheia + recorte com
  alpha + palavra grande, movimento por transform em função de `t`.
- **L2 — Cadeia de passes:** L1 + blur de fundo, glow/bloom
  (limiar → blur → soma/screen), vinheta e grain semeado; variantes com
  passe de luz/blur em resolução cheia, 1/2 e 1/4 (REN-06).
- **L3 — Amostragem pesada:** L1 + displacement por mapa suave declarado e,
  onde o caminho suportar, refração/iluminação simples; variar força e
  resolução do mapa (REN-07).
- **L4 — Mídia em movimento:** L1 com vídeo-fonte em tela cheia ou dentro de
  forma/texto, frame-fonte exato pedido por `t`, com marcador de
  frame-fonte visível no material de teste (REN-13, MID-02).
- **L5 — Estresse de elementos:** muitos elementos/máscaras/partículas
  semeadas em contagens declaradas crescentes (curva de escalabilidade
  inicial, REN-15), sem pretender ser a cena complexa final.

Cada degrau declara: nº de passes em tela cheia, área aproximada por passe,
resolução de cada passe e o que muda entre frames (para separar custo de
preparação amortizável de custo por frame).

### 6.3 Sequência de captura (cena S)

Sequência curta animada derivada de L1 (movimento + marcador de frame +
troca de palavra em instantes declarados), longa o bastante para detectar
repetição/atraso e medir regime permanente. Comprimento e repetições são
proposta a aprovar (seção 10); a sequência precisa ser renderizável também
**fora de ordem e frame isolado** para o teste de determinismo.

### 6.4 Material de fronteira FFmpeg

- Trecho de áudio curto e conhecido (tom/clique em instantes declarados)
  para conferir origem de tempo e offset no mux (SIN-10 no que toca a
  fronteira; sincronia musical completa é outro experimento).
- Vídeo-fonte curto com marcador de frame, em codec/resolução declarados,
  para L4 e para o teste de frame exato.

## 7. Procedimento passo a passo

Ordem obrigatória: cada fase só começa se a anterior produziu evidência
registrada; falha numa fase não cancela as demais caminhos, mas cancela as
conclusões que dependiam dela. Uma variável por vez: ao mudar flag, backend,
método de captura ou resolução de passe, todo o resto fica congelado.

### Fase 0 — Congelar ambiente e manifesto

1. Reexecutar o inventário somente-leitura (seção 4) e registrar: data/hora,
   SO/kernel, CPU visível, RAM total/livre/swap no início, disco livre,
   caminho+versão+hash de cada executável/biblioteca que será usado,
   ambiente Python exato por caminho, fontes usadas com hash.
2. Registrar a ficha de cada dependência a instalar (seção 5.2) e só instalar
   as aprovadas, registrando versão/hash obtidos.
3. Congelar assets (seção 6) por hash; gerar a cartela L0 e os valores
   esperados calculados (cores, posições, marcador) antes de qualquer
   render.
4. Fixar por escrito, antes de medir: limiares (seção 10), nº de repetições,
   aquecimentos descartados, ordem de execução dos caminhos (intercalada ou
   aleatorizada com semente registrada, para CPU compartilhada/aquecimento
   não favorecer sempre o mesmo caminho) e condições de parada (seção 7.8).
5. Criar perfil de browser descartável e diretório de evidências isolado;
   rede desligada ou bloqueada para os processos do experimento.

### Fase 1 — Disponibilidade e backend efetivo (fumaça)

Para cada caminho C1–C13 aplicável:

1. Inicializar a frio (processo novo) e registrar sucesso/falha, erro
   literal, tempo de inicialização e memória inicial.
2. Criar o contexto/superfície no tamanho final 1080×1920 (não só em
   tamanho de brinquedo: limite de textura/superfície é parte da resposta).
3. Registrar o **backend efetivo** com a melhor evidência que a API oferece:
   - WebGL: versão, vendor/renderer via `WEBGL_debug_renderer_info` quando
     disponível, atributos do contexto obtidos, extensões relevantes,
     limites (tamanho máximo de textura/renderbuffer), precisão de shader.
   - WebGPU: existência de `navigator.gpu`, adapter obtido ou erro literal,
     informações do adapter (incl. se é adapter de fallback/software),
     features e limites relevantes.
   - Canvas 2D/SVG/DOM: atributos do contexto, `devicePixelRatio` efetivo,
     tamanho real do buffer vs. tamanho CSS.
   - CanvasKit/Skia: superfície criada (CPU ou WebGL2) declarada e
     confirmada pela API, versão do módulo.
   - CPU/FFmpeg: versões, build e filtros/encoders efetivamente presentes.
   - Browser como um todo: versão reportada pelo próprio browser e, se
     acessível via CDP, informações de sistema/GPU equivalentes ao
     `chrome://gpu` — registrar o que o browser diz de si, não o que a flag
     pediu.
4. Repetir a inicialização a frio o nº de vezes proposto (seção 10) para
   distinguir “funcionou uma vez” de disponibilidade estável.
5. Qualquer caminho que só funcione com flag insegura, sem sandbox ou com
   rede é registrado exatamente assim; isso não o reprova automaticamente,
   mas entra no critério (seção 10) e exige a aprovação da seção 5.3.

### Fase 2 — Matriz de flags do navegador (só C1–C6)

Testar, um conjunto por vez, no mínimo:

| Conjunto | Intenção |
|---|---|
| F0: headless, sem flag gráfica | comportamento padrão real (o que acontece se ninguém fizer nada) |
| F1: `--use-gl=angle --use-angle=swiftshader` | SwiftShader como driver OpenGL ES |
| F2: `--use-gl=angle --use-angle=swiftshader-webgl --enable-unsafe-swiftshader` | SwiftShader como fallback WebGL com opt-in |
| F3: `--disable-gpu` (e variante documentada equivalente, se houver) | caminho “sem GPU” explícito — verificar o que sobra de Canvas/SVG/WebGL |
| F4: flags de WebGPU/Vulkan documentadas para a versão (ex.: `--enable-unsafe-webgpu`, `--use-vulkan=swiftshader`, seleção de adapter de software), uma combinação por vez | WebGPU em software, se existir |
| F5: perfil de cor forçado (ex.: sRGB) ligado/desligado | efeito sobre cor capturada (COM-08 na fronteira) |

Para cada conjunto: repetir Fase 1 (contexto + backend efetivo) e a cartela
L0 (Fase 3). Flag desconhecida/ignorada pelo browser deve ser detectada
(backend não mudou = flag não fez o que se pensava) e registrada, nunca
presumida eficaz. Não empilhar flags “que funcionaram num blog”: conjunto
que não se sabe explicar não entra na conclusão.

### Fase 3 — Correção visual na cartela (L0)

1. Renderizar L0 uma vez por caminho/conjunto de flags, capturando por cada
   método de captura aplicável (screenshot CDP, leitura direta de canvas/
   buffer, exportação PNG, cópia de textura WebGPU).
2. Comparar automaticamente contra os valores esperados: cor por região
   (diferença máxima/média por canal), gradiente (degraus/banding),
   alpha/franja nos três fundos, geometria (posição/tamanho de marcadores
   em px), texto presente na fonte certa (comparação com referência do
   mesmo caminho e detecção de fallback), dimensões exatas do frame
   capturado e marcador de identidade legível.
3. Comparar também **entre caminhos e entre métodos de captura do mesmo
   caminho**: divergência entre screenshot e leitura direta do mesmo desenho
   é achado de primeira classe (H3), não ruído.
4. Guardar os frames L0 de todos os caminhos como folha de contato para
   julgamento visual registrado (borda, serrilhado, borrão), além das
   métricas automáticas.

### Fase 4 — Captura determinística em sequência (cena S)

1. Para cada caminho aprovado na Fase 3, renderizar a sequência S inteira
   com `render(t)` explícito: nenhum relógio de parede, nenhuma animação
   CSS/SMIL com relógio próprio, nenhum vídeo tocando em tempo real;
   assets (fonte, imagem, frame de vídeo) resolvidos e confirmados antes
   da captura de cada frame — a barreira de prontidão usada (ex.:
   `document.fonts.ready`, decodificação de imagem, seek confirmado) é
   registrada por caminho, porque “esperar um pouco” não é barreira.
2. Conferir automaticamente, frame a frame: marcador de identidade igual ao
   índice pedido, nenhum frame preto/vazio/repetido/atrasado, dimensões e
   hash por frame.
3. Repetir a sequência: (a) segunda execução idêntica, processo novo;
   (b) frames isolados fora de ordem (subconjunto declarado, incluindo
   primeiro, último e frames de troca de palavra); (c) se o caminho
   suportar, duas instâncias em paralelo sobre fatias distintas.
   Comparar hashes entre (a), (b), (c) e a execução original.
4. Testar o tempo virtual do CDP (`Emulation.setVirtualTimePolicy`, recurso
   experimental) como **variante separada** de captura, se for cogitado para
   o motor: mesmo protocolo, conclusão própria; ele não substitui o
   `render(t)` explícito sem passar neste mesmo teste.
5. Injetar as falhas clássicas uma a uma e exigir falha alta, não frame
   errado silencioso (OPE-14): fonte ausente, imagem ausente/atrasada,
   frame de vídeo não resolvido, contexto perdido (WebGL/WebGPU) no meio da
   sequência.

### Fase 5 — Custo por degrau de carga (L1–L5)

1. Para cada caminho aprovado nas Fases 3–4, renderizar cada degrau L1–L5
   por um nº declarado de frames em regime, com aquecimento declarado e
   descartado da medição (compilação de shader, cache de glifo e primeira
   decodificação são medidos à parte como custo de preparação, não
   escondidos nem misturados ao regime).
2. Medir com relógios monotônicos e contadores do sistema operacional,
   separando obrigatoriamente as etapas da seção 8; nunca reportar só o
   tempo total.
3. Intercalar a ordem dos caminhos entre repetições e registrar carga da
   máquina antes/depois de cada bloco; bloco executado sob disputa de CPU
   declarada é marcado e, se necessário, refeito — não apagado em silêncio.
4. Em L2/L3, variar resolução de passe (cheia, 1/2, 1/4) e registrar custo
   **e** diferença visual contra a resolução cheia do mesmo caminho.
5. Em L5, variar contagem de elementos/máscaras/partículas em degraus
   declarados até o ponto de quebra (erro, swap, tempo que inviabiliza a
   própria medição) ou até o teto aprovado; a curva é o resultado, não um
   ponto único.
6. Extrapolar para o edit de referência (40 s a 30 fps = 1.200 frames) só
   como aritmética declarada a partir do s/frame medido, rotulada
   “extrapolação”, separando preparação única de custo por frame.

### Fase 6 — Integração FFmpeg (C14, todos os caminhos aprovados)

1. Alimentar o FFmpeg com a mesma sequência S (e um trecho de L4) por três
   vias: (a) pipe de frames crus com formato de pixel, tamanho e fps
   declarados; (b) pipe de imagens PNG; (c) arquivos de frame em disco.
   Registrar custo e memória de cada via separadamente (codificação PNG por
   frame é custo de captura, não do codec).
2. Codificar para o alvo de referência 1080×1920/30 fps com codec e
   parâmetros declarados (candidato natural: H.264 via `libx264`, por
   compatibilidade de entrega; registrar preset/CRF/perfil usados e tratar
   qualquer outro codec como variante), com conversão de cor declarada
   (matriz, faixa, primárias — o que entra RGB e o que sai YUV precisa estar
   escrito, não implícito).
3. Muxar o áudio de fronteira (seção 6.4) e conferir: contagem exata de
   frames no arquivo final, duração, fps constante, offset áudio/vídeo
   medido no material de teste, e marcador de frame legível após
   codificação nos frames declarados (perda de frame na fronteira aparece
   aqui).
4. Decodificar o resultado e comparar frames declarados contra os frames de
   entrada (diferença atribuível à codificação com perdas é esperada e
   quantificada; diferença de cor sistemática, deslocamento de 1 frame ou
   frame trocado é defeito).
5. Repetir a codificação idêntica e conferir reprodutibilidade do arquivo/
   frames decodificados sob mesmo manifesto (REN-14 na fronteira).

### Fase 7 — Estabilidade e repetibilidade

1. Execução longa declarada (sequência S repetida ou L2 por nº de frames
   proposto na seção 10) no caminho mais promissor de cada família
   (navegador CPU, shader em software, CPU sem navegador): registrar
   falhas, vazamento de memória (RSS ao longo do tempo), perda de contexto,
   degradação de s/frame entre início e fim.
2. Reexecutar L0 + S após reiniciar processo e, se viável, após reiniciar a
   sessão da VM, conferindo hash idêntico sob mesmo manifesto.
3. Registrar o que acontece ao interromper no meio (matar o processo) e
   retomar de um frame declarado: o frame retomado é idêntico ao da
   sequência contínua? (OPE-02 na prática.)

### 7.8 Condições de parada e segurança da execução

Parar e registrar (não “empurrar até passar”) se: swap crescer de forma
sustentada, processo for morto por falta de memória, disco de evidências
atingir o orçamento, o browser exigir rede/conteúdo não confiável para
funcionar, ou uma flag insegura se mostrar necessária fora do conteúdo
local do experimento. Parada por essas causas é resultado do experimento
sobre aquele caminho/configuração, com a causa registrada.

## 8. Métricas

Reportar por caminho × cena × método de captura, com nº de repetições,
mediana e dispersão (mínimo/máximo ou percentis declarados) — nunca média
única escondendo frame caro ([MATRIZ] §6.4.1). Tempos sempre separados:

| Etapa | O que entra | Como isolar |
|---|---|---|
| **Preparação (uma vez)** | inicialização do processo/browser, criação de contexto, compilação de shader/programa, carga e shaping inicial de fonte, decodificação e pré-escala de assets, abertura do vídeo-fonte | relógio em torno de cada subetapa; custo a frio e a quente separados |
| **Preparação por frame** | busca/decodificação do frame de vídeo exato, upload de textura, rasterização de texto dinâmico, atualização de máscara/mapa | contadores em torno da subetapa dentro do laço de frames |
| **Processamento/rasterização** | avaliação da cena em `t` (layout, transform) e desenho/passes até o frame existir no buffer | relógio em torno de avaliar+desenhar, antes de qualquer leitura |
| **Captura/leitura** | `readPixels`/cópia de textura, exportação PNG, screenshot CDP, conversão de formato de pixel | relógio em torno só da leitura/exportação |
| **Transferência** | IPC browser→processo controlador, escrita em pipe/arquivo, base64 se houver (registrar como custo evitável se existir) | bytes transferidos e tempo; comparar vias da Fase 6 |
| **Codificação/mux FFmpeg** | ingestão, conversão de cor, encode, mux de áudio | tempo de parede e CPU do processo FFmpeg separados do produtor de frames |
| **Total** | soma declarada + tempo de parede do bloco | conferir que a soma das etapas explica o total; resíduo grande é etapa não medida e deve ser nomeado |

Métricas de recurso e qualidade, por bloco medido:

- **CPU:** tempo de usuário+sistema por processo da árvore (browser, GPU
  process em software, controlador, FFmpeg), núcleos efetivamente usados,
  contenção observada.
- **Memória:** pico de RSS por processo e total, swap usado antes/durante/
  depois, crescimento ao longo da execução longa, nº de buffers de frame
  simultâneos quando conhecido. Frame 1080×1920 RGBA8 ≈ 8,3 MB e float
  ≈ 33 MB ([DES] §7.1) são a régua para interpretar o pico, não meta.
- **Estabilidade:** inicializações com sucesso/total, contextos perdidos,
  crashes, frames incorretos por tipo (preto, repetido, atrasado, fora de
  ordem, fonte errada), falhas altas vs. silenciosas nas injeções da Fase 4.
- **Qualidade visual:** diferença por pixel contra esperado/referência
  (máxima, média, % de pixels acima da tolerância declarada), erro de cor
  por região da cartela, degraus de gradiente, franja de alpha, erro
  geométrico em px, e julgamento visual registrado da folha de contato.
  PSNR/SSIM podem acompanhar como resumo secundário, nunca substituir a
  diferença localizada (um frame trocado tem PSNR ótimo e está errado).
- **Reprodutibilidade:** hashes por frame entre execuções, fora de ordem,
  paralelo e retomado; divergência atribuída a variável registrada ou
  declarada inexplicada.
- **Contexto da medição:** manifesto completo (Fase 0), carga da máquina,
  estado de cache (frio/quente), ordem de execução. Número sem contexto não
  entra na conclusão.

## 9. Evidências produzidas

Diretório de evidências da execução (fora de qualquer projeto existente,
nomeado e datado), contendo no mínimo:

1. **Manifesto do ambiente** (Fase 0) e fichas de dependência/licença/
   proveniência do que foi instalado.
2. **Tabela de disponibilidade/backend efetivo** por caminho × conjunto de
   flags, com erros literais.
3. **Frames L0 de todos os caminhos/métodos** + folha de contato + relatório
   automático de comparação contra o esperado e entre caminhos.
4. **Hashes e conferência de marcador** de todas as sequências S (original,
   repetida, fora de ordem, paralela, retomada) e registro das falhas
   injetadas e da resposta de cada caminho.
5. **Dados brutos de medição** (por frame/bloco, não só resumo) em formato
   legível por máquina, com o resumo mediana/dispersão derivado deles.
6. **Arquivos de vídeo da Fase 6** + conferência de contagem de frames,
   offset e frames decodificados comparados.
7. **Relatório final do experimento**: por caminho, veredito nos critérios da
   seção 10, hipóteses H1–H6 confirmadas/refutadas, riscos da matriz com
   situação atualizada proposta (seção 12) e decisão habilitada (seção 13).
   Achado negativo entra com o mesmo destaque que o positivo.

## 10. Critérios objetivos de aprovação e reprovação por tecnologia

Regras gerais, válidas para todos os caminhos:

- **Correção e determinismo são portões; velocidade é medida.** Como a
  liberdade criativa está acima da velocidade e não há presets, nenhum
  caminho é reprovado só por ser lento. Lentidão vira reprovação apenas
  contra orçamento de tempo aprovado por Angelo antes da execução
  (parâmetro `ORÇAMENTO` abaixo) — e mesmo então a conclusão é “não cabe
  neste orçamento nesta VM”, com as alternativas da seção 11, nunca
  “funcionalidade eliminada”.
- **Backend desconhecido ou silencioso reprova o caminho naquela
  configuração**, mesmo com frame bonito: sem saber o que rodou, não há
  reprodutibilidade nem comparação válida (REN-03/REN-04).
- **Frame errado silencioso reprova** o método de captura naquela
  configuração (preto, repetido, atrasado, fonte substituída sem erro).
  Falha alta e explicada não reprova o caminho; reprova só a configuração
  que a exige, se ela for evitável.
- Todos os limiares numéricos abaixo são **[PROPOSTA A APROVAR]** — valores
  sugeridos para Angelo aprovar/ajustar antes da execução. Nenhum deles é
  medição, meta herdada da Etapa 1 ou promessa de desempenho. Onde aparece
  `ORÇAMENTO`, o valor é decisão do usuário ainda não tomada ([MATRIZ]
  §6.4.4); sem ele, o experimento reporta o número medido e deixa o
  veredito de velocidade em aberto, sem inventar aprovação.

### 10.1 Portões por dimensão (todos os caminhos)

| Dimensão | Aprovação | Reprovação |
|---|---|---|
| Disponibilidade real | inicializa e cria contexto/superfície 1080×1920 em **[PROPOSTA: 3/3]** inicializações a frio, sem rede e só com conteúdo local | não inicializa, só em tamanho menor, ou só com rede/conteúdo externo |
| Backend efetivo | backend identificado e registrado em toda execução; troca de backend, se houver, é detectada e reportada | backend desconhecido, ou diferente do pedido sem registro |
| Render/captura correta (L0) | dimensões exatas; cor das regiões dentro de **[PROPOSTA: ±2/255 por canal]** do esperado (tolerância para arredondamento de cor, a confirmar); marcador legível; texto na fonte declarada; sem franja de alpha acima da tolerância declarada | frame preto/vazio, cor sistematicamente errada, fonte substituída em silêncio, geometria deslocada além de **[PROPOSTA: 1 px]** |
| Captura em sequência (S) | **[PROPOSTA: 90 frames (3 s)]** consecutivos com marcador exato em 100% dos frames, zero preto/repetido/atrasado | qualquer frame incorreto sem erro reportado |
| Reprodutibilidade | hash idêntico em 100% dos frames entre execução repetida, fora de ordem e retomada (paralelo, onde suportado, idem) | qualquer divergência sob mesmo manifesto sem causa registrada |
| Falha alta | fonte/imagem/frame de vídeo ausente e contexto perdido interrompem com erro claro | degradação silenciosa em qualquer injeção |
| Memória/estabilidade | execução longa de **[PROPOSTA: 900 frames (30 s)]** em L2 sem crash, sem perda de contexto não recuperada, sem crescimento de RSS sem teto e sem swap sustentado; pico de RSS reportado contra a RAM total da VM com margem declarada **[PROPOSTA: pico total ≤ 75% da RAM]** | crash/OOM/swap sustentado na configuração mínima do caminho, ou vazamento que cresce com o nº de frames |
| Tempo | s/frame por degrau medido e reportado com etapas separadas; aprovado em velocidade somente se a extrapolação para 1.200 frames couber no `ORÇAMENTO` aprovado (preparação única fora da conta por frame, declarada à parte) | acima do `ORÇAMENTO` aprovado — veredito de orçamento, não de capacidade; sem `ORÇAMENTO`, sem veredito de velocidade |
| Qualidade visual relativa | diferença contra a referência declarada dentro da tolerância pré-aprovada, ou divergência conhecida, localizada e aceita por julgamento registrado | divergência visual relevante sem explicação (banding, franja, borrão, cor) |
| Integração FFmpeg | contagem exata de frames, 1080×1920/30 fps constantes, offset áudio/vídeo dentro de **[PROPOSTA: ±1 frame]** no material de teste, marcador correto após decodificação | frame perdido/duplicado na fronteira, fps variável não declarado, deslocamento sistemático de cor ou de 1 frame |

### 10.2 Particularidades por tecnologia

- **C1 DOM/CSS e C2 SVG:** aprovam como superfície de composição se passarem
  nos portões e se o custo de layout/pintura em L1–L2 for medido sem
  explosão ao crescer o nº de nós (L5); filtros SVG aprovam/reprovam
  **individualmente** (blur pode aprovar e displacement reprovar no mesmo
  caminho). Reprovação típica esperada a registrar: captura via screenshot
  divergindo da leitura direta, ou custo de pintura dominando sem
  mitigação.
- **C3 Canvas 2D:** aprova como raster CPU do navegador se leitura direta
  for íntegra e determinística; `OffscreenCanvas`/worker é veredito
  separado. Limite conhecido a confirmar, não a presumir: efeito por pixel
  e tipografia avançada não são nativos ([TEC] §5.2) — este experimento
  mede o custo do que ele faz, não o reprova pelo que ele não promete.
- **C4 WebGL / C6 SwiftShader:** cada conjunto de flags (F0–F3) tem veredito
  próprio. Aprova como caminho de efeitos se contexto + captura íntegra
  existirem em pelo menos um conjunto documentado e seguro para conteúdo
  local, com backend nomeado (qual SwiftShader). Se só funcionar com flag
  insegura, o veredito é “aprovado condicionalmente para conteúdo próprio
  e confiável”, com a condição escrita — nunca aprovação genérica.
  `preserveDrawingBuffer` ligado vs. leitura síncrona: aprova o método que
  for íntegro; custo extra do método aprovado entra na medição.
- **C5 WebGPU:** três vereditos possíveis e distintos — (i) indisponível
  nesta VM/configuração (resultado válido; WebGPU sai do caminho crítico e
  fica como evolução atrás de abstração, [TEC] §5.4); (ii) disponível via
  adapter de software com captura íntegra por cópia de textura (screenshot
  preto com leitura correta aprova a leitura e reprova o screenshot, não o
  WebGPU); (iii) disponível mas com fallback silencioso ou captura não
  íntegra (reprovado na configuração). Adapter de software nunca pode ser
  reportado como “GPU”.
- **C7 CanvasKit/Skia WASM:** superfície CPU (`MakeSWCanvasSurface`) e
  superfície WebGL2 (`MakeCanvasSurface`) têm vereditos separados; a
  segunda herda todos os portões de C4/C6. Aprova como raster+texto CPU se
  a superfície CPU passar nos portões sem depender de contexto WebGL.
  Sem aprovação de instalação, veredito é “não testado — dependência
  ausente”.
- **C8–C13 CPU sem navegador:** aprovam como referência/alternativa se
  passarem nos portões; divergência de versão entre ambientes Python é
  registrada e o ambiente aprovado é nomeado (o outro ambiente não herda o
  veredito). FFmpeg como compositor parcial (C12) aprova **por filtro/
  receita**, não em bloco.
- **C14 FFmpeg codificador:** aprova por via de entrada (pipe cru, pipe PNG,
  arquivos) e por conjunto de parâmetros de codificação; via aprovada com
  custo de captura alto (PNG) continua aprovada em correção e marcada em
  custo — a escolha entre vias é decisão posterior com os números na mesa.

## 11. Alternativa em caso de falha

Falha de um caminho nunca encerra o experimento nem elimina funcionalidade;
ela desloca o trabalho para o caminho seguinte, nesta ordem de contingência:

| Falha observada | Alternativa imediata dentro do experimento | Consequência registrada |
|---|---|---|
| WebGL não cria contexto em nenhum conjunto de flags | seguir com C1–C3, C7–C13; efeitos shader viram passes CPU/FFmpeg ou pré-render | Proposta C condicionada a GPU futura; REN-01 confirmado para WebGL nesta VM |
| WebGL só com flag insegura | testar com conteúdo local isolado se aprovado (seção 5.3); senão, tratar como indisponível | condição de segurança escrita no veredito; decisão de Angelo sobre aceitar a condição |
| WebGPU indisponível ou só screenshot preto | leitura por cópia de textura; se nem isso, registrar indisponibilidade e seguir | WebGPU fora do caminho crítico inicial; evolução futura atrás de abstração de rasterizador ([DES] §7.2) |
| Screenshot do compositor incorreto, leitura direta correta | adotar leitura direta como método de captura do caminho | screenshot reprovado como método; caminho segue aprovado pela leitura |
| Captura correta mas lenta (PNG/base64/IPC dominando) | comparar pipe cru vs. PNG vs. arquivos; leitura em buffer reutilizado | gargalo nomeado na etapa certa; otimização de captura vira requisito, não chute |
| CanvasKit/libvips/resvg sem aprovação de instalação | caminho marcado “não testado”; CPU coberta por C3/C9–C12 | decisão de instalação adiada com ficha pronta, sem bloquear o resto |
| Cadeia de passes em software muito mais lenta que CPU direta | passe em resolução reduzida, ROI, pré-render/cache do passe caro, envelope temporal (efeito caro só no impacto) — medidos em L2/L3 | orçamento de passes por cena vira regra de desenho ([DES] §7.1); efeito preservado |
| Memória/swap inviabiliza paralelismo ou float | serial, 8-bit, menos buffers simultâneos, limite de trabalhadores por memória | paralelismo dimensionado por medição (REN-10/REN-11), não por nº de núcleos |
| Todos os caminhos de navegador falham | caminho CPU sem navegador (C9–C13) + FFmpeg como espinha dorsal | propostas A/B/C reformuladas; D vira base — decisão de Angelo com evidência |
| FFmpeg perde frame/cor na fronteira | corrigir formato de pixel/cor declarados e repetir; trocar via de entrada | defeito de fronteira isolado do defeito de captura; nenhum dos dois contamina o outro |
| Nenhum caminho cabe no orçamento de tempo aprovado | reportar custo por degrau e as alavancas medidas (resolução de passe, pré-render, seletivo/retomável) e a opção GPU com o custo que a justificaria | é exatamente a evidência que a decisão “GPU se testes demonstrarem necessidade” pede; funcionalidade não é cortada |

## 12. Riscos da matriz reduzidos por este experimento

“Reduzido” aqui significa: o experimento produz a evidência que hoje falta
para sair de “não investigado/em investigação” para uma situação
fundamentada — não que o risco desapareça. A situação final de cada risco
só muda após a execução e o relatório da Fase 7.

**Redução direta (o experimento foi desenhado para eles):**

- **REN-01** — ausência de GPU / contexto WebGL/WebGPU (Fases 1–2).
- **REN-02** — SwiftShader mais lento que CPU direta (Fase 5, mesmo efeito
  nos dois lados).
- **REN-03** — WebGPU imaturo no Linux headless e fallback silencioso
  (Fases 1–2, backend efetivo obrigatório).
- **REN-04** — divergência entre backends/superfícies (matriz caminho ×
  flags × captura, Fases 2–3).
- **REN-05** — captura headless íntegra (Fases 3–4, marcador por frame).
- **REN-10** — memória máxima (pico de RSS/swap por configuração, Fases
  5 e 7; parcial quanto a paralelismo extremo).
- **REN-13** — preparação de assets: decode/escala/upload/frame exato
  (etapas separadas, L4, Fase 6).
- **REN-14** — reprodutibilidade entre execuções sob manifesto (Fases 4, 6,
  7; entre máquinas/versões continua aberto).
- **OPE-05** — dependências ausentes/instalação em Linux (Fase 0, fichas).
- **OPE-06** — compatibilidade Linux headless: navegador, GPU emulada e
  captura (Fases 1–4; é o mesmo fato de REN-01/REN-05 pelo lado
  operacional).
- **OPE-12** — orçamento de tempo/paralelismo sem medição (números por
  degrau; o orçamento em si continua decisão de Angelo).

**Redução parcial (evidência relevante, sem fechar o risco):**

- **REN-06** (custo de passes full-res) e **REN-07** (displacement/
  refração/iluminação) — custo medido nos degraus L2/L3, sem cobrir todo o
  vocabulário de efeitos.
- **REN-11** (paralelismo) — igualdade serial × paralelo × fora de ordem na
  Fase 4; curva completa de speedup fica para experimento próprio.
- **REN-12** (prévia × final) — só se uma variante de resolução reduzida for
  incluída como caminho adicional; fidelidade de julgamento (OPE-10) não é
  medida aqui.
- **REN-15** (escalabilidade) — curva inicial em L5; extrapolação além do
  medido continua hipótese.
- **OPE-01** (determinismo) e **OPE-02** (fora de ordem/paralelo/retomada) —
  provados para as cenas e caminhos testados; o modelo de tempo do motor
  ainda precisa da sua própria disciplina.
- **OPE-03** (licenças), **OPE-13** (proveniência) — fichas do que este
  experimento instalar; o restante das dependências do motor segue aberto.
- **OPE-04** (fonte como dependência invisível) — detecção de fonte
  atrasada/substituída na cartela; inventário completo de fontes não é
  deste experimento.
- **OPE-08** (regressão visual) — L0/S e seus hashes são o embrião do corpus
  de golden frames; a suíte é trabalho posterior.
- **OPE-09** (deriva de versão) — manifesto e reexecução sob mesma versão;
  efeito de atualizar versão não é testado aqui.
- **OPE-14** (falha silenciosa/observabilidade) — injeções da Fase 4 e
  manifesto; cobertura de falhas novas continua aberta.
- **COM-07** (franja de alpha), **COM-08** (espaço de cor), **COM-11**
  (blend entre backends), **MID-02** (frame exato de vídeo), **MID-11**
  (cor), **MID-16** (memória com muitas camadas) — evidência de fronteira
  na cartela/degraus, sem fechar os riscos de composição/mídia.

**Não cobertos por este experimento** (não devem ser dados como reduzidos):
tipografia e sincronia (TIP-*, SIN-*), modelo de cena/grafo (COM-01…COM-06,
COM-09, COM-10, COM-12), cache e ROI (REN-08, REN-09), mídia real além da
fronteira (MID-* restantes), manutenção do núcleo (OPE-07), prévia fiel ao
julgamento (OPE-10) e cache operacional (OPE-11).

Testes da matriz que este experimento executa, no todo ou na parte aqui
especificada: T-REN-01…T-REN-05, T-REN-10, T-REN-13, T-REN-14 (diretos);
T-REN-02/T-REN-06/T-REN-07/T-REN-11/T-REN-15 e T-OPE-01/T-OPE-02/T-OPE-05/
T-OPE-06/T-OPE-12/T-OPE-14 (parciais, nos limites acima).

## 13. Próxima decisão habilitada

Com o relatório deste experimento, Angelo poderá decidir com evidência — e
não antes dele:

1. **Família de rasterizador inicial** entre as propostas A–D de [ARQ] §9
   (navegador CPU, Remotion sobre o mesmo navegador, PixiJS/shader em
   software, Python CPU), sabendo quais caminhos-base existem de fato.
2. **Se GPU é necessidade demonstrada ou não** para o vocabulário pretendido
   — e, se for, para quais passes, com o custo medido que a justifica.
3. **Contrato de captura** do motor (método aprovado por caminho, barreira
   de prontidão de assets, verificação de frame íntegro) como requisito
   fechado, não como detalhe de implementação.
4. **Instalações a aprovar** (CanvasKit, libvips, resvg, bindings) com ficha
   de licença/proveniência e ganho medido ou explicitamente não medido.
5. **Orçamento de tempo** de prévia/final informado por s/frame real por
   degrau de carga, em vez de promessa — e, com ele, o veredito de
   velocidade que este experimento deixa em aberto sem esse número.
6. **Desenho dos próximos experimentos** (tipografia protagonista,
   sincronia, efeitos pesados, paralelismo) sobre caminhos aprovados, sem
   gastar medição em caminho que o ambiente já reprovou.

## 14. Limitações desta especificação

- Nenhum número de desempenho é afirmado: toda a Etapa 1 e esta frente são
  documentais; s/frame, memória sob carga e qualidade comparada só existem
  depois da execução.
- A matriz de flags (Fase 2) reflete a documentação oficial conhecida na
  data desta especificação; flags mudam entre versões do Chromium e devem
  ser reconferidas na versão congelada na Fase 0. Flag que a versão não
  reconhecer é resultado, não erro do protocolo.
- Cenas L0–L5 são representativas de tipos de trabalho, não do edit final:
  custo e qualidade de cena real com vocabulário completo podem divergir, e
  a extrapolação para 1.200 frames é aritmética declarada, não medição do
  edit inteiro.
- Resultado vale para esta VM, estas versões e estes assets; outra máquina,
  GPU ou versão reabre REN-04/REN-14/OPE-09 e exige reexecução ao menos das
  Fases 1, 3 e 4.

## 15. Fontes

Documentos internos: `ESTUDO_TECNOLOGIAS.md`,
`ANALISE_DESEMPENHO_E_RENDERIZACAO.md`, `PROPOSTAS_ARQUITETURAIS.md`,
`MATRIZ-CONSOLIDADA-DE-RISCOS-E-PLANO-DE-VALIDACAO.md` (mesma pasta desta
investigação; seções citadas no texto).

Documentação oficial consultada para esta especificação (consulta
documental; nenhum comportamento foi assumido como provado nesta VM):

- Chromium — *Using Chromium with SwiftShader* (SwiftShader como driver
  OpenGL ES vs. fallback WebGL, descontinuação do fallback automático e
  opt-in `--enable-unsafe-swiftshader`):
  https://chromium.googlesource.com/chromium/src/+/refs/tags/99.0.4839.3/docs/gpu/swiftshader.md
- Chrome for Developers — *Chrome Headless mode* e *Chrome for Testing*
  (headless unificado, binário versionado sem auto-update):
  https://developer.chrome.com/docs/automation-and-testing/headless e
  https://developer.chrome.com/docs/automation-and-testing/chrome-for-testing
- Chrome for Developers — *What's New in WebGPU (Chrome 144)* (rollout de
  WebGPU no Linux começando por GPUs Intel recentes — ou seja, sem GPU não
  é o caminho padrão):
  https://developer.chrome.com/blog/new-in-webgpu-144
- Chromium — definição do domínio `Emulation` do CDP
  (`setVirtualTimePolicy` como recurso experimental):
  https://chromium.googlesource.com/chromium/src/+/4f2f28eb19e72605d92276c1f5249202d3d99281/third_party/blink/public/devtools_protocol/domains/Emulation.pdl
- Skia — *CanvasKit Quickstart* (superfície WebGL2 por padrão,
  `MakeSWCanvasSurface` para software, shaping de parágrafo):
  https://skia.org/docs/user/modules/quickstart/

---

*Fim da especificação do Experimento 1. Nenhum código foi escrito, nenhum
protótipo ou benchmark executado, nenhuma dependência instalada, nenhum
browser aberto e nenhum projeto existente modificado. A execução depende de
autorização explícita, dos limiares aprovados e das fichas de dependência
descritas nas seções 5 e 10.*

---

# Experimento 2 — Núcleo tipográfico (especificação da prova de conceito)

**Etapa 2 — só planejamento/documentação. Nenhum código, protótipo, instalação
ou modificação de projeto foi feito nesta frente.**
Data: 2026-12-13 · Saída de referência: **1080×1920, 30 fps**
Prioridade: **a mais importante da Etapa 2; critério eliminatório.**

Decisões aprovadas que regem esta especificação:

- Ambiente inicial: a VM atual; **GPU é possível se necessário** — limitação de
  hardware **não elimina funcionalidade**, apenas muda onde/como ela roda
  (pré-render, fila, outra máquina) e quanto custa.
- **Liberdade criativa máxima acima de velocidade.** Nenhuma meta de desempenho
  é inventada neste documento: tempo/memória serão **medidos e registrados** na
  execução futura, sem limiar de aprovação pré-fixado aqui.
- **Sem presets**: o experimento prova capacidades e limites, não um vocabulário
  fechado de efeitos nem parâmetros “seguros universais”.
- O motor ainda não tem nome; nenhum nome de outro projeto é usado aqui.

Base documental lida: `CATALOGO_TECNICAS_TIPOGRAFICAS.md` (CAT),
`ESTUDO_TECNOLOGIAS.md` (TEC, partes de texto/fontes) e as seções TIP da
`MATRIZ-CONSOLIDADA-DE-RISCOS-E-PLANO-DE-VALIDACAO.md` (riscos TIP-01…TIP-14,
testes T-TIP-01…T-TIP-14, cena-padrão 1 e cena-padrão 2). Inspeção
somente-leitura do ambiente em 2026-12-13 (ver §6.3).

---

## 1. Objetivo

Provar — ou reprovar — que existe um caminho de texto capaz de ser o **núcleo
tipográfico** do motor, demonstrando **ao mesmo tempo, nas mesmas palavras**:

1. Português com acentos íntegros (pré-compostos **e** combinantes);
2. **Shaping OpenType** de verdade (GSUB/GPOS: ligaduras, kerning,
   posicionamento de marcas/diacríticos, features estilísticas quando a fonte
   as tiver);
3. **Kerning e ligaduras preservados** sob animação;
4. Animação **independente** por glifo, por sílaba, por palavra e por frase,
   sem destruir o layout shaped de origem;
5. **Fonte variável** com animação de eixos (por palavra e por seletor/glifo),
   com política de reflow declarada e controlada;
6. Acentos/combinantes **solidários à letra-base** durante transformações;
7. **Preservação do layout** durante as animações: repouso final idêntico ao
   layout estático de controle; palavras já assentadas não são empurradas;
8. **Textura/imagem (e vídeo) preenchendo as letras** com silhueta legível;
9. **Máscaras** (revelação, recorte, texto como máscara e máscara sobre texto);
10. **Deformação** (afim, warp de contorno, displacement, texto em caminho)
    dentro de limites em que a letra continua sendo a letra;
11. **Perspectiva/profundidade** (plano por glifo/palavra em 2.5D, homografia,
    oclusão entre unidades) com borda limpa no tamanho final.

O experimento é eliminatório no sentido da cena-padrão 1 da matriz: caminho
que falhar em **acento, shaping ou repouso final** está reprovado como núcleo
tipográfico, por melhor que seja o resto. Falha restrita a um efeito opcional
(eixo específico de uma fonte, deformação extrema) reprova **aquele efeito
naquela fonte/rota**, não automaticamente o núcleo — mas fica registrada como
limite, nunca escondida.

## 2. Hipótese

**H1 (central).** Se o layout nascer de **um único shaping** da palavra/frase
inteira (glifos posicionados com advance/offset/cluster), e cada unidade
animável for um **agrupamento sobre essas posições de origem** — nunca um
re-shape de substrings —, então transformações independentes por
glifo/sílaba/palavra preservam kerning, ligaduras, marcas e largura total, e o
repouso final coincide com o texto estático.

**H2.** HarfBuzz (shaping) + FreeType (contorno/variação/rasterização de glifo)
formam um par suficiente e integrável aos caminhos de rasterização do
Experimento 1, sem depender do shaping opaco do navegador; rotas de navegador
(Chrome DOM/SVG/Canvas) e Skia/CanvasKit servem de **comparação e controle**,
não necessariamente de fonte de verdade.

**H3.** Animação de eixo de fonte variável é controlável se a política de
layout for declarada por cena (layout fixo × remedido) e o shaping for refeito
na instância animada quando o advance muda; sem isso, colisão/empurrão é o
resultado esperado (TIP-04/TIP-06).

**H4.** Preenchimento por textura/vídeo, máscara, deformação e perspectiva são
operações **sobre a representação** (contorno/máscara/plano) do glifo já shaped;
não precisam — e não devem — re-shapear nem re-medir o texto.

Cada hipótese é falseável pelos critérios do §10; resultado negativo é
resultado válido e deve ser reportado como tal.

## 3. Rejeição explícita: separar por caracteres sem preservar posicionamento

**Está rejeitada, como demonstração válida deste experimento, qualquer prova
que quebre a string em caracteres** (`split('')`, um `<span>`/`<tspan>` por
letra medido isoladamente, `fillText` letra a letra com advance próprio,
medição por prefixos como fonte de verdade) **sem preservar o posicionamento
tipográfico do shaping da palavra/frase inteira.**

Razões (CAT §1.1, §3; TIP-01/TIP-03/TIP-05):

- destrói kerning entre unidades e pode mudar o advance total (a palavra
  “pula” ao entrar/assentar);
- parte ligaduras (`fi`, `fl` quando a fonte as tem) em peças que não existem
  no desenho shaped;
- separa marca combinante da base (o acento vira “letra” própria, com advance
  e pivot errados);
- perde offsets de GPOS (posicionamento fino de diacrítico, ajustes de par);
- torna medição e desenho fontes divergentes (TIP-01): o que foi medido não é
  o que é desenhado.

Uma rota baseada em spans/caracteres só pode entrar no experimento como
**controle negativo** (§8, fase 6): ela deve ser detectada como divergente
pelas métricas. Se as métricas não a distinguirem da rota shaped, as métricas
estão fracas e o experimento não aprovou nada.

### 3.1 Como a prova demonstra composição correta com transformações independentes

O modelo de unidade a ser demonstrado (dado, não código):

1. **Shaping único por run.** Cada palavra/frase (run de mesma fonte, tamanho,
   features e coordenadas de variação) é shapeada **inteira, uma vez**, pela
   rota candidata. A saída registrada por glifo é: id do glifo, **cluster**
   (intervalo do texto de origem que o gerou), `x_advance`/`y_advance`,
   `x_offset`/`y_offset`, e flags relevantes (ex.: *unsafe-to-break*).
2. **Posição de origem.** A posição de repouso de cada glifo é a soma acumulada
   dos advances anteriores mais o seu offset — as coordenadas do layout
   inteiro. Nenhuma unidade é re-medida fora desse layout.
3. **Unidade mínima = cluster shaped.** A menor unidade animável é o cluster
   (base + marcas combinantes; ligadura = um glifo/cluster indivisível).
   Codepoint nunca é unidade. Ligadura não tem fronteira interna para stagger:
   anima como uma peça, e isso é comportamento **correto**, a declarar.
4. **Hierarquia de agrupamento.** Sílaba, palavra, linha e frase são
   agrupamentos de clusters sobre as posições de origem, com índices
   hierárquicos (global, na palavra, na linha — CAT §2.2) como dado. Agrupar
   não re-shapeia, não re-mede e não introduz espaço.
5. **Âncoras/pivots explícitos.** Cada unidade tem pivot declarado (centro da
   caixa do cluster, base/baseline, centro da palavra, âncora de linha
   0/50/100% para tracking), e a transformação é aplicada **em torno do pivot,
   sobre a posição de origem**. Rotação/escala não podem fazer a letra
   “andar” (TIP-05).
6. **Transformação como desvio temporário.** Animação é desvio em relação ao
   repouso shaped (translação, rotação, escala, skew, opacidade, blur, cor,
   tracking adicional, eixo variável). No fim do desvio, a unidade volta
   **exatamente** à posição de origem; o frame de repouso é comparado ao
   controle estático (pixel e posição).
7. **Exceções declaradas, não silenciosas.** Quando o efeito exige quebrar o
   shaping de propósito (ex.: tracking forte que desfaz o kerning percebido,
   morph que troca o glifo, fonte manuscrita cujo gesto pede palavra inteira
   em path), isso é registrado como **concessão editorial da cena**, com o
   antes/depois na evidência — nunca como comportamento padrão do núcleo.

É essa cadeia — shaping único → posições de origem → cluster → agrupamento →
pivot → desvio temporário → repouso idêntico — que a prova tem de exibir,
inclusive visualmente (overlay de clusters/pivots/baseline sobre a palavra).

## 4. Tecnologias e caminhos comparados

Nenhum caminho é declarado vencedor por esta especificação. O experimento
compara, no mesmo corpus e nas mesmas cenas:

| # | Caminho | Papel no experimento | O que precisa provar |
|---|---|---|---|
| A | **HarfBuzz + FreeType** (bibliotecas nativas; integração a definir na execução: binding, FFI ou processo auxiliar) | Candidato principal a fonte de verdade de shaping + contorno/variação | Shaping completo com clusters/offsets; contorno por glifo (outline) para path/máscara/deformação; variação de eixos aplicada a contorno **e** a advance; rasterização de glifo/máscara integrável ao Exp. 1 |
| B | **Skia/CanvasKit** (superfície CPU; GPU só se o Exp. 1 a habilitar) | Candidato a rasterizador com texto shaped (TEC §5.11) | Acesso a glifos posicionados (não só “desenhar string”), fonte variável, máscara/clip/blend, determinismo por frame |
| C | **Chrome headless: DOM/SVG/CSS** (texto vivo, `font-variation-settings`, CSS 3D, `background-clip: text`) | Comparação/controle; rota “shaping do navegador” | Se — e como — expõe posição por glifo/cluster; o que se perde ao separar em unidades; determinismo de captura |
| D | **Chrome Canvas 2D** (`measureText`/`fillText`, `letterSpacing`) | Controle dos limites conhecidos (TEC §5.2) | Confirmar/documentar que métricas agregadas não bastam para o núcleo (ou refutar, se houver recurso novo) |
| E | **opentype.js** (ou equivalente JS de leitura de fonte) | Ponte texto→path de comparação (CAT §1.1) | Onde seu shaping parcial diverge do HarfBuzz (ligadura, kerning, marca, feature); se serve como conversor de contorno sem ser fonte de verdade |
| F | **Pango + Cairo** (presentes no ambiente) | Referência de layout de parágrafo já integrada a HarfBuzz/FreeType | Se o nível “parágrafo” ajuda ou atrapalha o controle por cluster; qualidade de borda/máscara |
| G | Separação ingênua por caractere (spans/`fillText` por letra) | **Controle negativo obrigatório** (§3) | Deve ser detectada como divergente; se não for, as métricas falharam |

Regras da comparação:

- **Mesma entrada, mesma saída**: mesmo corpus (§7), mesmos tamanhos, mesmos
  fundos, 1080×1920, frames nos mesmos instantes (repouso, meio da animação,
  repouso final).
- **Uma fonte de verdade por cena**: medir e desenhar pela mesma rota
  (prevenção de TIP-01). Misturar medição de uma rota com desenho de outra só
  como variante rotulada de divergência.
- Caminho que não expõe glifo/cluster/offset **não pode** ser aprovado como
  núcleo por “parecer certo” no visual; no máximo é aprovado para uso restrito
  e declarado (ex.: palavra inteira estática).
- Desempenho é registrado (tempo/frame, memória) **sem limiar** nesta etapa:
  liberdade criativa acima de velocidade; custo alto vira decisão de
  pré-render/GPU/fila, não eliminação de funcionalidade.

## 5. Integração: HarfBuzz, FreeType, fontes variáveis e o Experimento 1

### 5.1 Divisão de responsabilidades a demonstrar

- **HarfBuzz — shaping.** Transforma o run (texto, fonte, direção, script,
  língua `pt`, features OpenType ligadas/desligadas declaradas, coordenadas de
  variação) em glifos posicionados: id, cluster, advances e offsets. É a
  única fonte das posições de origem (§3.1). Documentação oficial:
  https://harfbuzz.github.io/shaping-and-shape-plans.html e
  https://harfbuzz.github.io/shaping-operations.html (já citadas em CAT §22).
- **FreeType — fonte, contorno, variação, raster de glifo.** Abre a face,
  enumera eixos/instâncias de fonte variável, aplica coordenadas de variação
  (design coordinates), entrega o **outline** de cada glifo (pontos/contornos,
  incluindo furos/contraformas) e/ou rasteriza o glifo/máscara com
  antialiasing. FreeType **não** faz shaping: quem posiciona é o HarfBuzz;
  quem desenha a forma é o FreeType (ou o rasterizador do Exp. 1 a partir do
  outline). Referência oficial de variação:
  https://freetype.org/freetype2/docs/reference/ft2-multiple_masters.html
- **Fonte variável — contrato de coerência.** Ao animar um eixo, três coisas
  mudam juntas e precisam ser demonstradas juntas: (i) o contorno do glifo,
  (ii) o advance (e portanto o layout, se a política for remedida), (iii) o
  posicionamento de marcas. Animar só o contorno com advance congelado é a
  política “layout fixo” — legítima se declarada e sem colisão; animar advance
  sem re-shapear é erro. A prova registra, por frame amostrado, coordenadas de
  variação usadas no shaping **e** no contorno, provando que são as mesmas.
- **Caminhos de rasterização do Experimento 1.** Este experimento não escolhe
  o rasterizador; ele define o **contrato de entrega** que qualquer caminho do
  Exp. 1 (CPU, GPU se habilitada, pré-render) precisa aceitar sem re-shapear:
  1. lista de glifos shaped (id, cluster, posição de origem, pivot, índices
     hierárquicos) + transformações por unidade no instante `t`;
  2. representação por glifo conforme o efeito: texto vivo (quando a rota o
     sustenta), **path vetorial** (outline), **máscara raster/SDF**, ou plano
     texturizado para perspectiva — as quatro representações de CAT §1;
  3. preenchimento (cor, gradiente, textura/imagem/vídeo), máscara, blend,
     sombra/contorno de silhueta, ordem de profundidade;
  4. tempo como parâmetro explícito (`render(t)`, 30 fps), sem relógio de
     parede, para o frame ser reproduzível em qualquer ordem.
  Se um caminho do Exp. 1 só aceitar “string + posição”, ele está reprovado
  para o núcleo tipográfico (pode servir a outras camadas).

### 5.2 Pontos de integração que a prova deve exercitar

- Outline com furos (a, e, o, ç, ã) → path → máscara/preenchimento, sem fechar
  contraforma por erro de fill rule.
- Máscara de texto gerada **uma vez por estado** e reusada entre frames quando
  só a transformação muda; regenerada quando eixo/deformação muda a forma.
- Textura/vídeo dentro da letra: frame do vídeo-fonte **exato** (frames
  extraídos deterministicamente, não busca em elemento de vídeo headless —
  CAT §16, TIP-09), com variante com/sem contorno de silhueta.
- Perspectiva: plano por glifo/palavra projetado (CSS 3D × homografia própria
  × câmera do Exp. 1), com ordenação de profundidade e oclusão entre unidades
  vizinhas; borda inspecionada no tamanho final (TIP-11).
- Determinismo: mesmo `t`, mesma saída, renderizando frames fora de ordem e
  repetindo a cena; qualquer divergência é defeito registrado.

## 6. Dependências

### 6.1 Conceituais/documentais

- CAT §§1–5, 8–9, 15–16, 20–21 (representações, shaping, animação por unidade,
  deformação, perspectiva, caminho, máscara, preenchimento, arquitetura).
- TEC §§1, 5.1–5.2, 5.11, 8.5 (tipografia como critério eliminatório; limites
  de Canvas/DOM; Skia/CanvasKit).
- Matriz: TIP-01…TIP-14, T-TIP-01…T-TIP-14, cena-padrão 1 (tipografia
  complexa) e cena-padrão 2 (tipografia musical, na parte de layout/repouso).
- Documentação oficial: HarfBuzz (shaping, clusters), FreeType (variação,
  outline), especificação OpenType (GSUB/GPOS, `fvar`/`gvar`/`HVAR`, features
  `liga`/`kern`/`mark`/`mkmk`/`ccmp`).

### 6.2 De execução futura (a autorizar; nada instalar nesta frente)

- Ambiente de execução com registro de versões (SO, bibliotecas de texto,
  navegador se usado, rasterizador do Exp. 1) antes de qualquer medição.
- Fontes candidatas do §7.3 com arquivo, versão e licença registrados
  (TIP-13) — **incluindo ao menos uma fonte variável**, que hoje não existe no
  ambiente (ver §6.3): sua obtenção é dependência explícita da execução, com
  licença conferida antes do uso.
- Material de preenchimento: textura/imagem e clipe curto com frame
  identificável (marca de frame) para a prova de frame exato (T-TIP-09).
- Fundo fotográfico e fundo chapado de teste; palavra-herói e tamanho de frase.

### 6.3 Estado do ambiente (inspeção somente-leitura, 2026-12-13)

Fatos observados na VM atual — valem como ponto de partida, não como garantia
para a execução (versões devem ser re-registradas lá):

- **HarfBuzz presente**: bibliotecas do sistema 8.3.0 (incl. Cairo/GObject/ICU/
  subset) e arquivos de desenvolvimento. Binding Python `uharfbuzz` **não**
  instalado; utilitários `hb-shape`/`hb-view` não encontrados no PATH.
- **FreeType presente**: 2.13.2, com arquivos de desenvolvimento.
- **Fontconfig 2.15.0, Cairo 1.18.0, Pango 1.52.1** presentes (caminho F).
- **fontTools 4.46.0 e Pillow 10.2.0** presentes em Python 3.12.3 (inspeção de
  tabelas de fonte; não são shaper nem rasterizador do núcleo).
- **Nenhuma fonte variável instalada**: varredura das fontes do sistema
  (1.984 arquivos listados por `fc-list`) não encontrou tabela `fvar`. Logo,
  TIP-04/T-TIP-04 **não** podem ser executados só com o acervo atual — a fonte
  variável candidata precisa ser trazida e licenciada na etapa de execução.
- Fontes estáticas úteis já presentes (ver §7.3): Noto Sans/Serif, DejaVu Sans,
  Liberation Sans/Serif, com cobertura completa dos acentos do corpus e
  features `kern`/`liga`/`mark`/`mkmk`/`ccmp` nas Noto/DejaVu (Liberation:
  `kern`/`mark`/`mkmk`/`ccmp` e `dlig`, sem `liga` — contraste útil para a
  prova de ligadura).

## 7. Assets de teste

### 7.1 Corpus tipográfico PT-BR (frases e palavras)

Corpus mínimo (expande o §3.0 da matriz; é dado de entrada, não repertório):

- **Acentos e cedilha, minúsculas e maiúsculas:** “coração”, “manhã”, “açaí”,
  “açúcar”, “ônibus”, “avô/avó”, “pãozinho”, “história”, “saudade”, “você”,
  “também”, “órfão”, “índice”, “ÁÉÎÕÜ ÇÃÕ ÀÈÌÒÙ” (folha de cobertura).
- **Frases de leitura (palavra/frase/repouso):** “meu coração não aguenta”,
  “a manhã de açúcar e café”, “você também vai voltar”, frase longa que quase
  preenche a largura segura (quebra de linha e empurrão — TIP-06).
- **Pares de kerning:** “AV”, “To”, “Va”, “Yo”, “r.”, “Tô”, dentro de palavras
  (“AVENIDA”, “Tom”, “Valsa”) e isolados.
- **Ligaduras (se a fonte tiver; registrar ausência quando não tiver):**
  “fi”, “fl”, “ffi” em “filho”, “flor”, “ofício”, “aflição”; feature ligada ×
  desligada.
- **Ditongo/hiato e sílabas:** “saudade” (sau-da-de), “história”, “rua”,
  “pãozinho”, “coração” (co-ra-ção), “açaí”, palavra com `ch/lh/nh` e `qu/gu`
  (“chuva”, “filho”, “manhã”, “quero”, “água”).
- **Contraformas críticas:** “a e s o ç ã” e palavras “coração”, “saudade”,
  “açaí” para máscara/deformação (TIP-10).
- **Pontuação e sinais de letra cantada:** “d'água”, “— coração!”, “coração…”,
  aspas, parênteses, hífen de sílaba quando o roteiro o usar.

### 7.2 Formas combinantes (obrigatório, não opcional)

O mesmo texto em **duas codificações**, com codepoints registrados na evidência:

- Pré-composta (NFC): ex. “coração” com `ç` U+00E7, `ã` U+00E3.
- Decomposta/combinante (NFD): `c` + U+0327 (cedilha combinante), `a` + U+0303
  (til combinante), `a` + U+0301 (agudo), `o` + U+0302 (circunflexo),
  `u` + U+0308 (trema histórico, “lingüiça” como prova de cobertura, não de
  ortografia vigente).
- Casos de estresse: maiúscula com combinante (“A” + U+0303), dois
  diacríticos empilhados quando o português histórico/estrangeirismo pedir
  (registrar como estresse, não como requisito de leitura), combinante após
  ligadura potencial, e entrada com normalização **não** aplicada de propósito
  para provar que o núcleo não depende de o roteiro vir “limpo” — a política
  de normalização (normalizar na entrada × shapear como veio) deve ser
  declarada e o resultado visual tem de ser o mesmo.

Critério visual: pré-composto e combinante **indistinguíveis** em repouso e
solidários sob rotação/escala/stagger (o acento nunca fica para trás — TIP-05/
TIP-08).

### 7.3 Fontes candidatas e licenças a verificar

| Fonte candidata | Origem/estado | Para que serve na prova | Licença a verificar/registrar |
|---|---|---|---|
| Noto Sans (Regular/Bold) | Já no ambiente; `kern/liga/mark/mkmk/ccmp`, acentos completos no corpus | Rota principal estática; ligadura e kerning reais | SIL OFL 1.1 indicada no pacote e na tabela de nomes — confirmar versão do arquivo e registrar hash |
| Noto Serif (Regular/Bold) | Já no ambiente; features equivalentes | Contraste serifado; contraforma/serifa sob deformação | Idem |
| DejaVu Sans | Já no ambiente; cobertura ampla, `liga/dlig/hlig` | Estresse de cobertura/features | Licença Bitstream Vera/DejaVu indicada no pacote — registrar termos e restrição de nome |
| Liberation Sans/Serif | Já no ambiente; `kern` sem `liga` | Controle “sem ligadura padrão”: a prova deve registrar ausência, não inventar ligadura | SIL OFL 1.1 indicada — confirmar e registrar |
| **Fonte variável sans com `wght` (+ `wdth`/`slnt`/`opsz` se houver)** — candidatas a trazer: famílias variáveis abertas de uso corrente (ex.: Inter, Roboto Flex, Archivo, Fraunces para serifada/display) | **Não instalada** (§6.3); obtenção é dependência da execução | T-TIP-04: animação de eixo por palavra e por glifo, reflow, acentos nos extremos do eixo | Verificar licença **antes** de baixar/usar (esperado OFL nas candidatas citadas, mas **não presumir**: conferir arquivo, versão, eixos reais e cobertura PT-BR na folha de prova) |
| **Fonte display/manuscrita candidata** (a nomear com Angelo na execução) | Não definida | T-TIP-14: alternates contextuais, ligaduras de manuscrito, conexão/gesto, acentos PT-BR | Licença e cobertura de acentos são o próprio objeto da prova; sem licença registrada, não entra em cena |

Regras: nenhuma fonte entra na prova sem arquivo+versão+licença registrados
(TIP-13); fonte ausente/atrasada de propósito é um dos testes (fallback tem de
ser **detectado**, nunca substituição silenciosa); resultado vale para a
fonte/versão testada e não transfere automaticamente para outra.

### 7.4 Outros assets

- Textura de água/papel e imagem fotográfica para preenchimento; clipe curto
  com **marca de frame identificável** para conferir frame pedido × exibido.
- Fundo fotográfico e fundo chapado (claro e escuro).
- Overlay de diagnóstico gerado pela própria prova: caixas de cluster, pivots,
  baseline, advances — evidência visual do §3.1, não enfeite.

## 8. Procedimento (execução futura, nesta ordem)

**Fase 0 — Inventário e linha de base.** Registrar ambiente, versões,
bibliotecas, fontes (arquivo/versão/licença/hash), rasterizador(es) do Exp. 1
envolvidos e parâmetros (1080×1920, 30 fps, tamanhos herói/frase). Sem esse
registro, resultado não conta como validação (matriz §3.0).

**Fase 1 — Oráculo de shaping.** Shapear o corpus inteiro (§7.1–7.2) em cada
caminho A–F; registrar por glifo id/cluster/advance/offset e largura total.
Comparar rotas entre si e contra o controle estático desenhado pela mesma
rota. Exercitar features ligadas/desligadas (`liga`, `kern`, `mark`, alternates
quando houver) e as duas codificações (NFC × combinante). *(T-TIP-01, 02, 08,
14 em parte.)*

**Fase 2 — Unidades sobre posições de origem.** Construir clusters, sílabas,
palavras e frase como agrupamentos (§3.1) e exibir o overlay de diagnóstico.
Provar: ligadura como unidade indivisível; marca solidária à base; índices
hierárquicos (stagger global × reiniciando por palavra) na ordem declarada.
*(T-TIP-03, 05, 07.)*

**Fase 3 — Animação e preservação de layout.** Para cada unidade (glifo,
sílaba, palavra, frase): entrada com stagger (translação/rotação/escala/
opacidade/blur), tracking animado com âncora de linha, palavra-chave ampliada,
frase longa entrando palavra a palavra. Frames obrigatórios: repouso inicial,
meio, **repouso final comparado ao controle estático**; medir deslocamento de
palavras já assentadas e de pares de kerning. *(T-TIP-03, 05, 06, 07, 12 em
parte.)*

**Fase 4 — Fonte variável.** Com a fonte variável licenciada: inventário de
eixos; animação de eixo por palavra e por seletor/glifo; políticas layout
fixo × remedido lado a lado; acentos e contraformas nos extremos e no meio do
eixo; registro de coordenadas usadas no shaping e no contorno por frame
amostrado. *(T-TIP-04; alimenta TIP-06.)*

**Fase 5 — Representação: preenchimento, máscara, deformação, perspectiva.**
Sobre glifos já shaped, sem re-shapear:
(a) textura/imagem e vídeo dentro da letra, com/sem contorno de silhueta,
    fundo claro/escuro/misto, conferência de frame exato;
(b) máscaras: revelação geométrica animada, texto como máscara de imagem,
    imagem/forma como máscara do texto, feather declarado;
(c) deformação em degraus do leve ao extremo: afim (skew/escala não-uniforme),
    warp de contorno subdividido, displacement, texto em caminho (arco/onda)
    com correção de tracking por curvatura — registrar onde a contraforma
    fecha e onde a leitura falha, sem transformar isso em preset;
(d) perspectiva/profundidade: plano por glifo e por palavra (flip, inclinação,
    parede de texto), oclusão entre unidades, inspeção de borda no tamanho
    final, parada e em movimento.
*(T-TIP-09, 10, 11.)*

**Fase 6 — Controles negativos e falhas injetadas.** (i) Rota ingênua por
caractere (caminho G) no mesmo corpus: as métricas **têm** de acusar
divergência de largura/kerning/ligadura/marca. (ii) Fonte ausente e fonte
atrasada: o pipeline tem de detectar e bloquear/avisar, nunca substituir em
silêncio. (iii) Feature pedida que a fonte não tem: registrar ausência.
*(T-TIP-13; valida a própria régua.)*

**Fase 7 — Cenas-padrão.** Montar a **cena-padrão 1** (tipografia complexa)
com todos os elementos obrigatórios da matriz §4.1 num único caminho por vez;
e a parte tipográfica da **cena-padrão 2** (frase entrando palavra a palavra
com stagger por glifo, assentamento e repouso medido, sílaba tônica destacada)
com tempos de entrada **declarados como dado** (sincronia musical em si é de
outra frente; aqui prova-se que o núcleo sustenta o layout sob esses tempos).
Repetir render fora de ordem para determinismo.

**Fase 8 — Leitura.** Exibição em tamanho de celular das variantes de
animação (com repousos diferentes) para pessoa que não conhece o texto, uma
exibição por variante, registrando leitura correta e esforço (desenho fino a
aprovar antes da execução; limiar L3 da matriz ainda não definido — sem ele,
esta fase é evidência qualitativa, não aprovação). *(T-TIP-12.)*

## 9. Evidências e métricas

### 9.1 Evidências obrigatórias (artefatos da execução)

1. Ficha de ambiente/versões/fontes/licenças (fase 0).
2. Tabelas de shaping por caminho e por item do corpus (glifo, cluster,
   advance, offset, largura total), incluindo NFC × combinante e features
   ligadas/desligadas.
3. Pranchas visuais lado a lado por caminho: repouso, meio da animação,
   repouso final, overlay de clusters/pivots/baseline; fundo chapado e
   fotográfico; tamanho real e ampliação de borda.
4. Sequências curtas (30 fps) das animações por unidade, fonte variável,
   preenchimento/máscara/deformação/perspectiva e das cenas-padrão 1 e 2
   (parte tipográfica), com frames de repouso extraídos para comparação.
5. Relatório de divergências: onde cada caminho difere do controle, com
   magnitude e imagem; incluindo o controle negativo (caminho G) e as falhas
   injetadas.
6. Registro de tempo/frame e memória por cena/caminho — **medição para
   decisão futura de pré-render/GPU, sem limiar de aprovação nesta etapa**.
7. Decisão registrada por caminho: aprovado como núcleo / aprovado para uso
   restrito declarado / reprovado, com o critério (§10) que decidiu.

### 9.2 Métricas

- **Posição:** erro máximo/médio de posição por glifo (px a 1080×1920) entre
  repouso final animado e controle estático; diferença de advance/largura
  total; deslocamento máximo de palavra já assentada; erro em pares de
  kerning críticos.
- **Integridade tipográfica (sim/não por item):** ligadura preservada/partida;
  marca solidária/separada; acento faltante/substituído/cortado; feature
  aplicada/ausente; fronteira de sílaba percebida como espaço.
- **Fonte variável:** variação de advance por eixo; nº de colisões/quebras de
  linha novas por política (fixo × remedido); coerência shaping × contorno.
- **Preenchimento/máscara/deformação/perspectiva:** frame de vídeo exato
  (±0/±1/erro); leitura correta da palavra preenchida; parâmetro em que a
  contraforma fecha e em que a leitura falha (por fonte/palavra, sem virar
  preset); avaliação de serrilhado/borrão/“fervura” de borda em tamanho real.
- **Determinismo:** igualdade de frames repetidos e fora de ordem.
- **Custo (só registro):** tempo/frame e memória por caminho/cena.

Os limiares numéricos de posição usados em §10 (erro ≤ 2 px; repouso dentro de
2 px) são os **critérios propostos na matriz (T-TIP-01/03/05), a aprovar por
Angelo antes da execução** — não são medições nem metas de desempenho. Se
Angelo quiser régua mais fina (ex.: igualdade exata em coordenadas shaped
antes da rasterização), ela substitui o limiar sem mudar o desenho da prova;
em coordenadas shaped, a expectativa do modelo §3.1 é identidade, e qualquer
desvio ali é defeito a explicar, não tolerância a consumir.

## 10. Critérios objetivos de aprovação/reprovação (eliminatórios)

Um caminho só é **aprovado como núcleo tipográfico** se passar em **todos** os
critérios E1–E8. Falha em qualquer um reprova o caminho como núcleo (pode
restar uso restrito declarado, §11). E9–E11 aprovam/reprovam efeitos; falha
neles não reprova o núcleo, mas o efeito fica fora até nova prova.

- **E1 — Shaping único e coerente.** Medição e desenho vêm da mesma rota;
  posições por glifo/cluster/offset são expostas e registradas; erro de
  posição no repouso final ≤ limiar aprovado (proposto: 2 px) e nenhum “pulo”
  visível entre entrada, assentamento e controle estático. *(TIP-01)*
- **E2 — Acentos PT-BR íntegros.** Zero falta/substituição/corte/deslocamento
  no corpus §7.1–7.2, maiúsculas e minúsculas, pré-composto e combinante
  indistinguíveis, em repouso, máscara, caminho e deformação leve. Qualquer
  acento errado reprova. *(TIP-08)*
- **E3 — Kerning e ligaduras preservados.** Largura final e pares críticos
  dentro do limiar aprovado contra o controle; ligadura existente tratada
  como unidade indivisível; ausência de ligadura na fonte registrada como
  ausência, não contornada em silêncio. *(TIP-03)*
- **E4 — Unidade = cluster, pivot correto.** Rotação/escala por glifo em torno
  do pivot declarado, sem “andar”; marca solidária à base em toda
  transformação; ordem de stagger conforme índice hierárquico declarado.
  *(TIP-05)*
- **E5 — Layout preservado sob animação.** Palavras assentadas não se movem
  (além de arredondamento), nenhuma quebra de linha nova não intencional,
  frase longa e palavra-chave ampliada sem invasão de margem não declarada;
  sílaba agrupada sem fragmentar a palavra (fronteira não lida como espaço,
  largura final idêntica ao controle). *(TIP-06, TIP-07)*
- **E6 — Fonte variável sob controle.** Eixo animado por palavra e por glifo
  com coordenadas coerentes entre shaping e contorno; política de reflow
  declarada e cumprida (sem colisão/empurrão não intencional); acentos
  íntegros nos extremos do eixo. Se nenhuma fonte variável licenciada puder
  ser trazida, E6 fica **não executado** e o núcleo não pode ser declarado
  completo — registra-se a pendência, não se finge a prova. *(TIP-04)*
- **E7 — Falha de fonte detectável e licença registrada.** Fonte ausente/
  atrasada é detectada e bloqueia/avisa o render; nenhuma substituição
  silenciosa; toda fonte usada tem arquivo/versão/licença registrados.
  *(TIP-13)*
- **E8 — Régua válida.** O controle negativo por caractere (caminho G) é
  acusado como divergente pelas métricas; determinismo confirmado (frames
  repetidos/fora de ordem idênticos). Se a régua não distingue o errado, o
  experimento inteiro é inconclusivo, mesmo com visual bonito.
- **E9 — Preenchimento legível e frame exato (efeito).** Palavra preenchida
  por textura/vídeo lida sem adivinhar nas variantes de material aprovadas;
  frame exibido = frame pedido na rota escolhida. *(TIP-09)*
- **E10 — Máscara/deformação/perspectiva com limite conhecido (efeito).**
  Existe faixa de parâmetro documentada, por fonte/palavra, em que
  contraforma e leitura sobrevivem, com margem antes da falha; borda aceita
  em tamanho real parada e em movimento. *(TIP-10, TIP-11)*
- **E11 — Features/gesto da fonte display (efeito/fonte).** Features
  prometidas aparecem na rota; gesto/conexão sobrevive ao regime de animação
  escolhido (ou o regime muda para palavra inteira, declarado). *(TIP-14)*

Legibilidade em animação (TIP-12) atravessa E5/E9/E10, mas sua aprovação
formal depende do limiar de leitura (L3) ainda não definido; até lá, a fase 8
produz evidência e nenhuma variante é declarada “legível” por decreto.

## 11. Alternativas em caso de falha

- **Se HarfBuzz/FreeType não integrarem** ao caminho de rasterização do
  Exp. 1: tentar, nesta ordem de preferência declarada, (i) outra forma de
  integração das mesmas bibliotecas (binding/FFI/processo auxiliar/WASM),
  (ii) Skia/CanvasKit como dono de shaping+raster, (iii) Pango/Cairo,
  (iv) Chrome como dono do texto com uso restrito ao que ele expõe. Trocar a
  fonte de verdade exige **repetir as fases 1–3** no novo caminho; não se
  herda aprovação.
- **Se um caminho não expõe cluster/offset** (provável em Canvas 2D/DOM):
  rebaixá-lo a uso restrito e declarado (palavra/frase inteira, sem stagger
  por glifo que prometa kerning), nunca remendar com medição de outra rota.
- **Se a fonte variável falhar** (sem eixo útil, acento quebrado, reflow
  incontrolável): trocar a fonte candidata; ou usar instâncias estáticas
  interpoladas como estados declarados (perde-se animação contínua de eixo —
  registrar a perda); ou restringir o eixo a palavra-herói com layout próprio.
  O efeito não é prometido em cena antes de passar em E6.
- **Se deformação/máscara fechar contraforma** na faixa desejada: fonte mais
  bold/maior, palavra-herói em vez de frase, deformação sobre path subdividido
  em vez de raster, ou palavra inteira em path/raster preservando gesto
  (manuscrito). Limite continua documentado; não vira preset.
- **Se perspectiva/borda falhar** num caminho (serrilhado, ordenação de
  profundidade): homografia própria, supersampling/pré-render da cena, ou
  caminho de rasterização com GPU se o Exp. 1 o habilitar — hardware não
  elimina a funcionalidade, só muda o custo.
- **Se todos os caminhos falharem em E1–E5:** o núcleo tipográfico não está
  provado e **nenhuma arquitetura deve ser fechada** sobre ele; volta-se à
  decisão com o relatório de divergências (é o resultado mais valioso possível
  de um experimento eliminatório: impedir construir o motor sobre areia).

## 12. Riscos TIP reduzidos por este experimento

| Risco | Como a prova o reduz | Residual após aprovação |
|---|---|---|
| TIP-01 Shaping divergente medição×desenho | Fase 1 + E1: fonte única, erro por glifo medido | Vale p/ fonte/versões testadas; fonte nova exige nova folha |
| TIP-02 HarfBuzz indisponível/incompatível | Inventário real (§6.3: presente 8.3.0, sem `uharfbuzz`) + fase 1 no caminho A | Integração escolhida ainda precisa de manutenção/versão fixada |
| TIP-03 Perda de ligadura/kerning | §3.1 + fases 2–3 + E3 + controle negativo | Concessões editoriais por cena continuam possíveis e declaradas |
| TIP-04 Fonte variável/reflow | Fase 4 + E6, políticas fixo×remedido | Por fonte/eixo; display sem variável continua sem o efeito |
| TIP-05 Pivot/cluster/âncora | Fase 2–3 + E4, overlay de diagnóstico | Deformação de contorno é E10, não coberta por E4 |
| TIP-06 Layout de frase instável | Fase 3 (frase longa, palavra-chave) + E5 | Densidade/duração reais de letra: cena-padrão 2 completa |
| TIP-07 Sílaba fragmenta palavra | Fases 2–3 + E5 (lado visual) | Silabificação linguística é de outra frente (SIN-05) |
| TIP-08 Acentuação PT-BR | Corpus §7.1–7.2 + E2 (zero tolerância) | Fonte nova/de época exige nova folha de prova |
| TIP-09 Textura/vídeo na letra | Fase 5a + E9, frame exato | Contraste julgado por cena/material real |
| TIP-10 Máscara/deformação × contraforma | Fase 5b–c + E10, limite por fonte/palavra | Faixa segura não vira preset universal |
| TIP-11 Borda/antialiasing | Fase 5d + E10, tamanho final em movimento | Recompressão de plataforma fora do alcance da prova |
| TIP-12 Legibilidade em animação | Fases 3/7/8: repouso medido + leitura | Aprovação formal depende do limiar L3 não definido |
| TIP-13 Fonte ausente/licença | Fase 0/6 + E7, falha injetada | Cada fonte/biblioteca nova exige registro próprio |
| TIP-14 Display/manuscrita/features | Fase 1/5 + E11, palavra inteira × glifo | Vale para a fonte candidata nomeada |

Testes da matriz cobertos por esta especificação: **T-TIP-01 a T-TIP-14**
(T-TIP-12 parcialmente, até existir limiar L3) e os elementos tipográficos das
**cenas-padrão 1 e 2**.

## 13. Próxima decisão habilitada

Com o relatório deste experimento, Angelo pode decidir, com evidência e não por
promessa de biblioteca:

1. **Qual caminho é a fonte de verdade tipográfica** do motor (e quais ficam
   restritos/proibidos para stagger por glifo) — decisão que destrava a
   arquitetura sem risco de reconstruir o núcleo depois.
2. **Se fonte variável entra como capacidade do núcleo** (e com qual fonte/
   licença) ou fica como efeito restrito a palavra-herói.
3. **Quais efeitos de representação** (preenchimento, máscara, deformação,
   perspectiva) nascem aprovados, com limites documentados por fonte/palavra —
   sem presets.
4. **Onde o custo medido** (tempo/frame, memória) pede pré-render, fila ou GPU,
   sabendo que custo não elimina funcionalidade.

Sem este experimento aprovado, fechar arquitetura, prometer efeito em cena ou
escolher fonte display seria decidir no escuro justamente no critério que a
Etapa 1 apontou como o que mais elimina candidatos (TEC §1.3).

---

# Experimento 3 — Composição audiovisual e efeitos

**Etapa 2 do motor de criação e renderização de vídeos musicais — frente de
especificação.**
**Estado: somente planejamento/documentação. Nenhum código, protótipo,
instalação, benchmark ou modificação de projeto foi feito nesta frente.**
Este documento especifica um experimento futuro; ele não afirma que qualquer
efeito já funciona, já foi medido ou já foi aprovado visualmente.

## 0. Decisões que governam este experimento

Decisões aprovadas por Angelo e tomadas como premissa, sem reabertura aqui:

1. **Ambiente inicial: a VM atual.** GPU é possível depois, se um resultado
   deste experimento mostrar que ela é necessária para um uso concreto.
2. **Liberdade criativa máxima acima de velocidade.** Tempo de render é
   medido, reportado e comparado, mas não é, sozinho, critério para eliminar
   um recurso nem para reprovar uma qualidade visual superior. Um caminho
   lento pode ser aprovado se o custo for conhecido, reproduzível e aceito
   por Angelo para aquele uso.
3. **Sem conjuntos fechados de efeitos.** O vocabulário é aberto: efeito novo
   deve poder entrar como peça nova combinável, sem reescrever a cena nem
   obrigar o uso de uma receita pronta. Receitas nomeadas, quando existirem,
   são apenas ponto de partida editável parâmetro a parâmetro.
4. **Saída de referência: 1080×1920, 30 fps.** Resolução e fps são parâmetros
   registrados do experimento; a aprovação principal é nesta saída.
5. **Limitação de hardware não elimina funcionalidade.** Se um efeito não
   couber num caminho, ele muda de lugar (composição → pré-render →
   preparação de asset), de resolução de trabalho, de envelope temporal ou
   de backend (CPU → híbrido → GPU futura) — não sai do vocabulário.

Consequência direta para a leitura dos resultados: este experimento não
procura "o efeito mais rápido". Procura saber, para cada família e para cada
combinação, **o que é possível, com que qualidade, a que custo medido, com
que reprodutibilidade e por qual estratégia** — para Angelo decidir onde
vale pagar tempo, memória, preparação ou, eventualmente, GPU.

### 0.1 Fontes desta especificação

Lidos integralmente ou nas seções indicadas, na pasta `investigacao/`:

- `CATALOGO_EFEITOS_VISUAIS.md` — famílias de efeito, custo qualitativo
  relativo (B/M/A/MA), dificuldade, classificação
  (já existe / desenvolver / algoritmo próprio / depende de GPU para tempo
  real / pré-renderizável) e inventário local da Etapa 1 (§1).
- `ESTUDO_TECNOLOGIAS.md` — camadas do problema (modelo de cena/tempo,
  rasterização/composição, mídia, codificação), tecnologias candidatas e
  critérios de comparação.
- `ANALISE_DESEMPENHO_E_RENDERIZACAO.md` — conta de área (1080×1920 =
  2.073.600 px; ≈8,3 MB/frame RGBA8; ≈33 MB/frame float), CPU honesta × GPU
  emulada, determinismo offline e prévia × final com o mesmo modelo.
- `MATRIZ-CONSOLIDADA-DE-RISCOS-E-PLANO-DE-VALIDACAO.md` — riscos COM-01 a
  COM-12, MID-01 a MID-18 e REN-01 a REN-15; testes T-COM, T-MID e T-REN
  correspondentes; cenas-padrão 3, 4, 5, 6 e 7; estratégia para efeitos
  pesados (composição × pré-render × preparação externa); critérios de
  desempenho sem orçamento inventado.

Onde a matriz e o catálogo tratavam GPU como indisponível em definitivo ou
falavam em conjuntos fechados de uso, vale a decisão atual do §0: GPU é
ramo condicional futuro e o vocabulário é aberto. Onde os documentos da
Etapa 1 registram inventário da VM (FFmpeg 8.1.2 com filtros listados;
NumPy/Pillow/SciPy presentes; OpenCV, rembg, MediaPipe, ONNX Runtime e
modelos ausentes; navegador não localizado numa checagem e dado como
disponível em outra), este experimento trata tudo como **a revalidar na
abertura da execução** (Fase 0, §9.1) — inventário antigo não é premissa.

### 0.2 Regra de limiares

Nenhuma meta numérica de tempo, memória ou qualidade é herdada nem inventada
nesta especificação. Todo número que funcione como limiar aparece marcado
**[PROPOSTA — aprovar antes de executar]** e só vira critério depois de
aprovado e registrado no protocolo da execução. Diferem disso os critérios
de **correção** (frame errado silencioso, cache velho, vazamento fora da
máscara, divergência sob o mesmo manifesto): nesses, "zero ocorrências" não
é meta de desempenho, é definição de resultado correto, herdada dos testes
T-COM/T-MID/T-REN da matriz.

## 1. Objetivo

Provar — ou refutar, com evidência atribuível — que o motor consegue compor
**material real** (fotografias, vídeos, texturas, recortes com alpha) em
múltiplas camadas e aplicar sobre ele um vocabulário aberto de efeitos
combináveis com parâmetros independentes, a 1080×1920 e 30 fps, sem destruir
o visual: borda limpa, cor consistente, profundidade/oclusão coerentes,
letra legível quando ela é protagonista e resultado reproduzível frame a
frame.

O objetivo se decompõe em cinco perguntas, nesta ordem:

1. **Composição básica é correta?** Camadas, ordem de desenho, transform
   herdado, máscaras, alpha/transparência, blend modes e vídeo preenchendo
   texto/forma produzem exatamente a imagem pedida, sem franja, vazamento ou
   ordem ambígua?
2. **Cada família de efeito é controlável?** Glow/bloom, blur (espacial,
   direcional, temporal), displacement e distorções, partículas, iluminação
   (sombra, especular, feixes, relighting aproximado), perspectiva,
   sombras, oclusão e profundidade/parallax respondem aos seus parâmetros
   de forma previsível, animável e sem artefato dominante?
3. **Combinações se sustentam?** Ao empilhar efeitos em matriz progressiva
   (§7), o resultado continua dirigível — mudar um parâmetro muda só o que
   ele governa — ou a interação entre efeitos torna o conjunto imprevisível,
   ilegível ou inviável sem explicação?
4. **Qual estratégia paga cada efeito?** Para o mesmo resultado visual
   alvo, quanto custam, separadamente, preparação, processamento,
   captura (quando houver navegador) e codificação em cada estratégia:
   CPU direta, GPU emulada na VM, GPU real futura (ramo condicional),
   híbrido, pré-render/cache, processamento por região (ROI) e resoluções
   intermediárias reduzidas?
5. **O vocabulário é realmente aberto?** Um efeito novo, não previsto nesta
   especificação e revelado só na execução (§7.5), entra como peça nova
   combinável sem reescrever cena, núcleo ou efeitos existentes?

Fora do objetivo: escolher arquitetura definitiva, fechar biblioteca,
produzir um edit publicável, validar sincronia musical fina de onset
(frente própria; aqui o sinal musical entra como entrada dada) e validar
tipografia avançada em si (frente própria; aqui a letra entra como máscara,
material e critério de legibilidade sob efeito).

## 2. Hipóteses

Hipóteses falsificáveis; cada uma indica o que a derruba. "Derrubar" não
elimina o recurso (§0.5): muda a estratégia recomendada para ele.

- **H1 — Composição por camadas com máscara e alpha premultiplicado
  padronizado é correta e barata em CPU.** Derruba: franja/halo mensurável
  sobre fundos extremos, vazamento fora da máscara ou ordem de desenho
  ambígua mesmo com a convenção declarada (COM-01, COM-07, MID-05).
- **H2 — Efeitos de luz e blur em resolução intermediária (1/2, 1/4)
  preservam o visual aprovado a custo aproximadamente proporcional à
  área.** Derruba: diferença visual acima da tolerância aprovada já em 1/2,
  ou custo que não cai com a área por dominância de outra etapa (REN-06).
- **H3 — Displacement com mapa suave em meia resolução e margem de borda
  declarada entrega líquido/refração/distorção dirigíveis sem smear
  dominante.** Derruba: esticamento de borda ou rasgo visível na amplitude
  mínima que o efeito pede (REN-07, MID-12).
- **H4 — A interação entre efeitos é governável por ordem canônica por
  família, sem perder liberdade de parâmetro.** Derruba: pares/triplas em
  que nenhuma ordem testada satisfaz ao mesmo tempo máscara, material e
  brilho, ou em que mudar um parâmetro altera camadas não relacionadas
  (COM-05, COM-12).
- **H5 — Parallax por camadas com profundidade declarada sustenta a
  ilusão sem buraco; 2.5D com depth estimado só sustenta amplitude
  limitada.** Derruba: buraco, halo ou erro de borda no movimento-alvo
  mesmo em camadas manuais (COM-09, MID-09, MID-17).
- **H6 — Pré-render/cache e preparação externa amortizam o efeito pesado
  sem perder editabilidade, desde que a chave de cache e a receita de
  preparação sejam completas.** Derruba: qualquer resultado velho
  silencioso em mutação de entrada, ou ajuste comum que obrigue a refazer
  a preparação inteira (REN-09, MID-15).
- **H7 — ROI com margem derivada dos parâmetros iguala o quadro inteiro
  com ganho de tempo registrado.** Derruba: nenhuma margem testada iguala
  a referência, ou a margem necessária consome o ganho (REN-08).
- **H8 — Na VM sem GPU, shader emulado (SwiftShader/ANGLE) não vence CPU
  direta em cadeia de passes full-res; pode ser competitivo em passe
  único.** Derruba: medição contrária, com qualidade equivalente e backend
  registrado (REN-01 a REN-04). Se H8 se confirmar e ainda assim houver
  efeito que só a forma shader entrega na qualidade pedida, o ramo GPU
  real (§8) é acionado como decisão, não como eliminação.
- **H9 — Um efeito não previsto entra como peça nova reutilizando
  máscara, sinal, cache e ordem canônica existentes, sem tocar nas cenas
  já aprovadas.** Derruba: necessidade de reescrever cena/núcleo, quebrar
  determinismo ou duplicar infraestrutura para o efeito existir (§7.5).
- **H10 — Prévia em perfil reduzido, do mesmo modelo, prevê o julgamento
  do final no que importa (movimento, sincronia, hierarquia), ainda que
  não preveja acabamento fino.** Derruba: decisão de aprovação que mudaria
  entre prévia e final nos mesmos tempos (REN-12).

## 3. Escopo de composição com elementos reais

### 3.1 Materiais e camadas

A cena de teste compõe, em combinações declaradas por fase (§9):

- **Fotografias** em tela cheia, reenquadradas para o vertical, como fundo,
  como recorte e como textura dentro de forma/letra; foto boa e foto-limite
  do acervo (resolução/orientação/nitidez registradas em ficha, MID-01).
- **Vídeos** em tela cheia, dentro de forma e dentro de palavra; vídeo
  calmo e vídeo com movimento rápido/oclusão; CFR e, se existir no acervo,
  VFR; frame exato endereçável por tempo/índice (MID-02).
- **Múltiplas camadas** com grupos aninhados, transform herdado
  (posição, escala x/y, rotação, âncora/pivô), ordem de desenho explícita
  entre irmãos e câmera virtual (pan/zoom) sobre o conjunto (COM-01).
- **Recortes com alpha** de pessoa/objeto (foto e vídeo), incluindo casos
  difíceis: cabelo, roupa clara e escura, instrumento, transparência/véu,
  fundo parecido com o sujeito (MID-05 a MID-07).
- **Texturas** (papel, grão, halftone, tecido) maiores que o quadro,
  ladrilháveis e procedurais, em pan/zoom (MID-04).
- **Letra como elemento de composição**: palavra protagonista com
  preenchimento, contorno, sombra e glow; palavra atrás do artista
  (oclusão); palavra em perspectiva limitada (COM-06, COM-09, MID-10,
  MID-17). Shaping e sincronia fina são entrada dada, não objeto aqui.

### 3.2 Máscaras, alpha e transparência

- Máscara como cidadã de primeira classe: toda camada pode ter máscara
  (forma vetorial, gradiente, luminância/croma, segmentação, manual com
  keyframes), com feather animável, contração/expansão e morfologia de
  limpeza declaradas (catálogo §15).
- **Alpha premultiplicado padronizado em toda fronteira** (preparação,
  composição, passe de efeito, captura, codificação), declarado no
  manifesto; a variante não premultiplicada só entra como controle para
  demonstrar a franja, nunca como caminho aprovado (COM-07, MID-05).
- Descontaminação de cor de borda como etapa nomeada da preparação do
  recorte, separando erro de máscara de erro de alpha no julgamento.
- Máscara temporal (rotoscopia) com tratamento de consistência declarado:
  bruta × suavizada temporalmente × manual interpolada; flicker e atraso
  medidos, não só julgados (COM-10, MID-07).
- Compartilhamento de máscara/textura entre consumidores com parâmetros
  distintos, sem contaminação cruzada (COM-04).

### 3.3 Vídeo preenchendo texto ou forma

- Máscara de palavra reutilizada enquanto a palavra vive; vídeo/textura
  interna com transform próprio (escala, posição, tempo/offset) independente
  do transform da palavra (MID-10, COM-12).
- Ordem canônica a validar: fundo composto → máscara → material interno →
  efeito sobre o conjunto → contorno/sombra/glow (COM-12).
- Variantes: com e sem contorno de silhueta; fundo claro e escuro; palavra
  curta e longa; vídeo interno calmo e agitado; resolução interna cheia e
  reduzida.
- Critério central: legibilidade em tamanho de celular, em movimento, por
  quem não conhece a letra, após codificação final (T-MID-10) — técnica que
  funciona com palavra ilegível reprova neste uso.

### 3.4 Blend modes e cor

- Modos declarados por uso (screen, addition/lighter, multiply, overlay,
  soft-light, difference e os que a cena pedir), cada um com o lugar onde
  acontece registrado (FFmpeg × Canvas × shader × NumPy), porque modo de
  mesmo nome pode divergir entre backends (COM-11).
- Espaço de trabalho declarado por camada/passe: sRGB 8-bit como base e
  linear float onde a soma de luz pedir, com custo de memória/tempo medido
  na comparação — não decidido por gosto sem número (COM-08, MID-11).
- Conversão de cor uma única vez, num lugar só: foto (sRGB/ICC), vídeo
  (YUV, matriz, faixa limitada/cheia), recorte e letra com espaço/faixa
  registrados na ficha do asset (MID-11).
- Cartela de referência (pele, preto, branco, saturado, gradiente)
  atravessando preparação → composição → efeito → codificação.

## 4. Famílias de efeito a especificar e testar

Para cada família: funcionamento esperado, parâmetros independentes
obrigatórios, artefatos que o teste deve revelar e lugar(es) onde pode ser
calculada — (i) composição frame a frame, (ii) pré-render/reuso,
(iii) preparação externa de asset, conforme a estratégia de efeitos pesados
da matriz. Parâmetro independente significa: animável por tempo, onset ou
envelope sem obrigar a mudar outro parâmetro, e com efeito localizável no
resultado (ver teste de independência, §7.4).

### 4.1 Blur e motion blur

- **Formas:** gaussiano/box separável; direcional (ângulo + raio); variável
  guiado por mapa (depth-of-field falso); preservador de borda
  (bilateral/smart); temporal (mistura de subframes, rastro com decaimento).
- **Parâmetros:** raio, ângulo/direção, mapa-guia e sua escala, resolução
  do passe (1, 1/2, 1/4), envelope temporal, região (ROI + margem).
- **Artefatos a revelar:** franja por alpha não premultiplicado, halo
  cortado por ROI, rastro que lê como eco em vez de motion blur, custo de
  supersampling temporal multiplicando a cena inteira.
- **Lugares:** (i) padrão; (ii) fundo borrado estático vira asset;
  (iii) variante pré-escalada do asset. Motion blur por fluxo óptico só
  entra se dependência for aprovada (§6.3); o fake direcional/temporal é o
  caminho base (catálogo §3).

### 4.2 Glow e bloom

- **Formas:** bloom por threshold de luminância com joelho suave → blur em
  pirâmide de resoluções reduzidas → soma screen/addition; glow de elemento
  a partir da máscara alpha, sem threshold; glow que pulsa com a batida
  (intensidade dirigida por sinal).
- **Parâmetros:** threshold, joelho, raio/escalas da pirâmide, intensidade,
  cor do glow, blend, resolução do passe, envelope/sinal.
- **Artefatos:** branco lavado/estourado em 8-bit, corte duro de threshold,
  halo cortado por ROI, glow nascendo de borda suja do recorte.
- **Lugares:** (i) em resolução reduzida é o padrão; (ii) glow estático de
  título/elemento vira asset, ou pré-renderiza-se a camada de luz e anima-se
  só a intensidade; (iii) alpha limpo preparado.

### 4.3 Displacement, distorções, líquido e refração

- **Formas:** displacement por mapa (ruído suave, gradiente, depth,
  heightmap/normais); distorções por fórmula (onda, lente, fisheye,
  redemoinho, pinça/inchaço); líquido fake (superfície ondulando,
  metaballs/goo); refração falsa (vidro/gota/lente com especular de borda);
  morph/transição líquida entre duas mídias com correspondência marcada.
- **Parâmetros:** escala/amplitude, mapa e sua suavização, resolução do
  mapa (cheia/meia), margem de borda da camada, modo de borda
  (smear/wrap/mirror/blank), fase/velocidade, envelope, pontos de
  correspondência (morph).
- **Artefatos:** smear sem margem, rasgo com mapa duro, refração de fundo
  ainda não composto, ghosting de morph sem direção, letra ilegível sob
  distorção (só impacto curto e intencional).
- **Lugares:** (i) passe de amostragem dirigível é o padrão; (ii) mapa
  animado em loop reutilizável; (iii) heightmap/normais, correspondência e
  depth preparados e revisados sobre a mídia específica. Solver de fluido
  não é exigido aqui; se a cena pedir fluido "de verdade", ele entra como
  pré-render (ii) ou sprite real preparado (iii), sem eliminar o fake
  dirigível (i) (matriz §5.1, §5.6).

### 4.4 Partículas

- **Formas:** poeira, faísca, confete, neve/chuva, estrela; emissor livre,
  emissor preso a elemento/letra e emissor disparado por onset/batida;
  chuva/neve também por textura rolando com displacement, como controle
  barato.
- **Parâmetros:** contagem, tamanho e variação, vida, velocidade,
  aceleração (gravidade/vento/turbulência), rotação, cor/alpha, blend
  (aditivo para luz), profundidade falsa (escala/alpha/blur por camada),
  seed por identidade.
- **Artefatos:** sprite colado na lente (sem profundidade), custo de
  fill-rate com sprite grande, aleatoriedade que muda com a ordem de
  render, loop de ambiente reconhecível.
- **Lugares:** (i) sistema na composição reagindo à música é o padrão;
  (ii) loop de ambiente contínuo; (iii) sprites preparados em poucos
  tamanhos/rotações e blurs.

### 4.5 Iluminação, sombras e feixes de luz

Família menos demonstrada nos documentos da Etapa 1 (matriz §5.7) e por
isso especificada com mais cuidado aqui, sem prometer relighting físico:

- **Formas:** sombra projetada de recorte (deslocamento, blur, opacidade,
  cor); sombra de contato sobre o fundo específico; luz de cenário
  (janela/feixe estático com intensidade animável); especular falso em
  refração/superfície; vinheta; grade de unificação (paleta, grão, luz
  comum); god rays por sprite de cone e por blur radial sobre máscara de
  oclusão; relighting aproximado guiado por depth/normais, como variante
  exploratória declarada.
- **Parâmetros:** direção/ângulo da luz, distância e suavidade da sombra,
  intensidade e cor da luz, posição da fonte (feixes), nº de amostras e
  resolução do passe radial, máscara de oclusão, envelope/sinal.
- **Artefatos:** sombra que contradiz a profundidade declarada, feixe sem
  oclusão lendo como zoom blur brilhante, banding por amostras de menos,
  colagem que não pertence ao mesmo mundo (luz/grão/nitidez incompatíveis,
  MID-13).
- **Lugares:** (i) sombra/blend/vinheta animáveis e blur radial em
  resolução reduzida; (ii) luz de cenário e feixe decorativo como camada
  reutilizável; (iii) máscara de oclusão, normal/depth e sombra de contato
  preparados e revisados.

### 4.6 Perspectiva, profundidade, parallax e oclusão

- **Formas:** homografia de plano (foto/texto em parede, chão, capa,
  tela) com quatro cantos livres e animáveis; parallax por camadas com
  fator de velocidade por profundidade declarada; 2.5D com depth (manual
  por camada, gradiente simples e, só se aprovado, depth estimado por
  modelo) alimentando deslocamento, DOF falso e névoa por distância;
  oclusão com palavra atrás do artista/objeto e transição por elemento em
  primeiro plano; retrato-janela (silhueta como máscara de lugar).
- **Parâmetros:** cantos/inclinação, fator de parallax por camada,
  amplitude de câmera, mapa de profundidade e sua origem, faixa de
  profundidade recortada, ordem de profundidade declarada, margem de
  preenchimento onde o fundo estava ocluído.
- **Artefatos:** borrão ao ampliar região pequena, letra ilegível em
  perspectiva forte, buraco de desoclusão, halo de DOF falso, letra vazando
  sobre o corpo, sombra incoerente com a ordem declarada.
- **Lugares:** (i) transform e parallax por camadas; (ii) depth/máscara por
  asset cacheados; (iii) depth manual, máscara revisada e preenchimento de
  fundo preparados. Aprovação em foto não transfere para vídeo; registrar
  separado (MID-17).

### 4.7 Acabamento e tempero

- **Formas:** grain de filme (monocromático, grão > 1 px, mais visível nos
  meios-tons), ruído procedural (Perlin/fBm) como textura e como mapa,
  aberração cromática constante e radial, glitch pontual com seed e
  envelope (faixas, canais, pixelização), reflexo em superfície plana com
  fade e ondulação, LUT/grade final.
- **Parâmetros:** intensidade, tamanho de grão, seed, deslocamento por
  canal e seu perfil radial, envelope de impacto, opacidade/fade do
  reflexo.
- **Artefatos:** grain que some ou vira custo de bitrate após codificação da
  plataforma, ruído colorido lendo como TV fora do ar, aberração constante
  lendo como erro de registro, glitch contínuo destruindo a leitura.
- **Lugares:** (i) passe final barato; (ii) loop curto de grain/ruído
  reutilizável; (iii) textura preparada. Efeito permanente sobre a letra
  que comprometa leitura está fora do uso aprovado, salvo impacto curto
  intencional e registrado.

### 4.8 Sinal musical como entrada de efeito

Onset, batida e envelope de áudio chegam como dados com tempo em segundos;
o experimento valida a **amostragem** desse sinal por frame e seu efeito
sobre parâmetros (intensidade de glow, disparo de partículas, pulso de
escala/tracking, envelope de glitch), não a qualidade da detecção musical.
Regra de amostragem declarada antes, igual em prévia e final, com erro
temporal medido em ms/frames contra impulsos em tempos conhecidos
(COM-03). Offset de cada mídia e de cada loop registrado como dado, nunca
ajustado "no olho" sem registro (MID-03).

## 5. Assets de teste e direitos

### 5.1 Conjunto mínimo de assets

Nenhum asset é baixado, gerado ou preparado nesta frente; a lista abaixo é
o que a execução deve reunir e fichar antes de compor. Cada asset entra com
ficha: identificador, origem, licença/direito de uso, dimensões reais,
orientação, espaço de cor/faixa, alpha presente ou não, uso máximo
permitido e receita de preparação quando houver derivado.

| Grupo | Conteúdo mínimo | Para provar |
|---|---|---|
| Foto boa | Retrato e cena com resolução de sobra para tela cheia vertical e zoom moderado | MID-01, cena 3 |
| Foto-limite | Foto antiga/pequena/orientação EXIF traiçoeira do acervo real | MID-01, MID-12 |
| Ilustração | Desenho/colagem fora da distribuição de foto | MID-06, MID-09 |
| Recortes | Pessoa com cabelo, roupa clara, roupa escura, instrumento, transparência/véu | MID-05 a MID-07, cena 6 |
| Vídeo calmo | Arquivo com movimento lento, CFR | MID-02, MID-10, cena 4 |
| Vídeo difícil | Movimento rápido, oclusão parcial, fundo parecido com o sujeito; VFR se existir | MID-02, MID-07, MID-08 |
| Vídeo sintético | Número de frame queimado na imagem, evento visual marcável | MID-02, MID-03, REN-05, REN-13 |
| Texturas | Papel, halftone, tecido, grão; uma maior que o quadro e uma ladrilhável | MID-04, MID-13 |
| Fundo gráfico | Papel/cenário claro e escuro, gradiente suave | COM-07, COM-08, MID-13 |
| Cartelas de controle | Cor (pele, preto, branco, saturado, gradiente), grade/linhas finas, borda alpha fina, marcador único por frame | COM-06 a COM-08, COM-11, MID-11, MID-12, REN-05 |
| Mapas | Displacement suave, heightmap/normais de gota/vidro, depth manual por camada, máscara de oclusão | REN-07, COM-09, §4.3, §4.5 |
| Sprites | Partícula em poucos tamanhos/rotações/blurs, feixe de luz, fumaça real com alpha se houver direito | §4.4, §4.5, matriz §5.1–§5.3 |
| Palavras | Palavra curta e longa com acento/cedilha, em repouso legível, fonte licenciada e registrada | MID-10, cena 5 |

### 5.2 Direitos e proveniência

- Material sem proveniência registrada não entra em cena aprovada nem em
  biblioteca reutilizável; pode, no máximo, entrar em teste interno
  descartável marcado como tal (MID-14).
- Ficha de direito registra: origem, licença, uso comercial permitido,
  plataformas, atribuição exigida e data da conferência. Critério jurídico
  é de Angelo/assessoria; o experimento só exige o registro completo e
  auditável (T-MID-14).
- Modelo de segmentação/depth, fonte e biblioteca seguem a mesma regra:
  licença conferida na fonte oficial antes de qualquer instalação ou uso
  (dependências, §6.3). Atenção registrada na Etapa 1: variantes de modelo
  de depth diferem de licença entre si; a ficha é por modelo e versão, não
  por família.

## 6. Tecnologias candidatas e dependências

Nenhuma tecnologia é escolhida aqui. O experimento compara caminhos onde a
comparação decide alguma coisa, e registra backend efetivo sempre — troca
silenciosa de backend reprova a medição, não o efeito (REN-03, REN-04).

### 6.1 Caminhos candidatos por camada

| Camada | Caminhos a comparar | Papel esperado / ressalva |
|---|---|---|
| Preparação de mídia | FFmpeg (decode, escala, conversão, frame por índice); libvips (variantes pré-escaladas, composição de imagem grande); Pillow/NumPy/SciPy (mapas, máscaras, álgebra de alpha) | Decode único, variante no tamanho de uso, receita registrada (REN-13, MID-15) |
| Composição 2D | Canvas 2D/SVG no navegador headless, se o navegador for confirmado na Fase 0; Skia/CanvasKit em superfície CPU; composição em grafo FFmpeg (`overlay`/`blend`/`maskedmerge`/`alphamerge`) | Qualidade de borda/blend e custo por passe decidem; FFmpeg é fraco como autor de cena, forte como compositor de mídia |
| Efeito por pixel | Filtros nativos FFmpeg (`gblur`, `displace`/`remap`, `rgbashift`, `noise`/`perlin`, `perspective`, `varblur`, `maskedmerge`); NumPy/SciPy vetorizado como "shader CPU"; SVG filters (`feGaussianBlur`, `feDisplacementMap`, `feTurbulence`) com custo declarado; shader WebGL/GLSL | `geq`/expressão por pixel e `feTurbulence` por frame full-res são caminho de exceção pré-renderizado, nunca padrão (catálogo §22, §24) |
| Cena 2D com filtros | PixiJS (sprites, máscaras, filtros combináveis, shader próprio) | Forte condicional: desenhado para GPU; na VM mede-se o custo emulado antes de qualquer promessa |
| Perspectiva/3D pontual | CSS 3D, FFmpeg `perspective`, warp próprio; Three.js com planos texturizados se a cena pedir câmera de verdade | Módulo pontual, não compositor principal sem justificativa 3D |
| Tempo/sinal | Timeline própria ou GSAP em modo busca determinística (`seek(t)` sobre timeline construída dos dados, sem relógio) | Callbacks com estado acumulado quebram determinismo; regra declarada antes |
| Codificação | FFmpeg, parâmetros fixos e registrados por perfil (codec, qualidade, fps, faixa de cor) | Tempo de codificação medido separado; grain/glitch julgados também após codificar |
| GPU real (ramo condicional) | WebGL/WebGPU com GPU, ou backend equivalente, atrás da mesma descrição de cena | Só entra por decisão após evidência de necessidade (§8.3); a cena não pode precisar ser reescrita para usá-lo |

### 6.2 Dependências de execução (a confirmar na Fase 0)

- Inventário somente-leitura da VM: executável e versão do navegador (a
  contradição documental da Etapa 1 precisa ser resolvida por fato),
  FFmpeg e filtros um a um, Python e pacotes, CPU/RAM disponíveis sob
  carga, espaço para cache e evidências (REN-01, REN-10).
- Contexto gráfico: criação de WebGL/WebGPU headless em modo padrão e com
  flags de software rendering documentadas, backend efetivo reportado,
  extensões e erros (T-REN-01, T-REN-03).
- Fontes da cena registradas com licença; ausência da fonte exata deve
  falhar alto, nunca trocar em silêncio.
- Condição da VM registrada em cada medição (carga concorrente, repetições),
  porque CPU compartilhada varia e número sem condição não é comparável.

### 6.3 Dependências que exigem decisão explícita antes de instalar

OpenCV (tracking, fluxo, GrabCut), segmentação por modelo (rembg/MediaPipe
ou equivalente), depth por modelo (variante com licença compatível),
ONNX Runtime e qualquer plugin/biblioteca nova. Para cada uma, antes de
instalar: necessidade demonstrada por um caso deste experimento, licença
conferida na fonte oficial, tamanho/custo de manutenção e alternativa sem
ela mantida no vocabulário (máscara manual/chroma, depth manual por camada,
tracking manual interpolado). **Esta especificação não autoriza instalação
alguma.**

### 6.4 Regras de determinismo que valem para todos os caminhos

Herdadas da análise de desempenho (§7.4) e tratadas como condição do
experimento, não como efeito a testar isolado:

1. Tempo é entrada: `render(t)`/`render(frame)`; proibido relógio de
   parede, animação com relógio próprio e vídeo "tocando" durante a captura.
2. Aleatoriedade semeada por identidade (seed + id do elemento + frame),
   nunca por sequência de chamadas — render paralelo e retomável.
3. Estado é função dos dados: simulação/partícula calculável em `t` ou
   reproduzível deterministicamente desde o início da cena.
4. Assets resolvidos antes do frame: fonte carregada, imagem decodificada,
   frame de vídeo exato buscado; frame capturado antes disso é erro, e
   deve ser detectado como erro.
5. Qualquer frame renderizável sozinho, fora de ordem e em paralelo, com o
   mesmo resultado.
6. Manifesto de render por execução: versões, flags, backend efetivo,
   fontes, seeds, parâmetros, perfil de qualidade e estado do cache.

## 7. Matriz de combinações progressivas

Efeito isolado bonito não prova vocabulário combinável. A matriz abaixo
sobe em degraus, e cada degrau só é julgado com o anterior registrado.
Em todos os degraus: mesma cena-base declarada, mesmos assets, mesmos
tempos `t`, um fator variado por vez, referência de comparação declarada
antes de executar.

### 7.1 Degrau 0 — Base sem efeito

Colagem limpa: fundo foto/vídeo, recorte com alpha, textura, palavra em
repouso, ordem de desenho e transform herdado conferidos contra posições
esperadas calculadas à mão (T-COM-01). É a referência visual e de custo de
todos os degraus seguintes. Se a base já tem franja, cor lavada ou ordem
ambígua, nenhum efeito é julgado até a base passar.

### 7.2 Degrau 1 — Famílias isoladas

Cada família do §4 sozinha sobre a base, em varredura de parâmetro
principal (fraco → alvo → um degrau além do alvo, para expor o limite) e,
quando aplicável, de resolução de passe (1, 1/2, 1/4) e de ROI/margem.
Saída por família: faixa útil de parâmetro, artefato que aparece primeiro,
custo por configuração e lugar recomendado (i/ii/iii).

### 7.3 Degrau 2 — Pares nas duas ordens

Pares que a prática combina, cada um nas duas ordens, mesmos parâmetros:

| Par | O que a ordem decide |
|---|---|
| Máscara × blur | Borda suave da máscara × franja do recorte borrado |
| Displacement × glow | Glow deslocado junto × glow estável sobre forma que ondula |
| Preenchimento de vídeo × contorno/sombra/glow | Silhueta legível × brilho comendo a letra |
| Refração × fundo composto | Refratar fundo final × refratar fundo incompleto |
| Blend de luz × grade/grain final | Luz integrada × grain colando a colagem |
| Parallax/oclusão × sombra | Sombra coerente × sombra contradizendo a profundidade |
| Perspectiva × displacement | Plano inclinado ondulando × ondulação projetada |
| Partículas × bloom | Faísca com halo × bloom lavando a partícula |
| Depth/DOF × máscara temporal | Halo de DOF × flicker de borda somados |
| Glitch/aberration × letra | Impacto pontual × legibilidade destruída |

Saída: ordem canônica proposta por família, com justificativa visual e de
custo registrada (T-COM-05, T-COM-12). Ordem canônica é regra de partida
editável, não proibição: desviar dela deve ser possível e o desvio,
registrado na cena.

### 7.4 Degrau 3 — Triplas e independência de parâmetro

Triplas representativas do uso real, por exemplo: vídeo dentro da palavra
+ glow + grain; recorte ocluindo palavra + sombra + parallax; displacement
líquido + refração + feixe com oclusão; partículas por onset + bloom +
aberração de impacto.

Sobre cada tripla, o **teste de independência**: variar um parâmetro por
vez (intensidade, raio, escala, seed, envelope, blend, resolução de passe)
mantendo todos os outros, e verificar que (a) só o aspecto governado muda,
(b) máscara, preenchimento, sincronia e camadas não relacionadas não se
alteram, (c) voltar o parâmetro ao valor anterior devolve exatamente o
frame anterior (hash), e (d) animar o parâmetro por sinal não desloca o
efeito em relação ao onset além da regra de amostragem declarada.

### 7.5 Degrau 4 — Pilha completa e cenas-padrão 3 a 7

Pilha completa do vocabulário sobre a cena complexa, com um efeito pesado
trocado por vez em variantes (bloom, feixes com oclusão, partículas,
displacement líquido, fumaça fake) para custo e defeito ficarem
atribuíveis, e depois todos juntos. É aqui que entram as cenas-padrão da
matriz, como corpus de julgamento e regressão:

| Cena | Conteúdo mínimo neste experimento | Prova principalmente |
|---|---|---|
| 3 — Fotografia | Foto em tela cheia reenquadrada; mesma foto como recorte sobre papel/textura; parallax leve; palavra em repouso; grain/grade de unificação; variante com depth e DOF falso | MID-01, MID-04 a MID-06, MID-09, MID-11 a MID-13 |
| 4 — Vídeo | Vídeo em tela cheia; mesmo vídeo em forma e em palavra; rotoscopia curta sobre fundo gráfico; loop/trecho alinhado a onsets; grain sobre vídeo; transição por oclusão | MID-02, MID-03, MID-07, MID-10, MID-11 |
| 5 — Efeitos combinados | Fundo foto/vídeo; palavra com preenchimento, contorno, sombra/glow; displacement/refração fora da letra; blur/bloom reduzidos; máscara animada; blend de luz; grain final; parâmetros animados independentemente e ao menos um por sinal | COM-03, COM-05, COM-07, COM-08, COM-11, COM-12, REN-06 a REN-09, REN-12 |
| 6 — Oclusão | Palavra grande atrás do artista; elemento em primeiro plano escondendo troca de fundo; retrato-janela; sombra de contato coerente | MID-05 a MID-07, MID-13, MID-17, COM-09 |
| 7 — Complexa | Fundo com parallax/depth, artista com oclusão, colagem de objetos/texturas, palavra com efeito dentro, um efeito pesado por variante e todos juntos, grain e grade comuns, grupos aninhados, textura/máscara compartilhadas, partículas, câmera virtual | COM-01 a COM-12, MID-16, REN-05, REN-09 a REN-15 |

Variações obrigatórias herdadas da matriz: foto boa × foto-limite; fundo
claro × escuro; com × sem unificação; vídeo calmo × movimento rápido;
palavra curta × longa; artista parado × em movimento; oclusão leve ×
pesada; prévia × final lado a lado; serial × paralelo × retomado com hash
comparado.

### 7.6 Degrau 5 — Efeito novo, não previsto (extensibilidade)

Teste que separa vocabulário aberto de catálogo fechado:

- **Procedimento:** encerrados os degraus 0–4, Angelo (ou quem ele designar
  sem participar da construção) revela um efeito **não descrito** nesta
  especificação nem no catálogo da Etapa 1, formulado como intenção visual
  sobre material real — por exemplo, em espírito, "a letra molha o papel
  onde encosta e a mancha seca com a batida" ou "o reflexo no chão vira
  janela para outro vídeo quando a palavra entra". Os exemplos são só de
  espírito; o efeito real fica selado até a execução para não ser
  pré-construído disfarçado.
- **Regras:** o efeito deve entrar como peça nova combinável reutilizando
  máscara, sinal, cache, ordem canônica e manifesto existentes; pode usar
  qualquer estratégia do §8; não pode exigir reescrever cenas dos degraus
  anteriores, quebrar determinismo nem duplicar infraestrutura de
  composição. Tempo de implementação e o que precisou ser tocado são
  registrados como resultado, sem meta inventada.
- **Julgamento:** efeito entregue e combinável com ao menos duas famílias
  existentes (ex.: com máscara e com sinal, ou com displacement e com
  grain), parâmetros independentes animáveis, frame reproduzível fora de
  ordem e cenas anteriores bit a bit intactas sob o mesmo manifesto.
  Precisar reescrever núcleo/cena reprova a extensibilidade na forma
  testada — e a correção é redesenhar o ponto de extensão, não fechar o
  vocabulário.

## 8. Estratégias comparadas e decomposição de tempos

### 8.1 Estratégias

A mesma cena-alvo (degrau 4 / cena 5 e cena 7) é executada, quando o
caminho existir, por cada estratégia aplicável. Comparação só vale com
resultado visual alvo equivalente ou diferença visual medida e julgada;
comparar tempo de resultados diferentes sem registrar a diferença é
medição inválida.

| Estratégia | O que muda | Ganha | Paga / risco que o teste expõe |
|---|---|---|---|
| CPU direta full-res | Todo passe a 1080×1920 em CPU (FFmpeg/NumPy/Skia CPU/Canvas 2D) | Referência honesta de qualidade e custo; sem dependência de contexto gráfico | Passes × área; memória float; tempo total |
| GPU emulada na VM | Shader WebGL/WebGPU via SwiftShader/ANGLE, se o contexto existir | Mesma linguagem do futuro com GPU | Tradução de API, JIT, cópias de textura, leitura de volta; pode perder para CPU direta (H8) |
| GPU real (condicional) | Mesmo grafo de cena em máquina/backend com GPU, por decisão posterior | Passe shader barato de verdade; contagem de partículas/amostras maior | Dependência de hardware; divergência visual entre backends a tabelar (REN-04) |
| Híbrido | Preparação e pós em FFmpeg/NumPy, composição em navegador/Skia, ou o inverso, com fronteiras declaradas | Cada etapa no caminho mais forte | Cópia/transferência entre etapas; blend/cor divergentes entre lugares (COM-11) |
| Pré-render/cache | Efeito calculado uma vez (loop, mapa, máscara, camada de luz, depth) e reutilizado, chave completa e versionada | Custo amortizado; prévia rápida | Invalidação, repetição de loop, editabilidade (REN-09, MID-15) |
| Preparação externa | Segmentação, depth, tracking, limpeza de borda, normalização de vídeo/cor antes da composição, com revisão | Erro caro revisado por humano; composição leve e determinística | Etapa por asset; refazer quando a entrada muda |
| ROI/regiões | Processar só a caixa do elemento + margem derivada dos parâmetros | Área processada muito menor em efeito local | Halo cortado, emenda, margem insuficiente (REN-08) |
| Resoluções intermediárias | Blur/glow/feixe/mapa/vídeo interno em 1/2, 1/4 ou escala declarada, ampliando ao compor | Custo ~ proporcional à área do passe | Diferença visual, banding, borda mole (REN-06, REN-07) |
| Envelope temporal | Efeito caro só nos frames de impacto; fora deles, desligado ou reduzido | Custo concentrado onde o olho está | Transição liga/desliga visível; amostragem de sinal (COM-03) |
| Paralelismo por fatias | Frames em processos paralelos, fora de ordem, retomável | Tempo de parede menor se houver núcleo e memória | Contenção, swap, estado oculto quebrando igualdade (REN-10, REN-11) |

### 8.2 Decomposição obrigatória de tempos

Nenhum resultado reporta só "tempo total". Cada execução registra,
separadamente, em segundos e por frame quando aplicável (mediana e
dispersão, nunca média única escondendo frame caro):

1. **Preparação** — decode, pré-escala/variantes, conversão de cor,
   segmentação/depth/tracking, geração de mapa/máscara/loop, upload de
   textura; por asset e amortizada por reuso, com cache frio e quente.
2. **Processamento** — composição e passes de efeito, por passe quando o
   caminho permitir instrumentar; nº de passes, área e resolução de cada
   um registrados.
3. **Captura** — leitura do frame do navegador/buffer para o pipeline,
   quando houver navegador; zero e declarado como não aplicável nos
   caminhos sem captura. Frame preto/limpo/atrasado contado aqui (REN-05).
4. **Codificação** — encode e mux finais nos parâmetros fixos do perfil,
   incluindo custo de grain/glitch sobre o bitrate/tempo.
5. **IO e espera** — leitura/escrita de cache e evidências, quando
   relevante, sem escondê-lo dentro do processamento.

E ainda: tempo até a primeira prévia útil, tempo de prévia por frame,
tempo total extrapolado para a duração de referência declarada no
protocolo (extrapolação rotulada como extrapolação, não medição) e tempo
de iteração ao mudar um parâmetro comum (o que precisa ser refeito).

### 8.3 Quando o ramo GPU é acionado

GPU real não é premissa nem eliminação: é decisão posterior a este
experimento, acionada se e somente se houver evidência de que (a) um efeito
ou combinação aprovados visualmente só se sustentam na forma shader com
amostras/contagem que a CPU da VM entrega a custo que Angelo julgar
inaceitável para o uso, ou (b) a divergência/custo do caminho emulado
inviabiliza o vocabulário aberto. O experimento entrega, para essa decisão:
custo medido por estratégia, qualidade por estratégia e o que mudaria na
cena para trocar de backend (idealmente nada — H9 e separação
modelo × rasterizador).

## 9. Procedimento

### 9.1 Fase 0 — Portão de abertura (sem compor nada)

1. Inventário da VM e do contexto gráfico (§6.2); resolver por fato a
   contradição sobre o navegador.
2. Fichas de asset e direitos completas (§5); asset sem ficha fica fora
   das cenas aprovadas.
3. Protocolo registrado antes de executar: cenas, tempos `t`, parâmetros,
   referências de comparação, tolerâncias visuais propostas e aprovadas,
   nº de repetições, perfis de qualidade (prévia/final), parâmetros de
   codificação e condição da VM. Tolerância definida depois de ver o
   resultado não vale como critério.
4. Decisões de dependência (§6.3) tomadas ou explicitamente adiadas, com a
   alternativa sem dependência mantida no desenho do teste.

**Parada:** sem inventário, sem ficha de direitos ou sem tolerâncias
registradas, o experimento não começa — número produzido sem isso não é
comparável nem aprovável.

### 9.2 Fases de execução

| Fase | Conteúdo | Testes da matriz incorporados |
|---|---|---|
| 1 — Base | Degrau 0; alpha sobre fundos extremos; blend em cartela; cor ponta a ponta; frame exato de vídeo | T-COM-01, T-COM-07, T-COM-11, T-MID-01, T-MID-02, T-MID-05, T-MID-11, T-REN-05, T-REN-13 |
| 2 — Isolados | Degrau 1 por família, varredura de parâmetro/resolução/ROI | T-REN-06, T-REN-07, T-REN-08, T-COM-06, T-COM-08, T-MID-04, T-MID-09, T-MID-12 |
| 3 — Pares e triplas | Degraus 2 e 3; ordem canônica; independência de parâmetro; sinal amostrado | T-COM-02 a T-COM-05, T-COM-12, T-MID-03, T-MID-10, T-MID-18 |
| 4 — Cenas-padrão | Degrau 4; cenas 3, 4, 5, 6 e 7 com variações obrigatórias; prancha julgada por Angelo antes de render longo | T-MID-06 a T-MID-08, T-MID-13, T-MID-16, T-MID-17, T-COM-09, T-COM-10 |
| 5 — Estratégias | Mesma cena-alvo por estratégia do §8.1; tempos decompostos (§8.2); cache frio/quente e mutações; serial/paralelo/fora de ordem/retomado | T-REN-01 a T-REN-04, T-REN-09 a T-REN-15, T-MID-15 |
| 6 — Efeito novo | Degrau 5 selado (§7.6), combinável com famílias existentes | Extensibilidade; regressão das cenas anteriores |
| 7 — Estabilidade | Sequência longa na cena 7; re-render idêntico sob mesmo manifesto; uma variável alterada por vez; falhas injetadas (asset ausente, fonte ausente, máscara corrompida) devem falhar alto | T-REN-14, determinismo (§6.4) |
| 8 — Julgamento | Prévia × final nos mesmos `t`; leitura da palavra sem conhecer a letra; prancha final e registro de decisão por família/estratégia | T-REN-12, T-MID-10, T-MID-13 |

Ordem é dependência, não burocracia: família isolada não é julgada sobre
base reprovada; combinação não é julgada antes dos pares; estratégia não é
comparada antes de existir cena-alvo aprovada visualmente; efeito novo só
depois do vocabulário conhecido estar estável, para a novidade ser de fato
nova.

### 9.3 Evidências a entregar por fase

Pacote único e auditável, sem depender de memória de quem executou:

- Manifesto de render de cada execução (§6.4.6) e protocolo da Fase 0.
- Frames de referência (golden) das cenas 3 a 7 nos tempos declarados,
  prancha de contato e recortes ampliados de borda/banding/smear/contato
  letra × corpo em 100%.
- Mapas de diferença contra a referência declarada (máxima/média por
  pixel) onde houver comparação numérica.
- Trechos em movimento em velocidade real e lenta para flicker, parallax,
  morph e legibilidade; julgamento em tamanho de celular registrado.
- Tabela de tempos decompostos (§8.2) com mediana/dispersão, repetições,
  estado de cache, backend efetivo e condição da VM; pico de memória e
  uso de CPU por configuração.
- Fichas de asset/direitos, receitas de preparação e chaves de cache.
- Folha de julgamento por família/combinação/estratégia: aprovado,
  aprovado com restrição de uso declarada, ou reprovado naquele caminho —
  com o defeito nomeado e a alternativa indicada (§11). Restrição de uso
  (ex.: "só em foto parada", "só impacto curto") é resultado legítimo;
  eliminação do recurso, não (§0.5).

## 10. Métricas

| Grupo | Métricas | Como reportar |
|---|---|---|
| Tempo | Preparação, processamento por passe, captura, codificação, IO (§8.2); s/frame de prévia e final; tempo até primeira prévia; tempo de iteração | Mediana e dispersão, repetições, cache frio/quente, backend e condição da VM |
| CPU | % por processo e total, núcleos efetivamente usados, contenção no paralelismo; CPU de decode/efeito/encode separadas quando possível | Por configuração de estratégia e grau de paralelismo |
| Memória | Pico de RSS por processo e total, swap, nº de buffers full-res simultâneos, tamanho e crescimento do cache | Por perfil 8-bit/float e paralelismo; falha de alocação contada |
| Qualidade visual | Diferença máxima/média vs. referência; franja/halo em px e por fundo; banding (degraus contáveis); smear de borda em px; área de buraco de desoclusão; vazamento fora da máscara em px; desvio de cor por etapa; aliasing/moiré julgado em movimento | Recorte ampliado + número quando houver; julgamento de Angelo registrado quando for gosto |
| Legibilidade | Leitura correta de primeira, sem conhecer a letra, em movimento e tamanho de celular; repouso legível antes da próxima palavra | Por palavra curta/longa, fundo claro/escuro, antes e depois de codificar |
| Temporal | Flicker de máscara (variação média/máxima de alpha na borda), atraso de máscara/sinal em frames/ms, offset e drift mídia × onset, frames duplicados/descartados/errados | Contagem e erro em frames; zero frame errado silencioso |
| Reprodutibilidade | Hash idêntico sob mesmo manifesto; divergência atribuída a variável registrada; igualdade serial/paralelo/fora de ordem/retomado/seletivo | Frames idênticos/divergentes por modo |
| Estabilidade | Sequência longa sem falha silenciosa; comportamento sob falha injetada; ponto de quebra ao escalar resolução/elementos/partículas | Erro explícito sim/não por injeção; curvas de escalabilidade |
| Editabilidade | O que precisa ser refeito ao mudar enquadramento/tempo/cor/palavra; tempo e etapas refeitas; o que o efeito novo precisou tocar | Por tipo de mudança; cena alterada sim/não |

Escalabilidade é medida como curva, não como ponto: variar um fator por vez
(resolução, duração/fps dentro do perfil, nº de camadas/máscaras/partículas,
amostras de feixe, raio de blur) e registrar onde tempo/memória quebram
(REN-15). Extrapolação além da varredura é hipótese rotulada.

## 11. Critérios de aprovação e reprovação

### 11.1 Aprovação por família e por combinação

Uma família/combinação aprova **num caminho e num uso declarados** quando,
ao mesmo tempo:

1. **Correção:** zero frame errado/preto/repetido silencioso; zero
   vazamento fora da máscara; zero resultado velho de cache em mutação;
   frame de vídeo exato sempre ou desvio conhecido e registrado.
2. **Visual:** defeito dominante ausente ou abaixo da tolerância aprovada
   na Fase 0 — franja, banding, smear, buraco, flicker e lavagem de cor
   julgados em recorte e em movimento, com Angelo como juiz final do que
   é gosto (colagem "mesmo mundo", legibilidade, intenção do morph).
3. **Controle:** parâmetros independentes conforme o teste do §7.4; ordem
   canônica registrada; sinal amostrado conforme a regra declarada, igual
   em prévia e final.
4. **Reprodutibilidade:** hash idêntico sob mesmo manifesto e entre modos
   de render; divergência só com variável registrada.
5. **Custo conhecido:** tempos decompostos, memória e CPU medidos e
   reportados. Custo alto **não reprova** por si (§0.2); custo desconhecido,
   não medido ou escondido em média única reprova a medição.

### 11.2 Reprovação — e o que ela significa

Reprova o **caminho/uso**, nunca o recurso em abstrato:

- Artefato acima da tolerância em todas as configurações testadas daquele
  caminho → tentar outro lugar (i/ii/iii), outra resolução de passe, ROI
  com margem maior, envelope mais curto ou backend diferente (§12).
- Legibilidade destruída no uso com letra protagonista → restringir o uso
  (fundo, impacto curto, forma grande ao lado da palavra sólida) e
  registrar a restrição; o efeito continua no vocabulário.
- Custo que Angelo julgar inaceitável para aquele uso, com qualidade
  aprovada → registrar como candidato a pré-render, preparação, envelope
  ou ramo GPU (§8.3), com o número que sustenta a decisão.
- Divergência entre backends sem explicação/registro, troca silenciosa de
  backend/fonte, falha silenciosa sob injeção → reprova a execução
  inteira até a observabilidade ser corrigida, porque contamina todas as
  outras medições.

### 11.3 Limiares propostos (não são metas até serem aprovados)

Para a Fase 0 aprovar, ajustar ou descartar — nenhum vale antes disso:

- **[PROPOSTA]** Diferença visual de passe reduzido/ROI vs. referência
  full-res: tolerância por família definida sobre recortes da cena 5,
  julgada lado a lado, em vez de um número único para tudo.
- **[PROPOSTA]** Offset mídia × onset corrigido a 0 e drift 0 dentro de
  ≤1 frame na duração de referência (herda a sugestão de T-MID-03, ainda
  por aprovar).
- **[PROPOSTA]** Repetições por medição suficientes para mediana e
  dispersão estáveis na condição registrada da VM; nº fixado no protocolo
  após a primeira fase, não antes de conhecer a variância.
- **[PROPOSTA]** Duração de referência para extrapolação de tempo total
  declarada por Angelo no protocolo (a referência documental de 40 s a
  30 fps = 1.200 frames é conta da Etapa 1, não formato aprovado).
- **[PROPOSTA]** Orçamento de tempo de prévia/final e de memória, se Angelo
  quiser um, definido depois de ver as curvas da Fase 5 — liberdade
  criativa acima de velocidade (§0.2) sugere orçamento como informação de
  decisão, não como portão eliminatório.

## 12. Alternativa em caso de falha, por família

| Se falhar | Alternativa que preserva o recurso |
|---|---|
| Blur/glow full-res caro ou lavado | Resolução de passe 1/2–1/4, pirâmide, joelho suave, ROI com margem, camada de luz pré-renderizada com intensidade animada, float só nas camadas de luz |
| Displacement com smear/rasgo | Mapa mais suave e em meia resolução, margem de camada maior, amplitude menor com envelope de impacto, mapa em loop pré-renderizado |
| Refração ilegível/estranha | Especular/contorno reforçados, elemento refrator menor, fundo preparado com contraste, uso restrito a transição |
| Feixe sem oclusão/banding | Sprite de cone para feixe decorativo; blur radial em 1/4 com máscara de oclusão preparada e mais amostras onde a cena pede |
| Partícula cara ou colada na lente | Sprite menor/pré-renderizado, profundidade falsa por camada, loop de ambiente, textura rolando para chuva/neve |
| Sombra/iluminação incoerente | Sombra de contato preparada sobre o fundo específico, grade/grão comuns, luz de cenário pré-renderizada com intensidade na composição |
| Parallax 2.5D com buraco | Parallax por camadas com profundidade declarada, amplitude limitada ao validado, preenchimento de fundo preparado, depth manual em vez de estimado |
| Oclusão vazando | Máscara revisada/manual, oclusão só em foto parada até o vídeo passar, forma geométrica como controle, palavra reposicionada sem perder a intenção |
| Vídeo na letra ilegível | Contorno de silhueta, vídeo interno mais calmo ou em resolução menor, palavra maior, vídeo em forma grande com palavra sólida ao lado |
| Rotoscopia tremendo/cara | Suavização temporal, máscara manual com keyframes, chroma quando o fundo ajuda, máscara cacheada por clipe com enquadramento travado |
| Tracking perdendo alvo | Manual interpolado como padrão de direção, automático só assistente com revisão, trajetória suavizada registrada |
| Shader emulado lento/divergente | CPU direta para a cadeia, shader só em passe único medido, híbrido com fronteira declarada; persistindo a necessidade, ramo GPU real (§8.3) |
| Cache velho ou preparação que prende | Chave completa versionada, receita registrada e refeita por comando único, invalidação explícita; sem isso, cache desligado até corrigir |
| Memória/swap no paralelismo | Menos trabalhadores, 8-bit onde bastar, orçamento de buffers, ROI/downscale, pré-render de camada estática |
| Efeito novo exige reescrever núcleo | Redesenhar o ponto de extensão (contrato de efeito: entrada, máscara, sinal, parâmetros, cache, manifesto) e repetir o degrau 5 com outro efeito selado |

## 13. Riscos reduzidos por este experimento

Grau de redução esperado se o experimento for executado como especificado:
**direta** = o experimento produz a evidência que decide o risco;
**parcial** = reduz, mas depende de outra frente, de decisão ou de material
futuro; **documental** = reduz por registro/auditoria, não por medição.
Nenhum risco é declarado resolvido por esta especificação — resolução só
com evidência da execução.

### 13.1 Composição (COM)

| ID | Risco | Redução | Onde |
|---|---|---|---|
| COM-01 | Árvore de cena: ordem e transform herdado ambíguos | Direta | Degrau 0, cena 7, T-COM-01 |
| COM-02 | Grafo de efeitos: ordem, ramificação, ciclos, reavaliação | Direta | Degraus 2–4, T-COM-02 |
| COM-03 | Grafo de sinais: amostragem, latência, ciclo de controle | Parcial — amostragem aqui; qualidade do onset é de outra frente | §4.8, degrau 3, T-COM-03 |
| COM-04 | Textura/máscara compartilhada: aliasing, mutação, vida útil | Direta | §3.2, cena 7, T-COM-04 |
| COM-05 | Efeitos independentes que interagem e não comutam | Direta | Matriz §7.3–§7.5, T-COM-05 |
| COM-06 | Perspectiva/2.5D: amostragem, legibilidade, plano único | Direta | §4.6, T-COM-06 |
| COM-07 | Alpha: premultiplicação, franja, máscara suave | Direta | §3.2, Fase 1, T-COM-07 |
| COM-08 | Cor: sRGB 8-bit × linear float, banding, blend lavado | Direta | §3.4, §4.2, T-COM-08 |
| COM-09 | Profundidade/oclusão: parallax, depth, texto atrás de objeto | Direta | §4.6, cena 6, T-COM-09 |
| COM-10 | Máscara temporal: flicker, suavização, consistência | Direta | §3.2, cena 4, T-COM-10 |
| COM-11 | Blend divergente entre backends | Direta | §3.4, §8.1, T-COM-11 |
| COM-12 | Preenchimento/refração dependentes de ordem | Direta | §3.3, §7.3, T-COM-12 |

### 13.2 Mídia real (MID)

| ID | Risco | Redução | Onde |
|---|---|---|---|
| MID-01 | Fotografia insuficiente para o quadro vertical | Direta para o acervo amostrado | §5.1, cena 3, T-MID-01 |
| MID-02 | Vídeo-fonte: frame exato, VFR, timebase | Direta para os codecs testados | Cena 4, T-MID-02, T-REN-13 |
| MID-03 | Sincronia mídia × onset e relógio do edit | Parcial — offset/drift aqui; onset é entrada dada | §4.8, T-MID-03 |
| MID-04 | Textura: emenda, repetição, moiré | Direta | §3.1, T-MID-04 |
| MID-05 | Recorte: franja, halo, premultiplicação | Direta | §3.2, T-MID-05 |
| MID-06 | Segmentação de fotografia | Parcial — depende de decisão de instalar modelo (§6.3); manual/chroma sempre testáveis | T-MID-06 |
| MID-07 | Rotoscopia de vídeo instável | Parcial — idem MID-06 para o caminho por modelo | Cena 4/6, T-MID-07 |
| MID-08 | Tracking: perda, jitter, warp de superfície | Parcial — manual direto; automático depende de dependência | T-MID-08 |
| MID-09 | Depth: erro, flicker, desoclusão | Parcial — manual/gradiente diretos; modelo depende de licença/instalação | §4.6, T-MID-09 |
| MID-10 | Vídeo dentro de texto/forma | Direta | §3.3, cena 4/5, T-MID-10 |
| MID-11 | Cor: espaço, gama, faixa, blend lavado | Direta | §3.4, T-MID-11 |
| MID-12 | Reamostragem, escala, perspectiva, margem | Direta | §4.3, §4.6, T-MID-12 |
| MID-13 | Heterogeneidade da colagem | Direta como julgamento registrado; receita vale para o estilo testado | §4.5, cena 3, T-MID-13 |
| MID-14 | Direitos/proveniência | Documental | §5.2, T-MID-14 |
| MID-15 | Preparação externa que perde editabilidade | Direta | §8.1, §10, T-MID-15 |
| MID-16 | Memória/IO com muitas camadas full-res | Direta | Cena 7, Fase 5, T-MID-16 |
| MID-17 | Oclusão e ordem de profundidade | Direta, foto e vídeo separados | Cena 6, T-MID-17 |
| MID-18 | Morph/transição líquida entre mídias | Direta para os pares testados | §4.3, T-MID-18 |

### 13.3 Renderização (REN)

| ID | Risco | Redução | Onde |
|---|---|---|---|
| REN-01 | Sem GPU; contexto WebGL/WebGPU indisponível | Direta para a VM atual; GPU real é ramo posterior | Fase 0, T-REN-01 |
| REN-02 | Shader em software mais lento que CPU direta | Direta para os passes testados | §8.1, H8, T-REN-02 |
| REN-03 | WebGPU imaturo no Linux headless, fallback silencioso | Direta para a versão testada; repetir a cada atualização | Fase 0, T-REN-03 |
| REN-04 | Divergência entre backends/superfícies | Direta para variantes presentes | §8.1, T-REN-04 |
| REN-05 | Captura headless íntegra | Direta | Fase 1/7, T-REN-05 |
| REN-06 | Custo de passes full-res (blur/bloom/pós) | Direta | §4.1, §4.2, T-REN-06 |
| REN-07 | Displacement/refração/iluminação com muitas amostras | Direta | §4.3, §4.5, T-REN-07 |
| REN-08 | ROI incorreto: halo, corte, margem | Direta por efeito/parâmetro | §8.1, H7, T-REN-08 |
| REN-09 | Cache/pré-render com invalidação incorreta | Direta para mutações enumeradas | Fase 5, T-REN-09 |
| REN-10 | Memória máxima: float, passes, paralelismo | Direta para configurações testadas | Cena 7, T-REN-10 |
| REN-11 | Paralelismo: contenção, ordem, estado compartilhado | Direta | Fase 5, T-REN-11 |
| REN-12 | Prévia/seletivo divergentes do final | Direta para os perfis testados | Fase 8, H10, T-REN-12 |
| REN-13 | Preparação de assets: decode, escala, upload, frame exato | Direta | §8.2, T-REN-13 |
| REN-14 | Reprodutibilidade entre execuções/versões/máquinas | Parcial — mesma máquina/versões direto; outra máquina só se incluída | Fase 7, T-REN-14 |
| REN-15 | Escalabilidade: resolução, fps, duração, elementos | Direta como curvas dentro da varredura | §10, T-REN-15 |

Cobertura: **COM-01 a COM-12 (12), MID-01 a MID-18 (18) e REN-01 a
REN-15 (15) — 45 IDs**, cada um com grau de redução honesto. Os parciais
concentram-se onde a evidência depende de outra frente (onset), de decisão
de instalação/licença (modelo de segmentação/depth, tracking automático) ou
de material/máquina futuros — nenhum deles é maquiado como resolvido.

## 14. Próxima decisão

Ao fim da execução, Angelo decide, com as evidências do §9.3 na mesa:

1. **Vocabulário aprovado por uso:** quais famílias/combinações entram no
   uso corrente, quais entram com restrição declarada (foto parada, impacto
   curto, fundo, forma grande) e qual ordem canônica vale como partida.
2. **Estratégia padrão por efeito pesado:** composição, pré-render ou
   preparação externa, com resolução de passe, ROI/margem e envelope
   registrados — sabendo o custo decomposto de cada um.
3. **Backend:** seguir só na VM em CPU, adotar híbrido, ou acionar o ramo
   GPU real (§8.3) para os usos em que a evidência pedir — sem reescrever
   cena, se H9 se confirmar.
4. **Dependências:** instalar ou não segmentação/depth/tracking por modelo,
   com licença e alternativa manual já comparadas.
5. **Orçamentos e tolerâncias definitivos:** tempo de prévia/final, memória
   e tolerâncias visuais que passam a valer como critério dos próximos
   edits, agora sobre curvas medidas e não sobre chute.
6. **Contrato de efeito novo:** se o degrau 5 aprovar, o ponto de extensão
   testado vira regra do motor; se reprovar, redesenhar o contrato antes
   de construir mais vocabulário sobre ele.

Decisão que esta especificação **não** pede agora: arquitetura definitiva,
biblioteca vencedora ou eliminação de qualquer recurso. O experimento
existe justamente para que essas decisões, quando vierem, venham com
evidência atribuível — e para que a liberdade criativa, que está acima da
velocidade, não seja cortada por limitação de hardware disfarçada de
critério técnico.

---

*Fim da especificação do Experimento 3. Somente documentação: nenhum
código, protótipo, instalação, benchmark ou modificação de projeto foi
feito nesta frente.*

---

# Etapa 2 — Experimento 4 (sincronização musical) e Experimento 5 (cena audiovisual representativa)

**Natureza:** especificação de planejamento/documentação. Nenhum código,
protótipo, instalação, execução de ferramenta ou modificação de projeto foi
feita nesta frente. Tudo abaixo é procedimento futuro, a aprovar antes de
executar.

**Decisões já aprovadas que esta especificação respeita:**

- VM atual como ambiente inicial; GPU possível depois, se a evidência mostrar
  necessidade — não como premissa.
- Liberdade criativa máxima acima de velocidade: custo é medido e reportado,
  não usado para amputar vocabulário antes da medição.
- Sem presets: os experimentos provam mecanismos combináveis e controle por
  ocorrência, não um estilo fechado.
- Saída 1080×1920 a 30 fps. Um frame = 33,33 ms; meio frame = 16,67 ms
  (aritmética do fps aprovado, não meta de qualidade).

**Fontes internas lidas:** `MATRIZ-CONSOLIDADA-DE-RISCOS-E-PLANO-DE-VALIDACAO.md`
(riscos SIN-01…SIN-12, testes T-SIN-01…T-SIN-12, condições §3.0, cena-padrão 2
— tipografia musical —, cena-padrão 7 — composição complexa —, lacuna L1 e
inventário de ambiente), `CATALOGO_TECNICAS_TIPOGRAFICAS.md` §3 (sílaba PT-BR),
`PENDENCIAS_E_RISCOS.md` (§11, cena representativa), `PROPOSTAS_ARQUITETURAIS.md`
§8.2–8.5 e propostas A–D, e a skill MPB existente
(`~/workspace/mpb-projeto/skills/mpb/SKILL.md`, etapa 4 — sincronia atual).

**Fato de partida (lacuna L1 da matriz):** nenhum documento da Etapa 1
especifica quem produz onsets, batidas, envelope, alinhamento palavra/sílaba e
eventos musicais — método, erro esperado e custo de correção manual estão em
aberto. A sincronização foi modelada como *consumo* de dado pronto
(`PROPOSTAS_ARQUITETURAIS.md` §8.3: "O motor consome sincronia; não a
inventa"). O Experimento 4 existe para fechar exatamente essa lacuna com
evidência; o Experimento 5 só faz sentido consumindo o dado que o Exp. 4
validar.

**O que já existe no ambiente/projeto (inspeção somente-leitura registrada na
matriz, 2026-12-13; nada foi executado nesta frente):**

- No venv `~/workspace/tools/mpb-tools/venv`: librosa 1.0.1, faster-whisper e
  demucs presentes no `pip list`; PyTorch 2.15.0+cu132 (build CUDA, uso seria
  CPU na VM sem GPU). Ausentes no Python do sistema.
- Pipeline atual do MPB (skill, etapa 4): separar a voz com
  `demucs --two-stems vocals` (no mix completo o Whisper "pega poucas
  palavras"), rodar Whisper + batidas gerando `palavras.json`/`batidas.json`,
  e conferir **todas** as frases com régua de energia de 50 ms, corrigindo em
  `palavras_final.json`; alvo prático registrado: palavra por palavra a
  ±1–2 quadros. Ou seja: já existe um fluxo automático + correção manual
  funcionando em produção de edits — o Exp. 4 não parte do zero, ele mede e
  formaliza esse fluxo e compara alternativas contra ele.
- Edits existentes que podem fornecer material real (a triar por audição,
  §4.5): Jorge Ben "Chove Chuva", "Cigana II", "Me Chamando de Paixão",
  "Domingas", "Salve Simpatia"; Chico Buarque "Construção"; Gal Costa
  "Eternamente"; Novos Baianos "Samba da Minha Terra"; e o arquivo
  `jorgeben_mpb_especial_1972.mp4` (TV Cultura, 1972) com cortes por música.

---

# EXPERIMENTO 4 — Sincronização musical com música real

## 4.1 Objetivo

Determinar, com música real de MPB e verdade de referência manual, **quem
produz cada sinal de sincronia** (onsets vocais, batidas, envelope, eventos
musicais, alinhamento de palavras e de sílabas), **com que erro temporal**,
**com que custo de correção manual** e **com que controle visual** sobre a
entrada de cada palavra/elemento — de modo que o motor receba um dado de
sincronia especificado, versionável e corrigível, em vez de um dado presumido.

O experimento responde quatro perguntas, nesta ordem:

1. **Produção:** qual combinação de métodos gera cada sinal (automação) e onde
   a intervenção manual é indispensável?
2. **Erro:** qual é a distribuição do erro temporal de cada sinal contra
   marcação manual, por tipo de caso (ataque suave, melisma, repetição…)?
3. **Correção:** quanto tempo humano custa levar o dado automático ao dado
   aprovado, e os overrides sobrevivem a reanálise e troca de corte?
4. **Controle:** o dado resultante permite dirigir visualmente a entrada de
   cada palavra/sílaba/elemento (antecipar, atrasar, alongar, ecoar) sem
   falsificar o tempo cantado?

## 4.2 Hipóteses (a testar, não fatos)

- **H4.1** Transcrição automática (Whisper/faster-whisper) sozinha **não**
  entrega alinhamento preciso em canto: ela responde "o que foi cantado" e
  tempos aproximados de segmento/palavra; o erro de início em nota longa e
  ataque suave — já registrado na skill atual ("O Whisper erra o início de
  palavras em canto") — exige etapa de alinhamento e/ou correção. Transcrição
  ≠ alinhamento.
- **H4.2** Alinhamento forçado com a letra conhecida e conferida (letra como
  entrada, não como saída da transcrição) reduz trocas de ocorrência em
  repetições e melhora fronteiras em relação aos tempos da transcrição.
- **H4.3** Separar a voz (Demucs) antes de alinhar/detectar onset vocal
  melhora o sinal em arranjo cheio, mas pode introduzir artefatos próprios
  (vazamento de instrumento, ataque suavizado) que deslocam o onset percebido
  — o ganho precisa ser medido, não presumido, comparando mix × stem vocal.
- **H4.4** Onset vocal, batida e envelope são sinais **independentes** com
  erros independentes: ancorar a ênfase principal no onset vocal e tratar
  batida/envelope como sinais corrigíveis evita que erro de grade contamine a
  letra (regra proposta em SIN-02, a aprovar).
- **H4.5** Sílaba cantada não é derivável só por regra ortográfica nem só por
  alinhamento de palavra: exige silabificação PT-BR + exceções + override, e
  o tempo de cada sílaba exige ou alinhamento sub-palavra (fonema) ou
  interpolação declarada dentro da palavra — duas rotas com erros diferentes.
- **H4.6** O gargalo real não é o erro médio do automático, e sim o **custo e
  a sobrevivência do override manual** (SIN-08): um método um pouco menos
  preciso, mas com correção rápida por id estável, pode vencer um método mais
  preciso com correção frágil.

## 4.3 Sinais a produzir e o que cada um significa

Definições operacionais propostas (a aprovar; sem definição, "erro" não é
mensurável):

| Sinal | Definição operacional proposta | Consumidor visual |
|---|---|---|
| Onset vocal de palavra | Instante em que a palavra começa a ser cantada, na percepção de quem ouve o mix (não o primeiro resíduo no stem) | Entrada da palavra, stagger, ênfase |
| Fim/duração de palavra | Instante em que a palavra deixa de soar ou é substituída pela próxima; em melisma, inclui o alongamento inteiro | Saída, alongamento tipográfico, repouso |
| Onset de sílaba | Início articulado de cada sílaba cantada dentro da palavra (pode fundir em elisão) | Animação por sílaba, destaque de tônica |
| Batidas / grade | Tempos do pulso percebido, com posição métrica quando declarada; sinal corrigível, não verdade única | Pulso, corte, entrada de elemento |
| Envelope | Curva contínua de energia/amplitude (voz e/ou mix, declarados separadamente) com ataque/liberação e normalização especificados | Escala, tracking, displacement, luz reativa |
| Eventos musicais | Marcos nomeados: início de verso/refrão/ponte, virada, entrada de instrumento, respiro estrutural | Troca de mundo/paleta/hierarquia, gancho |
| Camada vocal | Cada ocorrência pertence a principal, apoio/backing ou coro, com onset próprio ou derivado declarado | Eco tipográfico, hierarquia por voz |

Regras de representação que o experimento deve validar (desenho proposto,
ligado a SIN-06/SIN-08/SIN-11 e a `PROPOSTAS` §8.3):

- **Ocorrência, não palavra de dicionário:** cada palavra cantada tem id
  estável próprio; repetições do refrão são ocorrências distintas. Override
  ancora no id, nunca só no tempo absoluto.
- **Tempo em segundos (float) como verdade**, frame como amostragem a 30 fps
  com regra única declarada (frame mais próximo ou sub-frame para efeito
  contínuo), idêntica em prévia e final (SIN-09).
- **Origem e confiança por dado:** cada onset/fronteira registra de onde veio
  (método automático X, stem ou mix, correção manual, interpolação) — sem
  isso não há como auditar erro nem reaplicar override após reanálise.
- **Campos de performance:** alongamento/melisma, elisão com a palavra
  vizinha, respiro interno, repetição improvisada, camada vocal e decisão
  editorial (mostrar escrito × mostrar cantado) são campos da ocorrência, não
  gambiarra no tempo.
- **Origem de tempo única:** corte do trecho, análise, render e mux compartilham
  a mesma origem, com offset do corte registrado como metadado (SIN-10).

## 4.4 Tecnologias e caminhos comparados

Nenhuma ferramenta é presumida vencedora. O experimento compara **rotas de
produção do dado**, sempre contra a mesma verdade de referência (§4.6) e
incluindo o fluxo atual como linha de base. Presença no ambiente conforme
inventário da matriz; o que não está presente só entra se Angelo autorizar
instalação na etapa de execução (fora desta frente).

### Rota 0 — Linha de base atual do projeto (controle)

Demucs (stem vocal) → Whisper/faster-whisper com tempos de palavra → batidas →
conferência frase a frase com régua de energia de 50 ms → correção manual em
arquivo final. É o fluxo que já produziu edits aprovados; qualquer rota nova
precisa vencê-lo em erro, em custo de correção, ou em controle — não em
novidade.

### Rota A — Transcrição automática como fonte de tempos (a refutar ou delimitar)

faster-whisper (presente no venv) com `word_timestamps=True`. Documentação
oficial: é reimplementação do Whisper (OpenAI) sobre CTranslate2 e expõe
início/fim por palavra. Ressalva documental central: os tempos nativos do
Whisper são de segmento/utterance e, segundo o projeto WhisperX, podem errar
por vários segundos; tempos de palavra derivados da atenção do modelo são
estimativa, não alinhamento acústico. Em canto com acompanhamento, a skill do
projeto já registra erro de início. A rota existe no experimento para
**quantificar** esse erro em MPB real e delimitar onde a transcrição serve
(descoberta da letra cantada, mapa grosso de versos) e onde não serve
(fronteira de palavra para animação).

### Rota B — Alinhamento forçado com letra conhecida (candidata principal)

Letra conferida ocorrência a ocorrência como entrada; alinhador produz
fronteira de palavra (e, conforme a rota, de fonema/sílaba). Sub-rotas a
comparar, sem presumir disponibilidade:

- **B1. WhisperX** (alinhamento forçado wav2vec2 sobre transcrição Whisper):
  documentação oficial declara tempos de palavra por alinhamento wav2vec2,
  modelo de alinhamento **específico por idioma** (português consta entre os
  idiomas com modelo padrão nas versões documentadas — confirmar versão e
  modelo exatos na execução) e limitação com palavras fora do dicionário de
  alinhamento e fala sobreposta. Não consta como presente no ambiente.
- **B2. CTC forced alignment (torchaudio / MMS_FA ou wav2vec2 PT):** o tutorial
  oficial do torchaudio descreve o processo (emissões por frame → trellis →
  caminho mais provável → spans por token/palavra) e o bundle multilingue
  MMS_FA; atenção: a própria documentação avisa que APIs do torchaudio foram
  depreciadas/removidas em versões recentes (2.8/2.9) — versão fixada e
  verificada é pré-condição, não detalhe. PyTorch consta no venv; torchaudio e
  modelo, não confirmados.
- **B3. Montreal Forced Aligner (MFA):** alinhamento fonético clássico
  (modelo acústico + dicionário de pronúncia); documentação oficial lista
  modelo acústico e G2P para português (base GlobalPhone, fala — não canto).
  Produz fronteira de fonema, da qual sílaba pode ser agrupada. Custo de
  instalação/ambiente próprio (Kaldi/conda) é parte do que se mede. Não consta
  como presente.
- **B4. Alinhamento por energia/onset dentro de janela** (evolução da régua de
  50 ms atual): dado o intervalo aproximado da palavra, refinar o início pelo
  primeiro pico de energia/onset do stem vocal após o silêncio/valle anterior.
  É a rota mais simples e já parcialmente praticada; o experimento mede até
  onde ela vai sem modelo acústico.

Em todas as sub-rotas B, comparar **mix completo × stem vocal do Demucs**
como entrada (H4.3), e registrar modelo, versão, idioma e parâmetros — troca
de modelo invalida comparação anterior.

### Rota C — Sinais musicais (batida, onset instrumental, envelope, eventos)

- **librosa 1.0.1** (presente no venv): documentação oficial — `beat_track`
  (programação dinâmica de Ellis: força de onset → estimativa de tempo →
  picos aproximadamente consistentes com o tempo), `onset_detect`/
  `onset_strength` (fluxo espectral + peak picking, com `onset_backtrack`
  para recuar ao mínimo local anterior), `feature.rms` e afins para envelope.
  Parâmetros que afetam o resultado (hop_length, start_bpm, tightness,
  agregação) fazem parte do registro; hop_length define a resolução temporal
  bruta do sinal e precisa ser declarado em ms.
- Envelope derivado de RMS/energia com suavização ataque/liberação e
  normalização por seção **declaradas como parâmetros do experimento**
  (SIN-03), em variantes: cru, suavizado leve, suavizado forte — julgadas em
  nota sustentada (tremor) e em ataque (atraso do pico visual).
- Eventos musicais: marcação automática candidata (segmentação/novidade) só
  como proposta; a referência é editorial (§4.6). Se nenhum método automático
  for nomeado/aprovado, o experimento valida o caminho **manual assistido**
  (marcação editorial sobre forma de onda/grade) e registra a automação de
  eventos como lacuna remanescente, em vez de fingir cobertura.

### Rota D — Sílaba cantada

- Silabificador PT-BR por regras + dicionário de exceções editável + override
  por palavra (desenho do `CATALOGO` §3: ditongo × hiato por tonicidade,
  elisão funde sílabas, nomes próprios/gírias/inglês quebram regras; "nunca
  confiar 100% automático em palavra-herói").
- Tempo de sílaba por duas vias comparáveis: **D1** agrupar fonemas alinhados
  (B2/B3) nas sílabas da ocorrência; **D2** interpolar dentro do intervalo da
  palavra por pesos declarados (ex.: duração proporcional declarada por tipo
  de sílaba), marcado no dado como interpolação, não como medição.
- Elisão entre palavras ("meu amor" cantado fundido) é caso de representação:
  a ocorrência precisa poder declarar sílabas fundidas entre fronteiras de
  palavra sem quebrar ids nem layout (SIN-05/SIN-06, TIP-07).

### Correção manual e timeline (transversal a todas as rotas)

O experimento especifica e exercita a **superfície de correção**, porque
automação sem correção utilizável reprova o fluxo inteiro (SIN-08):

- Visualização de timeline com forma de onda (mix e stem), grade de batidas,
  envelope, ocorrências de palavra/sílaba e eventos, em segundos e em frames
  a 30 fps simultaneamente.
- Operações mínimas demonstradas: arrastar início/fim de palavra e de sílaba;
  dividir/fundir ocorrência (elisão, repetição improvisada); marcar
  melisma/alongamento; atribuir camada vocal; inserir/mover evento; corrigir
  batida individual e deslocar grade por seção; travar ocorrência corrigida
  contra reanálise.
- Cada correção grava: id da ocorrência, valor automático original, valor
  corrigido, autor/momento e motivo opcional — trilha que permite medir erro
  do automático mesmo depois de corrigido.
- **Controle visual da entrada:** demonstrar, sobre o dado corrigido, que a
  direção pode antecipar/atrasar a entrada visual de uma palavra ou elemento
  em relação ao onset (offset editorial declarado por ocorrência, sem alterar
  o onset medido), alongar a permanência em melisma, disparar eco de backing
  no onset do apoio e ancorar corte/efeito em batida ou evento — ou seja,
  tempo cantado e tempo visual são camadas separadas e ambas inspecionáveis.

## 4.5 Material de teste (corpus musical)

Segue o corpus mínimo proposto em §3.0 da matriz, detalhado por **caso
difícil** em vez de por música: cada trecho entra porque contém um caso que
pode reprovar uma rota. Trechos reais de MPB do acervo do projeto (§Fontes),
triados por audição antes da execução; nenhum trecho é afirmado aqui como
contendo o caso — a triagem confirma e registra trecho, tempos na música
original e letra conferida.

| # | Caso obrigatório | O que reprova se falhar |
|---|---|---|
| C1 | Verso lento, ataque vocal suave, arranjo esparso | Onset cedo/tarde sistemático (SIN-01) |
| C2 | Refrão rápido, frase densa | Fronteira comprimida, sem repouso (SIN-04/SIN-12) |
| C3 | Refrão repetido (mesma palavra/frase 2+ vezes) | Troca de ocorrência no alinhamento (SIN-04) |
| C4 | Melisma / vogal alongada por várias notas | Duração comprimida, fim invadindo a próxima (SIN-04/SIN-06) |
| C5 | Elisão entre palavras e dentro da palavra | Sílaba cantada ≠ escrita (SIN-05/SIN-06) |
| C6 | Backing/coro audível, palavra repetida pelo apoio | Eco fora do apoio, palavra fantasma (SIN-11) |
| C7 | Síncope e/ou rubato, introdução/ponte esparsa | Grade derivando ou trocando de fase (SIN-02) |
| C8 | Virada de seção clara + uma gradual | Evento no compasso errado (SIN-07) |
| C9 | Ditongo × hiato, nome próprio, palavra estrangeira/gíria na letra | Silabificação e dicionário de alinhamento (SIN-05) |
| C10 | Respiro no meio da frase e/ou repetição improvisada | Representação força falsificar o dado (SIN-06) |
| C11 | Trecho longo contínuo (ordem do edit real, ~40 s) | Deriva acumulada, custo de correção por minuto (SIN-02/SIN-08) |
| C12 | Gravação antiga/ruidosa do acervo (ex.: arquivo 1972), se Angelo aprovar incluí-la | Robustez fora do estúdio limpo; stem e alinhamento degradam |

Regras do corpus (propostas, a aprovar):

- Cada caso C1–C10 aparece em pelo menos um trecho; C11 é um trecho longo que
  pode acumular vários casos. Durações exatas e músicas são decisão de Angelo
  na aprovação do corpus — esta frente não fixa repertório nem duração como
  meta.
- Letra de referência é a **cantada**, conferida por audição ocorrência a
  ocorrência (a letra publicada não é a verdade final — regra já vigente no
  projeto); divergências escrito × cantado são registradas, não "corrigidas"
  em silêncio.
- Áudio de entrada registrado com origem, formato, taxa de amostragem e offset
  do corte; mix e stem derivados do mesmo corte, mesma origem de tempo.
- O corpus, uma vez aprovado, vira corpus de regressão: trocar modelo/método
  reexecuta o mesmo corpus e compara com os números anteriores.

## 4.6 Verdade de referência manual (ground truth)

Sem referência independente, "erro" é opinião. Protocolo proposto:

1. **Marcação antes de ver o automático.** Quem marca ouve o trecho e marca
   onsets/fins de palavra, sílabas dos casos C5/C9, batidas por seção,
   eventos e entradas de backing **sem acesso** à saída de nenhuma rota
   (procedimento já proposto em §3.0 da matriz).
2. **Ferramenta de marcação declarada:** forma de onda + escuta em loop lento
   por frase; marcação em segundos com resolução registrada. A referência
   também tem erro de audição — por isso o passo 3.
3. **Dupla marcação de uma amostra:** um subconjunto dos trechos é marcado duas
   vezes (pessoas diferentes ou mesma pessoa em sessões separadas, a definir)
   para medir a dispersão da própria referência. Erro automático menor que a
   dispersão da referência não é distinguível de acerto — o relatório declara
   esse piso em vez de fingir precisão infinita.
4. **Adjudicação:** divergências de marcação acima da tolerância de leitura
   (a aprovar) são resolvidas por escuta conjunta e registradas; casos
   genuinamente ambíguos (ataque muito suave, elisão total) são marcados como
   ambíguos e reportados à parte, não forçados a um número.
5. **Congelamento:** referência congelada e versionada antes das execuções;
   qualquer correção posterior gera nova versão e reavaliação declarada.

## 4.7 Procedimento

1. **Aprovar antes de executar:** corpus (§4.5), definições (§4.3), tolerância
   editorial de sincronia e orçamento de tempo de correção (limiares L3/L5 e
   decisão X8 da matriz — nenhum número é inventado nesta frente; ver §4.9).
2. **Congelar a referência manual** (§4.6) e registrar ambiente: versões de
   cada ferramenta/modelo, parâmetros, stem × mix, hop/resoluções, origem de
   tempo e offset de corte.
3. **Executar cada rota** (0, A, B1–B4 conforme disponibilidade aprovada, C, D)
   sobre o corpus inteiro, sem ajuste por trecho: parâmetro que muda por
   música é registrado como custo de operação, não escondido.
4. **Parear por id de ocorrência** e calcular as métricas (§4.8) por rota, por
   caso C1–C12 e no total. Separar erro de letra (transcrição divergente) de
   erro de tempo (fronteira errada com letra certa) — contaminam diferente
   (T-SIN-04).
5. **Exercício de correção cronometrado:** a partir da saída automática da
   rota candidata, corrigir um trecho representativo até o dado aprovado,
   cronometrando por tipo de correção; depois **reanalisar** (rodar o
   automático de novo) e **trocar o corte** (deslocar início/fim do trecho) e
   verificar override a override: preservado, reaplicado ou perdido — perda
   silenciosa é reprovação (T-SIN-08).
6. **Demonstração de controle visual:** com o dado corrigido, produzir a
   demonstração mínima de direção (§4.4, correção manual): palavra entrando no
   onset, sílaba tônica destacada no seu onset, melisma com permanência
   alongada, eco de backing no onset do apoio, pulso por batida/envelope com
   teto declarado, troca ancorada em evento, e um offset editorial deliberado
   numa palavra — tudo inspecionável frame a frame a 30 fps, em clipe curto de
   sincronia (não é a cena do Exp. 5; é prova de que o dado dirige a tela).
7. **Prova de amostragem e origem (SIN-09/SIN-10):** onsets em fases
   diferentes do frame (incluindo casos sintéticos de fase conhecida, como
   especifica T-SIN-09) renderizados em prévia e final com a mesma regra;
   marca de referência atravessando corte → análise → render → mux para medir
   offset final. Critério estrutural já especificado na matriz: diferença
   prévia × final de zero frames com a mesma regra; offset dentro de meio
   frame e repetível.
8. **Relatório por rota** com números, casos que falharam nomeados (trecho e
   ocorrência), custo de correção e recomendação de composição final do
   pipeline (que rota produz cada sinal), para decisão de Angelo (§4.11).

## 4.8 Métricas

Todas reportadas **com sinal** (cedo × tarde importa: letra atrasada e letra
adiantada são defeitos diferentes) e **por caso**, não só na média — média boa
escondendo melisma ruim é exatamente o fracasso que o corpus foi desenhado
para revelar.

- **Erro temporal por fronteira** (início e fim de palavra; início de sílaba;
  batida; evento; entrada de backing): mediana, percentis altos (p90/p95
  propostos como leitura, a aprovar), máximo, e distribuição em ms **e** em
  frames a 30 fps.
- **Taxa fora da tolerância:** % de ocorrências fora da tolerância editorial
  aprovada antes da execução (§4.9), por caso. Como referência de leitura —
  não como meta — a literatura de avaliação MIR (mir_eval) usa janelas de
  ±50 ms para onset e ±70 ms para batida; a 30 fps, ±50 ms ≈ ±1,5 frame, o
  que conversa com a prática atual do projeto (±1–2 quadros). A tolerância do
  motor é decisão editorial de Angelo, podendo ser mais exigente que a da
  literatura.
- **Falsos e perdidos:** onsets/palavras inventados, omitidos ou trocados de
  ocorrência (C3/C6), contados separadamente do erro de fronteira.
- **Viés sistemático:** erro médio com sinal por rota/caso (sempre cedo em
  ataque suave é defeito corrigível por compensação declarada; erro aleatório
  grande, não).
- **Deriva:** erro acumulado da grade de batidas ao longo do trecho longo
  (C11) e trocas de fase (tempo forte × fraco) por seção.
- **Envelope:** amplitude de tremor em nota sustentada, atraso do pico visual
  após o ataque (ms/frames), saturação no refrão (sim/não) — por variante de
  suavização (T-SIN-03).
- **Sílaba:** acerto de fronteira de silabificação por categoria (ditongo,
  hiato, elisão, nome próprio — T-SIN-05); erro temporal de sílaba por via
  D1 × D2; nº de exceções de dicionário necessárias por trecho.
- **Custo humano:** tempo de correção por minuto de música e por tipo de
  correção; nº de ocorrências que precisaram de correção; overrides
  preservados/perdidos em reanálise e troca de corte; erros reintroduzidos.
- **Custo de máquina:** tempo de análise por minuto de música por rota na VM
  atual (reportado, sem meta — liberdade acima de velocidade; serve para
  decidir se GPU entra e onde).
- **Representabilidade:** casos C4/C5/C6/C10 representáveis no dado sem
  falsificar onset/palavra (sim/não por caso, com a decisão editorial
  registrada) — T-SIN-06/T-SIN-11.
- **Amostragem/origem:** diferença prévia × final em frames por palavra;
  deslocamento onset → frame exibido em ms; offset final análise→mux em
  ms/frames e variação entre repetições (T-SIN-09/T-SIN-10).
- **Densidade:** repouso por palavra (tempo assentada e legível antes da
  próxima entrada) no trecho rápido C2, por regime de direção (integral com
  stagger, integral sem stagger, palavra-chave, destaque único), com leitura
  em uma exibição por quem não conhece a letra (T-SIN-12; limiar L3 a aprovar).

## 4.9 Critérios de aprovação/reprovação (estrutura; números a aprovar)

Nenhum limiar numérico novo é inventado aqui. O que se especifica é **onde**
cada número precisa existir antes da execução e **o que reprova
estruturalmente** independentemente de número:

**Números que Angelo aprova antes de executar** (sem eles, o experimento mede
mas não aprova):

- Tolerância editorial de onset/palavra (ms e/ou frames) e taxa máxima fora
  dela, possivelmente por caso (ataque suave pode ter tolerância distinta de
  refrão rápido — decisão editorial, X8).
- Orçamento de tempo de correção manual por minuto de música (L5).
- Limiar de leitura/repouso para o trecho rápido (L3).
- Dispersão aceitável da própria referência manual (§4.6, passo 3).

**Reprovações estruturais** (valem qualquer que seja o número aprovado,
herdadas de T-SIN-01…T-SIN-12):

- Erro sistemático não compensável ou taxa fora da tolerância que exija
  remarcar o trecho inteiro (o automático não economiza trabalho).
- Palavra exibida na ocorrência errada em repetição, ou eco de backing
  criando palavra que ninguém canta naquele momento.
- Caso comum do corpus (melisma, elisão, respiro) impossível de representar
  sem falsificar o dado.
- Override perdido em silêncio em reanálise/troca de corte, ou correção que
  consome o ganho do automático.
- Palavra entrando um frame diferente no final sem mudança de dado, ou offset
  constante acima de meio frame / variável entre renders idênticos.
- Grade de batidas trocando de fase ou fazendo o pulso brigar com a voz sem
  aviso ao diretor.
- Sílaba errada de forma sistemática em categoria comum, ou dependência de
  exceção para quase toda palavra.

**Aprovação** não é de uma ferramenta única: aprova-se uma **composição de
pipeline** (qual rota produz cada sinal, onde a mão humana entra, com que
custo medido) que atinja os números aprovados no corpus — ou se registra, com
evidência, que nenhuma composição atinge e qual alternativa segue (§4.10).

## 4.10 Alternativas em caso de falha

- **Alinhamento forçado não vence a linha de base:** manter o fluxo atual
  formalizado (Rota 0/B4) como produção oficial do dado, com a superfície de
  correção e os ids estáveis — o experimento ainda entrega erro medido, custo
  medido e dado especificado, que é o fechamento da lacuna L1.
- **Stem vocal piora o onset:** alinhar no mix e usar o stem só para
  transcrição/descoberta, ou vice-versa por sinal — decisão por evidência
  mix × stem, não por preferência.
- **Sílaba temporal não é confiável (D1 e D2 reprovam):** recuar o regime
  prometido para palavra + destaque de tônica com override conferido em
  palavra-herói (contorno já previsto em SIN-05), sem prometer animação por
  sílaba sincronizada onde o dado não sustenta.
- **Grade de batidas instável em rubato/síncope:** declarar trechos "sem
  grade" e ancorar pulso/corte em onset vocal e eventos — comportamento
  documentado é aprovação parcial prevista em T-SIN-02, não fracasso.
- **Backing não separável:** eco derivado com atraso declarado e marcação
  manual da entrada do apoio, em vez de onset automático do apoio (variante
  prevista em T-SIN-11).
- **Custo de correção alto demais em qualquer rota:** reduzir a promessa por
  trecho (regime palavra-chave/destaque único em frase densa, T-SIN-12) ou
  aceitar orçamento maior por edit — decisão de Angelo com o custo medido na
  mesa, coerente com liberdade criativa acima de velocidade.
- **Modelo/ferramenta indisponível ou licença incompatível:** a rota sai da
  comparação com o motivo registrado; nenhuma rota depende de instalação não
  autorizada.

## 4.11 Riscos reduzidos e decisão habilitada

**Riscos SIN cobertos diretamente:** SIN-01 (onset), SIN-02 (batida/deriva),
SIN-03 (envelope), SIN-04 (alinhamento/repetição), SIN-05 (silabificação
cantada), SIN-06 (elisão/melisma/respiro/improviso), SIN-07 (eventos),
SIN-08 (override), SIN-09 (quantização/prévia × final), SIN-10 (origem/mux),
SIN-11 (backing/coro), SIN-12 (densidade/repouso) — via testes T-SIN-01…
T-SIN-12 executados sobre o corpus, e a cena-padrão 2 (tipografia musical)
como leitura integrada dos regimes lento e rápido. Cobertura indireta:
TIP-06 (layout empurrado pela entrada), TIP-07 (sílaba, lado tipográfico),
TIP-12 (legibilidade sob movimento), MID-03 (sincronia mídia × onset, que
depende da qualidade do onset aqui produzida).

**Decisão habilitada:** escolher a **arquitetura de produção do dado de
sincronia** — métodos por sinal, papel e custo da correção manual, formato do
dado (ocorrência, id, origem/confiança, campos de performance, camada vocal),
regra de amostragem a 30 fps e tolerância editorial oficial. É a decisão que
destrava o Exp. 5 e qualquer escolha de arquitetura de renderização que
pressuponha sincronia palavra por palavra: sem ela, toda proposta A–D consome
um dado que ninguém sabe produzir.

## 4.12 Dependências, assets e evidências

- **Dependências:** corpus e tolerâncias aprovados por Angelo; letra cantada
  conferida; ambiente registrado (versões/modelos); autorização separada para
  instalar o que não consta no ambiente (WhisperX, MFA, torchaudio/modelos),
  se essas rotas forem incluídas. Não depende dos Exp. 1–3 para medir erro de
  tempo; a demonstração de controle visual (§4.7 passo 6) pode usar o caminho
  de render que os Exp. 1–3 validarem, ou o fluxo atual do projeto como
  suporte provisório declarado.
- **Assets:** trechos de áudio do corpus (mix + stem + metadados de corte),
  letras conferidas, referência manual versionada, saídas brutas de cada rota,
  dado corrigido com trilha de overrides, clipe curto de demonstração de
  controle.
- **Evidências entregues:** relatório por rota/caso com as métricas §4.8,
  lista nominal de falhas (trecho/ocorrência), tempos de correção, prova de
  sobrevivência de override, prova prévia × final/offset, e recomendação de
  pipeline com o que continua hipótese.

---

# EXPERIMENTO 5 — Cena audiovisual representativa

## 5.1 Objetivo

Renderizar — **vídeo, não imagem estática** — uma cena vertical completa
1080×1920 a 30 fps, com música real e o dado de sincronia aprovado no Exp. 4,
que exerça **simultaneamente** o vocabulário que o motor promete: foto/vídeo,
tipografia avançada, palavra preenchida por vídeo/textura, animação por glifo,
máscaras, deformação, efeitos combinados, partículas/iluminação, sincronia e
múltiplas camadas — e comparar **prévia × render final** provando que são a
mesma lógica de composição e a mesma temporalidade, com orçamentos diferentes.

É a cena representativa pedida em `PENDENCIAS_E_RISCOS.md` §11.1, ampliada ao
espírito da cena-padrão 7 (composição complexa/integração) e incorporando a
cena-padrão 2 (tipografia musical) e a cena-padrão 5 (efeitos combinados):
não um teste de um efeito, e sim a prova de que os mecanismos **coexistem sem
se destruir** — legibilidade, sincronia, determinismo e custo medidos juntos.

## 5.2 Hipóteses (a testar, não fatos)

- **H5.1** Existe pelo menos uma arquitetura candidata (entre as que os
  Exp. 1–3 mantiverem vivas) que renderiza a cena completa na VM atual com
  qualidade aprovada por Angelo e custo (tempo/frame, memória) que ele aceite
  para um edit real — ou a evidência mostra que GPU/pré-render de partes é
  necessário, e onde.
- **H5.2** Prévia e final podem ser o mesmo modelo com dois orçamentos
  (resolução/qualidade parametrizadas): mesma cena declarada, mesma regra de
  amostragem temporal, mesmos frames de entrada de palavra/efeito; só mudam
  parâmetros declarados de qualidade. Se a prévia aprova o que o final
  reprova (ou vice-versa), a hipótese cai e o processo de aprovação precisa
  ser redesenhado.
- **H5.3** Efeitos combinados são independentes de verdade: mudar um efeito
  (ordem, intensidade, resolução de passe) não quebra máscara, preenchimento,
  layout nem sincronia — independência de parâmetro sem independência ilusória
  de resultado (COM-03/COM-05/COM-12).
- **H5.4** O custo do empilhamento é atribuível: variantes que ligam um efeito
  pesado por vez mostram onde o orçamento estoura, em vez de um número único
  inexplicável (estratégia da matriz §5: composição × pré-render × preparação
  externa, por efeito).

## 5.3 Dependência dos Experimentos 1–4

O Exp. 5 é o experimento de integração e **não começa do zero**:

- **Exp. 1–3** (frentes irmãs desta etapa) entregam o que estiver validado
  sobre tipografia/shaping, renderização/composição e mídia/efeitos pesados:
  rotas candidatas vivas, backend gráfico real da VM, custo por passe,
  estratégias de cache/pré-render e limites conhecidos. O Exp. 5 usa **só**
  mecanismos que passaram nesses experimentos ou cuja falha está registrada —
  não reintroduz, disfarçado de cena, um mecanismo já reprovado.
- **Exp. 4** entrega o dado de sincronia aprovado (ocorrências, onsets,
  sílabas, batidas, envelope, eventos, camada vocal, regra de amostragem) do
  trecho musical da cena. Sem Exp. 4, a cena provaria composição com tempo
  inventado — exatamente o vício da lacuna L1.
- Se um experimento anterior reprovar um mecanismo obrigatório da cena
  (§5.4), a cena usa a **alternativa registrada** daquele experimento e o
  relatório do Exp. 5 declara a substituição; a cena não serve para ressuscitar
  mecanismo reprovado sem nova evidência.

## 5.4 Conteúdo obrigatório da cena

Trecho musical real do corpus do Exp. 4 (preferência: trecho que acumule frase
cantada, uma palavra alongada ou tônica destacável e uma virada/evento, para a
cena ter arco; duração exata é decisão de aprovação, na ordem de um trecho de
edit, não de um loop de demonstração). Direção visual livre — sem preset —,
mas os **mecanismos** abaixo são obrigatórios e cada um precisa ser
identificável e inspecionável isoladamente (variantes §5.6):

1. **Fundo com mídia real:** foto de arquivo em tela cheia com reenquadramento
   vertical e/ou vídeo de arquivo com frame exato por `t` (nunca "tocar e
   capturar"), com parallax/profundidade entre camadas.
2. **Artista/recorte com máscara:** recorte com alpha sobre o fundo e palavra
   parcialmente **atrás** do artista (oclusão), com sombra de contato coerente
   com a ordem de profundidade declarada.
3. **Frase sincronizada palavra por palavra** nos onsets do Exp. 4, com
   assentamento e repouso legível medidos; layout da frase estável (palavra
   que entra não empurra as outras sem controle — TIP-06).
4. **Animação por glifo** (stagger/cascata dentro da palavra, preservando
   kerning e acentos) e, onde o Exp. 4 sustentar, **animação/destaque por
   sílaba** com override conferido na palavra-herói.
5. **Palavra preenchida por vídeo** com frame identificável e **palavra
   preenchida por textura**, com e sem contorno de silhueta; preenchimento não
   vaza da letra e a palavra continua legível em movimento.
6. **Tipografia avançada:** fonte com acentos do português íntegros, shaping
   correto e, se a rota candidata prometer, eixo de fonte variável animado
   por palavra/glifo com layout remedido ou decisão declarada de layout fixo.
7. **Máscaras animadas:** máscara de forma/texto/imagem revelando ou escondendo
   elemento no tempo (incl. transição por oclusão na virada), sem flicker de
   borda.
8. **Deformação:** displacement/onda/perspectiva sobre elemento e/ou palavra,
   em parâmetro dentro da faixa proposta e um degrau além numa variante, para
   expor o limite sem destruir a cena principal.
9. **Efeitos combinados:** blur/bloom ou glow em resolução de passe declarada,
   blend de luz, grain/grade de unificação final — parâmetros animáveis
   independentemente, ao menos um dirigido por sinal musical (onset/envelope
   do Exp. 4) com teto visual declarado.
10. **Partículas e/ou iluminação:** sistema de partículas moderado com seed
    fixa e/ou luz com oclusão (god rays fake ou equivalente validado nos
    Exp. 1–3), reagindo ou não ao onset de forma declarada — repetição de loop
    reconhecível é defeito a revelar, não a esconder.
11. **Múltiplas camadas e grupos:** colagem de objetos/texturas recortados,
    grupos aninhados com transform herdado, câmera virtual (zoom/pan) e ao
    menos um plano em perspectiva; ordem de desenho/oclusão inspecionável.
12. **Evento musical dirigindo a cena:** troca de hierarquia/paleta/mundo
    ancorada no evento nomeado do Exp. 4; eco de backing em camada própria se
    o trecho tiver backing (ou registro de ausência).
13. **@ do canal como parte do cenário** se Angelo quiser manter a regra atual
    do MPB (@tchelo.mp4 integrado à cena, sem estar junto da letra) — item de
    direção a confirmar na aprovação da cena, não mecanismo do motor.

Cada item declara, no roteiro da cena: mecanismo, rota/backend que o executa,
parâmetros, sinal musical que o dirige (se houver) e em qual variante ele é
isolado. Item sem variante isolável não é evidência, é enfeite.

## 5.5 Procedimento

1. **Roteiro da cena aprovado antes de renderizar:** trecho, dado de sincronia
   (versão do Exp. 4), assets com metadados (dimensões, alpha, cor, licença/
   origem, variantes pré-escaladas), fontes com arquivo/versão/licença,
   lista de mecanismos §5.4 e variantes §5.6. Aprovação de Angelo sobre o
   roteiro e sobre uma prancha de frames-chave **não substitui** a aprovação
   do vídeo em movimento.
2. **Render final** 1080×1920, 30 fps, determinístico: tempo como entrada
   explícita `render(t)`, seeds fixas, assets resolvidos antes do frame,
   versões fixadas e registradas; áudio muxado da mesma origem de tempo do
   Exp. 4.
3. **Render de prévia** da **mesma cena declarada**, mudando apenas parâmetros
   declarados de orçamento (resolução/escala, resolução de passes de
   luz/blur, qualidade de amostragem) — proibido "ajustar a prévia" com outra
   lógica, outro layout ou outra regra temporal.
4. **Variantes de atribuição** (§5.6) renderizadas no mesmo protocolo.
5. **Repetição e trecho:** render repetido idêntico (hash/comparação de
   frames), render de um trecho isolado do meio da cena (precisa casar com o
   render inteiro nos frames comuns) e, se a rota prometer paralelismo,
   render paralelo × sequencial com hash comparado e memória registrada.
6. **Inspeção:** vídeo completo em movimento julgado por Angelo; folha de
   frames-chave; inspeção quadro a quadro das entradas de palavra, da virada
   e das transições (defeito de 1 frame só aparece assim — prática já vigente
   no projeto); inspeção em 100% das bordas de recorte/máscara/preenchimento;
   leitura da frase em uma exibição por quem não conhece a letra.
7. **Relatório** com métricas §5.7, defeitos nomeados por mecanismo/variante,
   comparação prévia × final e recomendação de arquitetura (§5.10).

## 5.6 Variantes obrigatórias (atribuição de custo e defeito)

- **Base:** cena completa sem o efeito pesado da vez (um por variante:
  partículas, bloom/glow, displacement, vídeo dentro da palavra, depth/DOF se
  houver) × **tudo junto** — custo e defeito de cada efeito ficam atribuíveis
  (cena-padrão 7).
- **Ordem de efeitos** trocada numa variante declarada (COM-05): o resultado
  muda só onde a ordem deveria importar, e a diferença é explicável.
- **Resolução de passe** de luz/blur (cheia × reduzida declarada): qualidade
  lado a lado e custo, sem halo cortado por ROI nem borda serrilhada nova.
- **Prévia × final** lado a lado (§5.8).
- **Fundo claro × escuro** atrás de recorte/palavra preenchida (franja e
  legibilidade mudam com o fundo).
- **Com × sem unificação** (grain/grade final): julgar o que a etapa faz, em
  vez de presumir que ajuda.
- **Backend/rota:** se mais de uma arquitetura candidata seguir viva após os
  Exp. 1–3, a mesma cena (mesmo roteiro, mesmos assets, mesmo dado) é
  renderizada em cada uma; diferença de cena entre rotas invalida a
  comparação. GPU só entra como variante se Angelo autorizar e a evidência da
  VM a justificar — registrando o que muda em qualidade e custo, sem
  transformar GPU em premissa retroativa.

## 5.7 Métricas e evidências

Sem metas inventadas: mede-se e reporta-se; o orçamento aceitável de tempo de
render por edit (prévia e final) é decisão de Angelo (L5), tomada **com** estes
números — coerente com liberdade criativa acima de velocidade, custo alto não
reprova sozinho, mas custo desconhecido ou que inviabiliza completar o render
na VM reprova a rota para esse uso.

- **Custo:** segundos/frame (mediana e dispersão, por variante e no tudo-junto),
  tempo total do trecho, memória de pico, uso de swap, tamanho de cache e
  custo de preparação de assets separado do custo por frame.
- **Determinismo:** igualdade de frames entre renders idênticos (hash),
  entre sequencial × paralelo e entre trecho isolado × render inteiro;
  qualquer divergência é nomeada por frame e mecanismo.
- **Sincronia na cena:** frame de entrada de cada palavra/eco/efeito dirigido
  por sinal × frame esperado do dado do Exp. 4 (diferença em frames);
  offset final do mux; repouso por palavra na cena real.
- **Legibilidade:** leitura em uma exibição sem conhecer a letra; inspeção de
  palavra preenchida por vídeo/textura em movimento; contraste da letra sobre
  foto/vídeo nos fundos claro e escuro.
- **Qualidade de borda/cor:** franja/halo de recorte sob glow, vazamento de
  preenchimento, banding em gradiente/bloom, alpha premultiplicado incorreto
  (borda escura), cor lavada em blend — inspeção em 100% registrada por item.
- **Estabilidade temporal:** flicker de máscara/rotoscopia, tremor de envelope
  em sustentação, loop de partícula/pré-render reconhecível, frame de
  vídeo-fonte errado/duplicado/descartado.
- **Evidências entregues:** vídeo final e prévia (arquivos, não só frames),
  variantes, folha de frames-chave, registro completo de versões/parâmetros/
  seeds/assets/fontes/licenças, tabela de custo por variante e lista de
  defeitos com o mecanismo responsável.

## 5.8 Prévia × render final (mesma lógica, dois orçamentos)

Comparação especificada em três níveis, porque resolução diferente impede
igualdade pixel a pixel e fingir o contrário invalida a prova:

1. **Temporalidade idêntica (igualdade exigida):** mesmo frame de entrada e
   saída de cada palavra, sílaba, eco, efeito dirigido por sinal e troca de
   evento; mesma regra de amostragem do onset; mesmo offset de áudio.
   Diferença de 1 frame em qualquer entrada reprova a equivalência
   (SIN-09 aplicado à cena inteira).
2. **Composição idêntica em coordenadas normalizadas (igualdade dentro de
   tolerância declarada antes):** posição/tamanho/rotação de camadas, layout
   da frase, ordem de oclusão e enquadramento de mídia coincidem após escalar
   a prévia; tolerância em px do final declarada no protocolo, não escolhida
   depois de ver o resultado.
3. **Qualidade diferente só onde declarado:** resolução, passe de luz/blur,
   amostragem e compressão podem diferir **se** listados como parâmetros de
   orçamento antes do render; qualquer outra diferença visual (cor, borda,
   legibilidade, efeito que some ou aparece) é defeito de equivalência, não
   "diferença de prévia".

Leitura do resultado: a prévia só serve ao processo de aprovação de Angelo se
aprovar nela significar aprovar o final nos níveis 1 e 2 e prever o nível 3.
Se não, o relatório diz qual nível quebrou e qual é o processo substituto
(ex.: prévia em resolução cheia de trecho curto, ou aprovação por variantes),
em vez de manter uma prévia decorativa.

## 5.9 Critérios de aprovação/reprovação e alternativa em falha

**Aprovação da cena** exige as três coisas juntas (cena-padrão 7): números
medidos, julgamento visual de Angelo sobre o vídeo em movimento e
equivalência prévia × final nos termos §5.8. Passar no visual estourando a
viabilidade da VM, ou no custo destruindo a letra, é reprovação da rota para
esse vocabulário — não da cena como roteiro.

**Reprovações estruturais:**

- Mecanismo obrigatório §5.4 ausente, substituído sem registro ou só
  demonstrável em imagem estática.
- Palavra fora do onset aprovado, eco fora do apoio ou virada fora do evento
  na cena renderizada (o Exp. 4 aprovou o dado; a cena não pode perdê-lo).
- Prévia × final divergindo em temporalidade ou composição (§5.8 níveis 1–2).
- Render não determinístico, trecho isolado que não casa, ou frame errado
  silencioso.
- Legibilidade destruída pelo empilhamento de efeitos (efeito bonito que
  mata a letra reprova a combinação, e a variante isolada diz qual).
- Custo/memória que impede completar o render na VM atual sem trocar o
  vocabulário — salvo se a variante GPU/pré-render aprovada resolver com
  evidência.

**Alternativas em falha, por tipo:**

- **Um efeito inviável na composição:** mover o efeito de lugar — pré-render/
  reutilização com cache por conteúdo, ou preparação externa do asset
  (estratégia §5 da matriz) — mantendo o recurso no vocabulário e declarando o
  que se perde em editabilidade/reação ao sinal.
- **Rota inteira inviável na VM:** a cena, idêntica, é a evidência para decidir
  GPU no caminho de render final ou escolher outra arquitetura candidata;
  não se reduz a cena para caber na rota e depois se declara vitória.
- **Prévia não equivalente:** redesenhar o orçamento da prévia (ex.: mesma
  resolução, passes reduzidos) ou o processo de aprovação; nunca aprovar
  final por prévia sabidamente infiel.
- **Legibilidade × efeito em conflito:** direção decide por cena com a
  variante isolada na mesa (reduzir intensidade, mudar ordem, trocar fundo) —
  o motor precisa permitir o ajuste por parâmetro; se não permite, isso é
  defeito do modelo, registrado como tal.

## 5.10 Riscos reduzidos e decisão habilitada

**Riscos cobertos:** integração da cena-padrão 7 e efeitos combinados da
cena-padrão 5; COM-03/COM-05/COM-12 (independência e ordem de efeitos),
COM-07/COM-08/COM-11 (alpha/cor sob empilhamento), REN-06/REN-07 (custo de
passes), REN-08/REN-09/REN-12 (ROI/cache/prévia), MID-02/MID-03 (frame exato e
sincronia de mídia), MID-10 (vídeo dentro da letra), MID-17 (oclusão),
OPE-01/OPE-02 (determinismo sob carga), OPE-10 (prévia fiel), OPE-12
(orçamento), e os SIN já fechados no Exp. 4 **reverificados em cena real**
(SIN-09/SIN-10/SIN-12 em especial). Também responde às medições 1 e 5 de
`PENDENCIAS_E_RISCOS.md` §11 (cena representativa: segundos/frame, memória,
qualidade lado a lado; paralelismo real da VM).

**Decisão habilitada:** a **escolha de arquitetura do motor** (propostas A–D
ou híbrido resultante dos Exp. 1–3) com evidência de integração — qual rota
rasteriza, onde cada efeito pesado mora (composição × pré-render ×
preparação), qual é o orçamento de prévia/final, se GPU entra e para quê, e
qual vocabulário está provado para o primeiro edit real. Nenhum experimento
isolado escolhe arquitetura; este é o que transforma os resultados parciais
em decisão, porque é o único em que todos os mecanismos precisam funcionar
juntos, com música real, em vídeo.

## 5.11 Dependências e assets

- **Dependências:** Exp. 4 aprovado (dado de sincronia do trecho); Exp. 1–3
  com rotas candidatas e limites registrados; roteiro da cena aprovado;
  orçamento de tempo de render declarado por Angelo para leitura do custo
  (sem ele, o experimento reporta custo sem aprovar viabilidade).
- **Assets:** trecho musical + dado de sincronia versionado; foto(s) e vídeo(s)
  de arquivo com metadados e licença/origem; recortes com alpha; texturas;
  fontes com arquivo/versão/licença; cena declarada versionada (a mesma para
  prévia, final e variantes, mudando só parâmetros declarados).

---

# Resumo de cobertura e fontes

## IDs cobertos por esta frente

- **Exp. 4:** SIN-01, SIN-02, SIN-03, SIN-04, SIN-05, SIN-06, SIN-07, SIN-08,
  SIN-09, SIN-10, SIN-11, SIN-12; T-SIN-01…T-SIN-12; cena-padrão 2; lacuna L1
  (produção do dado de sincronia); limiares L3/L5 e decisões X8/X9 como
  números a aprovar; cobertura indireta de TIP-06, TIP-07, TIP-12, MID-03.
- **Exp. 5:** cena-padrão 7 (integração), cena-padrão 5 (efeitos combinados),
  cena-padrão 2 reverificada em cena; COM-03, COM-05, COM-07, COM-08, COM-11,
  COM-12; REN-06, REN-07, REN-08, REN-09, REN-12; MID-02, MID-03, MID-10,
  MID-17; OPE-01, OPE-02, OPE-10, OPE-12; medições 1 e 5 de
  `PENDENCIAS_E_RISCOS.md` §11; reverificação de SIN-09, SIN-10, SIN-12.

## Fontes externas consultadas (documentação oficial)

- librosa — `beat_track` (método em três estágios, parâmetros):
  https://librosa.org/doc/0.10.2/generated/librosa.beat.beat_track.html
- faster-whisper (SYSTRAN) — reimplementação do Whisper, `word_timestamps`:
  https://github.com/SYSTRAN/faster-whisper/blob/HEAD/README.md
- WhisperX — alinhamento forçado wav2vec2, modelo por idioma, limitação dos
  tempos nativos do Whisper: https://github.com/m-bain/whisperX
- torchaudio — forced alignment com wav2vec2/CTC e aviso de depreciação:
  https://docs.pytorch.org/audio/main/tutorials/forced_alignment_tutorial.html
  e https://docs.pytorch.org/audio/main/tutorials/ctc_forced_alignment_api_tutorial.html
- Montreal Forced Aligner — alinhamento com modelo acústico/dicionário e
  modelos para português:
  https://montreal-forced-aligner.readthedocs.io/en/latest/user_guide/workflows/alignment.html
  e https://montreal-forced-aligner.readthedocs.io/en/v1.0/pretrained_models.html
- mir_eval — janela de avaliação de onset (±50 ms padrão):
  https://mir-eval.readthedocs.io/latest/api/onset.html

*Fim da frente. Nenhum código foi escrito, nenhum protótipo ou benchmark
executado, nenhuma dependência instalada, nenhum projeto existente modificado
e nenhuma arquitetura definitiva escolhida. Limiares numéricos de aprovação
seguem como decisão de Angelo antes da execução; os únicos números afirmados
são os aprovados (1080×1920, 30 fps e sua aritmética), os do inventário de
ambiente já registrado na matriz e os padrões de avaliação citados das fontes
oficiais, marcados como referência e não como meta.*

---

# Consolidação documental — riscos, experimentos e decisão de arquitetura (Etapa 2)

**Motor de criação e renderização de vídeos musicais de Angelo — somente planejamento.**
Nenhum código, protótipo, instalação, benchmark, render ou modificação de projeto foi
feito nesta frente. Nenhuma arquitetura A/B/C/D é escolhida aqui.

## Fontes lidas e conferência de contagem

- `MATRIZ-CONSOLIDADA-DE-RISCOS-E-PLANO-DE-VALIDACAO.md` — 85 riscos, 85 testes futuros
  especificados (T-TIP/T-SIN/T-REN/T-COM/T-MID/T-OPE, um por risco), 7 cenas-padrão,
  estratégia de efeitos pesados, critérios de desempenho, inventário de ambiente e
  decisões pendentes. Contagem conferida nos títulos da matriz:
  **TIP 14 + SIN 12 + REN 15 + COM 12 + MID 18 + OPE 14 = 85**. IDs e títulos da
  tabela §2 foram copiados desses títulos (título curto = título da matriz, abreviado
  só onde indicado por reticências de sentido, nunca renomeado).
- `PROPOSTAS_ARQUITETURAIS.md` — modelo de composição (árvore de cena + grafo de
  efeitos + grafo de valores/sinais), propriedades animáveis, timeline/sincronia,
  mídia, requisitos tipográficos e propostas **A** (cena própria + rasterizador CPU
  no navegador), **B** (Remotion), **C** (PixiJS), **D** (Python CPU sem navegador),
  com tabela comparativa qualitativa e a ressalva de que nada foi medido.
- `PENDENCIAS_E_RISCOS.md` — riscos centrais, medições necessárias antes de decidir
  (cena representativa 1080×1920, Chrome headless, teste de eliminação tipográfico,
  frame exato de vídeo, paralelismo/memória) e perguntas de decisão.
- `ANALISE_DESEMPENHO_E_RENDERIZACAO.md` — premissas da VM sem GPU, conta de passes
  × área (1080×1920 = 2.073.600 px; ~8,3 MB/frame RGBA8; ~33 MB float; 40 s a 30 fps
  = 1.200 frames), CPU honesta × GPU emulada (SwiftShader), regras de determinismo
  offline e prévia × final pelo mesmo modelo.

Fatos de ambiente herdados da matriz (inspeção somente-leitura de 2026-12-13, a
revalidar no início da Etapa 2): VM Ubuntu 24.04, 4 vCPUs, ~7,8 GiB RAM com pouca
folga no instante, **sem GPU**; Chrome for Testing 158.0.8127.107 localizado no
projeto MPB (fora do PATH), com `libvk_swiftshader.so` empacotado — backend efetivo e
contexto WebGL/WebGPU headless **desconhecidos**; FFmpeg 8.1.2 presente; HarfBuzz
8.3.0/FreeType no sistema, sem binding Python (uharfbuzz ausente); bibliotecas JS
citadas (PixiJS, Remotion, GSAP, CanvasKit) **ausentes** no escopo checado; OpenCV/
rembg/ONNX Runtime presentes só em venvs do projeto, modelo rembg sem cache local;
biblioteca de fontes do projeto com 85 famílias (~130 arquivos, 22 variáveis, OFL
amostrado, não auditado).

## 1. Os cinco experimentos (definição desta consolidação)

Os documentos lidos especificam 85 testes e 7 cenas-padrão, mas **não nomeiam
"experimentos 1–5"**. Para a rastreabilidade ser completa e auditável, esta frente
define os cinco experimentos abaixo como **agrupamento proposto** dos testes/cenas já
especificados. Se outra frente da Etapa 2 já tiver nomeado os experimentos de outro
modo, os IDs E1–E5 seguem a numeração aprovada por Angelo (E3 = composição/efeitos, E4 = sincronia musical) — o conteúdo de cada grupo é o que
importa, e cada risco continua apontando para o grupo que o valida.

| ID | Experimento | Testes/cenas que agrupa | Pergunta que responde |
|---|---|---|---|
| **E1** | Ambiente, backend e captura íntegra | T-REN-01…05 (parte), T-OPE-03/04/05/06/13 (parte documental), T-TIP-02 (disponibilidade), matriz de blends T-COM-11 (parte) | O que realmente existe e roda headless nesta VM — navegador, contexto WebGL/WebGPU, backend efetivo, captura sem frame preto/limpo, fontes e dependências — e com que licenças/proveniência? |
| **E2** | Tipografia eliminatória | T-TIP-01…14, cena-padrão 1 | Algum caminho de texto sustenta shaping, acentos PT-BR, ligadura/kerning, fonte variável, animação por glifo/palavra/sílaba, textura/vídeo dentro da letra, máscara/deformação e borda limpa a 1080×1920, com repouso legível? |
| **E3** | Mídia real, composição e efeitos combinados/pesados | T-COM-01/02/04…12, T-MID-01…18 (exceto direitos), T-REN-06/07/08/13, cenas-padrão 3, 4, 5, 6 | Foto/vídeo/textura/recorte/oclusão e o vocabulário de efeitos combináveis funcionam juntos, com cor/alpha corretos, dentro de custo atribuível por passe/efeito? |
| **E4** | Sincronia musical e produção do dado | T-SIN-01…12, cena-padrão 2, T-COM-03 | Quem produz onset/batida/envelope/alinhamento/sílaba cantada, com que erro contra marcação manual, que custo de override, e a letra entra/assenta/repousa no tempo sem offset prévia×final×mux? |
| **E5** | Integração, desempenho, escala e regressão | T-REN-02/09…15, T-OPE-01/02/07…12/14, cena-padrão 7, comparação final A/B/C/D na cena representativa | A cena complexa completa roda determinística, paralela/retomável, com prévia fiel ao final, cache correto, memória/tempo medidos e rede de regressão — e qual arquitetura a evidência sustenta? |

Regras de leitura da tabela §2:

- **Total** = o experimento (sozinho ou em conjunto indicado) pode fechar o risco
  **no escopo testado** (cenas, fontes, trechos e backend declarados), com critério
  aprovado antes. "Total" nunca significa "para sempre/todos os casos futuros".
- **Parcial** = produz evidência necessária, mas resta resíduo nomeado na coluna de
  justificativa (outro trecho/fonte, longo prazo, decisão jurídica, extrapolação).
- **Fora desta validação** = nenhum dos cinco experimentos fecha o risco; a
  justificativa diz onde ele deve ser tratado. Mesmo nesses casos indica-se o
  experimento que produz a evidência parcial relacionada, para não haver risco órfão.
- Cada risco mantém seu teste especificado na matriz (T-…); o experimento é o
  agrupamento executável desses testes, não um substituto deles.

## 2. Tabela de rastreabilidade — 85 riscos → experimentos

### 2.1 TIP — Tipografia (14)

| ID | Título curto (matriz) | Experimento(s) | Cobertura | Justificativa / resíduo |
|---|---|---|---|---|
| TIP-01 | Shaping OpenType divergente entre medição, layout e desenho | E2 (+E5) | Total | Cena-padrão 1 compara medição×desenho por rota; E5 confirma na cena complexa. Resíduo: fontes não testadas. |
| TIP-02 | HarfBuzz indisponível ou incompatível na integração escolhida | E1 + E2 | Total | E1 inventaria disponibilidade por rota (Chrome, FFmpeg/libass, sistema sem binding); E2 prova equivalência de shaping. |
| TIP-03 | Perda de ligaduras e kerning ao animar por unidade | E2 | Total | Stagger por glifo/palavra/sílaba com repouso idêntico ao controle estático (cena 1). |
| TIP-04 | Fonte variável ausente, sem eixo útil ou com reflow não controlado | E2 | Total | Eixo animado por seletor nas fontes variáveis reais da biblioteca; ausência registrada reprova o efeito naquela fonte, não a cena. |
| TIP-05 | Animação por glifo com pivot, cluster e âncora errados | E2 | Total | Pivot/cluster/índice hierárquico observáveis na cena 1. |
| TIP-06 | Animação por palavra desestabiliza layout da frase | E2 + E4 | Total | E2: layout estático/entrada; E4: entrada palavra a palavra no onset sem empurrar a frase (cena 2). |
| TIP-07 | Animação por sílaba fragmenta a palavra e quebra fronteiras tipográficas | E2 + E4 | Total | E2 valida a unidade visual; E4 valida a sílaba cantada/override. Nenhum dos dois sozinho fecha. |
| TIP-08 | Acentuação PT-BR quebrada, cortada ou deslocada | E2 | Total | Folha de prova por fonte/rota/efeito; critério eliminatório da cena 1. |
| TIP-09 | Textura/vídeo dentro do texto destrói legibilidade ou dessincroniza | E2 + E3 | Total | E2: silhueta/legibilidade/frame identificável; E3: vídeo dentro da palavra em composição real (cena 4). |
| TIP-10 | Máscaras e deformações destroem contraforma e identidade da letra | E2 (+E3) | Total | Faixa segura e um degrau além na cena 1; E3 confirma sob efeitos combinados. |
| TIP-11 | Borda/antialiasing serrilhado, borrado ou inconsistente ao animar | E2 + E5 | Total | E2 no tamanho final sob escala/rotação/perspectiva; E5 sob perfil prévia×final e escala. |
| TIP-12 | Legibilidade perdida em animação (movimento sem repouso) | E4 (+E2) | Total | Repouso medido por palavra nos regimes lento/rápido (cena 2); E2 dá a base estática. Limiar de leitura é aprovação de Angelo (§6). |
| TIP-13 | Fonte indisponível, substituída ou sem licença adequada | E1 + E2 | Parcial | E1: inventário/licença registrada das fontes usadas; E2: fallback detectável. **Fora:** auditoria jurídica completa das 85 famílias e de fontes futuras. |
| TIP-14 | Fonte display/manuscrita sem features OpenType esperadas ou com gesto destruído | E2 | Total | Fontes display/manuscritas reais da biblioteca na cena 1; ausência de feature registrada, não presumida. |

### 2.2 SIN — Sincronização musical (12)

| ID | Título curto (matriz) | Experimento(s) | Cobertura | Justificativa / resíduo |
|---|---|---|---|---|
| SIN-01 | Onset vocal detectado errado (cedo, tarde, falso ou perdido) | E4 | Total | Erro contra marcação manual prévia, trechos lento e rápido. Resíduo: outros gêneros/vozes fora do corpus. |
| SIN-02 | Batida/tempo estimado com deriva, síncope ou rubato | E4 | Total | Grade por seção contra referência manual; deriva medida, não presumida. |
| SIN-03 | Envelope de áudio tremido, atrasado ou mal mapeado para propriedade visual | E4 (+E3) | Total | E4 mede tremor/atraso do sinal; E3 confirma aplicado a efeito (displacement/glow) sem roubar legibilidade. |
| SIN-04 | Alinhamento palavra por palavra erra fronteira, repetição ou palavra alongada | E4 | Total | Repetições e melisma explícitos no corpus da cena 2. |
| SIN-05 | Silabificação PT-BR automática diverge da sílaba cantada | E4 | Total | Acurácia contra sílaba cantada marcada; ditongo/hiato/elisão no corpus. |
| SIN-06 | Performance cantada foge do texto escrito (elisão, melisma, respiro, improviso) | E4 | Parcial | Representação no dado é validável; improviso fora do corpus continua exigindo override (SIN-08). |
| SIN-07 | Eventos musicais mal segmentados (seção, entrada de instrumento, virada) | E4 | Parcial | Virada ancorada em evento nomeado é validável; segmentação automática geral de arranjo não fecha num corpus curto. |
| SIN-08 | Override manual insuficiente, trabalhoso ou inconsistente | E4 (+E5) | Total | Custo de correção medido no trecho e sobrevivência à troca de corte; E5: sobrevivência a re-render seletivo. |
| SIN-09 | Quantização de frame e divergência prévia × final deslocam a sincronia | E4 + E5 | Total | Regra de amostragem declarada e igual nos dois perfis; frame de entrada conferido. |
| SIN-10 | Origem de tempo do áudio diverge entre análise, render e mux final | E4 + E5 | Total | Offset zero análise→render→mux medido no arquivo final, não só na prévia. |
| SIN-11 | Vozes múltiplas (backing, coro, dueto) sem camada nem onset próprios | E4 | Parcial | Fecha só se o corpus tiver backing audível com eco; ausência registrada deixa dueto/coro denso para corpus futuro. |
| SIN-12 | Densidade da frase excede tempo de leitura e de assentamento | E4 (+E2) | Total | Regime rápido com repouso/assentamento medidos e regime de seleção declarado; limiar é de Angelo. |

### 2.3 REN — Renderização (15)

| ID | Título curto (matriz) | Experimento(s) | Cobertura | Justificativa / resíduo |
|---|---|---|---|---|
| REN-01 | Ausência de GPU e indisponibilidade de contexto WebGL/WebGPU | E1 | Total | É a pergunta fundadora do E1: contexto cria ou não, com que flags/backend. |
| REN-02 | WebGL/WebGPU em software (SwiftShader) mais lento que CPU direta | E1 + E3 + E5 | Total | E1 prova existência; custo comparável só com passe real (E3) e cena completa (E5). Sem E3/E5 seria chute. |
| REN-03 | WebGPU imaturo no Linux headless e fallback silencioso | E1 (+E5) | Total | Adapter/backend registrado por render; fallback detectado, não presumido ausente. |
| REN-04 | Divergência entre backends de software e variantes de superfície | E1 + E5 | Total | Matriz backend×cena com hash/diferença visual; E5 repete na cena complexa. |
| REN-05 | Captura headless íntegra (frame preto, buffer limpo, fonte/vídeo atrasado) | E1 + E5 | Total | E1: padrão conhecido pixel a pixel; E5: sequência longa sem frame errado silencioso. |
| REN-06 | Custo de passes full-res: blur, bloom/glow e pós empilhado | E3 + E5 | Total | Custo por passe e empilhado, resolução reduzida 1/2–1/4; aprovação depende do orçamento de Angelo (§6). |
| REN-07 | Displacement, refração e iluminação com muitas amostras | E3 | Total | Varredura amostras×resolução×qualidade na cena 5; fake × solver × pré-render comparados. |
| REN-08 | Processamento por região (ROI) incorreto: halo, corte e margem insuficiente | E3 (+E5) | Total | ROI × quadro inteiro pixel a pixel, margem derivada do efeito. |
| REN-09 | Cache e pré-render com invalidação incorreta (resultado velho) | E5 (+E3) | Total | Mutação de parâmetro/asset com cache quente × frio; E3 fornece os assets cacheáveis. |
| REN-10 | Memória máxima: frames float, passes simultâneos e processos paralelos | E5 (+E3) | Total | Pico de RSS por perfil 8-bit/float e grau de paralelismo na VM real (~7,8 GiB). |
| REN-11 | Paralelismo com contenção, ordem e estado compartilhado | E5 | Total | Serial × paralelo × fora de ordem com comparação de frames e speedup medido. |
| REN-12 | Renderização seletiva e prévia divergentes do final | E5 (+E4) | Total | Prévia ampliada × final nos mesmos `t`; E4 cobre o deslocamento de sincronia. |
| REN-13 | Preparação de assets: decodificação, escala, upload e frame exato de vídeo | E3 + E5 | Total | Decode/escala/upload separados do passe de efeito; frame-fonte por marcador. |
| REN-14 | Reprodutibilidade entre execuções, versões e máquinas | E5 | Parcial | Mesmo manifesto = mesmo frame é validável; **fora:** reprodutibilidade entre versões/máquinas futuras sem registro — vira disciplina de manifesto, não teste único. |
| REN-15 | Escalabilidade: resolução, fps, duração e nº de elementos | E5 | Parcial | Curvas tempo/memória no intervalo testado; **fora:** extrapolação para formatos futuros acima do testado. |

### 2.4 COM — Composição audiovisual (12)

| ID | Título curto (matriz) | Experimento(s) | Cobertura | Justificativa / resíduo |
|---|---|---|---|---|
| COM-01 | Árvore de cena: ordem de desenho e transform herdado ambíguos | E3 (+E5) | Total | Transforms conhecidos × posições calculadas à mão; E5 com grupos aninhados na cena 7. |
| COM-02 | Grafo de efeitos: ordem, ramificação, ciclos e custo de avaliação | E3 (+E5) | Total | Ramificação/reuso com contagem de avaliações; regra acíclica declarada. |
| COM-03 | Grafo de valores/sinais: amostragem, latência e ciclo de controle | E4 + E3 | Total | Impulsos em tempos conhecidos lidos por frame (E4) aplicados a efeito real (E3). |
| COM-04 | Compartilhamento de texturas/máscaras: aliasing, mutação e vida útil | E3 (+E5) | Total | Dois consumidores com parâmetros distintos sobre o mesmo recurso; E5 sob cache. |
| COM-05 | Combinação independente de efeitos que interagem (não comutam) | E3 | Total | Matriz de pares nas duas ordens (cena 5); ordem canônica/receitas nomeadas como saída. |
| COM-06 | Transformações e perspectiva/2.5D: amostragem, legibilidade e plano único | E3 | Total | Grade/texto em perspectiva crescente nos caminhos candidatos. |
| COM-07 | Alpha: premultiplicação, franjas e máscara com borda suave | E3 | Total | Recorte sobre fundos claro/escuro/saturado, inspeção de borda em 100%. |
| COM-08 | Espaços de cor: sRGB 8-bit × linear float, banding e blend lavado | E3 + E5 | Total | Gradientes/somas de luz 8-bit × float; E5 liga a decisão a memória/tempo. Decisão final é de Angelo com a evidência. |
| COM-09 | Profundidade e oclusão: parallax, depth e texto atrás de objeto | E3 | Total | Cena 6 (oclusão) + variante depth manual × IA; aprovação em foto não transfere para vídeo. |
| COM-10 | Máscara temporal: flicker, suavização e consistência entre frames | E3 | Total | Borda em movimento com métrica de variação de alpha entre frames. |
| COM-11 | Blend modes divergentes entre backends (FFmpeg × Canvas × shader) | E1 + E3 | Total | E1 inventaria modos disponíveis por backend; E3 mede equivalência modo×backend. |
| COM-12 | Preenchimento e refração dependentes de ordem de composição | E3 (+E2) | Total | Variar só a ordem fundo→máscara→material→efeito→brilho; E2 cobre a letra protagonista. |

### 2.5 MID — Mídia real (18)

| ID | Título curto (matriz) | Experimento(s) | Cobertura | Justificativa / resíduo |
|---|---|---|---|---|
| MID-01 | Fotografia insuficiente para o quadro vertical | E3 | Total | Foto boa × foto limite do acervo real, ficha de uso máximo registrada (cena 3). |
| MID-02 | Vídeo-fonte: frame exato, VFR e timebase | E3 (+E4) | Total | Acerto de frame e drift medidos; CFR × VFR se existir no acervo. |
| MID-03 | Sincronização de mídia com onset e com o relógio do edit | E3 + E4 | Total | Loop/trecho alinhado a onsets conhecidos; mesmo relógio do E4. |
| MID-04 | Textura: emenda, repetição e moiré | E3 | Total | Textura real em escala de uso, fundo claro × escuro. |
| MID-05 | Recorte: franja de alfa, halo e premultiplicação | E3 | Total | Mesmo protocolo de COM-07 sobre recortes reais do acervo. |
| MID-06 | Segmentação de fotografia (pessoa/objeto) | E3 | Parcial | Qualidade/custo com as ferramentas presentes (rembg em venv, modelo sem cache); **fora:** garantia para fotos futuras fora do corpus e download de modelo sem aprovação. |
| MID-07 | Rotoscopia de vídeo: instabilidade temporal | E3 | Parcial | Trecho curto calmo × movimento/oclusão; clipe longo e casos extremos ficam como orçamento de preparação por clipe. |
| MID-08 | Tracking: perda de alvo, jitter e warp de superfície | E3 | Parcial | Só fecha para o tipo de alvo/superfície do corpus; tracking genérico não é prometido. |
| MID-09 | Estimativa de profundidade: erro, flicker e desoclusão | E3 | Parcial | Depth manual × IA na cena 3/6; modelo de depth não localizado no ambiente — depende de aprovação de dependência/licença. |
| MID-10 | Vídeo dentro de texto ou forma | E3 (+E2) | Total | Palavra curta × longa, legibilidade sem conhecer a letra. |
| MID-11 | Cor: espaço, gama, faixa e blend lavado | E3 | Total | Foto × vídeo × letra na mesma cena; preto levantado/faixa errada revelados. |
| MID-12 | Reamostragem, escala, perspectiva e margem de displacement | E3 | Total | Escala/perspectiva/margem com asset real e inspeção em 100%. |
| MID-13 | Heterogeneidade da colagem (luz, grão, resolução, sombra) | E3 | Total | Com × sem unificação, julgamento registrado de Angelo — é critério de gosto com evidência, não métrica automática. |
| MID-14 | Direitos e proveniência de foto, vídeo, textura e stock | — (E1 parcial) | **Fora desta validação** | Direito de uso/publicação não se valida renderizando. E1 só produz a ficha de proveniência/licença dos assets usados nos experimentos; a decisão de uso comercial/publicação é jurídica e de Angelo (§6). |
| MID-15 | Preparação externa que perde editabilidade | E3 + E5 | Parcial | Mede o que a preparação congela e o custo de refazer; editabilidade de receitas futuras é disciplina de registro, não teste único. |
| MID-16 | Memória e IO ao compor muitas camadas full-res | E5 (+E3) | Total | Cena 7 com muitas camadas, cache quente/frio, pico de RAM/IO medido. |
| MID-17 | Oclusão e ordem de profundidade (texto atrás do artista) | E3 | Total | Cena 6 foto × vídeo, oclusão leve × pesada, contato em 100% e em movimento. |
| MID-18 | Morph e transição líquida entre mídias reais | E3 | Parcial | Morph entre o par de mídias do corpus; correspondência genérica entre mídias arbitrárias continua subespecificada nos documentos. |

### 2.6 OPE — Operação/manutenção (14)

| ID | Título curto (matriz) | Experimento(s) | Cobertura | Justificativa / resíduo |
|---|---|---|---|---|
| OPE-01 | Determinismo quebrado por relógio, aleatoriedade ou estado acumulado | E5 (+E1) | Total | Mesmo `t` = mesmo frame, seed por identidade; E1 elimina relógio de parede na captura. |
| OPE-02 | Reprodução de frame fora de ordem, em paralelo e após falha | E5 | Total | Frame isolado/paralelo/retomado com hash comparado, inclusive com vídeo-fonte. |
| OPE-03 | Licenças de software, plugin e modelo descobertas tarde | E1 | Parcial | E1 levanta licença do que cada rota exige (ex.: faixa gratuita do Remotion, modelos); **fora:** decisão financeira/jurídica final e licenças de itens futuros. |
| OPE-04 | Fontes e assets como dependência invisível | E1 + E5 | Parcial | Manifesto de render com fonte/asset/versão é validável; inventário completo do acervo é trabalho contínuo. |
| OPE-05 | Dependências ausentes e instalação em Linux | E1 | Parcial | E1 confirma o que falta por rota; instalar qualquer coisa exige autorização explícita separada — sem ela, o experimento registra a ausência como resultado. |
| OPE-06 | Compatibilidade Linux headless: navegador, GPU emulada e captura | E1 | Total | É o núcleo do E1 (mesma evidência de REN-01/03/05, lida como operação). |
| OPE-07 | Manutenção do núcleo próprio e acoplamento ao rasterizador | — (E5 parcial) | **Fora desta validação** | Manutenção ao longo de meses não se prova num experimento. E5 só evidencia acoplamento (quanto da cena é API de um rasterizador) e custo de troca de backend; dono/processo é decisão de Angelo (§6). |
| OPE-08 | Regressão visual sem rede de segurança | E5 | Parcial | As 7 cenas-padrão viram corpus de regressão inicial com hash/diferença; **fora:** a disciplina de mantê-lo a cada mudança futura. |
| OPE-09 | Deriva de versão (navegador, FFmpeg, bibliotecas, modelo) | E5 | Parcial | Re-render com uma versão alterada quantifica a deriva; **fora:** deriva futura — mitigação é manifesto + versões fixadas. |
| OPE-10 | Prévia que não prevê o final | E5 | Total | Mesma evidência de REN-12, lida como processo de aprovação. |
| OPE-11 | Cache: invalidação, colisão e crescimento | E5 (+E3) | Total | Invalidação/colisão testáveis; crescimento medido no corpus, teto de disco é política a aprovar. |
| OPE-12 | Orçamento de tempo e paralelismo sem medição | E5 (+E3) | Total | Medição completa s/frame, total, RAM, speedup; o **valor** do orçamento aceitável é de Angelo (§6) — sem ele mede-se, não se aprova. |
| OPE-13 | Proveniência e segurança de downloads (modelo, fonte, asset, plugin) | E1 | Parcial | Origem/integridade do que os experimentos precisarem; **fora:** auditoria de segurança completa e downloads futuros. Nada é baixado sem aprovação. |
| OPE-14 | Falha silenciosa e falta de observabilidade do render | E1 + E5 | Total | Frame não-vazio, backend/versões registrados, erro visível em vez de frame errado; E5 em sequência longa. |

### 2.7 Contagem de cobertura

| Grupo | Riscos | Total | Parcial | Fora desta validação |
|---|---:|---:|---:|---:|
| TIP | 14 | 13 | 1 | 0 |
| SIN | 12 | 9 | 3 | 0 |
| REN | 15 | 13 | 2 | 0 |
| COM | 12 | 12 | 0 | 0 |
| MID | 18 | 11 | 6 | 1 (MID-14) |
| OPE | 14 | 7 | 6 | 1 (OPE-07) |
| **Total** | **85** | **65** | **18** | **2** |

Nenhum risco sem destino: 65 podem fechar no escopo testado, 18 fecham parcialmente
com resíduo nomeado e 2 estão fora desta validação com justificativa e evidência
parcial associada (MID-14 direitos, OPE-07 manutenção de longo prazo). "Parcial" e
"fora" não são descarte: são a lista honesta do que a Etapa 2 **não** decide.

## 3. Ordem de execução, dependências e portões de aprovação

### 3.1 Grafo de dependências (textual)

```text
                 ┌─────────────────────────────────────────────┐
                 │ G0 — Portão inicial de Angelo               │
                 │ (autorizar Etapa 2; corpus, limiares,       │
                 │  orçamento-alvo ou "medir sem aprovar",     │
                 │  downloads/instalações permitidos ou não)   │
                 └──────────────────┬──────────────────────────┘
                                    ▼
   E1 Ambiente/backend/captura ─────┤  (fundação: sem backend e captura
        │                           │   íntegra, nenhum resultado visual
        │                           │   posterior é confiável)
        ├──────────────┬────────────┤
        ▼              ▼            ▼
   E2 Tipografia   E4 Sincronia   (preparação de assets do E3:
   (cena 1)        (cena 2)        seleção/ficha de foto, vídeo,
        │              │           textura, recorte — sem compor)
        │              │            │
        └──────┬───────┘            │
               ▼                    ▼
        G1 — Portão: núcleo tipográfico + sincronia aprovados?
             (rota(s) de texto sobreviventes; tolerância de onset;
              sílaba cantada no núcleo ou não)
               │
               ▼
   E3 Mídia/composição/efeitos (cenas 3, 4, 5, 6)
               │
               ▼
        G2 — Portão: vocabulário visual e custo por efeito aprovados?
             (ordem canônica de efeitos; o que é composição ×
              pré-render × preparação externa; cor/alpha)
               │
               ▼
   E5 Integração/desempenho/escala/regressão (cena 7)
   + comparação A/B/C/D na mesma cena representativa
               │
               ▼
        G3 — Portão final: escolha de arquitetura por Angelo
             com a matriz decisão×evidência (§4) preenchida
```

Dependências duras e por quê:

- **E1 antes de tudo.** REN-01/03/05 e OPE-06 são pré-condição de leitura de
  qualquer resultado: se o contexto não cria, cai em fallback silencioso ou a
  captura vem preta/atrasada, E2–E5 medem o artefato errado. E1 também fixa o
  manifesto (versões, flags, fontes) que torna os demais comparáveis.
- **E2 e E4 depois de E1, em paralelo entre si.** Tipografia (cena 1) e sincronia
  (cena 2) só se encontram em TIP-06/07/12 e SIN-12; o corpus e a marcação manual
  do E4 não dependem da rota de texto, e a folha de prova do E2 não depende do
  áudio. Rodar em paralelo economiza uma rodada sem perder atribuição.
- **Preparação de assets do E3 pode começar junto de E2/E4** (selecionar foto boa ×
  limite, vídeo CFR/VFR, textura, recorte, fichas de proveniência), mas a
  **composição** do E3 depende de G1: não faz sentido compor palavra com textura/
  vídeo (TIP-09/MID-10) nem oclusão de palavra (MID-17) antes de saber qual rota
  de texto sobrevive e com que repouso.
- **E5 por último.** Integração, paralelismo, cache, prévia×final e escala só têm
  significado sobre o vocabulário que G2 aprovou; medir desempenho de efeito que
  será descartado ou movido para pré-render é número sem decisão.
- **Comparação A/B/C/D é transversal, com leitura final no E5.** Cada experimento
  roda nas rotas candidatas que ainda estiverem vivas (E1 pode eliminar rota sem
  backend; E2 elimina rota sem tipografia; etc.). O E5 não é "testar as quatro do
  zero": é a cena representativa completa nas sobreviventes, com o mesmo manifesto.

### 3.2 Portões de aprovação de Angelo

| Portão | Antes de | Angelo aprova/decide | Se reprovar |
|---|---|---|---|
| **G0** | E1 | Autorizar a Etapa 2; corpus (trechos, fontes, fotos/vídeos); limiares (tolerância de onset, legibilidade/repouso, borda/recorte); orçamento-alvo de tempo ou instrução explícita de "medir sem critério de aprovação"; o que pode ser baixado/instalado (modelos, bibliotecas JS, bindings) e o que não pode | Não começa; ou começa só a parte documental/inventário |
| **G1** | E3 (composição) | Rota(s) de texto sobreviventes; sílaba cantada no núcleo com override ou fora; tolerância de sincronia confirmada com o erro medido; custo de override aceitável | Repete E2/E4 com outra rota/corpus, ou reduz promessa (ex.: palavra em vez de sílaba) por decisão registrada |
| **G2** | E5 | Vocabulário de efeitos e ordem canônica; lugar de cada efeito pesado (composição × pré-render × preparação); espaço de cor/alpha; qualidade visual das cenas 3–6 | Efeito muda de lugar/resolução/envelope temporal — não é eliminado do vocabulário sem decisão dele |
| **G3** | Qualquer implementação | Arquitetura A/B/C/D (ou híbrido declarado) com a evidência do §4; orçamento de tempo final; GPU futura entra ou não no fluxo; licenças aceitas | Volta-se ao experimento cuja evidência faltou; nenhuma implementação começa sem G3 |

Regra dos portões: experimento não se autoaprova. Número medido sem limiar
pré-aprovado é relatório, não aprovação — é a lição de OPE-12/PEND §11.

### 3.3 O que pode paralelizar (e o que não pode)

- **Pode:** E2 ∥ E4; preparação/seleção de assets do E3 ∥ E2/E4; levantamento
  documental de licenças/proveniência (E1) ∥ qualquer experimento; marcação manual
  de onsets do corpus ∥ E1/E2.
- **Não pode:** E3-composição antes de G1; E5 antes de G2; comparação A/B/C/D
  "final" antes de E5; qualquer experimento visual antes de E1 fechar captura
  íntegra na rota que ele usa.
- **Paralelismo de máquina ≠ paralelismo de frentes:** rodar dois renders pesados ao
  mesmo tempo na VM de 4 vCPUs/~7,8 GiB contamina a medição de tempo/memória
  (REN-10/11). Medições de E3/E5 devem ser sequenciais na máquina, mesmo que as
  frentes de análise avancem em paralelo.

## 4. Critérios para escolher A/B/C/D depois dos testes (sem escolher agora)

### 4.1 Regras de decisão propostas

1. **Eliminação antes de pontuação.** Falha em critério eliminatório reprova a rota
   como núcleo, por melhor que seja o resto: acento/shaping/repouso (E2), captura
   íntegra e determinismo (E1/E5), sincronia dentro da tolerância aprovada (E4).
   É o teste de eliminação tipográfico de PROPOSTAS §8.5 generalizado.
2. **Mesma cena, mesmo manifesto, mesmo orçamento.** Só se compara A/B/C/D com a
   cena representativa idêntica, versões/flags/fontes registradas e estado de cache
   declarado (quente × frio). Número sem manifesto não entra na matriz.
3. **Evidência medida > documentação de biblioteca.** Capacidade declarada em doc
   oficial conta como hipótese; o que decide é o resultado em E1–E5 nesta VM.
4. **Custo total, não só s/frame.** Tempo de preparação de assets, custo de
   override manual, tempo até a primeira prévia útil, memória e manutenção própria
   entram com o mesmo peso formal que o tempo de render.
5. **Licença e dependência são critério, não rodapé.** Faixa gratuita do Remotion,
   licença de modelo/fonte/plugin e presença real da dependência no ambiente
   (E1/OPE-03/05) podem eliminar rota viável tecnicamente.
6. **Empate técnico decide-se por reversibilidade.** Se duas rotas passarem, prefere
   -se a que mantém modelo de cena/tempo separado do rasterizador (migração CPU→GPU
   futura sem reescrever a cena), conforme ANALISE §7.2.

### 4.2 Matriz decisão × evidência (a preencher com E1–E5)

| Critério de decisão | Evidência que o alimenta | A. Própria + CPU navegador | B. Remotion | C. PixiJS | D. Python CPU |
|---|---|---|---|---|---|
| Backend existe e captura íntegra headless | E1 (REN-01/03/05, OPE-06) | a medir | a medir | a medir (ponto mais frágil esperado) | não depende de navegador — confirmar por construção |
| Tipografia protagonista (shaping, variável, glifo, textura na letra) | E2 cena 1 (TIP-01…14) | a medir (DOM/SVG/Canvas × CanvasKit) | a medir (herda navegador) | a medir (texto como textura/máscara) | a medir (peças a montar; HarfBuzz sem binding hoje) |
| Sincronia palavra/sílaba e override | E4 cena 2 (SIN-01…12) | a medir | a medir | a medir | a medir (modelo próprio; prévia interativa ausente) |
| Efeitos combináveis ricos e ordem canônica | E3 cena 5 (COM-05/12, REN-06/07) | a medir (efeito por pixel é código próprio) | a medir (efeito dentro de componente) | a medir (vocabulário shader mais rico; custo em software) | a medir (cada efeito é projeto) |
| Mídia real: foto/vídeo/textura/recorte/oclusão | E3 cenas 3/4/6 (MID-01…18) | a medir | a medir (frame exato de vídeo é ponto frágil) | a medir | a medir (libvips/OpenCV ausentes/presentes por venv) |
| Desempenho na VM (s/frame, total, RAM, paralelismo) | E5 cena 7 (REN-02/06/10/11/15, OPE-12) | a medir | a medir (custo DOM por frame) | a medir (emulação CPU) | a medir |
| Determinismo, prévia fiel, cache, regressão | E5 (OPE-01/02/08/10/11, REN-09/12/14) | a medir | a medir (modelo de frame puro é o contrato) | a medir | a medir |
| Tempo até o primeiro edit completo | E3+E5 (registro de esforço) | esperado maior (construir motor) | esperado menor | intermediário | esperado maior |
| Manutenção própria e acoplamento | E5 parcial (OPE-07) + julgamento | núcleo próprio total | dependência React/API/licença | acoplamento à API Pixi | núcleo próprio total |
| Licença/terceiro | E1 (OPE-03/13, TIP-13, MID-14) | sem licença de núcleo | faixa gratuita limitada — confirmar uso | livre (confirmar) | livre nas peças (confirmar por peça) |
| Evolução com GPU futura | E1+E5 (separação modelo×rasterizador) | troca de backend | parcial | caminho rápido natural | fraca |

As células "a medir/esperado" são hipóteses dos documentos da Etapa 1, **não**
resultados. A matriz só vira decisão em G3, preenchida com números e pranchas dos
experimentos e com os pesos que Angelo der a velocidade × qualidade × flexibilidade
(§6). Nenhuma soma de pontos substitui os critérios eliminatórios da regra 1.

## 5. Estratégias alternativas para as limitações da VM

Limitação central: **sem GPU, 4 vCPUs, ~7,8 GiB RAM com pouca folga** — todo passe
é CPU, inclusive shader emulado, e 1080×1920 custa ~8,3 MB/frame RGBA8 por passe
(~33 MB float). As estratégias abaixo não eliminam recurso criativo: mudam o
**lugar** (composição × pré-render × preparação externa), a **resolução de
trabalho** ou o **envelope temporal** do efeito, como já consolidado na matriz §5.

| Estratégia | Como compensa a VM | Experimento que a valida | Risco que ela mesma cria |
|---|---|---|---|
| Preparação externa de assets (segmentação, rotoscopia, depth, tracking, limpeza de borda, normalização de vídeo/cor, pré-escala ao tamanho de uso) | Tira inferência e decode/escala do caminho por frame; composição consome máscara/alpha como dado revisado | E3 (MID-06/07/09/15, REN-13); custo amortizado medido em E5 | Perda de editabilidade e receita a registrar (MID-15); refazer quando a entrada muda |
| Cache por conteúdo (camada estática, máscara, depth, mapa, loop, textura) com chave completa e versionada | Frame repetido/prévia não recalcula o que não mudou | E5 (REN-09, OPE-11), assets vindos do E3 | Invalidação errada = resultado velho silencioso; crescimento de disco |
| Pré-renderização de efeito pesado (solver de fluido, god rays com oclusão, glow estático, loop de fumaça/partículas, mapa de displacement) | Custo alto uma vez, barato por uso; prévia rápida | E3 cena 5/7 variantes (REN-06/07); reuso medido em E5 | Loop reconhecível; não reage à batida/letra do edit; editabilidade |
| Resolução reduzida para luz/blur (1/2–1/4), pirâmide, ROI com margem derivada do efeito | Corta passes full-res, o termo dominante da conta passes×área | E3 (REN-06/08, COM-08) | Halo cortado, banding, divergência prévia×final (REN-12) |
| CPU direta em vez de GPU emulada (Skia CPU/Canvas 2D/libvips/OpenCV/FFmpeg onde o passe é simples) | Evita tradução de API, JIT de shader e cópias do SwiftShader | E1+E3+E5 (REN-02/04) | Vocabulário de shader rico fica mais caro de construir (proposta A/D) |
| Envelope temporal do efeito caro (só no impacto/onset, não o tempo todo) | Efeito-assinatura existe sem pagar full-res em todo frame | E3 (SIN-03 aplicado), E5 custo total | Transição de entrada/saída do efeito precisa de direção para não parecer corte |
| Prévia em perfil reduzido pelo **mesmo modelo** (escala, qualidade de blur, nº de partículas) | Aprovar movimento/sincronia sem esperar o final | E5 (REN-12, OPE-10), E4 (SIN-09) | Prévia que aprova o que o final reprova, se os perfis divergirem |
| Render seletivo/retomável por trecho e paralelo por fatias com seed por identidade | Corrigir um trecho sem re-renderizar o edit; usar os 4 vCPUs sem estado compartilhado | E5 (REN-11, OPE-01/02) | Contenção de memória/swap; divergência por ordem se houver estado oculto |
| Fake dirigível antes de solver (displacement com ruído suave, sprite de feixe, sombra/blend como luz) | Vocabulário completo em custo M em vez de MA, reagindo à letra | E3 (REN-07, COM-05/12) | Fake reconhecível se a cena pede fotografia — aí pré-render/preparação assumem |
| GPU futura fora da VM (máquina de Angelo ou nuvem) para o render final pesado, mantendo modelo separado do rasterizador | Remove o teto da VM sem reescrever a cena | Só evidência indireta: E1/E5 medem o teto atual e o acoplamento (OPE-07 parcial) | **Decisão de Angelo** (§6): muda REN-01…03 de bloqueio para opção; custo/fluxo/licença próprios. Não é premissa desta consolidação |

## 6. Cronograma lógico por entregáveis (sem prazos inventados)

Sequência e dependências apenas — nenhum prazo é proposto, porque nenhum documento
mediu tempo de experimento nem Angelo definiu orçamento. Cada linha só começa com o
portão anterior aprovado.

| Ordem | Entregável | Entradas | Saídas (evidência) | Portão de saída |
|---|---|---|---|---|
| 0 | Ata de abertura da Etapa 2 | Documentos da Etapa 1 + esta consolidação | Corpus, limiares, orçamento-alvo ou "medir sem aprovar", permissões de download/instalação registradas | **G0** |
| 1 | E1 — Relatório de ambiente/backend/captura | VM revalidada, Chrome for Testing localizado, FFmpeg, fontes | Backend efetivo por rota, captura íntegra provada ou reprovada, manifesto de versões/flags, fichas de licença/proveniência, lista do que falta por rota | G0→ (sem portão próprio; bloqueia os demais se captura falhar) |
| 2a | E2 — Prancha e relatório de tipografia (cena 1) | Rotas vivas do E1, fontes reais da biblioteca, corpus PT-BR | Rota(s) de texto aprovadas/reprovadas por critério eliminatório, faixa segura de deformação, custo por frame da cena | **G1** (junto com 2b) |
| 2b | E4 — Relatório de sincronia (cena 2) | Trechos lento/rápido, marcação manual prévia, dado de onset/alinhamento/sílaba | Erro de onset/palavra/sílaba, custo de override, offset prévia×final×mux, decisão sobre sílaba cantada | **G1** (junto com 2a) |
| 3 | E3 — Pranchas e relatório de mídia/composição/efeitos (cenas 3–6) | Assets preparados com ficha, rota de texto de G1, vocabulário de efeitos | Ordem canônica de efeitos, lugar de cada efeito pesado, cor/alpha decididos com evidência, custo atribuível por passe/efeito | **G2** |
| 4 | E5 — Relatório de integração/desempenho (cena 7) + matriz A/B/C/D preenchida | Vocabulário de G2, cena representativa completa | s/frame, total, RAM, speedup, hash de determinismo, prévia×final, corpus de regressão inicial, matriz decisão×evidência completa | **G3** |
| 5 | Ata de decisão de arquitetura | Matriz preenchida + pesos de Angelo | Arquitetura escolhida (ou retorno a experimento), orçamento final, licenças aceitas, próximos passos de implementação — **fora desta etapa** | **G3** aprovado |

## 7. Limitações e decisões que ainda exigirão aprovação de Angelo

### 7.1 Limitações desta consolidação e da validação proposta

- Os cinco experimentos são **agrupamento proposto** (§1): os documentos não os
  nomeiam. Se outra frente os definiu diferente, remapear por conteúdo.
- "Total" é sempre **no escopo testado** (corpus, fontes, trechos, backend). Corpus
  curto não prova gênero/voz/fonte/mídia futuros — é o resíduo dos 18 parciais.
- MID-14 (direitos) e OPE-07 (manutenção de longo prazo) **não fecham** nesta
  validação, por natureza.
- Sem orçamento-alvo de Angelo, E3/E5 medem desempenho mas **não aprovam**
  desempenho (OPE-12).
- Nenhum número de desempenho desta consolidação é medição: são contas de área e
  hipóteses documentais herdadas.
- Dependências citadas mas ausentes (bibliotecas JS, CanvasKit, libvips, binding
  HarfBuzz, modelo rembg/depth) só entram se Angelo autorizar download/instalação;
  sem autorização, a ausência é o resultado registrado do E1.

### 7.2 Decisões pendentes (herdadas da matriz §8 e de PENDENCIAS §11)

1. Render final sempre nesta VM, ou pode usar máquina com GPU quando o efeito pedir?
2. Orçamento aceitável de tempo para prévia e final (duração/fps de referência).
3. Prioridade velocidade × qualidade × flexibilidade quando houver conflito; grau
   de liberdade criativa e recursos inegociáveis, mesmo pesados.
4. O que precisa ser tempo real e o que pode ser pré-renderizado/preparado
   externamente.
5. Restrições financeiras e de licenciamento (ferramentas comerciais, fontes pagas,
   modelos restritivos, uso comercial dos edits, faixa do Remotion).
6. Sílaba cantada PT-BR no núcleo desde o início, com override manual?
7. Rotoscopia/depth/tracking podem depender de modelos externos, ou fora do núcleo?
8. Alvo inicial 1080×1920 confirmado, com evolução posterior para onde?
9. Limiares: tolerância de sincronia, legibilidade mínima, borda/recorte aceitável,
   tempo de preparação de assets, teto de cache.
10. Quem mantém núcleo e acervo (fontes, assets, direitos) ao longo do tempo.
11. Qual proposta aprofundar primeiro se G0 quiser reduzir rotas antes de E2–E5
    (reduzir rota é decisão dele, não eliminação silenciosa desta frente).

## 8. Recursos/assets consolidados necessários aos cinco experimentos

### 8.1 Comuns a todos

- Manifesto de render único (versões, flags, backend, fontes, seeds, parâmetros,
  estado de cache) — sem ele nenhum número é comparável.
- Corpus fechado e fichado antes de G0: trechos de música, frases PT-BR, fontes,
  fotos, vídeos, texturas, recortes, com proveniência/licença registradas.
- Critérios/limiares aprovados por experimento **antes** da execução (portões §3.2).
- Registro de medição padronizado: cena/assets, resolução/fps/duração, perfil,
  backend efetivo, repetições, mediana/dispersão de s/frame, pico de RAM,
  diferença visual vs. referência, julgamento visual de Angelo quando for gosto.
- Espaço de disco para cache/pré-renders do corpus e política de teto (a aprovar).

### 8.2 Por experimento

| Experimento | Recursos/assets necessários | Estado conhecido (matriz) |
|---|---|---|
| E1 | Chrome for Testing localizado; FFmpeg/ffprobe; inventário de fontes do sistema e da biblioteca do projeto; lista de dependências por rota A/B/C/D com licença; padrões de captura de cor/posição conhecidas | Chrome 158 presente fora do PATH, backend desconhecido; FFmpeg 8.1.2 presente; bibliotecas JS ausentes no escopo checado; HarfBuzz sistema sem binding Python |
| E2 | Frase PT-BR com acentos/cedilha/ditongo/hiato/par de kerning; palavra-herói e tamanho de leitura; fontes reais: display, manuscrita, variável com eixo útil (biblioteca tem 22 arquivos variáveis); textura e vídeo de frame identificável para preenchimento; fundo fotográfico e chapado | Biblioteca de 85 famílias presente, OFL amostrado e não auditado; CanvasKit/Skia como biblioteca ausente |
| E4 | Trecho lento de ataque suave + trecho rápido de refrão; marcação manual de onsets/palavras feita **antes** da saída automática; palavra alongada (melisma), elisão, sílaba tônica; backing audível ou registro de ausência; virada de seção; áudio com origem de tempo única | Peças no venv (librosa, faster-whisper, demucs) presentes mas não conectadas nem avaliadas em canto — são candidatas a testar, não solução presumida |
| E3 | Foto boa × foto limite do acervo; vídeo CFR e VFR se existir, calmo × movimento rápido/oclusão; textura real; recorte de artista (foto e vídeo); objetos de colagem; máscaras/depth preparados; variantes de efeito pesado uma por vez (bloom, god rays, partículas, displacement, fumaça fake) | OpenCV/rembg/ONNX só em venvs; modelo rembg sem cache (download exige aprovação); modelo de depth não localizado; MediaPipe ausente |
| E5 | Cena 7 completa (tudo junto, variantes um efeito pesado por vez); perfis prévia/final; fatias de render paralelo/retomado; as 7 cenas-padrão como corpus de regressão; cena representativa idêntica para A/B/C/D sobreviventes | VM 4 vCPUs/~7,8 GiB é o teto medido; nenhum benchmark prévio existe para comparar |

### 8.3 O que não é recurso desta etapa

Implementação do motor, edit final publicável, postagem, compra de licença/fonte/
modelo e qualquer download/instalação não autorizado em G0. Os experimentos produzem
**evidência para decidir**, não o produto.

---

*Fim da frente de consolidação. Somente planejamento documental: nenhum código,
protótipo, instalação, benchmark, render ou modificação de projeto; nenhuma
arquitetura escolhida. Próximo passo depende de autorização explícita de Angelo
(portão G0).*

---

## Tabela final — experimento, prova, evidência e decisão

| Experimento | O que precisa provar | Evidência esperada | Decisão habilitada |
|---|---|---|---|
| 1. Ambiente gráfico | Quais caminhos (Chrome headless, SVG, Canvas 2D, WebGL, WebGPU, SwiftShader, Skia/CanvasKit, CPU, FFmpeg) realmente funcionam na VM, com que backend, custo e reprodutibilidade | Matriz caminho × backend × correção × tempo/CPU/memória, hashes de reprodutibilidade, cartela de correção | Família de rasterizador candidata, necessidade demonstrada de GPU, contrato de captura, instalações a aprovar |
| 2. Núcleo tipográfico | Shaping OpenType PT-BR correto com glifos animados independentemente sem perder layout, ligaduras, kerning, acentos, fonte variável, textura/máscara/deformação/perspectiva | Folhas de prova, posições de origem vs. repouso, controle negativo acusado, cenas-padrão 1 e 2 | Fonte de verdade tipográfica; fonte variável como núcleo ou efeito; efeitos tipográficos aprovados |
| 3. Composição e efeitos | Efeitos combinados com controle independente sobre foto/vídeo/camadas/alpha/oclusão, incluindo efeito novo não previsto, sem destruir o visual | Matriz de combinações, cenas-padrão 3–7, custo por estratégia (CPU/GPU/híbrido/pré-render/cache/ROI/resolução) | Sistema de composição e organização de efeitos; lugar dos efeitos pesados |
| 4. Sincronização musical | Dado musical (batida, onset, envelope, palavra, sílaba) com erro medido contra referência manual e correção manual viável a 30 fps | Erros em ms/frames por caso difícil, custo de correção, demonstração de controle visual da entrada | Arquitetura de produção do dado de sincronia |
| 5. Cena representativa | Cena vertical completa renderizada em vídeo, prévia fiel ao final na mesma lógica de composição e temporalidade | Vídeo 1080×1920/30 fps, comparação prévia × final, custo e determinismo medidos | Escolha de arquitetura do motor |

## Encerramento

Este documento é o plano completo da Etapa 2. **Nada foi implementado**: nenhum código, protótipo, teste executável, instalação ou modificação de projeto, dependência, ambiente ou configuração foi realizado; apenas especificação documental e inspeção somente-leitura registrada nas frentes. O Experimento 1 **não** foi iniciado. Aguarda-se a revisão e a aprovação explícita de Angelo para qualquer execução.

