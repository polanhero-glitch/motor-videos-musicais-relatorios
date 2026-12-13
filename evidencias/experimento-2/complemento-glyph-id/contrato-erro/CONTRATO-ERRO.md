# Contrato robusto de erro do helper `hb_shape` — Frente C (parecer §4.2)

**Data:** 2026-12-13 · **Pasta:** `experimento-2/complemento-glyph-id/contrato-erro/`
**Problema (parecer2.md §4.2):** o helper imprime `{"error":"FT_New_Face"}` mas
termina com exit code 0; também descarta linha inválida só com aviso em stderr.
Um chamador que só olha o exit code trata erro como render bem-sucedido.

**Solução:** wrapper obrigatório `hb_shape_seguro.py` em volta do helper
existente, sem alterar o original. Contraste medido:

```
$ printf 'miss\t/nao/existe.ttf\t100\t-\t0\tcoração\n' | ../../scripts/hb_shape
{"id":"miss","error":"FT_New_Face"}        # helper_direto_exit=0  ← frágil
$ printf 'miss\t/nao/existe.ttf\t100\t-\t0\tcoração\n' | python3 hb_shape_seguro.py
{"ok": false, "erro_tipo": "helper_reportou_erro", ..., "linha": 1, "id": "miss",
 "font": "/nao/existe.ttf", "texto": "coração"}   # (stderr) wrapper_exit=3
```

## Origem / integridade (nada fora desta pasta foi modificado)

| Item | Caminho | SHA-256 |
|---|---|---|
| Helper original (binário, só executado) | `../../scripts/hb_shape` | `3c6e5f4fec8df69a64b3b0c9e1bef8cb5724c0fa4f8206800c0db7fe207df723` |
| Fonte C original (só lida) | `../../scripts/hb_shape.c` | `81c00a76e9565dc627a981c1b7b06bb2741f90b3212ab0e4db97c1970f99461e` |
| Wrapper (novo) | `hb_shape_seguro.py` | `e2a94c2b14946a2a675bcb6d3ff142305f985bb02179dc3ad6129419b2d17bf6` |
| Testes (novo) | `test_contrato_erro.py` | ver `resultados_testes.json` (meta) |
| Fonte de teste | `/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf` (512672 B) | `89c3c497f618fdaa0b2d1e98fef93582f28c71debd2c4a8cdf41f190ced2909d` |
| Fixture truncada 4096 B (cópia descartável dos 4096 primeiros bytes da fonte acima) | `fixtures/notosans_truncada_4096.ttf` | `914394f8187fe249d0b248acbce958c55dccb412b5b6cabe6302d11f18f94cef` |
| Fixture truncada 65536 B (idem, 65536 primeiros bytes) | `fixtures/notosans_truncada_65536.ttf` | `02b43516627b31080ba35f503bc617073810acd8453cd385eb23d2845fa7c9c9` |
| Helper falso p/ defeitos simulados (gerado pelo teste) | `fixtures/helper_falso.py` | `00afc55f8bcd00255f76d1bb2260595cf5a755136d2a0b12a8743fceeda114bb` |

Nenhuma instalação/download. O helper falso parte da saída válida real do
helper e injeta só o defeito sob teste (modo via `FAKE_MODO`), para que só
aquele defeito possa causar a rejeição.

## O contrato

**Entrada** (stdin, TSV, mesmo formato do helper, uma entrada por linha):
`id \t font \t size_px \t features \t cluster_level \t texto_utf8`

**Sucesso** — somente se **todas** as entradas forem válidas:
- exit code `0`;
- stdout com **exatamente uma linha JSON validada por entrada**, na ordem
  das entradas (linhas originais do helper, após validação integral).

**Falha** — qualquer defeito em qualquer linha:
- exit code **não-zero** (tabela abaixo);
- **stdout vazio** (saída atômica: nenhum resultado parcial para o chamador
  consumir por engano, mesmo que outras linhas do lote estejam boas);
- stderr com uma linha JSON associando o erro à entrada:
  `{"ok":false,"erro_tipo":...,"detalhe":...,"linha":N,"id":...,"font":...,"texto":...}`.

**Exit codes:** `0` sucesso · `2` entrada/uso inválido · `3` falha do
helper/fonte · `4` resposta do helper inválida.

**Validações aplicadas (todas obrigatórias):**
1. Entrada: ≥1 linha (sem sucesso vácuo), 6 campos TSV, id/font/texto não
   vazios, ids únicos, `size_px>0`, `cluster_level∈{0,1,2}`.
2. Pin opcional `--font-sha256 CAMINHO=HEX` (repetível): hash da fonte
   conferido antes do helper — defesa autoritativa contra fonte
   truncada/corrompida/trocada.
3. Helper: exit ≠ 0 ⇒ falha (mesmo com JSON válido); **qualquer stderr ⇒
   falha** (o helper real avisa em stderr e segue com exit 0 ao descartar
   linha — pelo contrato isso nunca é aviso ignorável); timeout ⇒ falha;
   helper ausente ⇒ falha.
4. Contagem: nº de linhas de saída == nº de entradas (nem faltando, nem
   sobrando); resultado casado por posição **e** `id`/`font`/`size_px`/
   `features`/`cluster_level`/`scale=size*64` conferidos contra a entrada.
5. JSON: parse estrito por linha (incompleto/truncado ⇒ rejeitado), objeto,
   sem chave `error` (erro do helper nunca é sucesso).
6. Campos: todos os campos de topo e de glifo presentes e com tipo exato
   (`bool` não passa por `int`); `glyphs` não vazio; `visual_index`
   sequencial; `cluster_byte` dentro do texto; `upem>0`, versões não vazias.
7. **Glyph ID 0 (`.notdef`) ⇒ rejeitado** (`glyph_id_zero_inesperado`), com a
   fatia de texto do cluster no detalhe. Não há allowlist: quem quiser
   desenhar `.notdef` de propósito está fora deste contrato.
8. Consistência numérica: soma de `x_advance` == `total_x_advance`;
   `abs_x/abs_y` == acumulado + offset, glifo a glifo.
9. Contorno: `outline_points/contours < 0` (FT_Load_Glyph falhou) ⇒
   rejeitado. **Heurística anti-degradação:** glifo visível com
   `outline_points=0` e extents vazios ⇒ rejeitado
   (`contorno_vazio_inesperado`) — é a assinatura medida de fonte truncada
   que ainda carrega (ver teste 03b). Espaço/formatação/marca combinante
   isolada podem ter contorno vazio legítimo e são aceitos (teste 09a).

**Uso:**
```bash
python3 hb_shape_seguro.py [--helper CAMINHO] [--timeout SEG] \
    [--font-sha256 CAMINHO=HEX]... < entradas.tsv > shaping.jsonl
# --helper padrão: ../../scripts/hb_shape (relativo a este arquivo)
```

## Testes automatizados — 22/22 PASS

Comando: `python3 test_contrato_erro.py` (exit 0). Cada teste registra
comando completo, exit code, stdout e stderr em `resultados_testes.json` e
`resultados_testes.log` nesta pasta.

| # | Teste | Esperado | Obtido | erro_tipo / checagem |
|---|---|---|---|---|
| 01 | entrada válida "coração" Noto Sans 100px | exit 0 | **0 PASS** | 1 linha JSON, 7 glifos, ids `[70,82,85,68,169,165,82]`, total 23583 |
| 02 | fonte ausente | exit 3, stdout vazio | **3 PASS** | `helper_reportou_erro` (helper sozinho sairia 0) |
| 03a | fonte truncada 4096 B | exit 3 | **3 PASS** | `helper_reportou_erro` (FT_New_Face) |
| 03b | fonte truncada 65536 B (carrega degradada) | exit 4 | **4 PASS** | `contorno_vazio_inesperado` |
| 03c | truncada 65536 B + pin sha256 da íntegra | exit 3 | **3 PASS** | `fonte_hash_divergente` |
| 03d | pin sha256 correto na fonte íntegra | exit 0 | **0 PASS** | idem teste 01 |
| 04 | JSON incompleto simulado (cortado no meio) | exit 4 | **4 PASS** | `json_incompleto_ou_invalido` |
| 05a | campo ausente simulado (`glyphs` removido) | exit 4 | **4 PASS** | `campo_ausente` |
| 05b | campo de glifo ausente (`glyphs[0].x_advance`) | exit 4 | **4 PASS** | `campo_ausente` |
| 06a | glyph ID 0 simulado | exit 4 | **4 PASS** | `glyph_id_zero_inesperado` |
| 06b | glyph ID 0 real (U+E000 sem cobertura) | exit 4 | **4 PASS** | `glyph_id_zero_inesperado` |
| 07 | lote boa+ruim+boa | exit 3, stdout vazio | **3 PASS** | erro associado a linha 2/id `ruim`/fonte/texto "manhã"; nenhuma saída parcial |
| 08a | helper exit 0 sem nenhuma linha (simulado) | exit 4 | **4 PASS** | `contagem_resultados_divergente` |
| 08b | helper devolve 2 linhas p/ 1 entrada (simulado) | exit 4 | **4 PASS** | `contagem_resultados_divergente` |
| 08c | resultado com id trocado (simulado) | exit 4 | **4 PASS** | `campo_divergente_da_entrada` |
| 08d | stderr com exit 0 (simulado; comportamento real p/ linha inválida) | exit 3 | **3 PASS** | `helper_stderr_nao_vazio` |
| 08e | helper exit 7 com JSON válido (simulado) | exit 3 | **3 PASS** | `helper_exit_nao_zero` |
| 08f | entrada TSV malformada | exit 2 | **2 PASS** | `entrada_malformada` (não chega ao helper) |
| 08g | stdin vazio | exit 2 | **2 PASS** | `entrada_vazia` (sem sucesso vácuo) |
| 08h | id duplicado no lote | exit 2 | **2 PASS** | `id_duplicado` |
| 09a | "a b" — espaço sem contorno legítimo | exit 0 | **0 PASS** | ids `[68,3,69]`, sem falso positivo da heurística |
| 09b | features `liga=1,kern=1`, cluster_level 2, "fi coração" | exit 0 | **0 PASS** | ids `[1967,3,70,82,85,68,169,165,82]` (ligadura fi=1967) |

## Achado relevante (03b)

Truncar a Noto Sans Regular (512672 B) em 65536 B **não** faz o FreeType
recusar a fonte: o helper sai 0 com JSON completo, glyph IDs corretos, mas
`glyph_name=""`, extents zerados, `outline_points=0` em todos os glifos e
`total_x_advance` divergente (23711 vs 23583 íntegro). Sem o wrapper, isso
passaria como shaping válido e renderizaria vazio/errado. O wrapper rejeita
pela heurística de contorno vazio; com pin de sha256, rejeita antes, por
hash — o pin é a defesa autoritativa e deve ser usado sempre que o hash
esperado for conhecido (gate de fonte do E7).

## Limites honestos

- A heurística de contorno vazio cobre a degradação medida (contorno some);
  uma corrupção que preserve contornos/extents plausíveis mas altere formas
  ou advances **não** é detectável sem referência — para isso, pin de
  sha256 (teste 03c) e/ou assinatura esperada de glyph IDs/advances.
- Glyph ID 0 é sempre erro neste contrato (sem allowlist de `.notdef`
  intencional); texto com caractere sem cobertura deve ser tratado antes
  (fallback de fonte é decisão do chamador, fora do wrapper).
- O wrapper valida o contrato do helper atual (Latin/LTR/pt, campos acima);
  se o helper ganhar campos novos, eles passam sem validação até serem
  incluídos em `CAMPOS_TOPO`/`CAMPOS_GLIFO`.
- Não substitui o gate de fonte do E7 (nome interno, licença, cobertura):
  complementa-o na camada de execução/erro.
