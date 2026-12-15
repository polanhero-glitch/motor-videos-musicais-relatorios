# Fase 3G-R5 — Semântica operacional da incerteza temporal e do limite inferior (REQ-SIN-06)

Data: 2026-12-15. Escopo exclusivamente documental, conforme parecer independente da Fase 3G-R4 (`04ebbe0`, ressalva R13) e instrução da Fase 3G-R5 (`d00c425`). Nenhum código foi escrito, alterado ou executado; nenhum áudio foi aberto, ouvido, copiado, hasheado ou processado; nenhum teste, prévia, vídeo ou edit foi gerado; nada foi baixado, instalado ou gasto. Nenhuma arquitetura ou framework é escolhido aqui.

Este adendo fecha documentalmente a ressalva R13 do parecer da 3G-R4 e prevalece sobre a [Fase 3G](FASE3G-ESPECIFICACAO-ENGENHARIA-SINCRONISMO-REQ-SIN-06.md) e os adendos [3G-R1](FASE3G-R1-CORRECOES-ENGENHARIA-SINCRONISMO-REQ-SIN-06.md), [3G-R2](FASE3G-R2-FRONTEIRA-TERMINAL-SINCRONISMO-REQ-SIN-06.md), [3G-R3](FASE3G-R3-CENSURA-DIREITA-SINCRONISMO-REQ-SIN-06.md) e [3G-R4](FASE3G-R4-EVIDENCIA-CENSURA-PREFLIGHT-REQ-SIN-06.md) **somente** na definição e na derivação da incerteza usada em R10.2/R10.4. Os documentos anteriores são preservados integralmente como histórico, sem reescrita; onde a palavra genérica `uncertainty` ou o escalar `uncertainty_end` aparecerem sem esta semântica, vale este adendo. A [matriz de rastreabilidade](FASE3G-MATRIZ-RASTREABILIDADE-SINCRONISMO-REQ-SIN-06.md) (linha normativa R12 e linhas diretamente afetadas), o [fechamento da Fase 3G](FECHAMENTO-FASE3G-ESPECIFICACAO-ENGENHARIA-SINCRONISMO-REQ-SIN-06.md), o README, o estado atual e o Plano-mestre foram atualizados na mesma entrega, sobre as versões remotas mais recentes.

Regra permanente ativa e inalterada: antes de toda edit, teste de sincronia com áudio da música/gravação/trecho exatos enviado a Angelo; edit só após aprovação explícita dele, vinculada ao manifesto exato. Silêncio não aprova. Nada aqui reinterpreta aprovações anteriores nem muda o escopo.

Nota de nomenclatura: a ressalva **R13** deste adendo é a do parecer independente da 3G-R4. Ela não é a linha **R13** da matriz de rastreabilidade (manifesto imutável `M` + evento de aprovação `A`), que permanece inalterada.

## R13.1 — Definição formal de `uncertainty_end`

`uncertainty_end` é uma **margem temporal unilateral conservadora**: o máximo deslocamento plausível, para dentro do intervalo observado (isto é, para instantes anteriores), do último instante positivo defensavelmente demonstrável em relação a `last_positive_interval.support_end`, causado por incertezas residuais de localização temporal que **ainda não estejam incorporadas** na definição desse `support_end`.

Em linguagem simples: `support_end` diz até onde a janela de evidência alcança; `uncertainty_end` diz quanto desse alcance final pode ser ilusão de localização — janela, quadro, conversão de relógio, atraso do detector — e portanto quanto precisa ser descontado antes de afirmar "a voz estava ativa até aqui". O que sobra depois do desconto é o que a evidência realmente prova.

Consequências obrigatórias da definição:

1. **Não é** desvio-padrão, erro médio, erro quadrático médio, intervalo de confiança bilateral, tolerância arbitrária, latência nominal isolada, resolução de quadro isolada nem margem subjetiva de segurança. Nenhuma dessas grandezas pode ser inserida no campo sem uma derivação registrada que a converta em margem unilateral conservadora nos termos deste adendo. Em especial, multiplicar um desvio-padrão por um fator qualquer não produz, por si só, uma margem conservadora: sem distribuição, cobertura e calibração declaradas, o resultado é um número sem semântica e o registro é inválido (R13.6).
2. **É unilateral e conservadora por construção**: ela só desloca o limite provado para trás (instantes anteriores). Nunca pode deslocar o limite para frente, nunca pode criar evidência além do suporte e nunca pode transformar lacuna em cobertura.
3. **É uma duração**, não um instante: tem unidade de tempo, é não negativa e finita, e só pode ser subtraída de um instante expresso na mesma timebase e unidade, ou após conversão rastreável registrada (R13.4).
4. **É residual**: mede somente a incerteza que resta depois de tudo o que a definição de `support_end` já incorporou. Subtrair de novo o que já foi incorporado é dupla contagem (R13.5); omitir o que não foi incorporado é prova inflada. As duas falhas são proibidas quando silenciosas.
5. **Não mede qualidade do método nem acerto de sincronização.** Uma margem pequena não significa sincronização boa; uma margem grande não significa sincronização ruim. Ela mede apenas quanto do fim do suporte pode ser afirmado sem depender de suposições não registradas.

## R13.2 — Campo obrigatório e registro de proveniência

Toda classificação `right_censored` passa a exigir, no registro de evidência de R10.2, o campo `uncertainty_end` como objeto completo — nunca como escalar solto e nunca ausente. O campo genérico `uncertainty` de R10.2 fica substituído, para o fim do intervalo, por este registro; incertezas de outras fronteiras (início, atribuição) continuam registradas nos seus próprios campos e não podem ser fundidas neste.

| Subcampo | Conteúdo obrigatório |
|---|---|
| `value` | Valor numérico da margem, ou `null` quando desconhecida (R13.6). Nunca omitido |
| `unit` / `timebase_id` | Unidade de duração e identificação da timebase em que o valor está expresso; idênticas às de `support_end`, ou com conversão registrada (R13.4) |
| `kind` | `deterministic` ou `probabilistic` (R13.3) |
| `coverage` | Obrigatório se `probabilistic`: nível de cobertura unilateral alegado, população/condições de validade e referência da calibração. Proibido se `deterministic` |
| `method` / `method_version` | Método que produziu a margem e sua versão, com parâmetros que afetam o valor |
| `components` | Lista de componentes considerados (R13.5), cada um com valor, origem e estado `included_in_support` ou `residual` |
| `combination_rule` | Regra usada para combinar os componentes residuais no valor final (R13.5) |
| `resolution` / `rounding` | Resolução temporal do registro e direção de arredondamento aplicada (R13.4) |
| `provenance` | Origem do valor: cálculo a partir de quais entradas, com quais hashes/versões do manifesto |
| `validity_conditions` | Condições sob as quais a margem vale (fonte, método, parâmetros, faixa de operação); fora delas, o valor não se aplica |

Registro sem qualquer subcampo obrigatório é incompleto e não sustenta `right_censored` nem limite numérico: o estado é `unknown`, com motivo registrado, nos termos de R10.5.

## R13.3 — Determinística ou probabilística

A margem é de um de dois tipos, e o tipo faz parte do significado do limite derivado:

- **`deterministic`**: o método declara, sob as condições de validade registradas, que o deslocamento para dentro não excede `value` em nenhum caso admitido por essas condições. Só este tipo sustenta a leitura "atividade provada até `phonetic_end_lower_bound`" sem qualificação probabilística. A declaração é do método e das suas condições; este adendo não a valida nem a transforma em garantia implementada.
- **`probabilistic`**: o valor é um quantil unilateral calibrado: sob a população e as condições registradas, o deslocamento para dentro não excede `value` com a cobertura declarada. Nesse caso:
  - `coverage`, método de calibração, tamanho e origem da amostra de calibração e condições/população aplicáveis são obrigatórios;
  - o limite derivado deve ser rotulado como probabilístico, com a cobertura, em todo documento, manifesto e prévia que o exibir; apresentá-lo como prova determinística é proibido;
  - sem calibração evidenciada que sustente a cobertura alegada, a margem **não é defensável**: `value` é `null`, o estado é `unknown` e nenhum limite numérico é gerado. Não existe cobertura presumida, padrão ou herdada de outro método, outra voz ou outra condição;
  - calibração feita em condições diferentes das do registro (outra fonte, outro método, outros parâmetros, outra faixa de operação) não se transfere silenciosamente: ou a transferência é justificada e registrada, ou a margem é desconhecida.

Nenhum dos dois tipos autoriza escolher número por conveniência. Se não houver margem defensável de nenhum tipo, não se inventa valor: aplica-se R13.6.

## R13.4 — Unidade, timebase, conversão, resolução e arredondamento

1. **Mesma timebase ou conversão rastreável.** `uncertainty_end.value`, `support_end` e `terminal_boundary` só entram na mesma fórmula depois de expressos na mesma unidade e timebase. Toda conversão registra fator, origem, offset aplicado e a incerteza da própria conversão como componente (R13.5).
2. **Incerteza de conversão é componente, não detalhe.** Offset de relógio desconhecido, deriva de taxa de amostragem, reamostragem, padding/offset de recorte e quantização de quadro/amostra contribuem com margem própria: em termos de registro, o componente de conversão limita o deslocamento total que essas operações podem introduzir no fim do suporte, incluindo o efeito da deriva acumulado ao longo do intervalo convertido. Offset não limitado implica margem desconhecida, não zero.
3. **Resolução não é incerteza.** A grade temporal do método (hop, duração de quadro, janela de análise) só entra na margem pela parcela de localização que ela realmente deixa indeterminada e que não esteja já incorporada em `support_end`. Declarar "a resolução é X, logo a incerteza é X" sem essa análise é inválido; declarar zero porque "a grade é fina" também.
4. **Arredondamento sempre conservador e registrado.** Ao converter ou registrar: `uncertainty_end` arredonda **para cima**, `support_end` convertido arredonda **para baixo** e `phonetic_end_lower_bound` arredonda **para baixo**, sempre na resolução declarada. Arredondamento que aumente o limite provado é proibido.
5. **Representação canônica.** Valores temporais do registro são inteiros na unidade da timebase ou decimais exatos registrados como texto; ponto flutuante binário não é representação canônica do manifesto. A mesma evidência e o mesmo manifesto produzem sempre o mesmo `value` e o mesmo limite (R13.7).

## R13.5 — Componentes, combinação e dupla contagem

A margem final é construída a partir de componentes declarados, no mínimo avaliando cada uma destas famílias — declarar uma família como não aplicável exige justificativa registrada, não silêncio:

| Família | O que pode deslocar o fim provado para dentro |
|---|---|
| Timebase/conversão | Offset, deriva de taxa, reamostragem, padding, quantização de amostra/quadro na conversão |
| Janela/quadro | Duração e hop da janela, convenção do timestamp representativo, resolução da última subjanela analisável, agregação que só afirma atividade em algum ponto da janela |
| Detecção | Latência e cauda de resposta do descritor, suavização temporal, limiar que mantém o detector ativo após o fim real, resolução da decisão positivo/negativo |
| Atribuição | Parcela final do suporte que poderia pertencer a outra voz, backing, instrumento ou cauda/reverberação, quando essa parcela é temporalmente delimitável |
| Curadoria/escuta humana | Resolução e viés de marcação de quem ouviu/marcou, quando a evidência é humana |

Regras de combinação e de contagem:

1. **Livro de componentes.** Cada componente é registrado como `included_in_support` (já incorporado na definição de `support_end`, com a justificativa de como) ou `residual` (ainda não incorporado, entra na margem). Nenhum componente pode estar nos dois estados, e nenhum pode faltar sem justificativa de não aplicabilidade.
2. **Só o residual é subtraído.** `uncertainty_end.value` combina exclusivamente os componentes `residual`. Exemplo normativo: se `support_end` já é o fim da última subjanela positiva com semântica de intervalo válida, a duração da janela já está incorporada e não é subtraída de novo; se `support_end` é o fim de uma janela agregada sem semântica de intervalo no trecho final, o problema não é de margem — é de evidência, e o estado é `unknown` por R10.3, qualquer que seja a margem.
3. **Combinação determinística conservadora.** Componentes residuais determinísticos combinam por **soma** dos limites unilaterais. É a única regra padrão admitida, porque não pressupõe independência nem distribuição.
4. **Combinação probabilística sem atalhos.** Raiz da soma dos quadrados, soma de desvios-padrão e qualquer regra que pressuponha independência ou forma de distribuição só são admitidas com essa pressuposição declarada e sustentada pela calibração registrada. Sem isso, vale uma de duas rotas: quantil conjunto calibrado diretamente sobre o deslocamento total, ou soma conservadora dos quantis componentes com alocação de cobertura registrada (por exemplo, repartição de Bonferroni), de modo que a cobertura final alegada não exceda a sustentada.
5. **Atribuição não delimitável não vira número.** Se a parcela final ambígua não pode ser delimitada temporalmente, nenhuma margem finita a corrige: o estado é `unknown` por R10.3, e registrar uma margem grande "para compensar" é proibido.
6. **Dupla contagem declarada é o único excesso tolerado.** Se o estado de inclusão de um componente não puder ser estabelecido, há duas saídas admitidas: tratar o registro como incompleto (`unknown`), ou subtrair o componente como residual declarando explicitamente a possível dupla contagem e que a margem resultante é conservadora em excesso, sem alegar exatidão. Dupla contagem silenciosa é proibida; omissão silenciosa também.

## R13.6 — Domínio, validação e falha segura (`unknown`, nunca zero)

Domínio válido de `uncertainty_end.value`: número finito, maior ou igual a zero, em unidade de duração compatível com a timebase do registro. Qualquer desvio abaixo torna a margem **desconhecida** — `value: null`, motivo registrado, `phonetic_end` e `phonetic_end_lower_bound` nulos e estado `unknown` — sem substituição por zero, por padrão ou por valor de outro registro:

- campo ou subcampo obrigatório ausente;
- valor negativo, não finito, não numérico ou em unidade/timebase incompatível sem conversão registrada;
- margem não quantificável de forma defensável pelo método declarado;
- margem probabilística sem cobertura, sem calibração evidenciada ou fora das condições calibradas;
- componente relevante omitido sem justificativa, ou livro de componentes inconsistente;
- método, versão ou parâmetros divergentes dos que produziram a evidência, sem rederivação registrada;
- margem que, aplicada, desloca o limite para antes do intervalo positivo demonstrado (R13.7).

**Zero nunca é default.** `value: 0` só é admissível com justificativa documentada, componente a componente, de ausência de incerteza temporal residual relevante: cada família de R13.5 ou está incorporada em `support_end` com justificativa, ou é demonstradamente nula nas condições do registro (por exemplo, timebase inteira exata sem conversão, suporte já definido como fim da última subjanela positiva e atribuição exata). "Não medimos a incerteza", "o método é preciso" e "a resolução é alta" não justificam zero. Zero sem essa justificativa é tratado como margem desconhecida.

Apresentar como `right_censored` um registro cuja margem é desconhecida ou inválida é evidência insuficiente apresentada como censura provada: `PREFLIGHT_BLOCKED` nos termos de R12.2. Reclassificado honestamente como `unknown`, vale o mapeamento normal de R12.2 (`PREFLIGHT_INCONCLUSIVE` com curadoria sinalizada, ou `PREFLIGHT_BLOCKED` sem curadoria defensável). Nenhum estado novo é introduzido por este adendo; se um dia se entender necessário um estado de censura sem limite numérico, isso exige adendo próprio e revisão do contrato e da matriz, não inferência ad hoc.

## R13.7 — Derivação determinística do limite inferior

Mantida a fórmula de R10.4, agora com semântica fechada:

```text
phonetic_end_lower_bound =
  min(terminal_boundary, last_positive_interval.support_end - uncertainty_end.value)
```

válida somente quando **todas** as guardas abaixo passam, nesta ordem:

1. `uncertainty_end` é um registro completo e válido nos termos de R13.2–R13.6, na mesma timebase de `support_end` e `terminal_boundary` após conversões registradas;
2. o critério de cobertura da borda R10.3 está satisfeito independentemente da margem — a margem nunca cria cobertura, só desconta do que o suporte já alcança;
3. o resultado, antes do `min`, não é anterior ao início do último intervalo positivo: se `support_end - uncertainty_end.value < last_positive_interval.support_start`, a incerteza apaga o instante provado e o estado é `unknown`, com limite nulo. Igualdade com o início prova somente aquele instante inicial e deve ser registrada como tal;
4. o limite final não é posterior a `terminal_boundary` e só iguala a borda quando a derivação realmente a produz — nunca por preenchimento com o teto;
5. arredondamentos aplicados nas direções conservadoras de R13.4 e registrados.

**Determinismo:** para o mesmo manifesto, a mesma evidência e o mesmo registro de incerteza, a derivação produz sempre o mesmo `phonetic_end_lower_bound`, bit a bit na representação canônica. Qualquer alteração de método, versão, parâmetros, componentes, conversão ou condições de validade produz um novo registro e um novo manifesto, preservando o anterior, e invalida preflight e aprovação vinculados ao manifesto antigo nos termos de R12.3 e da Fase 3F. O limite prova atividade da ocorrência até ele — e nada além dele; se a margem for probabilística, prova apenas com a cobertura rotulada (R13.3).

## Casos de teste futuros (documentais, não executados)

Acrescentam-se ao plano de testes futuros, sem execução nesta fase:

1. Margem zero com justificativa componente a componente: aceita; limite igual ao derivado sem desconto, com a justificativa no manifesto.
2. Margem zero sem justificativa, ou como default de campo ausente: rejeitada; estado `unknown`, limite nulo.
3. Margem positiva determinística com origem, componentes e cálculo reproduzíveis: limite derivado deterministicamente; mesmo manifesto, mesmo limite.
4. Margem ausente ou não quantificável: `value: null`, `unknown`, nenhum limite numérico; apresentada como `right_censored`, `PREFLIGHT_BLOCKED`.
5. Valor negativo, não finito, não numérico ou unidade/timebase incompatível sem conversão: rejeitado como desconhecido, nunca convertido em zero.
6. Margem probabilística sem cobertura ou sem calibração evidenciada, ou fora das condições calibradas: desconhecida; com calibração válida, limite rotulado probabilístico com a cobertura, nunca como prova determinística.
7. Componente já incorporado em `support_end` subtraído de novo silenciosamente: rejeitado; dupla contagem declarada e conservadora em excesso: aceita com o rótulo, sem alegação de exatidão.
8. Componente relevante omitido sem justificativa (por exemplo, latência do detector ou offset de conversão): registro incompleto, `unknown`.
9. Margem que desloca o limite para antes do início do último intervalo positivo: `unknown`, limite nulo; igualdade com o início registrada como prova só daquele instante.
10. Conversão de timebase com incerteza de offset/deriva registrada como componente e arredondamentos conservadores: limite reproduzível; conversão sem incerteza registrada: desconhecida.
11. Combinação probabilística por raiz da soma dos quadrados sem independência/distribuição sustentadas: rejeitada; quantil conjunto calibrado ou soma conservadora com alocação de cobertura: aceita nos termos registrados.
12. Alteração de método, versão ou parâmetros da margem: novo registro e novo manifesto; limite anterior preservado como histórico, preflight e aprovação antigos invalidados.
13. Regressões "a flor" e "único" continuam bloqueadas/inconclusivas conforme o caso, sem exceção nova; nenhuma margem compensa letra que não cobre o canto do recorte.

Nenhum desses testes foi executado; são contratos para implementação/validação futuras, que exigem autorização própria.

## Observação, contrato, teste e garantia

- **Observação qualitativa**: os pilotos aprovados por Angelo em três vozes sustentam a utilidade do método assistido de palavras e expuseram as falhas de cobertura/repetição e de fronteira terminal. Nenhum piloto mediu `uncertainty_end` com este registro, e nenhuma observação aqui prova comportamento geral nem calibra margem alguma.
- **Contrato especificado**: semântica operacional de `uncertainty_end` como margem temporal unilateral conservadora residual, com campo obrigatório, proveniência, tipos determinístico/probabilístico, componentes e combinação sem omissão nem dupla contagem silenciosa, domínio e falha segura para `unknown` sem zero default, e derivação determinística do limite inferior — somados a Fase 3G + 3G-R1 + 3G-R2 + 3G-R3 + 3G-R4.
- **Teste automatizado executado**: nenhum, para estes contratos.
- **Garantia implementada**: nenhuma. Trava, preflight e gate seguem manuais/documentais; este adendo não implementa cálculo de margem, bloqueio automático em código nem aprova gate algum, e nenhuma margem numérica é fixada ou calibrada aqui.

## Limites e parada

- Este adendo é documental: não implementa evidência de censura, cálculo de incerteza, preflight, gate, prévia ou render; o checklist atual continua manual.
- Não aprova REQ-SIN-06 nem G1/G2/G3; não valida sílaba fonética nem acurácia estatística; E4 humano REV2 inalterado; nenhuma tolerância ou margem nova fixada.
- Nenhuma nova música, teste, prévia, vídeo ou edit está autorizada por esta fase; 3G-R6 não é iniciada. A regra pré-edit continua obrigatória para a próxima edit solicitada.
- Parado para revisão independente. Arquitetura, implementação e qualquer produção audiovisual exigem decisão e autorização próprias, que este documento não concede.
