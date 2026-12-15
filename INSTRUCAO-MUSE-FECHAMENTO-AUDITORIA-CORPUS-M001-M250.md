# Próxima etapa — fechamento das pendências de auditoria do corpus M001–M250

**Autorização:** Angelo, 2026-12-15.  
**Responsável pela execução documental:** Muse.  
**Objetivo:** fechar, com rastreabilidade e sem inflar o estado de aprovação, as pendências remanescentes do corpus M001–M250 e entregar o pacote necessário para parecer independente do revisor.  
**Natureza:** auditoria documental e visual das evidências existentes, correções justificadas e consolidação. Não é nova pesquisa de referências, especificação integrada, arquitetura ou implementação.

## 1. Decisão de foco e encerramento da frente de proveniência E

A investigação de proveniência/autoria E dos 50 casos V001–V050 está suficientemente desenvolvida para deixar de ser a frente ativa. A V3 permanece **proposta pendente de aprovação do proprietário**, com E 0/47/3; P 50/50 delimitado e não revalidado nesta tarefa; L não localizada 50/50.

A partir desta instrução:

- Não abrir novas rodadas caso a caso para tentar elevar E de indício a comprovado.
- Não pesquisar a identidade de Trouman nem procurar corroboração adicional de V017.
- Não reinterpretar E=0 como ausência de qualidade, utilidade ou valor técnico das referências.
- Preservar P, E, L, verticalidade, FORTE/FRACO, qualidade visual e utilidade técnica como dimensões distintas.
- Reabrir um caso V somente se a auditoria visual independente encontrar uma contradição factual concreta que exija correção; registrar o achado e pedir decisão antes de ampliar a investigação de proveniência.
- Não alterar V3, V2, documentos originais ou análises individuais nesta etapa.

## 2. Primeiro trabalho: inventário real das pendências M001–M250

Antes de executar qualquer auditoria, ler o Plano-mestre, o README da Etapa 4, o índice de aprendizado, as sínteses cumulativas/finais, os relatórios de cada lote, os manifests e os registros de estado. Conferir commits e arquivos remotos atuais; não confiar em resumos históricos ou no estado declarado em um único README.

Produzir uma matriz de status com uma linha por referência M001–M250 e, no mínimo:

- ID e lote;
- situação documental atual (aprovado com ressalvas, aguardando auditoria, pendente, reprovado ou outro estado efetivamente documentado);
- existência e localização de análise, fichas, síntese, manifesto, logs e evidências binárias;
- integridade de hashes e disponibilidade de artifacts, quando aplicável;
- inspeção visual declarada e sua cobertura real (1/4/8/12 fps, crops, passagem integral);
- se o vídeo original foi efetivamente reproduzido/assistido, apenas amostrado ou não acessado;
- pendência concreta ainda aberta;
- ação mínima necessária para fechar;
- responsável pela verificação final;
- decisão proposta e justificativa.

Não presumir que os 250 itens têm o mesmo estado. Os registros atuais apontam, entre outras coisas, M191–M200 (Lote 12) e M241–M250 (Lote 17) como aguardando auditoria final. Confirmar isso no repositório e verificar se há outras pendências efetivas. Lotes já aprovados com ressalvas não devem ser reabertos integralmente sem achado concreto.

Os 19 extras enviados pelo usuário permanecem fora da contagem M001–M250. Preservar sua rastreabilidade separada; não incorporá-los silenciosamente à quota nem tratá-los como novas referências M.

## 3. Fechamento dirigido das pendências remanescentes

Depois do inventário, executar o trabalho necessário para resolver as pendências reais, priorizando os lotes ainda explicitamente aguardando auditoria final:

- **M191–M200 (Lote 12):** confrontar as dez análises, fichas, síntese, evidências, logs, manifestos, hashes, links e declarações de cobertura. Confirmar se os dez itens têm os artefatos esperados e se as ressalvas estão coerentes com o material disponível.
- **M241–M250 (Lote 17):** repetir a mesma conferência, incluindo a amostragem declarada de 4 fps integral, janelas 8 fps, microeventos 12 fps e crops. Verificar se os 2.677 quadros mencionados são inventário/saída computacional ou material efetivamente inspecionado por pessoa; usar a descrição correta e não transformar contagem gerada em prova de inspeção humana.
- **Demais M001–M240:** não repetir automaticamente a análise dos itens já aprovados com ressalvas. Resolver apenas pendências concretas encontradas no inventário (por exemplo, artefato ausente, hash divergente, link quebrado, afirmação de cobertura não sustentada, substituição/correção não refletida no índice ou ressalva sem destino).

Para cada lote pendente, confrontar os dados e evidências efetivamente disponíveis. Verificar:
1. identidade do arquivo e vínculo com o ID correto;
2. integridade dos pacotes e hashes publicados;
3. cobertura prometida versus cobertura realmente entregue;
4. consistência entre análise individual, ficha, síntese, índice e corpus;
5. distinção entre inspeção visual humana, amostragem, inventário computacional e reprodução integral;
6. proporção/canvas versus área ativa e verticalidade nativa;
7. classificação de profundidade/complexidade e FORTE/FRACO, sem inflar resultado;
8. afirmações de tracking, máscara, oclusão, parallax, parenting e keyframe, sem chamar um mecanismo de outro;
9. limitações de áudio: passagem muted não comprova escuta, sincronismo fino, beat, palavra ou sílaba;
10. autoria, fonte e licença: download ou publicação pública não é licença de reutilização.

Não inventar inspeção, escuta, acesso a fonte original, logs, hashes, reprodução ou evidência que não esteja disponível. Se um binário não puder ser obtido, registrar exatamente o que faltou e qual conclusão fica bloqueada. Se o navegador/conector não acessar a fonte, distinguir falha da ferramenta de indisponibilidade da fonte.

## 4. Parecer de encerramento e tratamento de correções

Entregar um relatório consolidado de fechamento M001–M250 contendo:

- matriz completa dos 250 IDs;
- resumo por lote, com status e contagem;
- pendências fechadas, pendências que permanecem e motivo;
- lista de inconsistências corrigidas, com arquivo/ID, antes/depois e evidência;
- lista de correções que não podem ser aplicadas sem nova decisão;
- hashes, comandos, logs, IDs de workflows/artifacts e links efetivamente verificados;
- limitações e cobertura não realizada;
- parecer por referência e por lote: aprovado, aprovado com ressalvas, pendente ou reprovado;
- síntese do que o corpus sustenta como observação, inferência e hipótese;
- recomendações de como os achados devem ou não virar requisitos do motor.

Não usar “corpus aprovado” como atalho para apagar ressalvas. A conclusão pode ser “fechado com ressalvas” se as pendências críticas forem resolvidas e as limitações restantes estiverem explícitas. Se uma pendência impedir conclusão, mantê-la aberta e explicar a dependência.

Preservar os documentos originais. Correções substanciais devem gerar nova versão ou adendo, com changelog e reconciliação; não sobrescrever análises antigas, sínteses anteriores ou evidências. Atualizar índice, README e ESTADO-ATUAL-DO-PROJETO somente depois de verificar os novos artefatos.

## 5. Interface com a auditoria visual independente V001–V050

A auditoria visual independente V001–V050 é uma frente separada, conduzida pelo revisor, não uma autoaprovação da Muse. A Muse deve:

- manter os pacotes, manifests, links, logs e evidências V001–V050 preservados e acessíveis;
- preparar um índice de acesso conciso que mapeie cada V001–V050 aos seus pacotes, evidências, relatórios e ressalvas;
- identificar previamente itens prioritários e o motivo, sem antecipar o veredito do revisor;
- não afirmar que a auditoria independente foi realizada;
- não alterar classificações ou dossiês V sem instrução específica.

O revisor fará a inspeção independente e publicará seu parecer próprio. A Muse poderá responder a achados objetivos depois, em tarefa separada.

## 6. Gate para a Especificação Integrada

Não iniciar a Especificação Integrada de Capacidades e Requisitos nesta tarefa. Ela só começa depois de:
1. auditoria visual independente V001–V050 concluída com parecer;
2. pendências M001–M250 resolvidas ou explicitamente encerradas com ressalvas aceitas;
3. síntese consolidada das bibliotecas revisada;
4. decisão do proprietário para avançar.

A especificação seguinte deverá transformar aprendizados validados em capacidades e requisitos verificáveis, sem escolher arquitetura antecipadamente. Deve separar o que foi observado, o que foi inferido e o que ainda exige E3/E4/E5. Não iniciar C001–C150, V051+, novas buscas ou ampliação de corpus.

## 7. Proibições e limites desta tarefa

- Não investigar novamente autoria E caso a caso, salvo contradição factual concreta descoberta na auditoria visual e autorizada pelo proprietário.
- Não pesquisar novas referências nem abrir M251+, V051+ ou C001–C150.
- Não iniciar arquitetura, protótipo, E3/E4/E5 ou implementação.
- Não declarar G1/G2/G3 aprovados.
- Não afirmar que licença foi concedida onde não há licença localizada.
- Não chamar de independente a revisão da própria Muse.
- Não alterar V3 nem converter sua proposta em aprovação.
- Não apagar ressalvas para uniformizar o estado do corpus.

## 8. Critério de conclusão e parada

A tarefa estará concluída quando houver:
- inventário de status M001–M250 sustentado por arquivos atuais;
- pendências concretas auditadas e resolvidas ou explicitamente mantidas abertas;
- parecer consolidado por lote e referência;
- índice de acesso para a auditoria independente V001–V050;
- README e estado atual coerentes com os artefatos publicados;
- nenhuma alegação de aprovação além do que as evidências sustentam.

Ao concluir, publicar os documentos e atualizar o estado do projeto. Parar para revisão do revisor e do proprietário. **Não iniciar a Especificação Integrada automaticamente.**
