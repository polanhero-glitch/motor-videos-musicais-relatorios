# Manifesto de ambiente tipográfico — Frente A, Experimento 2

Data: 2026-12-13 (comandos e saídas integrais em `logs/ambiente-comandos.log`,
`logs/sonda-compilacao.log`, `logs/varredura-fontes.log`). Nada instalado,
nada baixado, sem rede; escrita só nesta pasta isolada.

Sistema: Ubuntu 24.04.5 LTS, x86_64, Python 3.12.3 (`/usr/bin/python3`).

## Bibliotecas (versões medidas)

| Componente | Versão | Evidência |
|---|---|---|
| HarfBuzz (+cairo/gobject/icu/subset) | **8.3.0** | `pkg-config --modversion`, `hb-version.h`, sonda compilada (`hb_version_string()`) |
| FreeType | **2.13.2** | pacote `libfreetype6 2.13.2+dfsg-1ubuntu0.2`, sonda (`FT_Library_Version`), Pillow `features.version('freetype2')`. Atenção: `pkg-config --modversion freetype2` devolve `26.1.20` (versão libtool do .pc, **não** a do FreeType) |
| Pango / PangoCairo | **1.52.1** | pkg-config, sonda (`pango_version_string()`), `pango-view --version` |
| Cairo | **1.18.0** | pkg-config, sonda (`cairo_version_string()`) |
| Fontconfig | 2.15.0 | pkg-config; `fc-list` lista 1.875 fontes do sistema |
| FriBidi | presente (lib + dev via pango) | `ldconfig -p`, cflags do pkg-config |
| libraqm | 0.10.1 (sistema) | `libraqm0 0.10.1-1build1`, `ldconfig -p` |
| Pillow (sistema) | **10.2.0, RAQM ativo** | `features.check('raqm')=True`, `features.version('raqm')='0.10.1'`, `freetype2/harfbuzz/fribidi=True` |
| Pillow (venvs mpb-tools e rembg) | 13.0.0, RAQM ativo 0.11.0 | executado nos dois venvs; venv gatuno sem Pillow |
| fontTools | 4.46.0 (só Python do sistema) | `import fontTools` |
| uharfbuzz / PyGObject / pycairo / freetype-py | **ausentes** em sistema e nos 3 venvs | `ModuleNotFoundError` registrado no log |

## Headers, compiladores, linkagem

- Headers presentes: `/usr/include/harfbuzz/hb.h`, `hb-ft.h` (+ cairo/gobject/icu/subset),
  `/usr/include/freetype2/freetype/freetype.h`, `ftmm.h` (variação/multiple masters),
  `/usr/include/pango-1.0/pango/pango.h`, `/usr/include/cairo/cairo.h`.
  Pacotes `-dev`: libharfbuzz-dev, libfreetype-dev, libpango1.0-dev, libcairo2-dev, libfontconfig-dev.
- Compiladores: gcc/g++ 13.3.0, clang 23.1.8, pkg-config presente.
- Bibliotecas compartilhadas em `/usr/lib/x86_64-linux-gnu/` (`.so` de desenvolvimento
  incluídos: libharfbuzz, libfreetype, libpango-1.0, libpangocairo, libcairo, libraqm.so.0).
- **Sonda compilada e executada** (`scripts/sonda-compilacao.c` → `scripts/sonda`,
  `gcc … $(pkg-config --cflags --libs harfbuzz freetype2 pango cairo)`): compilou/linkou
  sem instalar nada; shapeou `coração fi AV Tô` em Noto Sans com clusters/advances por
  glifo (`fi` = 1 glifo gid 1967, cluster único — ligadura real) e abriu
  `Montserrat[wght].ttf` como variável (FreeType multiple masters: eixo Weight 100–900).
  É prova de viabilidade da rota A, não o núcleo.

## Ferramentas de linha de comando

- Presentes: `fc-list`, `fc-match`, `pango-view`, `pango-list`, `pango-segmentation`.
- **Ausentes**: `hb-shape`, `hb-view` (sem `/usr/bin/hb-*`), `otfinfo`, `ttx` no PATH
  (fontTools existe como biblioteca; `ttx` não está exposto). Shaping de diagnóstico
  precisa da sonda própria ou de binding — não há CLI do HarfBuzz.

## Chrome for Testing

- Binário existente: `~/workspace/tools/mpb-tools/browsers/chrome/linux-158.0.8127.107/chrome-linux64/chrome`
  — `Google Chrome for Testing 158.0.8127.107` (`--version` executado), 309.214.536 bytes.
  É o mesmo do Experimento 1 (hash registrado lá). Sem Chrome/Chromium no PATH;
  `~/workspace/tools/chrome/` contém só um `.deb` (não instalado nesta frente).

## Rotas viáveis (leitura do inventário, sem aprovar núcleo)

- **A — HarfBuzz + FreeType (C/FFI/processo auxiliar): viável já.** Headers+libs+compilador
  presentes e sonda shapeando com cluster/offset e lendo eixo variável. Falta só a forma
  de integração (não há `uharfbuzz`/`freetype-py`; opções sem instalar: compilar um
  processo auxiliar C, ctypes sobre as `.so`, ou pedir instalação de binding — decisão da execução).
- **F — Pango + Cairo: viável já** (libs, headers, `pango-view`); PyGObject/pycairo ausentes,
  então via C/ctypes, não via Python pronto.
- **Pillow + RAQM: viável como comparação/controle** (RAQM 0.10.1 sistema / 0.11.0 venvs,
  shaping via libraqm=HarfBuzz+FriBidi), mas a API do Pillow não expõe glifo/cluster/offset —
  pelo plano §4/§10 não pode ser fonte de verdade do núcleo (no máximo uso restrito).
- **C/D — Chrome DOM/Canvas:** binário presente para comparação/controle.
- Fontes variáveis: **já existem no workspace** (55 arquivos com `fvar`; 24 com cobertura
  completa do corpus PT — ver `fontes.md`), contrariando a premissa do plano §6.3, que só
  varreu o sistema. Nenhum download é pré-requisito do E6; TTF variáveis da biblioteca MPB
  (Montserrat, Fraunces, Caveat etc., OFL com evidência) servem direto na rota A.
  Ressalva: Inter/Noto variáveis do Blender são **woff2** (FreeType não abre woff2 direto).
