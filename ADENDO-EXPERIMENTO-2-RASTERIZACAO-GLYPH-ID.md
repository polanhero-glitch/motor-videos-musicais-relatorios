# Adendo ao Experimento 2 — rasterização glyph-ID, evidência visual e contrato de erro

**Projeto:** motor de criação e renderização de vídeos musicais
**Data:** 2026-12-13
**Base:** `RELATORIO-EXPERIMENTO-2-NUCLEO-TIPOGRAFICO.md` (commit `8809668`) e
`PARECER-CHATGPT-EXPERIMENTO-2-REVISAO-INDEPENDENTE.md` (commit `4b2648b`), seções 3, 4.1, 4.2 e 6.
**Evidências textuais:** [`evidencias/experimento-2/complemento-glyph-id/`](evidencias/experimento-2/complemento-glyph-id/)

Este adendo executa somente a complementação pontual A–C do parecer. Não repete o
Experimento 2, não inicia os Experimentos 3/4/5, não escolhe arquitetura e não
implementa o motor definitivo. Nada foi instalado ou baixado; projetos existentes
não foram modificados. Trabalho isolado em
`~/workspace/motor-validacao/experimento-2/complemento-glyph-id/`.

## A. Prova glyph-ID end-to-end

### Método

- Shaping do run completo (HarfBuzz 8.3, helper C descartável `glyphid.c`) como
  única fonte de glyph IDs, clusters, advances e offsets.
- Rasterização de cada glyph ID diretamente via FreeType 2.13.2
  (`FT_Load_Glyph` + `FT_Render_Glyph`, outline traduzido pela fração subpixel em
  1/64 px). Sem `ImageDraw.text` e sem re-shaping de substrings no caminho glyph-ID.
- Agrupamento por cluster/sílaba/palavra define apenas o deslocamento comum dos
  bitmaps já rasterizados; marcas e componentes do cluster permanecem solidários.
- Composição alpha-over float32 nas posições absolutas do run original.
- Controles: run inteiro pelo mesmo caminho em sequência e render sequencial
  independente no helper C.
- Animação por glyph/cluster/sílaba/palavra como desvio temporário (translação
  inteira + alfa sobre bitmaps em cache; sem rotação/escala nesta prova).

### Resultados medidos — 36 casos

Casos: os 9 textos Noto Sans da Frente C; ligaduras ffi/fl/aflição/flor; NFC/NFD
(incl. folha de cobertura); marcas combinantes (a+agudo+til, fi+agudo, A+til,
lingüiça); kerning AV/To/Va/Yo/r./Tô/Tom/Valsa; frase longa da Frente B; Caveat
coração / coração aflição / ligaduras / NFD.

| Comparação | Resultado |
|---|---|
| Repouso agrupado por cluster × controle run inteiro | **36/36 diff 0 px, max diff 0, SHA-256 igual** |
| Tile pré-composto por cluster × controle | 36/36 exato |
| Controle C independente × controle | 36/36 exato |
| Hash de controle da Frente C (RAQM) reproduzido | 9/9, pela rota hinting + origem inteira |
| Repouso final das 4 sequências stagger × controle | hash igual, diff 0 nas 4 |

Tabela completa por caso (texto, fonte, hashes, pixels diferentes, max diff) em
[`RESUMO-FRENTE-A.md`](evidencias/experimento-2/complemento-glyph-id/RESUMO-FRENTE-A.md)
e dados brutos em `dados/resultados.json`, `dados/casos.csv`,
`dados/shaping_casos.json` e `dados/animacao.json` na mesma pasta.

### Caveat — feature contextual preservada sem re-shaping

`coração` a 140 px mantém os glyphs contextuais do run inteiro
`c, o, r.ss01, a.ss01, ccedilla, atilde, o` (ids 233, 311, 405, 388, 236, 229, 311),
repouso diff 0. A rota ingênua por codepoint perde `calt` (r/a) e alarga
365,984 → 371,031 px. Contra o E11/`hb_var`: variante subpixel difere 2.344 px
(max 121); variante origem-inteira é diff 0 px — diferença integralmente explicada
por hinting/origem, não por shaping. Stagger por cluster da Caveat (7 unidades,
45 frames) não recorre a re-shaping: chamadas batch de shaping antes/depois da
animação 1/1, só deslocamento + alfa sobre bitmaps em cache.

### Diagnóstico RAQM fechado

Glyph-ID com hinting (`FT_LOAD_DEFAULT`) + origem inteira reproduz Pillow/RAQM
exatamente em 36/36 (diff 0) e o hash de controle da Frente C em 9/9. A divergência
RAQM × subpixel `nohint` (ex.: coração 2.456 px, max 186; AVENIDA 3.137 px; frase
longa 21.501 px) é integralmente hinting + arredondamento da origem fracionária,
não shaping. Baseline conferida: Noto ascender FreeType 107 px = Pillow 107 px;
Caveat 135 px = 135 px (wght=400). Existem portanto duas rotas glyph-ID exatas:
(a) subpixel `nohint`, posições fiéis a 1/64 px; (b) hinting + inteiro,
byte-idêntica ao controle RAQM anterior. Nenhuma tolerância foi usada para esconder
diferença: todas as divergências acima estão quantificadas.

### Animação

4 sequências stagger de 45 frames a 30 fps (frase por cluster, 23 unidades; por
sílaba, 8; por palavra, 4; Caveat por cluster, 7), frames PNG + MP4, repouso final
idêntico ao controle nas 4. MP4 tem perda; a prova é sobre os frames-fonte/alfa.

### E8 ampliada

Régua ampliada (sequência de glyph IDs/clusters, advances/offsets por glifo,
posições absolutas, hash/bitmap de repouso, diferenças locais) sobre os 76 itens da
Frente B: codepoint 56/76 → 56/76; grafema 36/76 → 36/76. Nenhum caso novo neste
universo; a régua ampliada é superconjunto estrito da antiga. Por sinal (codepoint):
largura 30, contagem/glyph-IDs/clusters 37, advances/offsets 56, posições 56,
bitmap 51. Bitmap sozinho não detecta ligaduras fi/fl/filho/flor/aflição (bitmap
ingênuo idêntico); glyph IDs/clusters detectam. Os não detectados (20 codepoint /
40 grafema) são casos em que a rota ingênua é idêntica em todas as assinaturas.

### Limitações e estratégia se o repouso um dia não for exato

Corpus/fontes/tamanhos testados (Noto Sans 100 px, Caveat 140 px wght default,
LTR PT-BR). Stagger só translação + alfa. Se um caminho futuro não reproduzir o
repouso exato, a estratégia registrada é atlas por (glyph ID, fração subpixel,
coordenadas de eixo) mantendo o shaping original — nunca substring re-shaped.

## B. Evidência visual binária — limitação provada e alternativa verificável

**Os binários não foram publicados neste commit, e isso é uma limitação técnica
provada, não uma omissão:**

- O catálogo vivo do conector GitHub tem 46 ferramentas. `create_or_update_file`
  declara literalmente: *"Content of the file, exactly as it should appear once
  written. Do not base64-encode it; this server does that before calling the REST
  API."* Mandar base64 gravaria um arquivo de texto base64, não o PNG.
  `push_files` aceita apenas `{path, content}` em string, sem campo de encoding.
- O snapshot push local é só UTF-8: conteúdo não-UTF-8 rejeita o snapshot inteiro,
  sem push parcial (guia `snapshot-push.md` do conector).
- Não há ferramenta de Release upload nem Git LFS no catálogo (releases são só
  leitura: `get_latest_release`, `get_release_by_tag`, `list_releases`).
- Contornar com autenticação paralela (`gh auth login`, PAT, token em chat) é
  vedado pelo guia do conector.

**Alternativa verificável entregue a Angelo:** pacote
`evidencias-binarias-experimento-2.zip` (7.014.081 bytes, SHA-256
`82c0cbeddcc69b6bd26d2b0543b0ca5ffff89c96f7725376303ae152f9e1f527`) com 256
arquivos preservando bytes e caminhos relativos: o conjunto representativo do
parecer §4.1 (34 arquivos, 3.403.330 bytes: cena 1, pranchas de repouso dos nove
textos, máscaras/contraformas, textura/vídeo, fonte variável, E11 e os 11 MP4) +
os binários da complementação glyph-ID (frames, MP4s stagger, controles PGM,
helper compilado), mais `SHA256SUMS.txt` interno. O mesmo manifesto está publicado
em texto em
[`SHA256SUMS-BINARIOS.txt`](evidencias/experimento-2/complemento-glyph-id/SHA256SUMS-BINARIOS.txt).

Para os binários entrarem no repositório preservando bytes, Angelo pode subir o
pacote pela web do GitHub (Add file → Upload files), como Release manual ou por
commit Git normal a partir da cópia local, nos caminhos
`evidencias/experimento-2/binarios/` e
`evidencias/experimento-2/complemento-glyph-id/`. Depois do upload, a conferência
é `sha256sum -c SHA256SUMS.txt`; só então os binários devem ser declarados
publicados. Nenhum arquivo foi recomprimido.

Inventário conferido: os 827 binários originais somam 83.852.826 bytes
(427 PNG, 383 PGM, 11 MP4, 2 TTF de controle, 4 helpers), exatamente o número do
parecer §4.1.

## C. Contrato robusto de erro do helper

Wrapper obrigatório `hb_shape_seguro.py` em volta do helper existente (original
intocado), em
[`contrato-erro/`](evidencias/experimento-2/complemento-glyph-id/contrato-erro/),
com contrato e tabela completa em `CONTRATO-ERRO.md`.

- Sucesso só se todas as linhas forem válidas: exit 0 e exatamente um JSON
  validado por entrada, na ordem.
- Qualquer falha: exit não-zero (2 entrada inválida, 3 helper/fonte, 4 resposta
  inválida), stdout vazio (saída atômica, sem parcial) e erro JSON em stderr
  associado a linha/id/fonte/texto.
- Valida contagem exata, parse JSON estrito, ausência de chave `error`, campos de
  topo/glifo com tipo exato, eco de id/fonte/tamanho/features/cluster/escala,
  glyph ID 0 rejeitado, soma de advances e posições absolutas consistentes,
  contorno carregado, stderr do helper = falha, exit do helper ≠ 0 = falha mesmo
  com JSON válido, ids únicos, sem sucesso vácuo. Pin opcional `--font-sha256`
  confere o hash da fonte antes do helper.
- **22/22 testes PASS**, incluindo fonte ausente (helper direto: erro JSON com
  exit 0; via wrapper: exit 3 associado), fonte truncada em 4.096 B (exit 3) e em
  65.536 B degradada (exit 4), JSON incompleto/campo ausente/glyph 0 simulados
  (exit 4), lote boa+ruim+boa (exit 3, stdout vazio, erro na linha 2).
- Achado: truncar a Noto Sans em 65.536 B não faz o FreeType recusar — helper sai
  0 com glyph IDs corretos, mas contornos vazios e total divergente. O wrapper
  rejeita; com pin de SHA-256, rejeita antes por hash (defesa autoritativa,
  recomendada sempre que o hash esperado for conhecido). Limite honesto: corrupção
  que preserve contornos/extents plausíveis só é detectável com pin/assinatura;
  glyph 0 é sempre erro (sem allowlist de `.notdef` intencional).

## Matriz E1–E11 atualizada (histórico anterior preservado no relatório)

| Critério | Leitura após complementação |
|---|---|
| E1 — shaping único | **PASS** — dados HarfBuzz e rasterização granular glyph-ID integrados e provados (36/36 repouso exato) |
| E2 — acentos PT-BR | **PASS** no corpus/fontes testados; não universalizar |
| E3 — kerning/ligaduras | **PASS** — shaping e desenho por unidade equivalentes provados |
| E4 — cluster/pivot | **PASS** — prova glyph-ID fecha o condicionamento do parecer |
| E5 — layout/entrada | **PASS limitado** — layout e onsets simulados; sem sincronia musical real (Experimento 4) |
| E6 — fonte variável | **PASS** nos eixos/fontes/políticas medidos; coordenadas HB e FT sincronizadas sempre |
| E7 — gate de fonte | **PASS** — preflight + contrato de erro robusto provado (22/22) |
| E8 — régua | **PASS** — controle negativo detectado; régua ampliada é superconjunto estrito (56/76 e 36/76, sem caso novo neste universo) |
| E9 — textura/vídeo | **PASS condicional** — mídia sintética; mídia real NOT RUN |
| E10 — máscaras/deformação | **PASS condicional** — faixa medida; extremo falha de forma detectável |
| E11 — display/manuscrita | **PASS restrito** — Caveat testado; glyph-ID preserva `calt` e permite stagger por cluster sem re-shaping; palavra inteira segue regime recomendado para o gesto |

Legibilidade formal continua **não aprovada** (limiar L3 indefinido). Desempenho
medido não reprova capacidade criativa. Nenhuma arquitetura foi escolhida.

## Encerramento

Complementação A–C concluída e publicada neste repositório (texto e dados; binários
no pacote verificável descrito na seção B). Parada antes do Experimento 3,
aguardando revisão de Angelo e do ChatGPT.
