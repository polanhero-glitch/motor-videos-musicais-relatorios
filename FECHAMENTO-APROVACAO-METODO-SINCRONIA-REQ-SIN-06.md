# Fechamento — aprovação do método de sincronia (REQ-SIN-06)

**Data:** 2026-12-15
**Veredito de Angelo:** “Ficou ótimo, está aprovado o método.”
**Escopo deste documento:** registrar a aprovação perceptiva do método e a regra permanente de produção. Sem áudio, vídeo ou letra integral publicados.

## Regra permanente definida por Angelo

> Antes de toda edit, a Muse envia a Angelo o teste de sincronia com o áudio da música/trecho da edit que será feita, para ele aprovar ou pedir melhoria da sincronia. Só depois da aprovação dele está liberado fazer a edit.

Esta regra vale para toda edit futura e antecede qualquer render de edit. O teste de sincronia é uma etapa de aprovação própria: sem o “pode” de Angelo sobre a sincronia, a edit não começa.

## Sequência de evidências que levou à aprovação

1. **Jorge Ben Jor — primeiro trecho:** método v2 (âncora CTC com letra conhecida + refino de ataque + fim prolongado por continuidade vozeada) julgado por Angelo “Wow, ficou MUITO bom”.
2. **Jorge Ben Jor — segundo trecho (transferência):** começo perfeito, quebra em “a flor” após 10,90 s. Causa raiz: a letra de entrada omitiu a repetição cantada; o alinhador esticou uma ocorrência sobre as duas. Correção com letra expandida e trava pré-render; Angelo julgou “Ficou muito bom”.
3. **Chico Buarque — “Construção” (outra voz):** perfeito, exceto “único” permanecendo na tela após terminar. Causa raiz: mesma família de falha na borda do recorte — a letra terminava antes do canto contido no recorte. Correção: letra cobrindo tudo o que é cantado no recorte (incluindo palavras-guarda) e invariante rígida de exibição `display_end <= next_start`. Angelo: “Agora sim, perfeito”.
4. **Gal Costa — “Eternamente” (teste final, voz feminina):** zero flags da trava mixagem × stem, zero sobreposições de exibição, nenhuma correção manual nos tempos. Angelo: “Ficou ótimo, está aprovado o método.”

## Método aprovado (resumo operacional)

1. Letra conhecida e conferida, cobrindo **tudo** o que é cantado dentro do recorte — repetições como ocorrências distintas e palavras-guarda do verso seguinte quando o recorte as contém.
2. Âncora CTC (forced alignment com letra conhecida) na mixagem e no stem vocal, pareadas por ocorrência.
3. Refino de ataque consonantal por fluxo espectral/RMS restrito à janela do CTC.
4. Fim de palavra prolongada por continuidade vozeada (vozeamento + F0 estável), limitada pela próxima articulação.
5. Trava pré-render fail-closed: divergência de início mixagem × stem > 0,30 s ou score médio < −5 nas duas fontes ⇒ inconclusivo, não renderizar silenciosamente.
6. Invariante rígida de exibição: nenhuma palavra permanece na tela após a próxima começar (`display_end <= next_start` para todas, incluindo a última exibida).
7. Correção humana versionada quando houver, sem apagar o automático.
8. **Teste de sincronia com áudio enviado a Angelo antes de toda edit; edit só após aprovação dele.**

## Limites honestos

- Aprovação perceptiva de Angelo em três vozes/recortes, avaliador não cego, sem referência temporal independente: não é validação científica geral nem aprovação formal do REQ-SIN-06/G1; G2/G3 seguem pendentes.
- Sílabas ainda não são medidas foneticamente; o método aprovado é de palavra.
- Timestamps do Whisper isolados, picos de onda como início automático e sílabas por divisão proporcional continuam **não** sendo solução.

## Próximo passo

Revisão independente deste fechamento e definição do próximo passo do projeto com o ChatGPT. A regra permanente acima já vale para a próxima edit.
