# Evidências — Experimento 2 (núcleo tipográfico)

Mapa dos artefatos do Experimento 2. Relatório principal:
[`RELATORIO-EXPERIMENTO-2-NUCLEO-TIPOGRAFICO.md`](../../RELATORIO-EXPERIMENTO-2-NUCLEO-TIPOGRAFICO.md).
Execução em pasta isolada `~/workspace/motor-validacao/experimento-2/` (VM),
sem instalar/baixar nada e sem modificar projetos existentes.

## O que está publicado neste commit (texto UTF-8)

| Pasta | Conteúdo |
|---|---|
| `inventario/` | `ambiente.md` (versões/headers/rotas), `fontes.md` + `fontes.json` (2.074 fontes varridas, 55 variáveis, 180 candidatas detalhadas, licenças com evidência), `ressalva-exp1-mp4.md` (correção 150.602 bytes) |
| `dados/` | `corpus.json`, `fontes.json` (4 fontes da frente B), `frente_c_resultados.json`, `variavel_resumo.json`, `e7_resultados.json`, `e11_resultados.json`, `frente_e_manifest.json` |
| `shaping/` | Dumps brutos por rota: `harfbuzz.json`/`harfbuzz.csv`, `harfbuzz_features.json`, `pango.json`, `pillow.json`, `chrome.json`, `naive_isolated.json` (controle negativo), `comparacao_rotas.json`, `analise.json`, `resumo.json`, `silabas_fronteira_cluster.json`, `determinismo_custo.json`, `variavel_shaping.json`, `variavel_advances.csv`, `variavel_coerencia.json`, `variavel_layout_fixo_vs_reflow.json`, `e11_shaping.json`, `manifest_sha256.json` |
| `scripts/` | Harnesses descartáveis: `inventario.py`, `frente_b.py`, `frente_c.py`, `frente_d.py`, `frente_e.py`, `chrome_route.py` + `chrome_page.html`, `resumo.py`, `gerar-markdown.py`, helpers C `hb_shape.c`, `hb_var.c`, `pango_shape.c`, `sonda-compilacao.c` |
| `logs/` | Logs completos das frentes A–E, compilação dos helpers, FFmpeg das sequências, comandos do inventário e da ressalva do Exp. 1 (inclui falhas e controles negativos) |
| `frames/` | Só os manifestos em texto (`manifest.json`, `manifest_frente_c.json`); os PNG/PGM são binários — ver limitação abaixo |
| `sequencias/` | Só `variavel_manifest.json`; os MP4 e frames são binários — ver limitação abaixo |
| `manifesto-sha256-todos-artefatos.txt` | SHA-256 + bytes dos **902** artefatos da pasta isolada |
| `binarios-nao-publicados-sha256.txt` | SHA-256 + bytes dos **827 binários não publicados** neste commit |

Nota de leitura: `shaping/resumo.json` traz `variable_font: BLOQUEADO_E6`,
registro da frente B (que só varreu `/usr/share/fonts`). Foi **superado**
pela frente D, que executou o E6 com fontes variáveis já existentes no
workspace (`dados/variavel_resumo.json`, `shaping/variavel_*.json`).

## Limitação de publicação dos binários (declarada, não fingida)

**Observação:** o conector GitHub disponível só publica texto UTF-8:
`push_files` recebe `content` como string e o procedimento de snapshot
rejeita conteúdo não-UTF-8; `create_or_update_file` também recebe `content`
como string e instrui a **não** base64-codificar (o servidor codifica).
Não há caminho suportado e seguro para PNG/MP4/PGM/TTF/binários compilados
por esse conector — enviar binário como string corromperia o arquivo.
Nenhum binário foi recomprimido nem substituído.

**Não publicados neste commit (827 arquivos, 83.852.826 bytes):**
427 PNG, 383 PGM, 11 MP4, 2 TTF truncadas de controle E7 e 4 helpers
compilados (`scripts/hb_shape`, `hb_var`, `pango_shape`, `sonda`).
Inventário completo com SHA-256 em `binarios-nao-publicados-sha256.txt`.
Os 11 MP4: `sequencias/cena2_musical_onset_simulado.mp4`,
`frase_stagger_silaba.mp4` (+`_repeticao`), `frase_stagger_glifo_cluster.mp4`
(+`_repeticao`), `variavel_montserrat_wght_reflow.mp4` (+`_repeat`),
`variavel_montserrat_wght_fixo.mp4`,
`variavel_montserrat_wght_por_glifo.mp4` (+`_repeat`),
`variavel_fraunces_multieixo_reflow.mp4`.
Pranchas representativas entre os PNG: `frames/prancha_repouso_*.png` (9),
`frames/variavel_prancha_*.png`, `frames/e11_prancha_features.png`,
`frames/e11_prancha_regimes.png`, `frames/e7_prancha_substituicao.png`,
`mascaras/prancha_mascaras_coracao.png`,
`mascaras/prancha_perspectiva_oclusao_sombra.png`,
`mascaras/ampliacao_borda_a_4x_nearest.png`,
`cenas/cena1_tipografia_complexa_1080x1920.png`, `cenas/cena2_t*.png`.

**Alternativa verificável:** Angelo pode subir a pasta
`~/workspace/motor-validacao/experimento-2/` (ou só os binários
representativos + MP4) pela interface web do GitHub
(*Add file → Upload files*) ou como asset de uma Release manual do mesmo
repositório, conferindo cada arquivo contra
`binarios-nao-publicados-sha256.txt`. Enquanto isso não acontece, a
inspeção visual independente dos binários segue limitada aos hashes,
manifestos e medições em texto aqui publicados — mesma ressalva já
registrada para o Experimento 1.

## Reprodução (resumo)

Ambiente e versões em `inventario/ambiente.md`; comandos exatos em `logs/`.
Ordem das frentes: `scripts/inventario.py` (A) → `frente_b.py` +
`chrome_route.py` + `resumo.py` (B) → `frente_c.py` (C) → `frente_d.py` (D,
E6) → `frente_e.py` (E, E7+E11). Helpers C compilam com os headers/libs já
instalados (comandos em `logs/compile-*.log` e `logs/sonda-compilacao.log`).
Nada foi instalado ou baixado; fontes usadas já existiam no sistema/workspace.
