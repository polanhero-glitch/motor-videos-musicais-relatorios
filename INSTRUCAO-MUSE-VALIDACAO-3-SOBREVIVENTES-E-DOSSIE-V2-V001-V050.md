# Instrução à Muse — validação adversarial dos 3 casos sobreviventes e nova proposta consolidada V001–V050

## Contexto e fontes obrigatórias
Leia integralmente:
- `etapa-4-pesquisa-visual/etapa-vertical/AUDITORIA-ADVERSARIAL-12-CASOS-E-CONSISTENCIA-DOSSIE-V001-V050.md` (commit 971058b);
- `DOSSIE-PROVENIENCIA-V001-V050-REVISAO-PROPOSTA.md`;
- `VALIDACAO-INDEPENDENTE-MATRIZ-PROVENIENCIA-V001-V050.md`;
- dossiê original, resolução P/E/L, auditoria cruzada e análises originais V003, V008 e V017;
- README e estado atual.

## Objetivo
Antes de aceitar a nova contagem E=3/44/3, testar adversarialmente os três casos que ainda sobrevivem como E=comprovado. Em seguida, produzir uma nova proposta consolidada que incorpore somente classificações sustentadas e elimine ambiguidades do apêndice histórico. Esta continua sendo proposta documental, não aprovação do corpus.

## Parte A — testar os três sobreviventes
Examinar individualmente V003, V008 e V017, sem presumir que a auditoria anterior acertou:
1. V003: a frase “Pedido atendido! 10 de vocês pediram” e os comentários integrados demonstram criação da animação/edição pela conta, ou apenas que a conta atendeu/organizou pedidos e publicou a peça? Separar autoria da série, direção/encomenda, execução da animação, montagem final, assets e áudio. Não usar “catálogo documentado” como evidência se não houver artefato concreto e localizável.
2. V008: assinatura manuscrita na mesa prova autoria da encenação/cenário por @tvdomcqueen, ou apenas presença de uma marca física no cenário? Quem é o agente criador que a evidência identifica? Não inferir autoria de filmagem, montagem ou tipografia interna. Considerar a possibilidade de assinatura colocada por terceiro/participante.
3. V017: verificar se “Video by Trouman” é efetivamente um crédito de terceiro independente do publicador e se atribui claramente a criação do vídeo (não só um nome associado). Distinguir crédito de publicação, encomenda, edição, animação e música. Se a legenda é controlada pelo próprio publicador, explicar por que ainda constitui corroborador independente ou rebaixar.
Para cada ID, documentar evidência exata, fonte dentro dos arquivos existentes, agente identificado, camada comprovada, hipóteses alternativas plausíveis, dependência de declaração/atribuição, lacunas e veredito. Não fazer pesquisa externa nova. Não elevar padrão seletivamente.

## Parte B — corrigir e consolidar a proposta
Criar novo arquivo, sem sobrescrever nada:
`etapa-4-pesquisa-visual/etapa-vertical/DOSSIE-PROVENIENCIA-V001-V050-REVISAO-PROPOSTA-V2.md`

O novo documento deve:
- preservar os eixos P/E/L independentes e o escopo restrito de P; deixar explícito que P não foi revalidado pela auditoria adversarial;
- aplicar os vereditos da Parte A e da auditoria adversarial dos 12 casos; se algum sobrevivente cair, recalcular E para todos os 50 IDs;
- manter V006, V009 e V021 em E indeterminado salvo evidência nova já existente nos arquivos;
- manter L como “licença de reutilização não localizada” (não converter ausência em autorização);
- manter verticalidade e FORTE/FRACO separados de autoria;
- incluir uma matriz única, legível e rastreável com 50 IDs, uma linha por ID, P/E/L e escopo/ressalvas, mais reconciliação entre original, revisão proposta V1 e V2;
- não declarar que P foi revalidado, que as URLs foram reexecutadas ou que surgiram novas evidências;
- preservar o histórico das decisões anteriores e identificar explicitamente o que foi alterado em relação à V1.

## Parte C — tornar o apêndice histórico impossível de confundir com o estado vigente
A auditoria apontou que o aviso atual é insuficiente. Na V2:
1. O aviso de abertura do apêndice deve declarar de forma explícita que todo o conteúdo subsequente é histórico, não vigente e não deve ser usado para inferir o estado atual.
2. Repetir um aviso curto no início de cada um dos cinco fragmentos.
3. Rebaixar os títulos dos cinco fragmentos para subtítulos de nível 3 e acrescentar “(histórico, superado; ver matriz vigente)”.
4. Renomear a coluna “Estado” nas cinco tabelas para “Estado histórico (superado — ver matriz vigente)”.
5. Depois de cada contagem antiga, inserir nota de que a contagem representa o critério original e não é comparável às contagens E/P/L atuais.
6. Explicar que “Autoria ALTA/MÉDIA”, “conta oficial”, “marca” e “correspondência exata/total” são avaliações históricas e não comprovam E nem ampliam o escopo atual de P.
7. Corrigir os conflitos de redação já listados na auditoria: referências cruzadas para os qualificadores dos casos; afirmação de P delimitado “em todo o documento”; qualificador omitido em V014; erro “FORTE-FRANCO”; declaração de script sem artefato/saída arquivados. Se não puder comprovar script, reformular como conferência manual/documental ou registrar que script não foi preservado.
8. Não apagar conteúdo histórico; sinalizar e contextualizar. Não copiar apêndice de modo que seus cabeçalhos voltem a parecer conteúdo vigente.

## Parte D — controles de qualidade
- Recalcular independentemente 50 IDs únicos, sem duplicação/omissão, e totais P/E/L; apresentar lista explícita por categoria.
- Conferir a separação entre E, verticalidade e FORTE/FRACO. Manter explícita a ressalva V020 no total FORTE, conforme auditoria.
- Verificar cada link interno e cada referência de ID da V2.
- Declarar as limitações: sem pesquisa externa; P não revalidado; ausência de logs brutos; nenhuma licença localizada; corpus não aprovado; auditoria visual independente ainda pendente.
- Não alegar execução de script sem salvar script e saída no repositório. Se criar script, incluir fonte, comando, saída e hash; caso contrário, fazer conferência transparente sem alegação de automação.

## Limites
- Não editar o dossiê original, a revisão proposta V1, as 50 análises originais ou relatórios de auditoria já publicados.
- Não aprovar o corpus nem encerrar a auditoria visual.
- Não iniciar V051+, C001–C150, arquitetura, protótipo ou implementação.
- Não fazer pesquisa externa nova.
- Não preservar E=3/44/3 por conveniência: a contagem da V2 deve seguir os três vereditos e as 50 linhas.
- Atualizar README e estado somente depois de concluir e verificar a V2; manter claro que aprovação do proprietário está pendente.

## Entregáveis e parada
1. Relatório curto da Parte A com os três vereditos.
2. Nova V2 consolidada e matriz de 50 linhas.
3. Changelog/reconciliação V1→V2.
4. README e estado atualizados com links e status correto.
5. Verificação pós-publicação de todos os arquivos e links.
Ao terminar, parar para revisão do proprietário. Não iniciar outra etapa por conta própria.