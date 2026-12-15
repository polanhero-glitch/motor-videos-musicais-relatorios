# Instrução à Muse — Fase 3G-R5: semântica operacional da incerteza temporal (REQ-SIN-06)

Data: 2026-12-15  
Base: parecer independente da Fase 3G-R4, commit `71aa5dcddd2fa62ed70704ceb5efa2d13f6b5be1`.

## Objetivo único

Fechar a ressalva R13: tornar `uncertainty_end`, usada em R10.4 para derivar `phonetic_end_lower_bound`, uma grandeza temporal definida, reproduzível, dimensionalmente válida e fail-closed.

## Escopo autorizado

1. Criar `FASE3G-R5-INCERTEZA-TEMPORAL-LIMITE-INFERIOR-REQ-SIN-06.md`.
2. Atualizar a linha normativa R12 da matriz e linhas diretamente afetadas.
3. Atualizar fechamento da Fase 3G, README, `ESTADO-ATUAL-DO-PROJETO.md` e Plano-mestre.
4. Acrescentar casos de teste futuros documentais, sem execução.
5. Preservar adendos anteriores; R5 prevalece somente na definição e derivação da incerteza usada em R10.2/R10.4.
6. Manter separação entre observação qualitativa, contrato especificado, teste executado e garantia implementada.

## Correções obrigatórias — R13

Definir `uncertainty_end` como margem temporal unilateral conservadora, não como desvio-padrão, erro médio, tolerância arbitrária ou simples resolução de quadro. Especificar:
- campo obrigatório, valor não negativo, finito, unidade e timebase idênticas ou conversão rastreável com `support_end`;
- origem, método/versão, parâmetros, resolução, cálculo e componentes considerados;
- quanto essa margem limita conservadoramente o último instante positivo demonstrável;
- se é determinística ou probabilística. Se probabilística, registrar cobertura/nível, calibração e condições/população aplicáveis; sem evidência de calibração, não declarar garantia;
- como combinar conservadoramente incertezas de timebase/conversão, janela/quadro, detecção e atribuição, evitando omissão e dupla contagem;
- relação com o suporte efetivo: não subtrair novamente incerteza que já esteja incorporada no `support_end`;
- domínio/validação: valor finito e não negativo, unidade compatível, derivação dentro do intervalo positivo demonstrado;
- regra fail-closed se a margem estiver ausente, for não quantificável, não calibrada quando probabilística, incompatível ou maior que o intervalo que sustenta a prova.

A fórmula atual pode ser mantida somente se a semântica do campo for suficiente para torná-la reprodutível. Zero não pode ser default; só é admissível com justificativa documentada de ausência de incerteza temporal residual relevante. Se não houver margem defensável, não inventar número e não gerar limite inferior numérico: classificar `unknown` conforme o contrato atual. Se a Muse entender necessário um novo estado, não o introduzir nesta fase; documentar a necessidade e parar para decisão/revisão.

## Casos futuros a acrescentar (não executar)

- margem zero explicitamente justificada;
- margem positiva com origem e cálculo reproduzíveis;
- margem ausente/não quantificável;
- valor negativo, não finito ou unidade/timebase incompatível;
- incerteza probabilística sem calibração/nível de cobertura;
- incertezas componentes já incluídas no suporte, para detectar dupla contagem;
- margem que desloca o limite para antes do intervalo positivo;
- conversão de timebase com incerteza registrada;
- alteração de método/parâmetros que invalida o manifesto e o limite derivado.

## Critérios de aceite documental

- `uncertainty_end` deixa de ser variável implícita e passa a ter definição formal, campos, unidades, domínio e proveniência.
- A derivação do limite inferior é determinística para o mesmo manifesto e evidência, sem assumir que desvio-padrão/erro médio equivale a limite conservador.
- Nenhuma incerteza é silenciosamente omitida, duplicada ou convertida em zero.
- Casos sem margem defensável falham de forma segura.
- Matriz R12 e linhas afetadas refletem o contrato vigente; histórico anterior é identificado como superado apenas nesse ponto.
- Nenhum teste é alegado como executado; nenhuma garantia como implementada.
- Links, referências, datas, commits e status conferidos.

## Proibições

Nenhum código, arquitetura/framework, protótipo, execução, teste automatizado/acústico, áudio aberto/ouvido/copiado/hasheado/processado, stem, música, prévia, vídeo, edit, download/instalação, corpus, anotador, contratação ou gasto. Não modificar E4 humano REV2. Não aprovar REQ-SIN-06/G1/G2/G3. Não iniciar 3G-R6.

## Parada obrigatória

Após publicar adendo, matriz, fechamento, README, estado e Plano-mestre, parar e aguardar revisão independente. Não escolher automaticamente a fase seguinte.

A regra permanente pré-edit permanece inalterada: teste de sincronismo com áudio da música/gravação/trecho exatos deve ser enviado a Angelo antes de toda edit; somente aprovação explícita dele, vinculada ao manifesto exato, libera aquela edit. Silêncio não aprova.
