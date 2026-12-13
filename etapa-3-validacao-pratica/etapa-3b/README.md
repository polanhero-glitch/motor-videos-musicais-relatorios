# Etapa 3B — código reproduzível da Etapa 3 (vertical slice)

Cópia de trabalho do código da Etapa 3 com a correção de reprodutibilidade
exigida pelo parecer: **nenhum caminho absoluto de fonte**. A cena em si não
mudou — `verificar.py`, `gerar_audio.py`, `detectar_onsets.py`,
`glyphid_var.c`, `config/cena.json` e `config/eventos.json` são idênticos
aos da Etapa 3; só `codigo/cena.py` e `codigo/render.py` mudaram
(ver `PATCH-REPRODUTIBILIDADE.diff`), mais o novo `config/fontes.json`.

Prova vertical integrada (10 s, 1080×1920, 30 fps). Mídia e áudio são
**sintéticos, gerados por código** (declarado). O helper compilado
`codigo/glyphid_var` **não** acompanha esta cópia: compila no clone (passo 3).

## Assets externos — declarado, não escondido

As 3 fontes variáveis **não estão neste repositório/pasta**. São assets
externos sob **SIL Open Font License 1.1**, declarados com tamanho e
SHA-256 exatos em `config/fontes.json`:

| Fonte | Arquivo (relativo à raiz das fontes) | Bytes | SHA-256 |
|---|---|---:|---|
| Montserrat | `montserrat/Montserrat[wght].ttf` | 744.936 | `0f7b311b2f3279e4eef9b2f968bcdbab6e28f4daeb1f049f4f278a902bcd82f7` |
| Fraunces | `fraunces/Fraunces[SOFT,WONK,opsz,wght].ttf` | 360.440 | `177ff6c0f14e5550a3c624247cd1189611d4eb65d000b14944c63d967958abbb` |
| Caveat | `caveat/Caveat[wght].ttf` | 403.648 | `0bdb6b660482d31531b3945849fba5916b3ef8695da7024a9e6b9ee3c4157988` |

Origem real dos bytes usados na Etapa 3 (workspace de Angelo, biblioteca
MPB): `workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/{montserrat,
fraunces,caveat}/`, cada uma com seu `OFL.txt` ao lado. Origens públicas
declaradas nos `OFL.txt`: Montserrat —
`https://github.com/JulietaUla/Montserrat.git`; Fraunces —
`https://github.com/undercasetype/Fraunces`; Caveat —
`https://github.com/googlefonts/caveat`.

**Limite honesto:** baixar hoje da origem pública pode trazer bytes de
outra versão. O gate (abaixo) exige os bytes exatos da tabela e **falha**
se divergirem — isso é proposital: renderizar com fonte diferente e chamar
de reprodução seria falso. Reprodução exata = mesmos bytes (cópia da origem
acima). Como a OFL 1.1 permite redistribuir a fonte com a licença, uma
decisão futura do coordenador/Angelo pode incluir as 3 fontes + `OFL.txt`
no repositório e eliminar este asset externo; nesta frente isso **não**
foi feito.

## Como a raiz das fontes resolve

Nesta ordem (`codigo/cena.py:_carregar_config_fontes`):

1. Variável de ambiente **`MOTOR_FONTES_RAIZ`** (nome configurável em
   `config/fontes.json:variavel_ambiente_raiz`), se definida e não vazia.
   Caminho relativo nela resolve a partir do diretório de trabalho atual.
2. Senão, `raiz_padrao_relativa` de `config/fontes.json` (padrão:
   **`fontes/`**), resolvida a partir da raiz do projeto (pasta-mãe de
   `codigo/`) — ou seja, num clone limpo basta pôr as fontes em
   `fontes/montserrat/…`, `fontes/fraunces/…`, `fontes/caveat/…`.

**Gate pré-render:** `cena.verificar_fontes()` confere existência, tamanho
e SHA-256 das 3 fontes antes de qualquer shaping/render (chamado no início
de `render.py:main` e de `cena.construir_runs`). Fonte ausente ou
divergente ⇒ erro explícito nomeando fonte, caminho esperado/obtido,
tamanhos e hashes, exit ≠ 0, nenhum frame gerado. Conferir só o gate, sem
renderizar: `python3 codigo/cena.py --verificar-fontes`.

## Reprodução a partir de clone limpo

Pré-requisitos de sistema (versões da execução original da Etapa 3,
`metricas/versoes.txt`): Python 3.12.3 com Pillow 10.2.0 + NumPy 1.26.4,
FFmpeg/ffprobe 8.1.2, gcc 13.3.0, HarfBuzz 8.3.0 e FreeType 2.13.2
(via `pkg-config harfbuzz freetype2`). Nada disso é instalado por este
código; em outra máquina/versões, pixels podem divergir — o que o gate
garante é só a identidade das fontes.

```bash
# 0. clone limpo: esta pasta como raiz (codigo/ config/ fontes/ ...)
cd etapa-3b   # ou a pasta onde o coordenador publicar este codigo

# 1. fontes (asset externo): uma das duas formas
#    a) apontar para uma raiz existente com as subpastas montserrat/fraunces/caveat
export MOTOR_FONTES_RAIZ=/caminho/para/biblioteca/fontes
#    b) ou copiar as fontes para ./fontes/ mantendo as subpastas, sem a variavel

# 2. conferir o gate antes de tudo (deve imprimir OK nas 3 fontes)
python3 codigo/cena.py --verificar-fontes

# 3. compilar o helper HarfBuzz+FreeType (nao acompanha o clone)
gcc -O2 -o codigo/glyphid_var codigo/glyphid_var.c $(pkg-config --cflags --libs harfbuzz freetype2) -lm

# 4. pastas de saida (num clone sem os .gitkeep)
mkdir -p audio dados frames metricas video

# 5. audio sintetico + onsets/eventos editaveis
python3 codigo/gerar_audio.py      # audio/trilha.wav + dados/audio.json
python3 codigo/detectar_onsets.py  # config/eventos.json + dados/onsets.json

# 6. render completo + verificacoes
python3 codigo/render.py           # video/etapa3_vertical_slice.mp4 + frames-chave + metricas
python3 codigo/verificar.py        # reprodutibilidade/seek/repouso/clipping/efeitos/ffprobe
```

Frame isolado (seek): `python3 codigo/cena.py 5.0 /tmp/frame.png`.
Override manual de sincronia: editar `t` em `config/eventos.json` e
re-renderizar. Efeitos independentes em `config/cena.json`.

## Estrutura desta pasta

- `codigo/` — `cena.py` (`render(t)` + gate de fontes), `render.py`,
  `verificar.py`, `gerar_audio.py`, `detectar_onsets.py`, `glyphid_var.c`
- `config/` — `fontes.json` (assets externos + hashes), `cena.json`,
  `eventos.json`
- `fontes/` — vazia no clone (`.gitkeep`): destino padrão das fontes
- `audio/ dados/ frames/ metricas/ video/` — saídas (`.gitkeep` no clone)
- `pacote-etapa3/` — binários da Etapa 3 para o Actions Artifact
  (MP4 + 5 PNGs-chave + WAV + `SHA256SUMS.txt` + `LEIA-ME.md`)
- `workflow/` — YAML pronto do Artifact (placeholder só da URL do asset)
- `testes/` — teste de reprodutibilidade (gate positivo/negativo, clone)
- `PATCH-REPRODUTIBILIDADE.diff` — diff exato contra o código da Etapa 3

## Manifest local × publicado

O manifest completo da Etapa 3 (`etapa-3/SHA256SUMS.txt`, 34 entradas) é o
inventário **local**; no GitHub (`etapa-3-validacao-pratica/`) só há texto,
então hashes de binários publicados lá apontam para arquivos que não estão
no repositório até chegarem via ZIP → Actions Artifact. O manifest do
pacote (`pacote-etapa3/SHA256SUMS.txt`) é o subconjunto autocontido que
viaja com os binários. Detalhe em `pacote-etapa3/LEIA-ME.md`.
