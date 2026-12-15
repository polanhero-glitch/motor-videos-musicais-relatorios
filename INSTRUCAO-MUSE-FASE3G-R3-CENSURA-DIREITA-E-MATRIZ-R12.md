# Instrução à Muse — Fase 3G-R3: censura à direita e linha R12 da matriz

Data: 2026-12-15. Autorização exclusivamente documental, decorrente do parecer independente da Fase 3G-R2.

## Objetivos

Fechar duas ressalvas:
- R8: distinguir fim vocal observado, voz comprovadamente ativa até a borda (censura à direita) e fim desconhecido sem evidência de atividade na borda.
- R9: atualizar a linha normativa R12 da matriz, que ainda não reflete integralmente a Fase 3G-R2.

## Correções obrigatórias

1. Preservar Fase 3G, 3G-R1 e 3G-R2 como histórico. Criar adendo 3G-R3, sem sobrescrever documentos históricos.
2. Definir estados distintos para:
   - fim vocal observado dentro do recorte: valor pontual com origem/incerteza;
   - voz observada ativa até a borda: estado `right_censored`, fim exato nulo e limite inferior observado registrado em campo explícito (por exemplo, `phonetic_end_lower_bound`), com timebase/unidade, origem, incerteza e evidência;
   - fim desconhecido sem evidência de atividade na borda: `unknown`, sem fabricar limite inferior.
3. Explicitar que `right_censored` é uma observação limitada à direita: prova apenas que a voz permaneceu ativa até o limite observado, não informa quando terminou depois dele. Não inferir atividade vocal a partir da duração visual da legenda.
4. Manter `terminal_boundary`, `phonetic_end` e `display_end` independentes. A igualdade `display_end = terminal_boundary` só pode existir como decisão de apresentação explicitamente curada, com proveniência e sinalização visual persistente; nunca decorre automaticamente de censura.
5. Atualizar tabela de casos, preflight e casos de teste futuros para separar: voz ativa na borda; palavra cortada sem evidência de atividade na borda; silêncio/cauda pós-vocal; fim desconhecido; curadoria de apresentação. Definir o que pode ser enviado como prévia diagnóstica e o que permanece bloqueado/inconclusivo.
6. Corrigir a própria linha principal R12 na matriz:
   - descrever os três campos e estados de censura;
   - referenciar 3G-R2 e 3G-R3, não apenas 3G-R1 R3;
   - atualizar casos de teste futuros;
   - declarar “contrato especificado; garantia não implementada” e “nenhum teste automatizado executado”.
   Preservar a antiga linha em histórico identificável, sem manter duas linhas normativas conflitantes.
7. Atualizar adendo/matriz/fechamento/README/Plano-mestre/estado atual, reconciliando os snapshots para que o primeiro snapshot vigente seja consistente e não indique próxima fase já superada.
8. Não mudar o escopo nem reinterpretar aprovações anteriores de Angelo.

## Limites absolutos

- Somente documentação. Sem código, arquitetura/framework, protótipo, execução de script ou teste automatizado.
- Não abrir, ouvir, copiar, hashear ou processar áudio; sem novo stem, música, prévia, vídeo ou edit.
- Sem downloads/instalações, serviços externos, contatos, contratação, corpus, anotadores ou gastos.
- Não alterar E4 humano REV2; não validar sílabas fonéticas; não declarar REQ-SIN-06/G1/G2/G3 aprovados.
- A regra permanente pré-edit continua ativa: toda edit exige teste audiovisual da gravação/edição/trecho exatos enviado a Angelo e aprovação explícita vinculada ao manifesto exato. Silêncio não aprova.

## Entrega e parada

Publicar adendo R3, matriz corrigida, fechamento atualizado e README/Plano-mestre/estado reconciliados. Verificar novamente os arquivos remotos e os commits, informar os SHAs e parar para revisão independente. Nenhuma fase posterior fica autorizada automaticamente.
