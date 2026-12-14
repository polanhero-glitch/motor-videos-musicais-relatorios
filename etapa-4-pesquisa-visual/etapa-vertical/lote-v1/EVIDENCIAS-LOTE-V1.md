# Evidências — Etapa vertical Lote 1 (V001–V025)

Pacote `etapa-vertical-lote-v1_evidencias.zip`: **61608936 bytes**, SHA-256 `aa5bcfc66b8fc5f2f938580b776dc8c5436a07fcff806a7f7b24ccd5f4858e19`, ZIP stored, pasta interna `pacote-evidencias-lote-v1/` com **326 imagens JPG** (por referência: contato 1 fps, folhas 4 fps cobrindo 100%, três janelas 8 fps, microevento 12 fps, 2 crops de detalhe e capturas da passagem integral muted) + README + SHA256SUMS (327 entradas verificáveis, conferidas em extração limpa).

Rota de publicação: Release `etapa-vertical-lote-v1` com o ZIP como asset → workflow `.github/workflows/etapa-vertical-lote-v1-artifact.yml` (cópia versionada em `lote-v1/workflow/etapa-vertical-lote-v1-artifact.yml`; baixa o asset, confere tamanho e SHA-256 exatos, extrai, exige 326 JPGs e valida os hashes internos) → Actions Artifact `etapa-vertical-lote-v1-evidencias`. Run e artifact registrados na issue #1.

Obras integrais não redistribuídas; imagens em escala de análise; download público não é licença; cópias de plataforma não são masters; passagens muted, sem escuta nem sincronismo fino alegados.

## Republicação em pacotes menores (pós-auditoria, 2026-12-14)

O revisor não conseguiu extrair o ZIP único de 61,6 MB no ambiente dele. O pacote original permanece intacto e registrado acima. As mesmas 326 imagens foram reempacotadas (deflate) em 5 ZIPs por grupo de 5 referências, cada um com README e SHA256SUMS próprios, para publicação como Release + workflow + artifact separados:

| Parte | Referências | ZIP | Bytes | SHA-256 | JPGs | Release/artifact |
|---|---|---|---|---|---|---|
| 1 | V001–V005 | `etapa-vertical-lote-v1-parte1-V001-V005_evidencias.zip` | 15164549 | `83560f5f58d522ac1010bced32d8760988922b42650209babcc2e53b681253e3` | 73 | `etapa-vertical-lote-v1-parte1` / `etapa-vertical-lote-v1-parte1-evidencias` |
| 2 | V006–V010 | `etapa-vertical-lote-v1-parte2-V006-V010_evidencias.zip` | 13645033 | `a9014c169abb7a23c63a10d57187c711ed3ac68cd203ac33401642d59c01eaca` | 64 | `etapa-vertical-lote-v1-parte2` / `etapa-vertical-lote-v1-parte2-evidencias` |
| 3 | V011–V015 | `etapa-vertical-lote-v1-parte3-V011-V015_evidencias.zip` | 9657072 | `f0f982e9f0c4d9f672ab631388450e1826de8ab0762be4eb1cefd172bb2eb249` | 60 | `etapa-vertical-lote-v1-parte3` / `etapa-vertical-lote-v1-parte3-evidencias` |
| 4 | V016–V020 | `etapa-vertical-lote-v1-parte4-V016-V020_evidencias.zip` | 10564978 | `67429dd6a310f6630aeeaccbb89826d9094307f959608bb9a90dd19919a95ab9` | 64 | `etapa-vertical-lote-v1-parte4` / `etapa-vertical-lote-v1-parte4-evidencias` |
| 5 | V021–V025 | `etapa-vertical-lote-v1-parte5-V021-V025_evidencias.zip` | 9727063 | `6f64195cb11bb1052eed6fb09693ed96ede24d7728e8b44ebfdfc46f67cb2047` | 65 | `etapa-vertical-lote-v1-parte5` / `etapa-vertical-lote-v1-parte5-evidencias` |

Workflows versionados em `lote-v1/workflow/etapa-vertical-lote-v1-parteN-artifact.yml` (baixam o asset da Release da parte, conferem tamanho/SHA-256, extraem, exigem a contagem de JPGs e validam o manifesto interno antes de publicar o artifact). Total reempacotado: 326 JPGs, idêntico ao pacote original.
