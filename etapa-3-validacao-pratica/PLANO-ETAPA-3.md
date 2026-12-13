# PLANO — Etapa 3 (vertical slice) do motor de vídeos musicais

Escrito **antes** de codificar (2026-12-13), na ordem real de execução planejada.
Escopo: prova vertical integrada pequena e real. Não é o motor inteiro, não congela
arquitetura, não é produção de 40 s+, não é a bateria dos Experimentos 3–5.

## 1. Cena / storyboard temporal / camadas

Formato: **1080×1920, 30 fps, 10,0 s (300 frames)**, MP4 offline (H.264 + AAC).
Frase original (letra inventada para a prova, sem obra de terceiros):
**“meu coração, não esquece a manhã de açúcar e café!”**
(ç, ã, ú, é, vírgula, exclamação — acentos/cedilha/pontuação no mesmo run/linhas.)

Composição (poster de edit musical, fundo creme → noite):

| Camada (fundo→frente) | Conteúdo | Origem/licença |
|---|---|---|
| 1. Fundo | gradiente creme→areia (estado A) cruzando para verde-petróleo escuro (estado B); grão determinístico (blend overlay) | sintético, código próprio |
| 2. Vídeo em arco | “pôr do sol sobre o mar”: céu em gradiente animado, sol subindo/descendo, faixas de mar com brilho móvel — **mídia sintética gerada por código, declarada** (não é foto/vídeo real) — recortado por **máscara em arco** (topo semicircular), com sombra suave | sintético declarado |
| 3. Eyebrow | `MANHÃ DE AÇÚCAR` pequeno, tracking manual por origens fixas | Montserrat variável (OFL 1.1) |
| 4. Palavra-herói | `coração` enorme (Fraunces variável), **preenchida pela textura/vídeo sintético** (mar animado dentro dos glifos), contorno/sombra | Fraunces (OFL 1.1) + sintético |
| 5. Frase | `meu coração, não esquece` / `a manhã de açúcar e café!` (Montserrat variável, wght animado, layout fixo) | Montserrat (OFL 1.1) |
| 6. Assinatura | `não esquece!` em Caveat, stagger por cluster | Caveat (OFL 1.1) |
| 7. Efeitos | sombra+blur (arco e herói), displacement ondulado (textura do herói + leve no arco), blend overlay do grão + vinheta — controles independentes em `config/cena.json` | código próprio |

Storyboard (tempos finais amarrados aos onsets detectados do áudio, §3):

- **0,0–1,2 s** — arco revela (máscara cresce), sol sobe; eyebrow entra por palavra.
- **~1,2–3,5 s** — herói `coração` entra **por cluster/glifo** (stagger, sobe+fade), textura do mar fluindo dentro das letras; wght da Fraunces anima.
- **~3,5–6,0 s** — frase entra **por palavra** (stagger palavra a palavra nos onsets), wght Montserrat 350→820 com origens fixas (sem reflow).
- **~6,0–7,5 s** — **transição de estado A→B**: fundo creme→noite, sol vira lua no arco, cores do texto cruzam, displacement pulsa num onset forte e decai.
- **7,5–8,8 s** — assinatura Caveat entra por cluster; wght retorna ao valor de referência; displacement→0.
- **8,8–10,0 s** — repouso tipográfico (dy=0, alfa=1, wght=referência) — comparável ao controle estático; só o vídeo sintético continua vivo.

## 2. Reuso do Experimento 2: literal × adaptação

**Literal (copiado/adaptado com crédito no código):**
- Helper C `glyphid.c` (complemento glyph-ID): shaping do run completo via HarfBuzz
  (scale=size×64, 1/64 px), rasterização por **glyph ID** via FreeType
  (`FT_Load_Glyph`+`FT_Render_Glyph`, outline traduzido pela fração subpixel),
  composição alpha-over float32. Nenhum `ImageDraw.text`, nenhum re-shaping de substring.
- `apply_coords` de `hb_var.c`: mesmas coordenadas em `hb_font_set_variations` +
  `FT_Set_Var_Design_Coordinates` (eixo não citado = default fvar).
- Fontes já inventariadas no Exp2 (Montserrat/Fraunces/Caveat variáveis, OFL 1.1,
  arquivos na biblioteca MPB do workspace, hashes registrados).

**Adaptação (novo nesta etapa):**
- Helper estendido (`codigo/glyphid_var.c`): campo de coordenadas variáveis por
  requisição de bitmap/shape — o `glyphid.c` original não aceitava coords.
- Wrapper Python `hb_shape_seguro`: única porta de shaping; valida glyph 0 (.notdef)
  = falha explícita, clusters monotônicos, registra nº de chamadas de shaping
  (prova de não re-shaping durante a animação: shaping 1× por run, antes dos frames).
- Timeline determinística `render(t)` em Python+NumPy+Pillow; áudio sintetizado +
  detecção de onsets; métricas/seek/reprodutibilidade.

## 3. Tecnologia mínima por função (ambiente real verificado)

Ambiente: Ubuntu, Python 3.12.3 do sistema com **Pillow 10.2.0 + NumPy 1.26.4**
(OpenCV **não** está no python do sistema — não instalar; não é necessário),
FFmpeg/ffprobe 8.1.2, gcc 13.3, HarfBuzz 8.3.0, FreeType 2.13.2 (pkg-config),
4 CPUs, ~8 GB RAM, sem GPU. **Nada será instalado/baixado.**

| Função | Tecnologia | Por quê |
|---|---|---|
| Shaping run completo | HarfBuzz via helper C | rota aprovada Exp2 (glyph-ID) |
| Raster glyph ID + eixo variável | FreeType via helper C | idem; coords FT=HB |
| Composição/efeitos/máscaras | NumPy float32 + Pillow (blur) | aprovado Exp1; determinístico |
| Áudio | síntese NumPy (obra original) → WAV | legal, sem terceiros |
| Onsets | envelope de energia + derivada (NumPy) | método simples, registrado |
| Encode | FFmpeg pipe rawvideo → libx264 + AAC | aprovado Exp1 |

Áudio: trilha instrumental **original sintetizada por código** (acordes +
percussão sintetizados, ~96 BPM, 10 s) — licença: obra própria gerada nesta
etapa, declarada no relatório. Sem voz ⇒ valida batida/onset instrumental,
**não** sílaba vocal (declarado). Detector roda sobre o WAV final; ≥3 eventos de
animação usam timestamps detectados; `config/eventos.json` é editável (override
manual) e o renderer lê dele.

## 4. Comandos reproduzíveis (ordem real)

```bash
cd ~/workspace/motor-validacao/etapa-3
gcc -O2 -o codigo/glyphid_var codigo/glyphid_var.c $(pkg-config --cflags --libs harfbuzz freetype2) -lm
python3 codigo/gerar_audio.py        # audio/trilha.wav + dados/audio.json
python3 codigo/detectar_onsets.py    # config/eventos.json (editável) + dados/onsets.json
python3 codigo/render.py             # video/etapa3_vertical_slice.mp4 + frames-chave + métricas
python3 codigo/verificar.py          # reprodutibilidade, seek, repouso, clipping, ffprobe
```

## 5. Critérios quantitativos e limites

- MP4: 1080×1920, 30 fps, 10,0±0,1 s, H.264+AAC (ffprobe).
- Repouso tipográfico × controle estático (mesma rota glyph-ID): **diff = 0 px**
  na máscara alfa do texto no frame final.
- Reprodutibilidade: 2 renders completos → frames-fonte com hash idêntico
  (MP4 pode diferir por encoder; a prova é nos frames + framemd5).
- Seek fora de ordem: frames isolados renderizados fora de ordem com hash igual
  aos mesmos frames do render sequencial.
- Clipping: bbox de tinta de cada run dentro das margens (≥40 px das bordas)
  inclusive no wght máximo; acentos/cedilha presentes (glyph names no shaping).
- Layout fixo: origens dos glifos idênticas entre wght mínimo/máximo (só a
  rasterização muda); largura de tinta pode variar — medido e reportado.
- Sincronia: ≥3 eventos com |t_animação − t_onset_detectado| ≤ 1 frame (33 ms).
- Métricas: tempo total, FPS médio de render, ms/frame, pico RAM (ru_maxrss),
  CPU (tempo de processo), espaço temporário; logs + exit codes; falha explícita
  (exceção ⇒ exit ≠ 0, nada de frame silenciosamente errado).
- Limites declarados: mídia do arco/herói é sintética (não prova foto real);
  áudio sem voz (não prova sílaba); 10 s não prova vídeo longo; sem GPU.

## 6. Dependências e licenças verificadas

- Montserrat[wght].ttf, Fraunces[SOFT,WONK,opsz,wght].ttf, Caveat[wght].ttf —
  SIL OFL 1.1 (OFL.txt ao lado de cada arquivo na biblioteca MPB; hashes no relatório).
- HarfBuzz (MIT-like), FreeType (FTL/GPL), Pillow (HPND), NumPy (BSD),
  FFmpeg (LGPL/GPL conforme build) — já instalados no sistema, nada baixado.
- Áudio e mídia visual sintética: gerados por código próprio nesta etapa.
