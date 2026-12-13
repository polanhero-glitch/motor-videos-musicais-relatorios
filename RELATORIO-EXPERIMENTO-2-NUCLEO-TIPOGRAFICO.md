# Relatório do Experimento 2 — núcleo tipográfico (eliminatório)

**Projeto:** motor de criação e renderização de vídeos musicais
**Data:** 2026-12-13 · **Pasta isolada:** `~/workspace/motor-validacao/experimento-2/`
**Especificação:** `PLANO-ETAPA-2-VALIDACAO-PRATICA.md` (Experimento 2, §7–§13) e
`PARECER-CHATGPT-EXPERIMENTO-1-E-PROXIMA-ETAPA.md` (seções 5–10)
**Evidências:** [`evidencias/experimento-2/`](evidencias/experimento-2/README.md)
(texto publicado; binários inventariados por SHA-256 — limitação declarada na §15)

Convenções deste relatório: cada afirmação central é marcada como
**observação** (o que se viu), **medição** (número obtido), **interpretação**
(leitura dos números), **hipótese** (não provado) ou **decisão** (escolha
registrada, não resultado). Caminhos citados são relativos a
`evidencias/experimento-2/` neste repositório, salvo indicação contrária.
Nada foi instalado ou baixado; nenhum projeto existente foi modificado;
nenhuma arquitetura foi escolhida.

## 1. Resumo executivo, veredito e escopo exato

**Veredito (interpretação fundamentada nas medições abaixo): o núcleo
tipográfico passa nos critérios eliminatórios E1–E8 na rota
HarfBuzz + FreeType, no escopo testado** — corpus PT-BR do plano, fontes
nomeadas com SHA-256 e licença registrada, VM atual, 1080×1920 nas
sequências/cenas. E6 (fonte variável) foi **executado**, não bloqueado:
havia fontes variáveis licenciadas já no workspace. E9–E11 (efeitos)
passam com escopo condicional declarado por efeito (§14).

Escopo exato do que **não** foi provado: legibilidade formal (limiar L3
indefinido — nenhuma aprovação formal é alegada); material real de
textura/vídeo dentro da letra (só sintético declarado); sincronia musical
real (onsets simulados declarados na cena-padrão 2); fontes além das
testadas; desempenho como orçamento (tempos sob VM compartilhada);
inspeção visual independente dos binários no GitHub (limitação do
conector, §15). Rotas comparadas foram **rebaixadas** onde a evidência
mandou: Pango não é oráculo sub-pixel; Pillow/RAQM e Chrome não expõem
glifo/cluster e ficam restritos a palavra/frase inteira (§6, §14).

## 2. Perguntas e hipóteses testadas

Perguntas do plano (§7–§10), sem reescrita posterior: (a) alguma rota
expõe shaping único e coerente — glifo, cluster, advance, offset — com
repouso final idêntico ao controle estático? (b) acentos PT-BR íntegros
em NFC e NFD, kerning e ligaduras preservados sob animação por
cluster/sílaba/palavra? (c) fonte variável com coordenadas coerentes
entre shaping e contorno, políticas layout fixo × reflow distintas?
(d) máscaras/contraformas íntegras sob transformação, textura/vídeo na
letra com frame exato? (e) falha de fonte detectável sem substituição
silenciosa? (f) a régua detecta o controle negativo ingênuo por
caractere? (g) features/gesto de fonte manuscrita sobrevivem a qual
regime de animação?

**Hipótese central testada:** shaping único do run → posições de origem →
clusters → agrupamentos (sílaba/palavra/frase) → pivots explícitos →
desvios temporários → repouso comparado ao controle. A hipótese rival —
separar por caractere/codepoint e re-shapear substrings — foi executada
como controle negativo e **refutada por medição** (§11).

## 3. Ambiente e cadeia de ferramentas

**Medição** (`inventario/ambiente.md`, `logs/ambiente-comandos.log`,
`logs/sonda-compilacao.log`): Ubuntu 24.04.5 LTS x86_64, Python 3.12.3;
HarfBuzz **8.3.0**, FreeType **2.13.2** (atenção: `pkg-config freetype2`
devolve 26.1.20, versão libtool do `.pc`, não a do FreeType), Pango
**1.52.1**, Cairo **1.18.0**, Fontconfig 2.15.0, libraqm 0.10.1 (sistema)
/ 0.11.0 (venvs), Pillow 10.2.0 sistema com RAQM ativo, fontTools 4.46.0,
gcc/g++ 13.3.0, Chrome for Testing 158.0.8127.107 (mesmo binário do
Experimento 1). Headers completos de HarfBuzz (`hb.h`, `hb-ft.h`),
FreeType (incl. `ftmm.h`), Pango e Cairo presentes; sonda C compilou,
linkou e shapeou sem instalar nada.

**Observação:** ausentes `uharfbuzz`, `freetype-py`, PyGObject (`gi`),
`pycairo`, e os CLIs `hb-shape`/`hb-view`/`otfinfo`. **Interpretação:**
a rota HarfBuzz+FreeType é viável já via helper C compilado (foi o
caminho usado: `scripts/hb_shape.c`, `scripts/hb_var.c`), ctypes ou
processo auxiliar; binding Python pronto exigiria instalação, que não
foi feita nem é pré-requisito da prova. A forma de integração definitiva
é decisão futura, não deste experimento.

## 4. Inventário de fontes, tabelas OpenType, eixos e licenças

**Medição** (`inventario/fontes.md`, `inventario/fontes.json`,
`logs/varredura-fontes.log`): varredura somente-leitura de `~/workspace`,
`/usr/share/fonts` e diretórios de usuário encontrou **2.074 arquivos de
fonte** (2.018 TrueType, 46 woff2, 6 woff, 4 coleções), **55 com tabela
`fvar`** (variáveis) e 180 candidatas detalhadas. **24 fontes variáveis
têm cobertura completa do corpus PT (60 codepoints) com evidência de
licença OFL** registrada (arquivo de licença vizinho e/ou name ID 13 —
licença nunca presumida pelo nome da família). 82/180 candidatas cobrem
os 60 codepoints no cmap — cobertura de cmap **não** prova shaping
(ver nuance ccmp na §11).

**Correção de premissa (observação):** o plano §6.3 dizia não haver fonte
variável instalada — verdade só para `/usr/share/fonts`. No workspace
(biblioteca de fontes do MPB etc.) já existiam variáveis TTF utilizáveis
direto na rota HarfBuzz+FreeType; nenhum download foi pré-requisito do
E6. Ressalva: variáveis woff2 (ex.: Inter/Noto do Blender) não abrem
direto no FreeType.

Fontes efetivamente usadas, todas com SHA-256 e licença conferidos
(`dados/fontes.json`, `dados/variavel_resumo.json`,
`dados/e7_resultados.json`): Noto Sans Regular
(`89c3c497…2909d`), Noto Serif Regular (`9d7583b7…ff67f`), DejaVu Sans
(`ae7b7855…7280`), Liberation Sans (`4659bc0c…144`) — frente B;
Montserrat[wght] variável (`0f7b311b…82f7`, wght 100–900, default 100) e
Fraunces[SOFT,WONK,opsz,wght] variável (`177ff6c0…`, opsz 9–144/wght
100–900/SOFT 0–100/WONK 0–1) — frente D/E6; Caveat[wght] variável
(`0bdb6b66…8798`, wght 400–700) — frente E/E11. Tabelas e features por
fonte estão nos JSONs citados (ex.: Montserrat GSUB com
`ccmp/dlig/liga/rvrn`, GPOS `kern/mark/mkmk`; Fraunces GSUB `liga`,
GPOS `kern`, **sem** `mark/mkmk/ccmp` — limite da fonte, §9; Caveat GSUB
`calt/dlig/frac/liga/salt/ss01/ss02`, GPOS `kern/mark/mkmk`, sem `swsh`).

## 5. Método de shaping e estrutura de dados produzida

**Método (decisão de harness, registrada):** helper C próprio sobre
HarfBuzz 8.3 + FreeType 2.13.2 (`scripts/hb_shape.c`, `scripts/hb_var.c`)
faz shaping único do run e despeja, por glifo: glyph ID e nome, cluster
(byte offset na origem), x/y advance, x/y offset, extents, direção,
script/idioma, features ativas, coordenadas de variação, escala e
largura total — dados brutos salvos antes de qualquer transformação
(`shaping/harfbuzz.json`, `shaping/harfbuzz.csv`,
`shaping/harfbuzz_features.json`, `shaping/variavel_shaping.json`,
`shaping/e11_shaping.json`). Posições absolutas são acumuladas dos
advances/offsets shaped; animação aplica desvios temporários em torno de
pivot explícito e retorna à posição de origem. Nível de cluster do
HarfBuzz registrado e comparado (cl0/cl1/cl2: 704 glifos; clusters
distintos 703/704/704 — `shaping/resumo.json:cluster_levels`).

Corpus (`dados/corpus.json`, do plano §7.1–7.2): **48 itens + 28 variantes
NFD = 76 linhas** por fonte na frente B (acentos/cedilha, folha de
cobertura maiúscula, frases de leitura, pares de kerning, ligaduras,
sílabas esperadas, contraformas críticas, pontuação, combinantes,
estresse), 4 fontes = 304 medições de largura por rota comparada.

## 6. Resultados completos por rota e por item do corpus

**Medição** (`shaping/comparacao_rotas.json`, `shaping/resumo.json`,
dumps por rota em `shaping/{harfbuzz,pango,pillow,chrome}.json`):
largura total vs. HarfBuzz, n=304 por rota —

| Rota | Δ máx. vs HB | Δ médio | Itens >0,5 px | Expõe glifo/cluster/offset? |
|---|---|---|---|---|
| Pillow RAQM `getlength` | **0,0 px (304/304 exato)** | 0,0 | 0 | **Não** |
| Chrome Canvas | 0,268 px | 0,016 px | 0 | **Não** |
| Pango | 15,266 px | 1,087 px | 194 | Sim (via C), mas larguras múltiplos de 1 px |
| Pillow básico (sem RAQM) | 16,453 px | 2,462 px | 237 | Não |

**Observação:** larguras do Pango saem em múltiplos de 1 px (hinting/
arredondamento inteiro), divergindo do advance sub-pixel do HarfBuzz em
até 15,27 px no corpus. **Interpretação/decisão de uso:** Pango **não** é
oráculo sub-pixel nem fonte de verdade de posição neste núcleo;
Pillow/RAQM mede largura igual ao HarfBuzz (é libraqm=HarfBuzz+FriBidi)
e o Chrome chega perto em largura, mas **nenhum dos dois expõe
glifo/cluster/offset** — uso restrito declarado a palavra/frase inteira,
**nunca** stagger por glifo prometendo kerning. Só a rota
HarfBuzz+FreeType expõe a estrutura completa que E1 exige. Resultados
item a item (76×4) estão nos dumps; nenhuma rota foi aprovada por
screenshot.

## 7. Texto original, normalização, grafemas, clusters e glifos

**Medição** (`shaping/analise.json`, `shaping/resumo.json:nfc_nfd`,
`shaping/silabas_fronteira_cluster.json`): NFC × NFD — **28/28 itens com
mesmos glyph IDs e Δ de largura 0,0 px**; o mapeamento origem→cluster é
preservado nos dois encodings (cluster = byte offset no texto de origem
daquela codificação). Relações muitos-para-muitos registradas sem presumir
1:1 (77 casos na fonte principal): ligadura 1 glifo ← N codepoints
(`fi` gid 1967, `fl` gid 1968, `ffi` gid 1969 em Noto Sans), base+marcas
(um cluster, glifos com offset, ex. `A`+U+0303, `a`+U+0301+U+0303).
Grafema Unicode ≠ cluster de shaping: o controle negativo por grafema
ainda erra (§11).

**Sílabas (observação):** no corpus/fonte principal nenhuma fronteira
silábica editorial atravessou cluster indivisível (ligadura fica dentro
da sílaba: fi-lho, a-fli-ção). Casos hipotéticos de fronteira dentro de
`fi/fl/ffi/ç/ã` são **detectados** pela estrutura (cluster starts
registrados) — a regra é agrupar a unidade inteira, nunca partir
ligadura ou marca para forçar stagger. Silabificação linguística em si
é de outra frente (SIN-05); aqui provou-se o lado tipográfico.

## 8. Kerning, ligaduras, marcas, acentos, sílabas e layout

**Kerning (medição,** `shaping/analise.json:kerning_liga`): desligar
`kern` muda a largura — prova de que o kerning está ativo no shaping
único: Noto Sans `r.` 52,09→68,09 px (**+16 px** sem kern), `To`/`Tô`
+7 px, `AV` +4 px, `Yo` +5 px; Liberation Sans `To` +11,08 px etc.
**Ligaduras:** `fi/fl/ffi` = 1 glifo cada; com `liga=0` viram 2–3 glifos
com a mesma largura total nestes casos — a unidade indivisível é o
glifo shaped, registrado como tal. **Marcas/acentos:** corpus NFC e NFD
íntegro nas fontes testadas (zero falta/substituição no shaping; §7),
incl. folha maiúscula `ÁÉÎÕÜ ÇÃÕ ÀÈÌÒÙ` e combinantes
U+0301/0302/0303/0308/0327; cena-padrão 1 reúne acentos, ligaduras,
kerning, NFD e contraformas em 1080×1920 (`dados/frente_c_resultados.json:cenas`,
PNG no inventário de binários).

**Repouso e layout (medição,** `dados/frente_c_resultados.json:repouso`):
**9 textos** (c00 sílaba, c00_nfd cluster, c01, c02, c09, c31, c33
sílaba, c25 cluster, c15 palavra) com **diff 0** entre repouso final e
controle estático (pixels diferentes >0: 0; hash de alfa idêntico),
incluindo NFD e ligadura; frames intermediários diferem (animação real,
não identidade trivial). Sequências 1080×1920 stagger por sílaba e por
glifo/cluster (60 frames, 30 fps) repetidas **byte-idênticas**
(SHA-256 `bbadf1d7…c30be` e `7e7528c6…288b`, framemd5 idênticos).
Cena-padrão 2: entrada palavra a palavra com posições de origem fixas,
sem empurrar palavras assentadas — **onsets simulados declarados**
(meu 0,0 / coração 0,45 / não 1,05 / aguenta 1,5 s), envelope sintético;
não é prova de sincronia musical.

## 9. Fonte variável e políticas layout fixo × reflow (E6 executado)

**Medição** (`dados/variavel_resumo.json`, `shaping/variavel_coerencia.json`,
`shaping/variavel_advances.csv`, `shaping/variavel_layout_fixo_vs_reflow.json`,
`logs/frente_d.log`): Montserrat `wght` 100–900 e Fraunces multi-eixo
(opsz/wght/SOFT/WONK), ambas OFL com evidência e cobertura 60/60.

- **Acoplamento HB×FT (observação crítica):** `hb_font_set_variations`
  **não** sincroniza o FreeType (e vice-versa) — probe nas duas ordens
  mostra coordenadas independentes (HB wght=900, FT wght=100 ao mesmo
  tempo). **Interpretação:** são obrigatórias **duas chamadas** com as
  mesmas coordenadas, uma por biblioteca; quem fizer uma só shapeia num
  peso e desenha noutro.
- **Coerência advance:** HB = FT em **1.901/1.901** medições, diff 0
  (extents divergem até ~53,6 unidades por arredondamento de contorno —
  registrado, não escondido). Ligaduras persistem ao longo dos eixos.
- **Marcas:** na Montserrat o offset da marca **varia com o eixo**
  (ex. cedilha combinante x_off −3783→−4103 de wght 100→900; acento
  y_off 749→1299) e acompanha o desenho. Na Fraunces, sem
  `mark/mkmk/ccmp`, marcas sem pré-composta ficam com **offset 0** —
  limite **da fonte**, não da rota; acentos pré-compostos íntegros nos
  extremos testados. Fonte nova exige folha própria (TIP-08 residual).
- **Layout fixo × reflow (políticas distintas, medidas):** Montserrat
  `coração filho` default (wght=100, 613,5 px) → wght=900: reflow
  708,3 px (+94,8) sem sobreposição (gap mín. de tinta 0,69 px);
  **layout fixo colide: 5 sobreposições**, gap mín. −12,41 px. Em
  wght=400 o fixo ainda não colide (gap mín. 2,91 px). **Interpretação:**
  animar eixo com layout fixo em faixa larga é inviável sem colisão
  declarada; reflow cumpre a política sem empurrão não intencional.
- **Animação de eixo** por palavra e por glifo executada (sequências
  60 frames/30 fps + pranchas); repouso no default explícito =
  controle, **hash idêntico, 0 pixels diferentes** nas duas fontes;
  MP4 de repetição **byte-idênticos** (reflow `a188c3a0…7aeb67a`,
  por-glifo `5260d5b1…9cb4`).
- **`rvrn` (observação):** na Fraunces, opsz ≥ 22 troca glifo
  (`h.alt`→`h` em "filho") — mudança de identidade do glifo ao longo do
  eixo, registrada; layout que presuma glifos constantes quebra aqui.
  **WONK** foi inerte nos textos/coordenadas testados (não é prova de
  inércia universal).

Nota: `shaping/resumo.json:variable_font` registra `BLOQUEADO_E6` da
frente B (varredura só do sistema). Está **superado** por esta seção;
o registro foi mantido no dump por rastreabilidade, não apagado.

## 10. Paths, máscaras, contraformas, textura/vídeo, deformação e perspectiva

**Medição** (`dados/frente_c_resultados.json:contraformas_repouso`,
`mascara_transformacoes_coracao`, `preenchimento`,
`profundidade_oclusao`): máscara = alfa de cobertura FreeType
(antialiasing; regra nonzero dos contornos TrueType já aplicada na
rasterização); furos contados por componentes do fundo que não tocam a
borda (alfa>128). Repouso: `a/e/o/ã` 1 furo cada, `ç/s` 0, `coração`
4 furos, `saudade` 5, `açaí` 2, `ofício` 2 — contraformas de
a/e/o/ç/ã conferidas explicitamente.

Sob transformação da palavra `coração` (4 furos): escala 0,5×/2,0×,
rotação 15°/45°, perspectiva, skew 0,35 e displacement amp 6/14
**preservam os 4 furos**. **Limite encontrado (medição):** elástico
extremo (amp 22 + escalaY 0,62) cria **furo espúrio de 1 px** (5 furos)
— a faixa segura existe e tem margem documentada; além dela a
contraforma falha de forma detectável, não silenciosa. Limite é por
fonte/palavra/parâmetro, **não** vira preset universal.

**Textura/vídeo na letra:** textura sintética declarada (gradiente+ruído
seed 42) e vídeo sintético declarado com marca de índice: frame exibido
= frame pedido nos 3 frames provados, cor média dentro da máscara
registrada. **Escopo honesto:** é prova de mecanismo e frame exato, não
de legibilidade com material real (foto/vídeo de verdade fica para
composição real). Perspectiva de palavra, sombra desfocada, oclusão por
objeto opaco e profundidade por escala/alfa demonstradas em prancha
(binário inventariado).

## 11. Controles negativos e falhas injetadas

**Controle negativo (medição,** `shaping/naive_isolated.json`,
`shaping/resumo.json:negative_control`): rota ingênua por codepoint é
**detectada em 56/76 itens**, erro máx. de largura **+16 px (+30,7%)**
em `r.`; por grafema, 36/76, mesmo erro máximo. A régua distingue o
errado — E8 não é inconclusivo. Re-shaping por substring também foi
refutado na Caveat (§14/E11): perde `calt`, muda largura e repouso
(1.345 pixels diferentes, diff máx. 255).

**Falhas de fonte injetadas (medição,** `dados/e7_resultados.json`):
gate = existência + SHA-256 vs. inventário + nome interno = pedido +
licença confirmada + shaping sem `.notdef` + Pillow carrega; falha ⇒
**BLOQUEADO antes do render, sem fallback**. Bloqueados: arquivo
inexistente/atrasado, truncada 4 KiB, truncada 64 KiB, sem cobertura e
substituição silenciosa via `fc-match` (pedir Caveat/Pacifico/
FonteInexistenteXYZ123 devolve Noto Sans com exit 0 e sem stderr — o
gate pega pelo nome interno). **Achado das rotas cruas (observação):**
sem gate, a truncada de 64 KiB **carrega degradada em silêncio** nas
rotas cruas HB/Pillow (getname `(None,None)`, `has_fvar=false`) e o
helper HB emite `{"error":"FT_New_Face"}` com **exit 0** — só o gate
SHA/nome bloqueia. **Interpretação:** o gate não é opcional; é parte do
núcleo. Verificação cruzada: **8/8 fontes** das frentes B–E com
SHA-256/licença conferindo contra o inventário. Nuance registrada:
cobertura decisiva é `.notdef` **após shaping**, não cmap cru — fonte
sem combinantes no cmap pode compor via `ccmp` (caso Abril Fatface:
NFD shapeia igual ao NFC); cmap é aviso, shaping é veredito.

## 12. Determinismo, repetição, custo e memória

**Determinismo (medição):** shaping repetido 3× com hash idêntico
(`66256099…7209a`, 76 linhas — `shaping/determinismo_custo.json`);
repouso diff 0 em 9 textos (§8) e nas variáveis (§9); MP4s de stagger
sílaba/glifo e de eixo variável byte-idênticos em repetição, framemd5
decodificados idênticos. Cena é função explícita do tempo, sem relógio
de parede no harness.

**Custo (medição sob VM compartilhada, sem limiar de aprovação):**
sequências 1080×1920 ≈ **198 ms/frame** (sílaba) e **231 ms/frame**
(glifo/cluster) no harness da frente C, RSS máx. ≈ **1,85 GB**
(`maxrss_kb 1845956`); operações isoladas: render frase por palavras
~30 ms, por clusters ~56 ms, displacement ~21,6 ms, perspectiva ~6,1 ms
(áreas declaradas no JSON); sequências variáveis ~5,8–6,5 ms/frame de
parede em 760×260 incluindo spawn do helper por frame. **Interpretação:**
custo é do harness descartável (re-renderiza substring por unidade, sem
cache de tile; spawn por frame), **não** teto do motor nem orçamento;
não reprova capacidade criativa. Estratégias possíveis (cache,
pré-render, ROI, GPU futura) são decisão posterior com estes números na
mesa. Contenção da VM compartilhada vale para todos os tempos (§15).

## 13. Comparação visual em tamanho final e ampliações

**Observação registrada:** pranchas de repouso/entrada/meio/repouso
final por unidade (9 textos), cena-padrão 1 e stills da cena 2 em
**1080×1920**, pranchas de máscaras/perspectiva/oclusão/sombra,
ampliação de borda 4× nearest, pranchas de extremos variáveis, de
features/regimes da Caveat e de substituição E7 — todas inventariadas
com SHA-256 em `binarios-nao-publicados-sha256.txt`, mas **não
publicadas neste commit** pela limitação do conector (§15). A comparação
numérica (diff 0, hashes) está publicada em texto; a inspeção visual
independente aguarda a subida dos binários pela alternativa verificável
descrita no README de evidências. Nenhuma alegação visual deste
relatório depende só de screenshot: cada uma tem medição ao lado.

## 14. Matriz E1–E11, veredito por caminho e limites de uso

Critérios do plano §10; E1–E8 eliminatórios, E9–E11 efeitos. Status no
escopo testado (fontes/corpus/VM declarados):

| Critério | Status | Evidência exata |
|---|---|---|
| E1 Shaping único e coerente | **PASS** (rota HB+FT) | dumps `shaping/harfbuzz*.json`; repouso diff 0 em 9 (`dados/frente_c_resultados.json:repouso`) |
| E2 Acentos PT-BR íntegros | **PASS** | NFC=NFD 28/28 Δ0 (`shaping/resumo.json:nfc_nfd`); corpus §8; limite Fraunces sem mark (§9) |
| E3 Kerning e ligaduras | **PASS** | `kern=0` +16 px em `r.`; `fi/fl/ffi` 1 glifo (`shaping/analise.json`) |
| E4 Unidade=cluster, pivot | **PASS** | pivots explícitos, marca solidária, repouso diff 0; fronteiras §7 |
| E5 Layout sob animação | **PASS** | cena 2 onsets simulados declarados; sílaba sem fragmentar (§7–8) |
| E6 Fonte variável | **PASS** (executado) | §9: HB=FT 1901/1901, reflow sem colisão, fixo colide (política), repouso hash idêntico |
| E7 Falha de fonte/licença | **PASS** (com gate obrigatório) | `dados/e7_resultados.json`: bloqueios + rotas cruas silenciosas (§11) |
| E8 Régua válida | **PASS** | controle negativo 56/76, máx. +16 px/+30,7%; determinismo §12 |
| E9 Preenchimento/frame exato | **PASS condicional** — mecanismo e frame exato com material **sintético declarado**; material real **NOT RUN** | `dados/frente_c_resultados.json:preenchimento` |
| E10 Máscara/deformação/perspectiva | **PASS condicional** — faixa segura documentada; elástico extremo falha detectável (furo espúrio 1 px) | §10 |
| E11 Features/gesto display | **PASS no regime palavra inteira** (Caveat) | `dados/e11_resultados.json` (abaixo) |

**E11 detalhe (medição):** Caveat variável OFL; `calt/liga/salt/ss01/ss02/
frac/dlig/ordn/case` funcionam na rota HB (ex. `r.ss01/a.ss01`, ligadura
`f_l`, `i.ss02`; `calt=0` muda glifos e largura 706,9→716,3 px);
`swsh/init/medi/fina/hlig/titl` **ausentes na fonte e não prometidos**.
Stagger por glifo com glyph IDs+posições do shaping inteiro tem repouso
**byte-idêntico** ao controle, mas durante o deslocamento o gesto
manuscrito quebra; re-shaping por substring é **proibido** (perde calt).
Regime declarado: **palavra inteira** como unidade para manuscrita.

**Veredito por caminho / limites de uso (decisão fundamentada):**
HarfBuzz+FreeType — única rota que passa E1–E8 como núcleo no escopo
testado. Pango/Cairo — rebaixado: não-oráculo sub-pixel (hinting 1 px,
Δ máx. 15,27 px). Pillow/RAQM — largura exata, sem glifo/cluster: uso
restrito palavra/frase inteira, nunca stagger por glifo prometendo
kerning (e substring proibida onde há calt). Chrome Canvas/DOM —
largura Δ máx. 0,27 px, sem glifo/cluster: mesmo uso restrito.
Skia/CanvasKit — **NOT RUN** (não instalado; nada foi instalado).
Legibilidade formal — **não aprovada** (L3 indefinido; evidência
qualitativa apenas).

## 15. Riscos residuais, limitações e testes não executados

| Risco | Reduzido? | Residual / evidência |
|---|---|---|
| TIP-01 shaping divergente medição×desenho | Sim, na rota HB+FT | Vale p/ fontes/versões testadas; misturar rotas reintroduz (§6) |
| TIP-02 HarfBuzz indisponível/incompatível | Sim (8.3.0 + helper C provado) | Integração definitiva (FFI/processo/binding) e versão fixada: decisão futura |
| TIP-03 perda de ligadura/kerning | Sim | Concessões editoriais por cena, declaradas |
| TIP-04 variável/reflow | Sim (E6 executado) | Por fonte/eixo; fixo colide em faixa larga; `rvrn` troca glifo; display sem variável sem o efeito |
| TIP-05 pivot/cluster/âncora | Sim | Deformação de contorno é E10, faixa própria |
| TIP-06 layout de frase instável | Parcial | Densidade/duração reais de letra e sincronia real: cena 2 completa (Exp. 4) |
| TIP-07 sílaba fragmenta palavra | Sim (lado tipográfico) | Silabificação linguística é SIN-05, outra frente |
| TIP-08 acentuação PT-BR | Sim nas fontes testadas | Fonte nova/de época exige folha própria; Fraunces sem mark/mkmk/ccmp |
| TIP-09 textura/vídeo na letra | Parcial (sintético) | Material real, contraste por cena: NOT RUN |
| TIP-10 máscara/deformação × contraforma | Sim com limite conhecido | Faixa segura por fonte/palavra, sem preset; extremo falha detectável |
| TIP-11 borda/antialiasing | Parcial | Tamanho final provado em prancha; recompressão de plataforma fora do alcance |
| TIP-12 legibilidade em animação | **Não fechado** | Aprovação formal depende do limiar L3 indefinido |
| TIP-13 fonte ausente/licença | Sim com gate | Gate é obrigatório (rotas cruas falham em silêncio); cada fonte nova, registro próprio |
| TIP-14 display/manuscrita/features | Sim p/ Caveat, palavra inteira | Vale p/ fonte nomeada; `swsh` ausente não prometido |

**Limitações e não executados (declarados):** binários (427 PNG, 383 PGM,
11 MP4, 2 TTF de controle, 4 helpers compilados; 83.852.826 bytes) **não
publicados** neste commit — o conector GitHub só aceita texto UTF-8
(`push_files`/`create_or_update_file` com `content` string; snapshot
rejeita não-UTF-8) e enviar binário como string corromperia o arquivo;
inventário SHA-256 completo e alternativa verificável (upload web ou
Release manual por Angelo, conferindo hashes) no README de evidências.
Nenhum binário foi recomprimido sem declarar. Skia/CanvasKit NOT RUN;
material real E9 NOT RUN; sincronia musical real NOT RUN (onsets
simulados); legibilidade formal NOT RUN (L3); GPU física não medida;
900 frames não executados (idem Exp. 1).

**Ressalvas do Experimento 1 rastreadas:** (1) MP4 — valor correto
**150.602 bytes** (5 arquivos, SHA-256 `ffa98e03…ac016`); quem errou foi
`RESUMO-CPU.md` (150.583, transcrição); JSONs primários estavam certos
(`inventario/ressalva-exp1-mp4.md`) — correção documental fica para quem
mantém o Exp. 1, nenhuma medição invalidada. (2) Binários do Exp. 1
seguem não publicados pela mesma limitação; idem Exp. 2 acima.
(3) Vereditos condicionais do Exp. 1 preservados (DOM/SVG só cartela;
WebGPU/OffscreenCanvas sem sequência completa; WebGL textura sem
repetição integral; sem GPU física). (4) `--no-sandbox` foi condição do
experimento isolado (root, perfil descartável), **não** padrão de
produção — usuário não-root + sandbox é requisito futuro. (5) Tempos sob
VM compartilhada/contenção, sem extrapolação para throughput garantido.

## 16. Conclusão técnica

**Provado (medição):** shaping único HarfBuzz+FreeType expõe
glifo/cluster/advance/offset e sustenta animação por cluster/sílaba/
palavra com repouso final idêntico ao controle (diff 0), acentos NFC=NFD,
kerning e ligaduras reais, fonte variável coerente HB×FT com políticas
fixo/reflow medidas, máscaras com contraformas íntegras numa faixa
documentada, gate de fonte que bloqueia falha silenciosa, e régua que
detecta o caminho ingênuo. **Refutado:** separação por
caractere/grafema e re-shaping por substring como base de animação;
Pango como oráculo sub-pixel; Pillow/Chrome como fonte de verdade por
glifo; layout fixo sob animação larga de eixo; confiança nas rotas
cruas sem gate. **Condicionado:** E9 a material sintético, E10 à faixa
segura, E11 ao regime palavra inteira, E7 ao gate obrigatório, tudo às
fontes/versões/VM testadas. **Desconhecido:** legibilidade formal (L3),
material real na letra, sincronia musical real, integração definitiva e
seu custo em produção, comportamento em fontes não testadas.

## 17. Próxima decisão solicitada a Angelo

Sem escolher arquitetura em nome dele, pede-se decisão sobre:
(1) aceitar HarfBuzz+FreeType como fonte de verdade tipográfica
candidata (e os rebaixamentos de Pango/Pillow/Chrome da §14) para a
próxima etapa, ou mandar provar outra rota antes; (2) fonte variável
como capacidade do núcleo (com reflow como política padrão e gate de
fonte obrigatório) ou efeito restrito a palavra-herói; (3) subir os
binários dos Experimentos 1 e 2 pela web do GitHub ou Release manual
(alternativa verificável da §15), para inspeção visual independente;
(4) definir o limiar de legibilidade L3 ou manter legibilidade como
julgamento qualitativo por cena; (5) autorizar o próximo experimento
(composição/efeitos e/ou sincronia) — este relatório **para aqui**:
não inicia Experimento 3/4, não escolhe arquitetura e não implementa o
motor antes de revisão independente e nova decisão explícita.
