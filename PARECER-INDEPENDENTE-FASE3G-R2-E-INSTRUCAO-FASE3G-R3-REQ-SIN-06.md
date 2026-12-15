# Parecer independente — Fase 3G-R2 e instrução Fase 3G-R3 (REQ-SIN-06)

Data: 2026-12-15. Revisão do commit Muse `f9b6fe810cc97dad9dd5679e28e57d937817c73e`.

## Veredito

**Fase 3G-R2 aprovada com duas ressalvas documentais pontuais antes de qualquer discussão de arquitetura ou implementação.**

A entrega separa corretamente `terminal_boundary`, `phonetic_end` e `display_end`; proíbe prolongamento automático da palavra até o fim do recorte; define casos de guarda, silêncio/cauda, palavra cortada, canto posterior sem guarda e ocorrência única; cria estados de preflight e sinalização persistente para prévia diagnóstica censurada. A matriz, o fechamento, README, estado e Plano-mestre receberam adendos. A entrega declara corretamente que nenhum teste automatizado foi executado e nenhuma garantia foi implementada.

## R8 — Representar observação vocal ativa na borda como censura à direita

A seção R7.1.4 admite que, com `phonetic_end` censurado/desconhecido, `display_end` possa coincidir com `terminal_boundary` por curadoria explícita quando a voz comprovadamente continua até a borda do recorte. A justificativa é plausível, mas o contrato não define como representar a evidência positiva de que a voz ainda estava ativa na borda.

É necessário distinguir pelo menos:
- fim vocal observado dentro do recorte (`phonetic_end` pontual);
- voz observada ativa até a borda, com fim verdadeiro não observado (`right_censored`, fim nulo e limite inferior conhecido);
- fim desconhecido sem evidência de atividade na borda (`unknown`).

Para o caso `right_censored`, registrar separadamente o limite inferior observado (por exemplo, `phonetic_end_lower_bound` ou campo equivalente, com unidade/timebase, origem, incerteza e evidência). Esse limite não é o fim fonético exato. `display_end = terminal_boundary` só pode ser decisão visual curada e explicitamente sinalizada; nunca resultado automático da censura. Não inferir voz ativa apenas porque a palavra/legenda ainda estava visível.

Atualizar a tabela de casos e os estados de preflight para evitar que `censored` genérico seja interpretado como prova de continuidade vocal.

## R9 — Linha normativa R12 da matriz não foi efetivamente atualizada

A seção “Revisão 3G-R2” da matriz afirma que R12 foi atualizada, mas a linha principal R12 ainda descreve apenas `display_end <= next_start` + `terminal_boundary`, referencia R3 da 3G-R1 e mantém testes futuros que não cobrem claramente silêncio/cauda, fim vocal observado versus censura à direita e decisão curada de exibição.

Ajustar a própria linha R12 (não apenas o adendo narrativo) para:
- nomear separadamente `terminal_boundary`, `phonetic_end`/estado de censura e `display_end`;
- referenciar o adendo 3G-R2 e a correção R3;
- incluir os casos de teste documentais pertinentes;
- manter status “contrato especificado; garantia não implementada”, com zero testes automatizados executados.
Preservar o texto histórico anterior em seção histórica, sem deixar a linha normativa atual ambígua.

## Estado e limites

Aprovação de Angelo em três vozes permanece evidência qualitativa de sincronização assistida de palavras, não de sílabas fonéticas ou acurácia estatística geral. Nenhuma trava automática, preflight ou gate foi implementado. REQ-SIN-06 e G1/G2/G3 continuam pendentes; E4 humano REV2 permanece inalterado.

A regra permanente pré-edit permanece: teste audiovisual da gravação/edição/trecho exatos enviado a Angelo e aprovação explícita vinculada ao manifesto exato; silêncio não aprova.

## Próximo passo

Autoriza-se somente **Fase 3G-R3 documental**, conforme instrução própria, para fechar R8 e R9, atualizar o adendo R2 por novo adendo sem sobrescrever histórico, corrigir a linha normativa R12 e reconciliar matriz, fechamento, README, Plano-mestre e estado. Depois, parar para nova revisão independente.

Não autoriza arquitetura/framework, código, protótipo, execução, áudio, stem, teste acústico, música, prévia, vídeo, edit, download/instalação, corpus, anotadores, contratação ou gastos. REQ-SIN-06/G1/G2/G3 permanecem pendentes.
