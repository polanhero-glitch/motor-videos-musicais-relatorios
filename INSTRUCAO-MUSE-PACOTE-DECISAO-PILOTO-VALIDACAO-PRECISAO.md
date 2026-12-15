# Instrução à Muse — pacote de decisão e pré-registro operacional da validação

Data: 15/12/2026  
Base: preparação publicada em `bc219a67bf55ec0e4880ab350e83c182baf7f0c2` e parecer independente desta etapa.

## Objetivo único

Transformar o protocolo prospectivo já publicado em um **pacote curto de decisão para Angelo**, com escolhas concretas e consequências claras. Esta etapa continua exclusivamente documental. Não executar o piloto.

## 1. Corrigir o relatório retrospectivo

Atualizar `RELATORIO-RETROSPECTIVO-ERROS-REFERENCIA-HUMANA-PARCIAL.md` preservando a versão/histórico por adendo, sem apagar os números:
- Método A: MAE início 0,800 s; MAE fim 0,430 s.
- CTC Fase 2: MAE início 0,110 s; MAE fim 0,420 s.
- A melhora nominal do início é 86,25% (7,27× menor), não “uma ordem de grandeza”.
- Não houve melhora agregada relevante do MAE de fim (0,430 → 0,420 s); destacar o erro de fim de −1,26 s no melisma.
- Os quatro tempos humanos têm incerteza declarada de ±0,15 s. Identificar os erros como diferenças nominais, não verdade temporal exata; não chamar eventos próximos de zero de acertos certos.
- Não criar intervalos de confiança, percentis ou generalizações.

## 2. Criar pacote de decisão

Criar `PACOTE-DECISAO-ANGELO-PILOTO-VALIDACAO-PRECISAO.md`, conciso e operacional, com:
- propósito e limite: piloto de viabilidade/cegamento parcial versus validação independente completa;
- campos que Angelo precisa decidir: gravação/edição exata, trecho, custodiante, anotador(es), unidade (palavra; sílaba só com marcação direta), número de eventos/estratos, tolerâncias e critérios de inconclusão;
- consequências de cada arranjo de papéis. Se Angelo anotar e avaliar, declarar cegamento parcial; se executor vir a referência antes de congelar a saída, o teste deixa de ser cego; dupla anotação só se houver dois humanos distintos;
- plano de congelamento: pré-registro e hash antes de execução; referência sob custódia e hash publicado; método/letra/parâmetros/saídas congelados antes da revelação; comparação só depois;
- critérios objetivos para não começar (escopo/licença incertos, áudio não local, ausência de referência direta, papéis sem separação, tolerância não pré-aprovada);
- quadro de decisão simples, sem pré-selecionar música, trecho ou pessoa por Angelo.

Não propor tolerâncias como se estivessem aprovadas. Pode mostrar ±100 ms palavra e ±80 ms sílaba apenas como propostas históricas ainda pendentes.

## 3. Inventário e integridade

Usar somente metadados e autorizações já documentados. Não procurar novas músicas, não abrir/reproduzir/copiar/hashear/extrair/transcodificar/processar áudio. Se não houver candidato com autorização exata já documentada, dizer explicitamente “nenhum candidato elegível documentado”; não improvisar.

## 4. Atualizações

Atualizar README, ESTADO-ATUAL-DO-PROJETO e PLANO-MESTRE para registrar:
- revisão independente da preparação aprovada com correção quantitativa;
- relatório N=4 corrigido;
- pacote de decisão publicado;
- próxima ação depende de decisão explícita de Angelo;
- nenhuma execução está autorizada.

Preservar os documentos históricos; adendos e novos arquivos, sem reescrever decisões anteriores.

## 5. Proibições e parada

Não processar áudio, não criar teste de sincronismo, prévia, vídeo ou edit; não executar código ou testes; não implementar arquitetura, cálculo, preflight ou trava; não instalar, baixar, contatar anotadores, contratar ou gastar; não alterar E4 humano REV2; não iniciar R6 ou qualquer fase de implementação.

A regra permanente pré-edit continua valendo, mas esta etapa não é uma edit e não autoriza gerar um teste de sincronismo.

Ao concluir, publicar os documentos e atualizar README/estado/Plano-mestre. Parar para Angelo decidir. REQ-SIN-06/G1/G2/G3 permanecem pendentes.
