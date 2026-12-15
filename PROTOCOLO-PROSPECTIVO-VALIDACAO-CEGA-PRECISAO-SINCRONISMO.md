# Protocolo prospectivo — validação cega de precisão do sincronismo

Data: 15/12/2026. Desenho para futura autorização de Angelo. Nada aqui está autorizado a executar: sem contratação, contato, gasto, novo áudio ou edit nesta etapa. Regra pré-edit obrigatória continua valendo independentemente deste protocolo.

## Princípio

Desenvolvimento e teste nunca se misturam. Tudo que já foi visto (Jorge Ben, Chico, Gal, 4 tempos de Angelo) é desenvolvimento. Teste cego exige referência nova, congelada antes da execução e inacessível a quem executa até as saídas estarem congeladas.

## Papéis

- **Custodiante da referência:** guarda os tempos humanos, publica só o hash antes da execução, revela depois do congelamento das saídas.
- **Executor do método:** recebe áudio/letra autorizados e parâmetros congelados; não vê a referência.
- **Avaliador:** recebe saídas + referência só após ambos congelados; calcula métricas pré-registradas.
- Sem pessoa independente, declarar cegamento parcial. Angelo marcando tempos é o menor caminho sem custo, com a limitação declarada de ser proprietário e avaliador histórico.

## Congelamento prévio (pré-registro)

Antes de qualquer acesso à referência: versão do método/código/modelo, letra com repetições e guardas, normalização, parâmetros, regra de seleção de trecho/eventos, inclusão/exclusão, tolerâncias, métricas, estratos e critérios de inconclusão. Hash do pré-registro publicado antes da execução.

## Referência

Anotação humana direta da unidade avaliada: palavra (início/fim) separada de sílaba cantada (só com marcação direta da realização; divisão proporcional excluída). Duas marcações independentes + adjudicação quando houver recurso; com um anotador só, declarar e tratar desacordo como incerteza, não como verdade. Intervalos de incerteza registrados e usados nas métricas separadamente do erro contra ponto adjudicado.

## Seleção

Trechos/eventos por regra pré-registrada, cobrindo casos difíceis: entrada após introdução, vogal prolongada/melisma, consoante fraca, sílabas emendadas, repetição cantada, fim de recorte com guarda/censura. Nunca selecionar só onde o método parece bom. Tamanho mínimo a justificar antes: sem N suficiente por estrato, resultado é descritivo/inconclusivo, não aprovação.

## Métricas

Por evento: erro assinado e absoluto de início e fim. Resumo: mediana, média e lista individual sempre; P90/P95 só descritivos com N declarado. Proporção dentro de tolerâncias pré-aprovadas por Angelo antes de ver resultados (propostas históricas ±100 ms palavra / ±80 ms sílaba seguem propostas, não aprovadas). Cobertura, ausentes, duplicados, espúrios, censura, incerteza declarada × erro observado. Braços separados: automático, refinamento acústico e fluxo assistido com revisão humana — assistido nunca comparado como automático.

## Inconclusão obrigatória

Referência contaminada, vazamento, N insuficiente, desacordo sem adjudicação, licença/escopo incerto, falta de marcação direta de sílaba ou tolerância escolhida após ver resultado ⇒ conclusão limitada/inconclusiva. Nunca aprovação por conveniência.

## Menor caminho sem custo de contratação

1. Angelo escolhe/autoriza um trecho novo já local, uso pessoal, sem publicar áudio.
2. Angelo (ou pessoa de confiança) marca início/fim das palavras sem mostrar à Muse; arquivo congelado com hash.
3. Muse executa o método congelado e congela as saídas.
4. Comparação aberta, erros evento a evento, Angelo julga.
5. Só depois decidir se vale validação maior com anotadores independentes.

## Decisões que Angelo precisará tomar

Autorizar trecho/gravação exata; quem marca a referência; tolerâncias; tamanho do teste; se aceita cegamento parcial sem custo ou quer independência completa com anotadores. Até lá: parado, sem execução.
