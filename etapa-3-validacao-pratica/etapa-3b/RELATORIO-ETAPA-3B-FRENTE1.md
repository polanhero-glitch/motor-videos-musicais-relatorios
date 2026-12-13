# Etapa 3B, Frente 1 — publicação verificável e reprodutibilidade (relatório local)

Data: 2026-12-13. **Nada foi publicado no GitHub nesta frente**; tudo abaixo
está verificado localmente e pronto para o coordenador publicar (cada
escrita no GitHub exige aprovação nova de Angelo). Relatórios publicados
não foram alterados; nenhuma outra frente foi iniciada.

## 1. Pacote binário da Etapa 3

`pacote-etapa3/` (nesta pasta): MP4 + 5 PNGs-chave + WAV copiados byte a
byte de `motor-validacao/etapa-3/` (`cmp` OK nos 7), mais `SHA256SUMS.txt`
e `LEIA-ME.md`. Total dos 7 binários: **19.932.228 bytes**.

| Arquivo | Bytes | SHA-256 |
|---|---:|---|
| `video/etapa3_vertical_slice.mp4` | 5.474.610 | `8b1a9be102a27e66742b64979dd2672cc86a037e36f3e1ed78e2c3b0fceb248b` |
| `frames/chave_t0.60_arco.png` | 2.493.022 | `e2df9e9da51f41456e193cf281bbe8617fb100c1eba54203c149d4a1d8d6868f` |
| `frames/chave_t2.20_heroi.png` | 2.591.481 | `8216a8a76c6069045fa32697a90b2f04f88a3e87539b25ff8fd21144e4fded42` |
| `frames/chave_t5.00_frase.png` | 2.624.632 | `67945f805460a960a0b0a7ef7646e0aa1758ba1cce22e2f693e544913a1d1489` |
| `frames/chave_t7.00_transicao.png` | 3.278.183 | `11d00763fbd4f321b006f79bf7390e17d78c9ff3828c3f531bbaf93f2fc709ad` |
| `frames/chave_t9.50_repouso.png` | 2.588.256 | `58bcdf160e3b8f3cfc2e2a63412f857bcfbc33028fd1db4a3767fd6c9cae5165` |
| `audio/trilha.wav` | 882.044 | `5ab47be3a53ec2fb43f452c4e207d48e828b847b40a2bae8f17cdc3406871421` |

ZIP para o Artifact: **`etapa3_binarios_para_artifact.zip`**
(`~/workspace/your_files/`), **19.937.624 bytes**, SHA-256
**`92933bba0a96993bcb2ca2e896f592c7d67ee085ff9858266ca96793febd4cf5`**.
ZIP stored (método 0, sem recomprimir os arquivos internos), entradas sob
`pacote-etapa3/`, timestamps fixos (2026-12-13) para o hash ser estável em
regeneração com o mesmo conteúdo. Conferido: `testzip` (CRC), extração em
pasta limpa, `sha256sum -c SHA256SUMS.txt` OK nos 8 itens e `cmp` contra
os originais da Etapa 3. Os 7 hashes conferem também com as entradas
correspondentes do manifest local completo da Etapa 3 (34 entradas).

Manifest local × publicado: distinguido em `pacote-etapa3/LEIA-ME.md` e no
`README.md` — o manifest completo é inventário local; no GitHub só há
texto, então hash de binário publicado lá só vira evidência conferível
quando o arquivo chega via ZIP → Artifact; o manifest do pacote é o
subconjunto autocontido que viaja com os binários.

## 2. Reprodutibilidade (caminhos absolutos das fontes)

Cópia de trabalho nesta pasta (`codigo/`, `config/`, `fontes/`, saídas com
`.gitkeep`). Mudanças exatas em `PATCH-REPRODUTIBILIDADE.diff` (132 linhas):
só `codigo/cena.py` e `codigo/render.py`; os demais arquivos de código e
`config/cena.json`/`eventos.json` são idênticos aos da Etapa 3 (`cmp`).
O binário compilado `glyphid_var` não acompanha a cópia (compila no clone).

- **Raiz parametrizada**: novo `config/fontes.json` declara as 3 fontes
  como assets externos (arquivo relativo, bytes, SHA-256, licença OFL 1.1,
  origem real no workspace e origem pública do `OFL.txt`). Resolução:
  variável de ambiente `MOTOR_FONTES_RAIZ` → senão `fontes/` relativo à
  raiz do projeto. Nenhum `/home/hatch` resta em `codigo/` + `config/`
  (grep conferido; os únicos caminhos absolutos do código original eram
  as 3 fontes em `cena.py`).
- **Gate pré-render**: `cena.verificar_fontes()` confere existência,
  tamanho e SHA-256 antes de qualquer shaping/render (início de
  `render.py:main` e de `cena.construir_runs`); falha explícita nomeando
  fonte/caminho/tamanhos/hashes, exit ≠ 0. Só o gate:
  `python3 codigo/cena.py --verificar-fontes`.
- **README de clone limpo** (`README.md`): assets externos declarados com
  tabela de hashes, como obter as fontes licenciadas (apontar a variável
  para a biblioteca existente ou copiar para `fontes/`; baixar do upstream
  OFL pode trazer outra versão e o gate falha — limite declarado),
  pré-requisitos com as versões da execução original e os passos completos.

Teste (`testes/testar_reprodutibilidade.py`, log em
`testes/resultado-2026-12-13.log`): **8/8 OK** — positivo via variável de
ambiente; positivo via default relativo em clone limpo em `/tmp`; negativo
hash (1 byte alterado, mesmo tamanho); negativo ausente; negativo tamanho
(truncada); helper compilado no clone e frame t=5,0 renderizado só com o
default relativo com **pixels idênticos** ao `chave_t5.00_frase.png` da
Etapa 3 (1080×1920); nenhum caminho absoluto restante. Não foi feito um
render completo de 300 frames nesta frente (o frame-chave confere a
resolução+gate+pixels; o render completo é o passo 6 do README).

## 3. Workflow do Actions Artifact

`workflow/etapa3-binarios-artifact.yml` + `workflow/LEIA-ME-workflow.md`.
Pronto exceto **1 placeholder claro**: `URL_ZIP` com `<TAG_A_DEFINIR>`.
Tamanho/SHA-256 do ZIP e do MP4 já são os valores reais medidos. O
workflow falha se o placeholder não for preenchido, baixa da origem
pública real (`curl -fL`), confere tamanho/SHA-256 exatos do ZIP, exige os
9 arquivos do pacote (falha se ausente), roda `sha256sum -c` do manifest e
publica `pacote-etapa3/` como Artifact `etapa3-binarios-vertical-slice`
com `compression-level: 0`, `if-no-files-found: error`, retenção 30 dias.

Verificação local: sintaxe YAML parseada (PyYAML) e passos de conferência
simulados contra o ZIP real via `file://` (download, tamanho, hash,
extração, presença, manifest, MP4 — tudo OK; passo do placeholder falha
como esperado). O workflow **não foi executado** no GitHub.

Depende da parte web/coordenador, nesta ordem: (1) subir o ZIP exato como
asset público (ex.: Release) e registrar a URL — sem regravar os bytes;
(2) preencher `URL_ZIP`; (3) criar `.github/workflows/` pela interface web
(conector retornou 403 para workflow, conforme a proposta da Etapa 3);
(4) disparar e conferir o log; (5) revisor baixa o Artifact antes de
expirar — a origem durável é o asset, não o Artifact.

## Limites

- Fontes continuam asset externo: reprodução exata exige os bytes
  declarados; incluí-las no repositório (a OFL permite, com `OFL.txt`) é
  decisão futura do coordenador/Angelo, não feita aqui.
- Pré-requisitos de sistema não são instalados pelo código; versões
  diferentes de Pillow/NumPy/FFmpeg/HarfBuzz/FreeType podem mudar pixels.
  O gate garante a identidade das fontes, não a do ambiente inteiro.
- ZIP/Artifact ainda não existem publicamente: sem URL real, o workflow
  falha de propósito no primeiro passo.
