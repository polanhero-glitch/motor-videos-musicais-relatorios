# Clone limpo da prova fotográfica (Etapa 3B, foto real) — procedimento e demonstração

Data da demonstração: 2026-12-13. Ambiente: Python 3.12.3, Pillow 10.2.0,
NumPy 1.26.4, gcc 13.3.0, HarfBuzz 8.3.0, FreeType (pkg-config) 26.1.20,
FFmpeg 8.1.2, OpenCV 5.1.0 (venv do projeto MPB, só para `recorte.py`).

## 1. Onde cada dependência é buscada (leitura do código)

`foto-real/codigo/cena_foto.py`:

- Linha 26–28: `ROOT = foto-real/`; insere
  `ROOT.parent.parent / "etapa-3" / "codigo"` no `sys.path` e faz
  `import cena as base`. Ou seja, espera o layout local
  `motor-validacao/{etapa-3,etapa-3b/foto-real}` — a base é o pipeline
  tipográfico da Etapa 3 (`Run`, `mascara_run`, `cor`, `compor_sobre`,
  `aplicar_sombra`, `ease_out`, `clamp01`, `wght_animado`,
  `coords_com_wght`, `_GRAO`, `_VINHETA`, `_stats`, `W`, `H`).
- Linha 31: `config/cena.json` da própria `foto-real/`.
- Linha 35: `assets/violao_recorte_rgba.png` (aberto já no import).
- Fontes: não são lidas por `cena_foto.py`; quem resolve é a base.
  A base original da Etapa 3 (`etapa-3-validacao-pratica/codigo/cena.py`,
  linhas 22–25) tem caminhos **absolutos** `/home/hatch/.../biblioteca/fontes/...`
  (Montserrat, Fraunces, Caveat) e `HELPER = ROOT/codigo/glyphid_var`
  (binário compilado, não versionado). A base corrigida da Etapa 3B
  (`etapa-3b/codigo/cena.py`) resolve as fontes por `MOTOR_FONTES_RAIZ` ou
  `fontes/` relativo, com gate de tamanho+SHA-256 em `config/fontes.json`;
  a cena em si é a mesma (ver `etapa-3b/README.md` e
  `PATCH-REPRODUTIBILIDADE.diff`).

`foto-real/codigo/recorte.py`: lê `assets/guitarra_di_giorgio_original.jpg`,
escreve `assets/mascara_alpha.png`, `assets/violao_recorte_rgba.png` e
`frames/conferencia_*.png`; exige `cv2` (OpenCV) + NumPy + Pillow. O
docstring cita o venv local `~/workspace/tools/mpb-tools/venv` — caminho da
máquina original, não do clone.

`foto-real/codigo/render.py`: importa `cena_foto` e `cena` (via o
`sys.path` que `cena_foto` monta), lê os 3 assets, escreve
`frames/`, `video/etapa3b_foto_real.mp4`, `logs/ffmpeg.log`,
`metricas/{ffprobe,render}.json`; exige `ffmpeg`/`ffprobe` no PATH.
As pastas de saída precisam existir (não são criadas pelo código).

Assets do pacote fotográfico (binários, fora da árvore de texto; hashes em
`foto-real/SHA256SUMS.txt`):

| Arquivo | SHA-256 |
|---|---|
| `assets/guitarra_di_giorgio_original.jpg` | `2efd63cd8b263e18ce2203b2b53c79b5e8d28dce83fc47c1a025aca3057eea07` |
| `assets/mascara_alpha.png` | `3e94092e3ceb00f9d08cd2f98b1ae1260a36ba5b1a572f2893fcf709bedb787f` |
| `assets/violao_recorte_rgba.png` | `3c48d7a03b441eeb3900382f89c23e4a29da5c310807dee07cbb9b741076cb7f` |

Foto: PJ/Wikimedia Commons, CC BY-SA 3.0 (ver `ORIGEM-E-LICENCA.md`).
Fontes Montserrat/Fraunces/Caveat variáveis: assets externos OFL 1.1,
bytes exatos declarados em `etapa-3b/config/fontes.json` (não versionadas).

## 2. Clone limpo do layout versionado como está: FALHA (demonstrado)

Cópia isolada em `/tmp` da árvore `etapa-3-validacao-pratica/` (staging que
espelha o repositório, já com `etapa-3b/codigo/glyphid_var.c`) + os 3 assets
em `etapa-3b/foto-real/assets/`:

```bash
cd etapa-3-validacao-pratica/etapa-3b/foto-real
python3 codigo/cena_foto.py 4.6 /tmp/frame.png
# ModuleNotFoundError: No module named 'cena'   (exit 1)
```

Motivo: `cena_foto.py:27` procura `etapa-3-validacao-pratica/etapa-3/codigo`,
que não existe no layout publicado — lá a base da Etapa 3 está na raiz
(`etapa-3-validacao-pratica/codigo/`) e a corrigida em `etapa-3b/codigo/`.
Mesmo se o caminho apontasse para a raiz, a base original tem fontes em
caminho absoluto da máquina original e o helper `glyphid_var` precisaria
ser compilado em `codigo/` da raiz. **Conclusão honesta: a prova
fotográfica não reproduz direto do clone do repositório como está; precisa
da montagem da seção 3 (ou de uma correção de caminho no código, decisão do
coordenador).**

## 3. Estrutura mínima isolada que reproduz (demonstrado)

Recria o layout que o código espera, só com árvores versionadas + assets do
pacote + fontes externas declaradas. A base usada é a **corrigida da Etapa
3B** (`etapa-3b/codigo/cena.py`, sem caminho absoluto), colocada em
`etapa-3/codigo/`; isso é uma substituição declarada em relação à execução
original (que usou a base da Etapa 3 com caminho absoluto) — a cena é a
mesma e o resultado saiu byte a byte igual (seção 4).

```
clone/
  etapa-3/
    codigo/cena.py          <- etapa-3b/codigo/cena.py        (sha256 f87cdf24…)
    codigo/glyphid_var.c    <- etapa-3b/codigo/glyphid_var.c  (sha256 be543100…)
    config/fontes.json      <- etapa-3b/config/ (+ cena.json, eventos.json)
    fontes/montserrat/Montserrat[wght].ttf                  (externo OFL, gate)
    fontes/fraunces/Fraunces[SOFT,WONK,opsz,wght].ttf       (externo OFL, gate)
    fontes/caveat/Caveat[wght].ttf                          (externo OFL, gate)
  etapa-3b/foto-real/
    codigo/{cena_foto,recorte,render}.py   <- etapa-3b/foto-real/codigo/
    config/cena.json                       <- etapa-3b/foto-real/config/
    assets/  (3 arquivos do pacote fotográfico, hashes da seção 1)
    frames/ video/ metricas/ logs/  (pastas de saída vazias)
```

Comandos (a partir de `clone/`, sem `MOTOR_FONTES_RAIZ` — vale o default
relativo `etapa-3/fontes/`; alternativa do README: exportar
`MOTOR_FONTES_RAIZ` para uma raiz existente com as 3 subpastas):

```bash
cd etapa-3 && python3 codigo/cena.py --verificar-fontes   # gate: OK nas 3
gcc -O2 -o codigo/glyphid_var codigo/glyphid_var.c \
    $(pkg-config --cflags --libs harfbuzz freetype2) -lm
cd ../etapa-3b/foto-real
python3 codigo/cena_foto.py 4.6 /tmp/frame_t4.60.png      # 1 frame (seek)
<python-com-opencv> codigo/recorte.py                     # refaz máscara/recorte
python3 codigo/render.py                                  # MP4 completo (150 frames)
```

## 4. Resultado da demonstração (2026-12-13, pasta temporária isolada)

- Gate de fontes: OK nas 3 (Montserrat 744.936 B `0f7b311b…`, Fraunces
  360.440 B `177ff6c0…`, Caveat 403.648 B `0bdb6b66…`), raiz resolvida pelo
  default relativo dentro do clone, sem variável de ambiente.
- Helper compilado do `glyphid_var.c` versionado: exit 0.
- Frame t=4,6: `OK … stats={'chamadas_shaping': 6, 'chamadas_bitmaps': 6,
  'bitmaps_pedidos': 146}`; PNG **byte a byte igual** ao original
  `frames/depois_t4.60_composicao.png` (SHA-256
  `a2b25fbb87fa993c293bffadb8924e8284348aed7c06aa5f9470d6b11ed68d4c`,
  pixels idênticos, maxdiff 0, RGB `c4cba900…` = `metricas/render.json`).
- `recorte.py` refeito no clone (OpenCV 5.1.0): mesma saída
  (cobertura 28,74%, bbox [128,73,741,1642], 10 componentes removidos) e
  máscara/recorte/conferências com hashes idênticos aos originais.
  Render após o recorte refeito: mesmo PNG de novo.
- `render.py` completo no clone: exit 0, 150 frames, 40,0 s,
  MP4 de 2.000.541 bytes com SHA-256
  `59aa27c58890ad547368622c4274c002d9f47e951358ca5a1629817842b8360f` —
  **idêntico ao MP4 original**; hashes RGB dos 3 frames-chave idênticos;
  `determinismo_t4.60=true`; shaping 6/65/447, igual ao original.

## 5. Limitações e pendências para o coordenador

1. Layout: sem a montagem da seção 3, o clone do repositório falha no
   import (seção 2). Correções possíveis (não aplicadas aqui): apontar
   `cena_foto.py` para `../../codigo` (base corrigida da Etapa 3B) ou
   documentar a montagem no README da foto-real.
2. Gate de fontes não é chamado pela cena fotográfica: `cena_foto.py` usa
   `base.Run` direto, e só `construir_runs()` da base chama
   `verificar_fontes()`. Na demonstração o gate foi rodado à mão antes;
   sem isso, fonte divergente não seria barrada nesta cena.
3. Assets binários (foto, máscara, recorte) e as 3 fontes não estão na
   árvore de texto: reprodução exige o pacote fotográfico (com os hashes
   da seção 1) e os bytes exatos das fontes OFL declarados em
   `config/fontes.json`. Baixar a foto de novo: URL e hash em
   `ORIGEM-E-LICENCA.md`; máscara/recorte podem ser refeitos pelo
   `recorte.py` (demonstrado idêntico), mas isso exige OpenCV.
4. `recorte.py` depende de OpenCV, que não é pré-requisito declarado do
   pipeline principal; o venv citado no docstring é da máquina original.
5. Igualdade byte a byte foi obtida nas mesmas versões de
   Python/Pillow/NumPy/gcc/HarfBuzz/FreeType/FFmpeg/OpenCV da execução
   original; em outras versões, pixels/MP4 podem divergir.
6. Share-alike CC BY-SA 3.0 da foto vale para a cena/frames derivados se
   publicados (ver `ORIGEM-E-LICENCA.md`) — decisão do coordenador.
