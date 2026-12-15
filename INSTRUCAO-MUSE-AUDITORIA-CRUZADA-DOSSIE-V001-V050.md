# Instrução à Muse — auditoria cruzada do dossiê de proveniência V001–V050

**Status:** nova tarefa documental autorizada.  
**Responsável:** Muse.  
**Escopo fechado:** somente V001–V050 já existentes.  
**Pré-requisito:** ler integralmente `etapa-4-pesquisa-visual/etapa-vertical/DOSSIE-PROVENIENCIA-V001-V050.md`, as 50 análises originais e as correções de auditoria relacionadas.

## Objetivo

Executar uma auditoria cruzada, linha a linha, para descobrir se o dossiê de proveniência representa fielmente as análises originais e se cada conclusão está sustentada pela evidência citada. A tarefa é de controle de qualidade documental, não uma nova pesquisa de referências e não uma aprovação do corpus.

## Verificações obrigatórias — 50/50

Para cada ID V001–V050, comparar lado a lado:

1. URL original, plataforma, identificador permanente, perfil/uploader e obra declarada.
2. Data de publicação e correspondência entre data da análise, metadados atuais e fuso/forma de representação.
3. Resolução, proporção, duração, FPS, codec, frames e SHA-256: identificar explicitamente quais valores vêm do arquivo local original e quais vêm da consulta atual de metadados.
4. Métricas de verticalidade e área ativa: verificar se o dossiê não transforma dimensões 9:16 em prova de concepção vertical nativa; checar coerência entre valores resumidos e medições descritas.
5. Autoria: separar autor da edição, autor da filmagem, performer, canal de publicação, titular da música e titular dos assets visuais. Verificar se a classe comprovado/indício é coerente com o critério publicado.
6. Licenças: conferir se o texto distingue permissão de exibição na plataforma, direitos autorais e licença de reutilização. Não presumir autorização por conta oficial, ausência de aviso, acesso público ou download.
7. Ressalvas já existentes: V006/V009 (faixa/atribuição incerta), V020/V024/V028/V043/V044 (vertical nativo indeterminado), V004/V005/V026/V027 (IA declarada/aparente e método indeterminado), e demais ressalvas individuais registradas nas análises.
8. Conclusões agregadas: recalcular contagens 32 comprovado + 18 indício + 0 não verificável + 0 contraditório; verificar se cada ID aparece exatamente uma vez, sem omissão ou duplicação. Recalcular licença localizada 0/50 e lista de verticalidade indeterminada.
9. Consistência do dossiê com o índice, estado do projeto, correções pós-auditoria e relatórios visuais já publicados.

## Evidência e classificação dos achados

Cada divergência deve conter:
- ID V;
- campo afetado;
- valor no dossiê;
- valor na análise ou fonte;
- evidência verificável e referência/URL;
- gravidade: crítica, alta, média ou baixa;
- impacto possível na classificação;
- correção recomendada.

Separar rigorosamente:
- erro factual confirmado;
- inconsistência entre documentos;
- afirmação não sustentada;
- lacuna sem evidência suficiente;
- diferença explicável por atualização temporal;
- limitação de ferramenta/plataforma.

Não corrigir silenciosamente. Não promover ou rebaixar classificação nesta tarefa. Se uma conclusão não puder ser confirmada, marcá-la como pendente, não como falsa.

## Entregáveis

1. `AUDITORIA-CRUZADA-DOSSIE-V001-V050.md`: método, resumo, tabela de 50 IDs e achados detalhados.
2. Matriz de divergências priorizada com impacto e destino de cada achado.
3. Lista de correções propostas, sem alterar os documentos originais nesta etapa.
4. Atualização do índice e do estado apenas para registrar a conclusão e apontar o relatório; não modificar classificações.
5. Commit publicado e SHA informado.

## Restrições

- Não pesquisar V051+ nem novas referências.
- Não iniciar arquitetura, protótipo ou implementação.
- Não reexecutar nem duplicar a tarefa de proveniência concluída, salvo consulta pontual necessária para resolver divergência documentada.
- Não alterar as 50 análises, o dossiê ou as classificações nesta etapa.
- Não afirmar que URLs, autoria, licenças ou métricas foram validadas além do que as evidências permitem.
- Não declarar aprovação do corpus.
- Ao concluir, parar e aguardar revisão.

## Critério de conclusão

A auditoria deve cobrir explicitamente os 50 IDs e apresentar contagem verificável. Uma auditoria completa pode concluir que existem lacunas; não é necessário produzir um resultado positivo. O objetivo é encontrar erros e delimitar o que ainda não está provado.
