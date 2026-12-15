# Pacote de decisão — piloto de medição da precisão da sincronia

Data: 15/12/2026. Documento curto para Angelo avaliar. **Nada foi executado**: sem áudio processado, sem vídeo, sem contratação, sem gasto, sem implementação.

## Em linguagem simples

A sincronia já foi feita e aprovada por Angelo em três vozes. Este piloto **não refaz a sincronia**: ele só mede, em segundos, quanto o método erra num trecho novo, comparando com tempos marcados por humano sem a Muse ver antes. A regra permanente continua igual em qualquer opção: antes de toda edit, teste de sincronia com áudio do trecho exato e aprovação explícita de Angelo.

Correção dos números antigos (N=4, referência conhecida, incerteza humana ±0,15 s): erro médio absoluto nominal de início caiu de 0,800 s (Método A) para 0,110 s (CTC), redução de 86,25% (7,27× menor, não 10×); o de fim ficou praticamente igual, 0,430 → 0,420 s, com erro de −1,26 s no fim prolongado antes do refino. Isso **não** é validação cega nem prova de precisão geral. Detalhe: [relatório retrospectivo corrigido](RELATORIO-RETROSPECTIVO-ERROS-REFERENCIA-HUMANA-PARCIAL.md).

## Opção A — piloto sem custo, cegamento parcial (recomendada para decidir)

| Item | Proposta concreta |
|---|---|
| Gravação exata | Chico Buarque, “Construção” (álbum *Construção*, 1971), arquivo já local no projeto MPB de Angelo; uso pessoal, sem publicar áudio. A autorização anterior cobriu só o piloto privado 3,0–28,0 s; este trecho novo exige autorização nova e específica de Angelo. |
| Trecho exato | 28,0–58,0 s da faixa (30,0 s), continuação imediata após o piloto já julgado; tempos humanos desse trecho nunca foram marcados nem vistos. |
| Unidade | Palavra cantada (início e fim). Sílaba fica fora deste piloto: só entra com marcação humana direta, nunca divisão proporcional. |
| Quantidade de eventos | Todas as ocorrências de palavra completas dentro do trecho, incluindo repetições cantadas e palavras-guarda do verso seguinte se o recorte contiver canto posterior. Mínimo para concluir: 30 eventos avaliáveis; abaixo disso, resultado é só descritivo/inconclusivo. |
| Responsável pela referência humana | Angelo marca início/fim de cada palavra ouvindo o trecho, sem mostrar os tempos à Muse, e guarda o arquivo consigo (custodiante). Ele registra também uma margem de incerteza por marcação. |
| Executor | Muse, com método/letra/parâmetros congelados e registrados antes; não vê a referência até congelar a saída. |
| Avaliador | ChatGPT recebe só as duas tabelas de tempos (sem áudio) depois de ambas congeladas e calcula os erros evento a evento; Angelo julga o resultado final. |
| Cegamento | **Parcial, declarado**: Angelo é proprietário, anotador único e juiz histórico; Muse e ChatGPT não são humanos independentes. Não há dupla anotação nem adjudicação. Se a Muse vir a referência antes de congelar a saída, o piloto deixa de ser cego e é declarado inconclusivo. |
| Custo | Zero contratação, zero gasto. Custo real é o tempo de Angelo marcando ~30–45 palavras. |

### Congelamento (ordem obrigatória)

1. Angelo aprova este pacote (gravação, trecho, papéis, tolerâncias) — sem isso, nada começa.
2. Pré-registro publicado com hash: método, letra com repetições/guardas, parâmetros, regra de eventos, tolerâncias e critérios abaixo.
3. Angelo marca a referência, guarda o arquivo e publica só o hash (SHA-256) dele.
4. Muse executa sem ver a referência e congela a saída com hash publicado.
5. Só então Angelo revela a referência; o avaliador compara; erros são listados palavra a palavra.
6. Nenhum ajuste do método usando esse trecho depois da revelação conta como novo teste: vira desenvolvimento.

### Tolerâncias e critérios propostos (Angelo aprova ou muda antes de começar)

Propostas históricas de ±100 ms (palavra) seguem **propostas, não aprovadas**. Para este piloto, propõe-se julgar assim:

- **Início**: mediana do erro absoluto ≤ 0,10 s **e** pelo menos 80% dos eventos dentro de ±0,20 s **e** nenhum evento acima de 0,30 s.
- **Fim**: mediana do erro absoluto ≤ 0,15 s **e** pelo menos 75% dentro de ±0,25 s **e** nenhum fim encerrado mais de 0,40 s antes da referência (falha tipo melisma).
- **Cobertura**: zero palavra cantada ausente, duplicada ou espúria; zero sobreposição de exibição (`display_end <= next_start`).
- Erros são reportados também descontando a incerteza declarada da marcação humana; evento dentro da incerteza não é chamado de acerto certo nem de erro certo.
- Cumprir os critérios = “piloto parcial aprovado”, **não** validação independente completa nem fechamento do REQ-SIN-06/G1.

### Inconclusivo obrigatório (não começar ou não concluir)

Escopo/licença incertos; áudio não local ou sem autorização específica do trecho; referência não direta ou vista pelo executor antes do congelamento; menos de 30 eventos; tolerância escolhida ou mudada depois de ver resultado; letra sem repetições/guardas conferidas; divergência mix × stem acima de 0,30 s ou score médio abaixo de −5 nas duas fontes sem resolução prévia registrada.

## Opção B — validação com independência completa

Mesma gravação/trecho/unidade/critérios da Opção A, mas com **dois anotadores humanos distintos** marcando sem ver o método nem um ao outro, um terceiro adjudicando divergências, custodiante separado do executor e avaliador sem participação no desenvolvimento. É a única forma de chamar o resultado de validação independente. Exige contato, contratação e custo ainda não cotados — **nada disso está autorizado**; só avançaria com orçamento aprovado por Angelo antes de qualquer contato.

## Opção C — não fazer piloto agora

Manter o método aprovado perceptivamente e a regra pré-edit como proteção prática, sem medição nova. Precisão numérica independente continua declarada como não demonstrada; REQ-SIN-06/G1/G2/G3 seguem pendentes. Nenhum custo e nenhum tempo de Angelo gasto marcando tempos.

## Decisão pedida a Angelo

Escolher **A** (piloto sem custo, cegamento parcial, ele marca os tempos), **B** (independência completa, com custo a cotar e aprovar) ou **C** (não fazer agora). Na Opção A, confirmar também gravação/trecho exatos acima e as tolerâncias propostas, ou indicar o que mudar. Silêncio não autoriza execução.
