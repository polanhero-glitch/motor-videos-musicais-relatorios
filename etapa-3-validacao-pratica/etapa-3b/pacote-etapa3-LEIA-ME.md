# Pacote binário da Etapa 3 — vertical slice (para Actions Artifact)

Binários da Etapa 3 do motor de vídeos musicais, copiados **byte a byte**
(`cmp` conferido) da pasta local `motor-validacao/etapa-3/`, sem recompressão
dos arquivos internos. Mídia e áudio são **sintéticos, gerados por código**
na Etapa 3 (declarado; não é foto/vídeo real nem gravação de terceiros).

## Conteúdo (7 binários + este arquivo + manifest)

| Arquivo | Bytes | SHA-256 |
|---|---:|---|
| `video/etapa3_vertical_slice.mp4` | 5.474.610 | `8b1a9be102a27e66742b64979dd2672cc86a037e36f3e1ed78e2c3b0fceb248b` |
| `frames/chave_t0.60_arco.png` | 2.493.022 | `e2df9e9da51f41456e193cf281bbe8617fb100c1eba54203c149d4a1d8d6868f` |
| `frames/chave_t2.20_heroi.png` | 2.591.481 | `8216a8a76c6069045fa32697a90b2f04f88a3e87539b25ff8fd21144e4fded42` |
| `frames/chave_t5.00_frase.png` | 2.624.632 | `67945f805460a960a0b0a7ef7646e0aa1758ba1cce22e2f693e544913a1d1489` |
| `frames/chave_t7.00_transicao.png` | 3.278.183 | `11d00763fbd4f321b006f79bf7390e17d78c9ff3828c3f531bbaf93f2fc709ad` |
| `frames/chave_t9.50_repouso.png` | 2.588.256 | `58bcdf160e3b8f3cfc2e2a63412f857bcfbc33028fd1db4a3767fd6c9cae5165` |
| `audio/trilha.wav` | 882.044 | `5ab47be3a53ec2fb43f452c4e207d48e828b847b40a2bae8f17cdc3406871421` |

Total dos 7 binários: 19.932.228 bytes. `SHA256SUMS.txt` (nesta pasta) traz
os mesmos hashes em formato `sha256sum -c`, incluindo este `LEIA-ME.md`
(o próprio `SHA256SUMS.txt` não se inclui).

## Como conferir

```bash
cd pacote-etapa3
sha256sum -c SHA256SUMS.txt   # todos devem dar OK; qualquer divergência = pacote inválido
```

## Manifest local × manifest publicado (não confundir)

- **Manifest local completo**: `motor-validacao/etapa-3/SHA256SUMS.txt`
  (34 entradas: código, config, dados, métricas, logs **e** os binários).
  É o inventário da pasta local inteira. Os 7 hashes acima são idênticos
  aos das entradas correspondentes desse manifest.
- **Publicado no GitHub** (`etapa-3-validacao-pratica/` no repositório
  `polanhero-glitch/motor-videos-musicais-relatorios`): só texto pelo
  conector. Se/quando o `SHA256SUMS.txt` completo estiver publicado lá,
  ele lista hashes de binários que **não estão no repositório** — num clone
  limpo, `sha256sum -c` falha por arquivo ausente até os binários chegarem
  por esta rota (ZIP → Actions Artifact). Hash publicado sem o arquivo ao
  lado é promessa conferível, não evidência já conferida.
- **Manifest deste pacote** (`pacote-etapa3/SHA256SUMS.txt`): subconjunto
  autocontido — só o que viaja no ZIP/Artifact, conferível sem a pasta
  local nem o repositório.

## Rota de publicação (estado em 2026-12-13)

Este pacote é zipado **sem compressão** (ZIP stored) como
`etapa3_binarios_para_artifact.zip`. A publicação em si depende da parte
web/coordenador: subir o ZIP como asset público (ex.: Release), registrar
URL + tamanho + SHA-256 do ZIP, criar o workflow em `.github/workflows/`
pela interface web e disparar a execução que baixa o ZIP, confere
tamanho/SHA-256 exatos, confere este manifest e publica o conteúdo como
Actions Artifact (`compression-level: 0`). Artifact expira (retenção
limitada); a origem durável é o asset público, não o Artifact.
