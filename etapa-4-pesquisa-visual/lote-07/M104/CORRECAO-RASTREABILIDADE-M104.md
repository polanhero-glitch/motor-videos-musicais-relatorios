# Correção de rastreabilidade — M104 (Nostromo, "Running Man")

Data da correção: 2026-12-13. Responde à ressalva bloqueante do parecer do Lote 7 e a `CORRECAO-MUSE-M104-RASTREABILIDADE-ANTES-LOTE-08.md`. A análise visual não foi alterada; esta correção é só documental.

## Divergência original (preservada)

`ANALISE-M104.md` afirmava consulta/download em **2026-12-13** e publicação do item no Archive.org em **2026-12-27**, 14 dias depois — data impossível. A divergência foi registrada na própria análise, mas não resolvida.

## Evidência recuperada

Reabertura da origem declarada em 2026-12-13 (resposta do servidor datada de Mon, 14 Dec 2026 00:42:33 GMT):

- Item: https://archive.org/details/bestamvsofalltime-running-man-anime-mv-by-nostromo
- Metadados: https://archive.org/metadata/bestamvsofalltime-running-man-anime-mv-by-nostromo (HTTP 200, `Content-Type: application/json`)
- Campos relevantes dos metadados (e-mail do uploader omitido por não ser necessário à rastreabilidade):

```json
{
  "identifier": "bestamvsofalltime-running-man-anime-mv-by-nostromo",
  "mediatype": "movies",
  "collection": "opensource_movies",
  "creator": "Nostromo",
  "description": "AMV by Nostromo uploaded from Bestamvsofalltime Youtube Channel",
  "title": "Bestamvsofalltime Running Man Anime MV By Nostromo",
  "publicdate": "2025-12-27 16:53:06",
  "addeddate": "2025-12-27 16:53:06",
  "curation": "[curator]validator@archive.org[/curator][date]20251227165325[/date][comment]checked for malware[/comment]"
}
```

- Arquivo derivado declarado na análise, nos metadados do item:

```json
{
  "name": "Bestamvsofalltime -Running Man- Anime MV -- by Nostromo.ia.mp4",
  "source": "derivative",
  "format": "h.264 IA",
  "original": "Bestamvsofalltime -Running Man- Anime MV -- by Nostromo.mp4",
  "mtime": "1766854494",
  "size": "20082058",
  "md5": "4276a7b5ff8fa160fc1d1352c9f6ccb5",
  "crc32": "4dcdc241",
  "sha1": "5a7cca2df6c9cc8b5197ac173600fd014987a603",
  "length": "165.37",
  "width": "854",
  "height": "480"
}
```

`mtime` 1766854494 corresponde a 2025-12-27T16:54:54Z, coerente com `publicdate`/`addeddate` de 2025-12-27.

## Conferência do arquivo local analisado

Cópia local `M104.mp4` no workspace de validação:

- Tamanho: 20.082.058 bytes — idêntico ao `size` dos metadados.
- MD5: `4276a7b5ff8fa160fc1d1352c9f6ccb5` — idêntico ao MD5 da derivada nos metadados.
- SHA-1: `5a7cca2df6c9cc8b5197ac173600fd014987a603` — idêntico ao SHA-1 da derivada nos metadados.
- SHA-256: `149f186655cce109576ce20d886dbf62b4f34f3137bff9700a33110301689eb9` — idêntico ao registrado na análise e em `metricas-resumo-M104.json`.
- Registro local de criação/modificação do arquivo: 2026-12-13 20:54:22 UTC, anterior à passagem integral registrada (início 2026-12-13T21:05:37Z) e coerente com a data de consulta/download declarada.

## Conclusão

A data de publicação do item é **2025-12-27**, não 2026-12-27. A divergência foi um **erro de transcrição do ano** na análise (2026 em vez de 2025). Com a data correta, o item foi publicado cerca de um ano antes da consulta/download de 2026-12-13, e não há impossibilidade temporal. A origem está confirmada: tamanho, MD5 e SHA-1 do arquivo local coincidem exatamente com a derivada declarada nos metadados do item. Não foi necessário reclassificar a proveniência como não confirmada, nem substituir arquivo ou análise visual.

## Arquivos corrigidos

- `ANALISE-M104.md`: data de publicação corrigida para 2025-12-27 com nota de correção e link para este registro.
- `NOTA-INVENTARIO-M104.md`: proveniência confirmada com hashes e referência a este registro.
- Este arquivo: trilha completa da correção.

Nenhuma síntese do lote repetia a data incorreta (conferido por busca de `2026-12-27` no repositório: única ocorrência era a própria análise).

Parado para nova auditoria. M111–M130 não iniciado.
