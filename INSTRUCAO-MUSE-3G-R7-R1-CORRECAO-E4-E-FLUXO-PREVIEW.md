# Instrução à Muse — 3G-R7-R1: correção documental do X1/E4 e fluxo de prévia

Data: 15/12/2026  
Base: parecer independente da 3G-R7, commit publicado nesta revisão.

## 1. Escopo autorizado

Executar **somente correção documental** dos dois pontos descritos abaixo:
- R7-R1: alinhar o experimento X1 ao protocolo humano E4 REV2;
- R7-R2: explicitar a separação entre prévia diagnóstica e render final na Alternativa A e nos contratos comuns.

Preservar a recomendação da Alternativa A como direção preferencial, a Alternativa B como reserva condicionada e a C como não recomendada como núcleo. Não reabrir a comparação inteira nem ampliar o escopo. Não escolher arquitetura definitiva.

## 2. R7-R1 — correção obrigatória do X1/E4

Atualizar o plano X1 e, onde necessário, o relatório integrado e a matriz comparativa para afirmar claramente:

1. E4 humano REV2 exige dois anotadores humanos independentes A/B, sem acesso às marcações um do outro nem à automação, e um adjudicador, preferencialmente terceira pessoa.
2. As marcações A/B originais são preservadas; adjudicação é registro separado, com autoria, motivo, sessão e versão.
3. Fase A (operabilidade/concordância humana) precede a Fase B (automação contra referência congelada); Fases C (correção/override) e D (mapeamento sílaba→clusters) são reportadas separadamente.
4. A referência adjudicada deve ser versionada e congelada com hash antes de revelar saídas automáticas.
5. O corpus exige origem, direitos/autorização e manifesto por gravação/edição exata. Download/link público não é licença.
6. Os três bloqueios do CHECKLIST-PRONTIDAO-PILOTO-E4.md devem ser resolvidos antes de executar o piloto: pessoas confirmadas; corpus autorizado/documentado; autorização explícita e separada de Angelo.
7. Angelo pode avaliar perceptivamente a prévia e decidir se o sincronismo apresentado está aceitável para aquela edição/manifesta exatos, conforme a regra pré-edit. Essa avaliação não substitui A/B/adjudicação, não constitui ground truth temporal independente e não aprova G1 sozinha.
8. Muse não é anotadora auditiva humana e nenhuma saída de modelo pode ser rotulada como anotação humana.
9. Não selecionar anotadores, música, gravação, edição, trecho ou prestador. Não iniciar X1; apenas especificar suas pré-condições.

Deixar claro que X1, mesmo executado futuramente, só contribui para G1 na extensão da evidência válida produzida e não dispensa os critérios completos do gate.

## 3. R7-R2 — corrigir fluxo de prévia e render final

Atualizar o diagrama lógico da Alternativa A e texto dos contratos para mostrar dois caminhos/estados distintos:
- prévia diagnóstica privada/local, gerada para inspeção do sincronismo e apresentação do teste exato a Angelo, sem status de edição final ou publicável;
- render final de edição, bloqueado até evento de aprovação explícita de Angelo (`SYNC_APPROVED`) vinculado ao manifesto M congelado, além dos gates independentes de direitos e visuais.

Manter:
- manifesto M congelado/hash antes do evento A;
- preflight separado de SYNC_APPROVED;
- PREFLIGHT_PASS não libera render final;
- PREFLIGHT_INCONCLUSIVE/BLOCKED não libera render final;
- alteração do manifesto invalida a aprovação;
- decisão editorial/aceite de apresentação não equivale a aprovação de sincronismo;
- preview diagnóstico não concede direitos de distribuição/publicação.

Não desenhar fluxo em que a aprovação prévia seja necessária para gerar a própria prévia diagnóstica. Não desenhar fluxo que permita que preflight PASS libere FINAL_EDIT_RENDER.

## 4. Arquivos e rastreabilidade

Preservar os três artefatos 3G-R7 originais, acrescentando revisão/adendo ou atualizando a versão de trabalho com histórico explícito:
- DECISAO-ARQUITETURA-E-PRONTIDAO-3G-R7.md;
- MATRIZ-COMPARATIVA-ALTERNATIVAS-ARQUITETURA-3G-R7.md;
- PLANO-EXPERIMENTOS-E-GATES-PRE-IMPLEMENTACAO-3G-R7.md.

Atualizar README, Estado Atual e Plano Mestre para registrar:
- recomendação A aceita como direção preferencial, não arquitetura definitiva;
- R7-R1/R7-R2 corrigidas documentalmente;
- X1/E4 não autorizado/executado e bloqueado pelas pré-condições REV2;
- prévia diagnóstica ≠ render final;
- REQ-SIN-06/G1/G2/G3 ainda pendentes;
- próxima parada: revisão independente do pacote corrigido.

Não modificar E4 humano REV2 nem o checklist normativo. Não alterar os 101 cenários da 3G-R6-R3 sem necessidade concreta.

## 5. Proibições e parada

Sem código, pseudocódigo executável, arquitetura implementada, protótipo, teste, benchmark, render, áudio/vídeo, nova medição, anotação, download/instalação, contato, contratação, compartilhamento ou gasto. Não executar X1/X2/X3/X4/X5/X6; não autorizar E3/E4/E5; não iniciar 3G-R8.

Ao concluir, fazer revisão cruzada dos documentos, publicar commits, informar hashes e parar. A etapa termina na correção documental e não autoriza nenhuma ação subsequente.
