# Parecer independente — Especificação Integrada v1

**Base revisada:** commit `defa8033d9527bc5fb1ba756ee2dee86b11333c5`  
**Veredito:** **APROVADA COM RESSALVAS**, exclusivamente como especificação documental.  
**Não significa:** aprovação de G1/G2/G3, autorização de arquitetura, protótipo, implementação ou execução de E3/E4/E5.

## 1. Síntese

A v1 cumpre seu objetivo central. Integra as fontes sem escolher arquitetura, mantém a ambição de produto independente das limitações da VM, separa evidência de hipótese e decisão do proprietário, e registra critérios de aceite e validação para 45 requisitos. A matriz de gates preserva a distinção entre onset instrumental já demonstrado e sincronização de palavra/sílaba cantada ainda não demonstrada.

A recomendação de priorizar E4 é correta: é a maior lacuna eliminatória com menor evidência direta. E3 pode ser preparado documentalmente em paralelo, mas renders/benchmarks pesados na VM devem ser sequenciais para não contaminar medições.

## 2. Pontos fortes confirmados

1. **Neutralidade arquitetural:** o modelo híbrido é apresentado como modelo conceitual, não como escolha de framework/backend.
2. **Ambição preservada:** VM, CPU, cache, pré-render e GPU futura alteram estratégia de execução, não eliminam capacidades.
3. **Tipografia:** shaping único, glyph IDs, clusters e repouso idêntico ao controle estão corretamente tratados como núcleo eliminatório, sem voltar à separação ingênua por caracteres.
4. **Sincronismo:** sílaba cantada é distinguida da sílaba linguística; melisma, elisão, rubato e correção humana aparecem como requisitos reais.
5. **Composição/tracking:** tracking é separado de parallax, parenting e keyframe manual; a evidência visual do corpus não é promovida a prova de mecanismo.
6. **Direitos e proveniência:** publicação, autoria e licença permanecem eixos distintos.
7. **Gates:** nenhum gate é declarado aprovado por causa de resultados parciais; arquitetura continua posterior a G3 e decisão de Angelo.

## 3. Ressalvas que precisam virar correções rastreáveis

### R1 — Protocolo de referência humana do E4 é insuficientemente operacional
A v1 exige anotação humana, dupla conferência em casos ambíguos e medição de erro/custo de correção, mas ainda não fixa no protocolo:
- unidade e convenção temporal da anotação (amostra, milissegundo e/ou frame; origem de tempo e tratamento de offset);
- definição operacional de início/fim de palavra e sílaba cantada;
- como registrar melisma, elisão, síncope, prolongamento, backing vocal, sobreposição e trechos ambíguos;
- independência entre anotadores, adjudicação de divergências e concordância mínima;
- separação entre conjunto de calibração/piloto e conjunto de avaliação reservado.

**Correção:** E4 deve começar com piloto curto de áudio real autorizado, dupla anotação independente e adjudicação. Angelo/revisor fixa os limiares eliminatórios após ouvir o piloto e antes da rodada completa. O conjunto de avaliação não pode ser usado para ajustar e depois declarar desempenho final.

### R2 — E4 precisa congelar a referência antes de comparar automação
O plano deve exigir que a anotação humana seja concluída e versionada antes de revelar/avaliar as saídas automáticas. Registrar versão do áudio, hash, taxa de amostragem, canal/mix, recortes, timebase e offsets. Sem isso, erro temporal e precisão/recall não são reproduzíveis.

### R3 — Tracking obrigatório versus “refutação” em G2
REQ-COM-04 classifica tracking fotográfico como obrigatório. A matriz de gates diz que E3 inclui “tracking ou sua refutação medida”. Refutar uma abordagem/algoritmo não satisfaz o requisito obrigatório do produto. A redação deve esclarecer: uma rota refutada registra falha e exige alternativa testável; G2 não pode ser aprovado enquanto a capacidade obrigatória não for demonstrada ou formalmente alterada por decisão de Angelo.

### R4 — Critérios de aceite ainda dependem de protocolo em alguns requisitos
A matriz é muito melhor que critérios vagos, mas alguns critérios são verificáveis apenas depois de operacionalizar o cenário:
- REQ-PROD-02 / REQ-CORE-06: definir o que conta como “efeito novo” e “decisão artística sem alterar o núcleo”, com demonstração de extensão sem editar o motor;
- REQ-CORE-02: especificar uma cena mínima de aceitação com hierarquia, grafo de efeitos, sinal automatizado e timeline, incluindo resultado esperado;
- REQ-TIP-09: corretamente pendente de decisão L3; não aprovar legibilidade formal antes do limiar/rubrica de Angelo;
- REQ-REN-05: publicar a rubrica operacional e a regra de reprovação por falha eliminatória antes da regressão.

Não inventar limiares agora. O protocolo deve identificar os campos pendentes e congelá-los antes do teste correspondente.

### R5 — Flash/fotossensibilidade requer validação do método, não só contagem
REQ-EFE-04 adota WCAG 2.3.1 como régua de produto, sem afirmar obrigação legal para TikTok. Correto. Antes de chamar o teste de automático/verificável, o plano precisa apontar método implementável para identificar flashes gerais e vermelhos, janelas móveis de um segundo, área/limiares e espaço de cor, com casos de controle. A análise deve ocorrer sobre o arquivo final exportado; caso o detector não consiga classificar, o resultado deve ser “não verificado”, nunca aprovado por ausência de alerta.

### R6 — Paralelismo lógico não pode contaminar medição
E3 e E4 podem avançar em frentes documentais/operacionais paralelas, mas renders e benchmarks pesados na VM devem ser sequenciais, conforme a limitação já documentada no plano-mestre. Não comparar tempos obtidos sob contenção concorrente.

## 4. Ajustes editoriais/semânticos

- Em E3, separar “falha da implementação testada” de “impossibilidade do requisito”: uma técnica pode falhar sem remover a capacidade do produto.
- Em E4, separar desempenho do alinhador automático, qualidade da referência humana e eficiência do fluxo de correção manual. São três resultados distintos.
- Em E5, duração “maior definida pelo uso” precisa ser decidida antes do ensaio correspondente; não extrapolar linearmente 10/30/60 s.
- Em todos os experimentos, registrar ativos autorizados, hashes, versões, configurações, seeds, cache frio/quente e repetições. Não usar áudio ou mídia sem autorização documentada.

## 5. O que NÃO considero defeito

- Não escolher arquitetura agora é correto.
- Não fixar orçamento de render ou L3 sem Angelo é correto.
- Não inventar limiar de sincronismo antes do piloto é correto, desde que haja congelamento antes da rodada completa.
- Não rebaixar tracking, sincronismo ou efeitos por limitação da VM é correto.
- E3/E4 em paralelo é aceitável como organização de trabalho, respeitando a sequência das medições pesadas.
- A especificação não deve ser reaberta para polimento editorial geral; corrigir apenas as ressalvas rastreáveis acima.

## 6. Veredito e próximo passo

**Aprovação com ressalvas.** A v1 é suficientemente sólida para avançar ao planejamento operacional dos experimentos, não para execução automática.

**Próximo passo recomendado: E4 — protocolo e piloto de sincronização de sílaba cantada.** Primeiro produzir protocolo, corpus autorizado, referência humana independente, método de adjudicação e plano de análise. Depois Angelo decide explicitamente se autoriza a execução do piloto. Somente após ouvir o piloto e fixar os limiares deve começar a rodada completa.

E3 pode receber preparação documental em paralelo, mas não deve competir com E4 por recursos de renderização/benchmark da VM. E5 continua bloqueado até resultados suficientes de E3 e E4.

**Nenhuma autorização de execução é concedida por este parecer.** A decisão de Angelo continua necessária.
