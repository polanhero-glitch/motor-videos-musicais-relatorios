# Piloto privado em outra voz — relatório sanitizado (REQ-SIN-06)

Data: 2026-12-15. Um único piloto, conforme instrução ajustada `a16073a` e autorização de Angelo em 2026-12-15 06:34 (testar outra música já local, uso pessoal, sem publicar áudio/vídeo). **Este relatório não contém áudio, stem, vídeo, letra integral, caminho privado nem hash que identifique o arquivo.** Manifesto detalhado e hashes ficam locais.

## Seleção

Primeiro candidato da lista inventariada na Fase 3D com stem já existente e sem contornar DRM: Chico Buarque, “Construção” (álbum *Construção*, 1971, conforme plano do projeto), arquivo já presente no projeto MPB de Angelo. Nenhuma cópia nova obtida, nenhum stem novo gerado, nenhum download/instalação/gasto. A autorização cobre somente este teste privado; não é licença geral nem permissão de distribuição.

Trecho único de 25,0 s por regra determinística registrada antes do processamento: 3,0–28,0 s da gravação (2,0 s antes do primeiro ataque vocal da primeira estrofe), três primeiros versos, voz solo, 25 ocorrências de palavra, com a repetição do fecho dos dois primeiros versos mantida como ocorrências distintas. Letra conferida contra a referência do projeto antes do alinhamento.

## Método (parâmetros congelados antes)

Mesma receita do método v2: âncora CTC (modelo local já autorizado) na mixagem com letra conhecida expandida; comparação CTC no stem existente, pareamento por ocorrência; ataque fricativo por fluxo espectral no stem com janela/limiares congelados; fim prolongado por continuidade vozeada limitada pela próxima articulação. Score tratado como compatibilidade do alinhamento condicionado, nunca confiança calibrada. Trava automática formal ainda não implementada/comprovada: foi usado checklist de revisão explícita (divergência de início mix×stem >0,30 s ou score médio de palavra <−5 nas duas fontes), limitação registrada.

## Resultado

- 21 de 25 ocorrências: mixagem e stem concordaram no início em até 0,14 s (concordância entre vistas, não erro de sincronização). Scores de palavra em geral próximos de zero nas duas fontes.
- **Divergência estrutural nas 4 últimas ocorrências** (fecho do terceiro verso): a mixagem esticou a sequência (inícios até 3,2 s depois dos do stem), enquanto o stem manteve a sequência. O greedy das duas fontes continha o início do verso seguinte dentro do recorte — mesma família de falha do “a flor”: sequência imposta mais curta que o cantado no recorte gera deriva silenciosa. A trava-checklist sinalizou as 4 ocorrências antes do render.
- **Resolução de curadoria registrada (manual, separada do automático):** as 4 ocorrências divergentes adotaram a proposta do stem, com a alternativa da mixagem preservada no registro local e as palavras marcadas em azul no vídeo. A última palavra ficou censurada no fim CTC do stem, porque a continuidade vozeada atravessava para o verso seguinte fora da sequência — nenhum término inventado.
- Fins prolongados recuperados por continuidade nos fechos dos dois primeiros versos (palavra exibida além do fim CTC, em verde no vídeo).
- Um único vídeo diagnóstico privado (720×1280, 30 fps, 25,0 s) gerado e conferido em quadros; fica somente local, entregue a Angelo fora do repositório. Sem iteração: nenhum parâmetro foi ajustado depois de ver o resultado, além da resolução de curadoria registrada e da censura declarada.

## Limites honestos

Evidência qualitativa de um recorte, avaliador não cego (Angelo julga de ouvido), sem referência humana independente: não é validação geral, não mede acurácia e não aprova REQ-SIN-06/G1/G2/G3. Sílabas não são medidas foneticamente. O recorte incluir o início do verso seguinte foi falha de seleção/letra do recorte, detectada pela trava — lição: a letra expandida precisa cobrir tudo o que é cantado dentro do recorte, ou o recorte precisa terminar antes do próximo ataque.

## Próximo passo

Parado para o julgamento de Angelo e revisão independente. Qualquer segunda iteração, segunda faixa ou novo vídeo exige nova autorização.
