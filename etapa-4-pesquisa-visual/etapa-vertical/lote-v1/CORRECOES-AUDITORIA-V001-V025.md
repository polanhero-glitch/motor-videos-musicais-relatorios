# Correções pós-auditoria documental — V001–V025 (2026-12-14)

Auditoria: `../AUDITORIA-INDEPENDENTE-V001-V025.md` (aprovação condicional documental; sem inspeção visual independente; V026–V050 não autorizado).

1. **V025 duração resolvida:** ffprobe no arquivo local (SHA-256 `6ba21724e61fd85b460df5178ebc9b391cbe2032666396a8a1abe4f43fff2ead`, 1.286.766 bytes): vídeo VP9 421 frames a 24 fps = 17,541667 s (time_base 1/12288); áudio AAC = 17,578005 s (1/44100); contêiner = 17,578005 s = valor do log do player. Não era erro de transcrição. Convenção alinhada: duração citada = contêiner 17,578 s, stream de vídeo 17,542 s declarado ao lado (análise V025, síntese com nota).
2. **V019 reclassificado FORTE COM RESSALVA** (análise alinhada ao índice/síntese): re-medição a 1 fps mostra conteúdo na metade inferior em todas as 28 amostras (mediana ≈10% dos pixels da metade), mas o conteúdo relevante termina em y≈0,80 — quinto inferior é fundo/microtexto. Contagem lida como **19 fortes plenos + 3 fortes com ressalva (V013/V019/V024) + 3 fracos justificados (V001/V002/V007) = 25**.
3. **V020 e V024: proveniência vertical INDETERMINADA** explicitada em análise, síntese e índice. Formato final 9:16 não prova criação/captação vertical nativa.
4. **V006 e V009: atribuição incerta mantida** — artista/faixa não promovidos a fato confirmado (V006 não identificado; V009 só tags da legenda).
5. **Tracking/áudio/sincronismo:** não demonstrados e não alegados; passagens muted, envelope/onsets são medição computacional.

## Evidências republicadas em pacotes menores
O revisor não conseguiu extrair o ZIP único de 61.608.936 bytes (mantido intacto e registrado). As mesmas 326 imagens foram reempacotadas em 5 ZIPs por grupo de 5 referências, com manifesto próprio, para publicação como Releases + workflows + artifacts separados (ver `EVIDENCIAS-LOTE-V1.md`). Parada para auditoria visual direta; V026+ não iniciado.
