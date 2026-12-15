# Instrução à Muse — preparação da validação de precisão com referências existentes e desenho cego

Data: 15/12/2026.
Responsável: Muse. Revisor independente: ChatGPT. Proprietário/decisor final: Angelo.
Autorização recebida: Angelo respondeu “Vocês fazem, depois eu avalio se está ok”, aceitando que a equipe prepare uma proposta prática sem contratar anotadores agora, usando referências já existentes e desenho cego, para posterior avaliação dele.

## 1. Objetivo e limite da autorização

Preparar uma auditoria de viabilidade e um protocolo de validação de precisão que aproveitem somente registros, referências e artefatos já existentes e cujo uso já esteja autorizado. O objetivo imediato é entregar a Angelo um pacote verificável para ele avaliar e decidir se autoriza uma etapa posterior.

**Esta autorização é preparatória/documental.** Não autoriza nova coleta ou anotação humana, contato com anotadores, contratação, gastos, compra de serviços, download/instalação, novo processamento ou extração de áudio, geração de stems, novos vídeos/prévias/edits, ampliação do escopo de gravações/edições/trechos, publicação de áudio/letra protegida, implementação do motor ou alteração de E4 humano REV2. Não usar ferramenta externa ou recurso pago. Não iniciar nova execução acústica.

É permitido inspecionar os documentos, tabelas, logs, métricas e metadados já publicados, e os registros locais já produzidos, apenas na medida em que isso não exija novo processamento de áudio nem amplie a autorização original. Se para responder for necessário abrir, reproduzir, extrair, transcodificar ou processar áudio, parar e pedir autorização específica.

## 2. Regra metodológica inegociável: não alegar cegamento retroativo

Antes de propor métricas, classificar cada referência existente conforme sua história de exposição:

- **Desenvolvimento/calibração contaminada:** tempos ou julgamentos que foram vistos pelos responsáveis pelo método, usados para corrigir parâmetros, escolher cortes, ajustar letra, adjudicar ou refazer vídeos.
- **Referência humana parcial conhecida:** anotação humana existente, mas já revelada a quem desenvolveu/revisou o método.
- **Avaliação independente/cega elegível:** referência criada independentemente, congelada antes da execução do método avaliado e mantida inacessível aos responsáveis por método, seleção de eventos, parâmetros e análise até o congelamento das saídas.
- **Avaliação perceptiva não temporal:** opinião de Angelo sobre o vídeo/método sem marcações temporais independentes. Não pode ser convertida em ground truth nem em erro de timestamp.
- **Inferência/correção derivada:** tempos inferidos por repetição, padrão, waveform, mix/stem ou julgamento do método. Nunca promover a referência independente.

Não chamar de cego um conjunto só porque a tabela foi escondida durante uma etapa tardia: se seus valores já foram conhecidos e influenciaram escolhas, houve vazamento. Não apagar histórico nem reclassificar dados antigos para criar cegamento artificial.

## 3. Inventário obrigatório dos dados existentes

Construir uma tabela de todos os itens potencialmente relevantes, com pelo menos:

- ID do item, obra/intérprete, gravação/edição/trecho e escopo autorizado;
- tipo de evidência: saída automática, correção humana ditada, inferência de curadoria, avaliação perceptiva, concordância entre vistas, ou outra;
- unidade anotada: palavra, sílaba ortográfica derivada, sílaba cantada observada, fonema, intervalo ou evento;
- número de eventos, cobertura, campos ausentes e censura;
- quem produziu, quando, método/versão, parâmetros conhecidos e histórico de correções;
- quem teve acesso aos tempos/referências e em que momento; uso em ajuste, seleção, correção ou decisão do método;
- status de independência/cegamento e justificativa verificável;
- licença/autorização e limites de uso já documentados; nenhum escopo novo presumido.

Examinar em especial, sem limitar-se a:

- E4-NH de “Chove Chuva”: saída Método A para 23 palavras; quatro tempos humanos de Angelo para as quatro primeiras palavras; correções de sílabas proporcionais derivadas desses tempos; correção do segundo “chove chuva” inferida por padrão + waveform; Método B `NOT_PRODUCED`.
- Pilotos de “Construção” (Chico Buarque) e “Eternamente” (Gal Costa): resultados e julgamentos perceptivos registrados, sem referência temporal independente anotada.
- Resultados comparativos Fase 1/Fase 2 e Fase 3A–3D: distinguir tempos humanos parciais, medidas retrospectivas, parâmetros selecionados após observar referência e evidência exploratória.
- Fechamento de aprovação perceptiva do método: não tratar aprovação de Angelo como anotação temporal cega.

## 4. Perguntas que o relatório deve responder

1. Existe hoje algum conjunto de eventos humanos que nunca tenha sido visto por Muse/ChatGPT ou usado para escolher, ajustar, corrigir ou aprovar o método?
2. Há algum subconjunto de eventos não exposto que possa ser isolado sem alterar retrospectivamente o método ou a seleção dos eventos?
3. A quantidade e diversidade existentes permitem calcular erro de início/fim de palavra? E de sílaba cantada? Não confundir sílaba proporcionalmente derivada com anotação acústica.
4. Quais itens podem ser usados apenas para desenvolvimento, demonstração ou análise de falhas, e quais poderiam ser avaliação independente?
5. Quais métricas seriam matematicamente calculáveis, mas metodologicamente inválidas por dependência, vazamento, amostra pequena, seleção retrospectiva ou censura?
6. O que falta para um teste realmente cego futuro, e qual é o menor caminho sem custos de contratação?

## 5. Desenho cego a especificar para futura autorização

Entregar um protocolo prospectivo que inclua:

- **Congelamento anterior:** versão do método, código/modelo, letra, normalização, parâmetros, regras de seleção de recorte, critérios de inclusão/exclusão, tolerâncias e plano estatístico definidos antes de qualquer acesso à referência de avaliação.
- **Separação de papéis:** custodiante da referência mantém os rótulos ocultos; executor do método não os vê; avaliador recebe saídas e rótulos somente após ambos serem congelados. Se não houver pessoa independente disponível, registrar essa limitação e não alegar cegamento completo.
- **Seleção sem olhar o rótulo:** eventos/trechos escolhidos por regra pré-registrada e independente dos erros observados. Não selecionar apenas casos em que o método parece bom.
- **Referência:** anotação humana independente e adequada à unidade avaliada, com duas marcações independentes e adjudicação quando exigido pelo protocolo. Não reaproveitar como teste cego as quatro palavras já conhecidas de Angelo.
- **Escopo palavra versus sílaba:** avaliação de palavra separada de sílaba fonética. Sílabas só entram se houver anotação direta da realização cantada; divisão proporcional da duração de palavra é excluída.
- **Métricas:** erro assinado/absoluto de início e fim por evento; mediana, média, P90/P95 apenas com N e lista individual; proporção dentro de tolerâncias pré-aprovadas; cobertura, ausentes, duplicados, espúrios, censura, incerteza declarada versus erro observado; estratos por caso difícil. Para N pequeno, percentis são descritivos e não inferenciais.
- **Comparadores:** separar alinhador automático, refinamento acústico e fluxo assistido com revisão humana. Não comparar o braço humano corrigido como se fosse modelo automático.
- **Reprodutibilidade:** manifesto, hashes de artefatos permitidos, versões, parâmetros, timebase, logs e histórico append-only; nenhuma publicação de áudio, stems ou letra protegida.
- **Critérios de inconclusão:** referência contaminada, N insuficiente, desacordo sem adjudicação, licença/escopo incerto, falta de cegamento ou ausência de marcações diretas para sílabas implicam conclusão limitada/inconclusiva, nunca aprovação por conveniência.

## 6. Plano de análise retrospectiva permitido agora

Pode-se fazer apenas uma análise documental/estrutural das tabelas já existentes:

1. Recalcular, a partir de números já publicados e sem áudio, os erros das quatro palavras humanas de Angelo contra a saída automática original, conferindo as contas e explicitando que são dados de desenvolvimento conhecidos, N=4.
2. Apresentar as correções por padrão + waveform em coluna separada, sem compará-las como se fossem ground truth.
3. Não calcular erro para “Construção” ou “Eternamente” sem timestamps humanos independentes documentados.
4. Não calcular precisão de sílaba usando as divisões proporcionais.
5. Não usar concordância mixagem/stem, score CTC, RMS, F0, confiança do Whisper ou julgamento perceptivo como substituto de referência temporal.
6. Se qualquer valor exigir acesso ao áudio ou novo processamento, omitir e registrar a limitação.

## 7. Entregáveis

Publicar apenas documentação sanitizada:

1. `AUDITORIA-VIABILIDADE-REFERENCIAS-EXISTENTES-VALIDACAO-PRECISAO.md` — inventário, origem, exposição, independência, cobertura, limites e veredito sobre existência ou não de teste cego elegível.
2. `PROTOCOLO-PROSPECTIVO-VALIDACAO-CEGA-PRECISAO-SINCRONISMO.md` — desenho futuro completo, pré-registro, papéis, métricas, amostra, cegamento, critérios de parada e dados mínimos necessários.
3. `RELATORIO-RETROSPECTIVO-ERROS-REFERENCIA-HUMANA-PARCIAL.md` — somente cálculos reproduzíveis a partir dos quatro intervalos humanos já publicados, rotulados como desenvolvimento/conhecidos, sem extrapolação.
4. Atualização do README, estado atual e Plano-mestre, com links, limites e próximo gate.
5. Lista de decisões/autorizações que Angelo precisará tomar para qualquer execução posterior.

## 8. Critérios de aceite da preparação

- Cada referência tem proveniência e histórico de exposição rastreados.
- Nenhuma inferência ou opinião perceptiva é promovida a anotação humana.
- Cegamento retroativo não é alegado.
- O protocolo separa palavra e sílaba cantada, desenvolvimento e avaliação, automático e assistido.
- Métricas e tolerâncias não são escolhidas depois de observar resultados.
- Custos de contratação atuais: zero; nenhuma contratação ou contato iniciado.
- Nenhum áudio novo processado, nenhum vídeo/edit produzido, nenhuma dependência instalada e nenhum custo incorrido.
- O relatório conclui explicitamente se existe ou não conjunto cego elegível hoje.

## 9. Parada e revisão

Depois de publicar os entregáveis e atualizar README/estado/Plano-mestre, parar. Não iniciar anotação, recrutamento, processamento, experimento, implementação, arquitetura ou nova edição. Entregar o pacote para Angelo avaliar. A decisão dele será necessária para qualquer etapa posterior.

REQ-SIN-06 e G1/G2/G3 permanecem pendentes; E4 humano REV2 permanece inalterado.

**Regra permanente pré-edit:** antes de qualquer edit, enviar a Angelo teste de sincronia com áudio da música/gravação/edição/trecho/letra exatos pretendidos; só após aprovação explícita e vinculada à versão exata pode haver edit. Silêncio não aprova; mudança relevante exige novo teste. Aprovação de sincronismo não concede direitos de distribuição nem aprovação visual.