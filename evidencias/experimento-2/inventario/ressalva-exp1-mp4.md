# Ressalva Exp. 1 — tamanho do MP4 (150.583 × 150.602 bytes)

Conferência em 2026-12-13, somente leitura em `~/workspace/motor-validacao/experimento-1/`
(comandos e saídas em `logs/ressalva-exp1-comandos.log`).

## Fato medido

Os 5 MP4 em `experimento-1/cpu/video/` têm, todos, **150.602 bytes** e o mesmo
SHA-256 `ffa98e0351967dbf841e34c46706fcea9b75461f75701638a5b720396c3ac016`:

- `s_rawpipe.mp4`, `s_pngpipe.mp4`, `s_pngfiles.mp4`, `s_pngfiles_mem.mp4`,
  `s_pngfiles_repeat.mp4` — `stat`/`ls -l`/`sha256sum` conferidos nesta frente.

**Valor correto: 150.602 bytes.** Diferença para o valor divergente: 19 bytes.

## Onde cada documento errou/acertou

- **Errou:** `experimento-1/cpu/RESUMO-CPU.md`, linhas 91–94 — tabela das 4 variantes
  (a/b/c/c-repetido) registra "150.583 B" nas quatro linhas, ao lado do hash
  `ffa98e03…` correto. É erro de transcrição no resumo: o hash citado é o do arquivo
  de 150.602 bytes, logo tamanho e hash do próprio resumo são incompatíveis entre si.
- **Acertaram:** `experimento-1/cpu/medicoes/ffmpeg_integracao.json` (`"bytes": 150602`
  nas 4 medições, com o mesmo SHA-256) e os `logs/ffprobe_s_*.json` (`"size": "150602"`).
  `medicoes/hashes.txt` também traz o SHA-256 integral correto dos 5 arquivos.
- Nenhum arquivo de 150.583 bytes existe na pasta do Exp. 1 (busca textual por
  `150583|150.583` só encontra o RESUMO-CPU.md).

## Conclusão

Corrigir mentalmente o RESUMO-CPU.md para 150.602 B; nenhuma medição do Exp. 1 é
invalidada (hashes e JSONs primários estão consistentes). Esta frente não editou
o documento do Exp. 1 (fora da pasta isolada) — correção fica para quem mantém o Exp. 1.
