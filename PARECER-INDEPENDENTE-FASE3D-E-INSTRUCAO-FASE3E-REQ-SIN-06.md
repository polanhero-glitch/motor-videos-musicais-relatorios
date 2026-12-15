# Parecer independente — revisão da Fase 3D REQ-SIN-06 e decisão do próximo passo

Commit revisado: 918fbd61f22083a166c66fa19aa3b7e70f555737  
Veredito: Fase 3D aprovada como avanço documental, com ressalvas técnicas que impedem promover a especificação de score/trava a critério validado. Nenhum candidato inter-gravação elegível foi identificado.  
Escopo: revisão documental do commit e do arquivo Fase 3D. Não houve execução de código, inspeção de áudio, validação dos hashes nem reprodução dos cálculos.

## 1. O que foi bem concluído

- Integridade textual por ocorrência e repetição explícita, com diff ordenado.
- Reconhecimento de que greedy CTC é evidência fraca, não ground truth.
- Pareamento mixagem/stem por chave de ocorrência.
- Estados de conflito e proposta fail-closed.
- Separação correta entre concordância mixagem×stem e erro contra referência independente.
- Matriz de 12 casos documentais e protocolo futuro inter-gravação.
- Inventário passivo concluindo que nenhuma outra gravação tem autorização documentada para este uso exato.

O encerramento sem novo processamento foi correto. A autorização privada anterior para “Chove Chuva” não se estende às outras faixas, gravações ou edições.

## 2. Ressalvas técnicas

### R1 — Score CTC não é métrica de confiança calibrada

O Viterbi CTC encontra o caminho de maior pontuação condicionado à sequência-alvo e ao recorte. Isso não prova que a sequência está correta, que o alinhamento temporal é exato ou que uma pontuação maior implica menor erro. A Fase 1 já demonstrou que confiança alta pode coexistir com erro temporal superior a um segundo.

A pontuação por palavra descrita como média de médias de caractere depende de como o caminho distribui quadros entre estados. Caracteres com um quadro e caracteres com muitos quadros recebem o mesmo peso final; isso pode produzir instabilidade e comparações enviesadas. O mínimo por caractere é útil como diagnóstico, mas não resolve a calibração.

Correção: rotular S_path, s_i e S_w como estatísticas internas de compatibilidade do alinhamento condicionado, não “confiança” probabilística, precisão ou acurácia. Não usar −5 como critério de aprovação/reprovação ou bloqueio definitivo. Pode permanecer como alerta exploratório histórico, claramente identificado como não calibrado.

### R2 — Rastreabilidade da fórmula ao código executado

A Fase 3D afirma que a fórmula foi extraída do código executado, mas não identifica de forma suficiente:
- commit exato do código;
- caminho e hash SHA-256 do script;
- função e trecho de linhas que calculam S_path, s_i e S_w;
- versão de tokenizer/vocabulário e mapeamento de estados;
- como frames são atribuídos a caracteres, separadores e blanks;
- se o score é calculado por fonte e por ocorrência ou se algum agregado foi reutilizado.

Correção: anexar referências verificáveis ao script histórico e à revisão exata, ou declarar que a fórmula é uma reconstrução documental ainda não reproduzida. Não afirmar identidade com o código sem essa trilha.

### R3 — Normalizações incompletas/ambíguas

S_path_por_caractere aparece com denominador incerto (com ou sem separador) e a proposta de “registrar os dois” não define qual é canônico. Dividir score por número de caracteres não o transforma automaticamente em métrica comparável: o caminho inclui blanks e a quantidade de frames depende do recorte e do alinhamento.

Correção: não chamar essas divisões de normalização validada. Definir campos descritivos distintos e denominadores inequívocos; guardar score bruto, número de frames, número de estados, caracteres-alvo, separadores, blanks e duração. Não comparar números entre recortes/modelos/fontes como se fossem escalas calibradas.

### R4 — Regra de score dentro da trava

A tabela bloqueia se S_w < −5 nas duas fontes ou se o score for inválido; uma fonte abaixo do limiar apenas exige revisão. Como o limiar não é calibrado, a diferença entre uma e duas fontes não tem justificativa estatística demonstrada. Também há sobreposição entre estados REVISAR e BLOQUEADO_SCORE.

Correção: manter score apenas como sinal de triagem/revisão, sem aprovar ocorrência por score e sem tratá-lo como barreira de segurança calibrada. Bloqueios duros devem decorrer de integridade textual não resolvida, pareamento ausente/ambíguo, dados inválidos, censura sem decisão e conflito temporal não resolvido. Se mantiver alerta −5 por continuidade histórica, rotular como heurística provisória, não como gate.

### R5 — Estados e exceções da trava

A proposta geral fail-closed é boa, mas deve explicitar precedência entre estados, resolução manual, falha parcial de fonte, ocorrência censurada, erro de score e trecho completo. APROVADO_PARA_RENDER deve significar apenas que os bloqueios operacionais foram resolvidos, não que a sincronização foi validada ou aprovada em acurácia.

Correção: tabela de precedência e transições; separar LIBERADO_PARA_RENDER_DIAGNOSTICO de qualquer status de validação/qualidade. Uma resolução manual não deve apagar o bloqueio original nem converter score ruim em evidência de acerto.

### R6 — Protocolo inter-gravação e elegibilidade

A conclusão “nenhum candidato elegível” está correta. O protocolo preparado não autoriza uso futuro de nenhuma faixa. Antes de selecionar faixa protegida, será necessária autorização clara para a gravação/edição exata e para o uso pretendido, além de origem/acesso lícito e respeito às restrições aplicáveis. A autorização privada dada para “Chove Chuva” não pode ser extrapolada.

## 3. Decisão independente

Aprovo a Fase 3D como trabalho documental concluído com ressalvas. Não há base para novo teste acústico inter-gravação neste momento, pois nenhum candidato está autorizado. Não recomendo pedir à Muse que escolha uma faixa por conta própria.

Próximo passo: Fase 3E documental corretiva, limitada a:
1. corrigir R1–R6;
2. anexar rastreabilidade exata do código ou rebaixar as fórmulas a reconstrução não reproduzida;
3. definir precedência/transições da trava e separar liberação de render diagnóstico de validação de qualidade;
4. preservar o inventário “nenhum candidato elegível”;
5. preparar protocolo de validação humana independente/cega, incluindo desenho amostral, anotação de palavras e sílabas, adjudicação, incerteza, confiabilidade entre anotadores, métricas por tipo de fronteira e critérios de parada, sem contatar ou contratar ninguém;
6. apresentar a Angelo as necessidades de decisão futura: material próprio/licenciado ou autorização explícita para gravação/edição exata; limites de custo; e decisão separada sobre contratação futura de anotadores.

## 4. Limites de autorização

Autorizado agora: documentação, correções, rastreabilidade por inspeção de arquivos de código já versionados e planejamento metodológico. A inspeção de código não deve executar scripts nem abrir/processar áudio.

Não autorizado: abrir/ouvir/processar qualquer novo áudio ou stem; gerar vídeo; baixar/instalar; gerar stems; ampliar corpus; contatar titulares/plataformas/anotadores; solicitar cotações; contratar/pagar; implementar motor; iniciar validação humana; alterar E4 humano REV2; declarar REQ-SIN-06 ou G1/G2/G3 aprovados.

Ao concluir Fase 3E, publicar relatório, README e estado, e parar para revisão independente e decisão de Angelo. Se não houver trilha de código suficiente para sustentar a fórmula, registrar explicitamente a lacuna — não inventar precisão retrospectiva.

Estado: Fase 3D aprovada documentalmente com ressalvas. Fase 3E documental corretiva autorizada. Novo teste acústico inter-gravação não autorizado. REQ-SIN-06 e G1/G2/G3 permanecem pendentes.
