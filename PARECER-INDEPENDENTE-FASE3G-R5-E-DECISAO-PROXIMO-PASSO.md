# Parecer independente — Fase 3G-R5 e próximo passo do motor

Data: 15/12/2026.
Commit Muse revisado: `5c671163d0993f56e98673a39c13b67fe7af620e`.
Escopo: revisão documental do adendo R5, matriz de rastreabilidade, fechamento da Fase 3G, README, estado atual e Plano-mestre. Nenhum áudio foi aberto ou processado; nenhum teste, prévia, vídeo, edit, código ou implementação foi executado nesta revisão.

## Veredito

**Fase 3G-R5 aprovada documentalmente.** A ressalva R13 do parecer da Fase 3G-R4 está fechada no nível de especificação. Não foi encontrada ressalva técnica impeditiva que exija uma R6 corretiva antes da decisão de continuidade.

Esta aprovação é estritamente documental. Não certifica que a margem possa ser estimada corretamente em dados reais, não valida a classificação `right_censored`, não demonstra precisão de sincronização e não implementa cálculo, preflight ou trava.

## Verificação da ressalva R13

1. **Semântica unilateral e residual:** `uncertainty_end` é definida como margem temporal conservadora residual, descontada apenas quando não está incorporada em `support_end`. O texto proíbe confundi-la com desvio-padrão, erro médio, tolerância arbitrária ou resolução isolada.
2. **Campo e proveniência:** o registro exige valor ou `null`, unidade/timebase, tipo, cobertura quando probabilístico, método/versão/parâmetros, componentes, regra de combinação, resolução/arredondamento, proveniência e condições de validade.
3. **Determinístico versus probabilístico:** o contrato distingue limite determinístico condicionado de quantil unilateral calibrado. O resultado probabilístico deve carregar sua cobertura e condições; sem calibração demonstrada, não produz limite numérico defensável.
4. **Componentes e dupla contagem:** timebase/conversão, janela/quadro, detecção, atribuição e curadoria são avaliados individualmente como já incorporados ou residuais. Só os residuais entram no cálculo. A soma determinística conservadora evita pressupor independência; a combinação probabilística exige quantil conjunto calibrado ou alocação explícita de cobertura.
5. **Falha segura:** valor ausente, inválido, incompatível, não quantificável, não calibrado ou que apaga o intervalo positivo não vira zero nem valor padrão. O resultado passa a `unknown`, sem limite numérico; `right_censored` sem margem defensável é bloqueado.
6. **Derivação e determinismo:** a fórmula de R10.4 permanece condicionada a guardas ordenadas, conversões rastreáveis e arredondamentos conservadores. O mesmo manifesto e a mesma evidência devem produzir o mesmo limite; mudança de método ou parâmetros invalida os resultados vinculados.
7. **Matriz normativa:** a linha R12 principal incorpora o contrato R5 e os casos de teste futuros. A linha R13 da matriz (manifesto `M` e evento de aprovação `A`) permanece distinta da ressalva R13 deste parecer.

## Limites que permanecem explícitos

- Nenhuma margem numérica foi fixada ou calibrada.
- Nenhum teste automatizado dos contratos R5 foi executado.
- Nenhum cálculo de incerteza, preflight ou gate foi implementado; a operação continua manual/documental.
- A aprovação perceptiva em três vozes demonstra utilidade do método assistido de palavras apenas no escopo observado; não valida sílaba fonética nem acurácia estatística geral.
- REQ-SIN-06 e G1/G2/G3 continuam pendentes; E4 humano REV2 permanece inalterado.
- A regra permanente pré-edit continua obrigatória: teste audiovisual da música/gravação/trecho/letra exatos, enviado a Angelo, e aprovação explícita vinculada ao manifesto exato antes de qualquer edit. Silêncio não aprova; mudança relevante exige novo teste. Aprovação de sincronismo não concede direitos de distribuição nem aprovação visual.

## Decisão de continuidade

A especificação documental acumulada da Fase 3G + R1–R5 pode ser tratada como **baseline de engenharia documental revisada**, sem confundi-la com arquitetura escolhida ou implementação pronta.

Não recomendo abrir uma R6 corretiva: R5 resolveu a única ressalva pendente da revisão R4. Também não recomendo iniciar implementação, arquitetura ou novo experimento por inferência. O próximo passo é um **gate de decisão de Angelo** sobre qual pacote de trabalho deve receber autorização própria.

O parecer não autoriza atividade adicional da Muse. A Muse deve aguardar a decisão explícita de Angelo, sem iniciar trabalho em paralelo.

## Próxima decisão recomendada

Recomenda-se que a próxima etapa, quando autorizada, seja preparar a validação independente necessária para transformar a evidência qualitativa atual em evidência mensurável contra referência humana congelada, incluindo escopo, direitos, participantes, critérios, métricas, custo e critérios de parada. Isso não autoriza contatar anotadores, obter/processar áudio, contratar, gastar ou executar validação; cada um desses atos depende de autorização específica.

Alternativamente, Angelo pode decidir manter o projeto em pausa ou autorizar uma etapa distinta de planejamento arquitetural. Nenhuma alternativa foi escolhida em seu nome.

**Parada:** revisão concluída; aguardar decisão de Angelo. Nenhuma fase posterior iniciada ou autorizada automaticamente.