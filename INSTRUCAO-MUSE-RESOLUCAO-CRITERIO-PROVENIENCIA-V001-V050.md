# Instrução à Muse — resolução dos achados críticos da auditoria V001–V050

**Status:** tarefa documental autorizada; executar após receber esta instrução.  
**Responsável:** Muse.  
**Escopo:** somente o dossiê e as 50 referências V001–V050 existentes.  
**Relatório-base:** `etapa-4-pesquisa-visual/etapa-vertical/AUDITORIA-CRUZADA-DOSSIE-V001-V050.md`.

## Objetivo

Resolver metodologicamente os cinco achados de alta gravidade da auditoria cruzada e tornar consistente a regra de classificação de proveniência **comprovado / indício** nos 50 registros. Não basta corrigir os cinco casos isoladamente: a regra deve ser explícita, operacional e aplicada uniformemente a V001–V050.

## Etapas obrigatórias

1. Ler integralmente a auditoria cruzada, o dossiê de proveniência, as 50 análises originais, as correções pós-auditoria e os documentos de índice/estado pertinentes.
2. Extrair os cinco achados de alta gravidade e localizar suas evidências exatas: V004, V005, V010, V024, V026 e V044, observando que alguns achados envolvem comparações entre mais de um ID. Não presumir que a lista de IDs equivale à lista de achados.
3. Propor uma definição precisa de **comprovado** e **indício**, especificando:
   - qual objeto está sendo classificado: autoria da edição, autoria/publicação do post ou proveniência geral;
   - quais evidências são suficientes e quais são apenas corroborativas;
   - como tratar publicação em conta oficial quando o editor não é identificado;
   - como tratar declaração de uso de IA quando o método, a autoria ou a contribuição humana não são demonstrados;
   - como tratar animação, filmagem, performance, música e assets de terceiros sem colapsar essas autorias numa única conclusão;
   - quando usar estado indeterminado/pendente, sem forçar uma classificação binária.
4. Testar a regra proposta contra os casos problemáticos e contra casos-controle de todos os lotes, incluindo exemplos de comprovado e indício. Se houver exceções, justificá-las com evidência específica, não com impressão.
5. Aplicar a mesma regra aos 50 IDs e produzir uma matriz completa com: ID, estado anterior, estado proposto, evidência que sustenta o estado, autoria separada por camada, lacunas e justificativa. Não alterar classificações verticais FORTE/FRACO por causa desta tarefa.
6. Recalcular todas as contagens e conferir que os 50 IDs aparecem exatamente uma vez. Separar contagem de autoria da edição, publicação/origem do post e licenças. Licença de reutilização deve continuar como categoria independente; não inferir licença de estado comprovado.
7. Responder a cada achado de alta gravidade com decisão, evidência, correção proposta e impacto. Registrar também os achados médios/baixos que dependam da nova regra.
8. Produzir uma proposta de correção do dossiê e dos documentos derivados. Não sobrescrever as análises originais nem aplicar alterações silenciosas. Manter diff/rastreabilidade entre valor anterior e proposta.
9. Atualizar índice e estado do projeto apenas para registrar a conclusão desta etapa e suas pendências; não declarar corpus aprovado.

## Entregáveis

- `RESOLUCAO-CRITERIO-PROVENIENCIA-V001-V050.md`: definição normativa, análise dos cinco achados de alta gravidade, testes com casos-controle, matriz 50/50, contagens e limitações.
- Proposta de correção do dossiê, com alterações rastreadas por ID e campo (pode estar no mesmo relatório ou em arquivo separado).
- Atualização do índice e de `ESTADO-ATUAL-DO-PROJETO.md`, apontando os entregáveis e o que permanece pendente.
- Commit publicado, com SHA informado.

## Restrições

- Não pesquisar V051+ nem adicionar referências.
- Não iniciar C001–C150, arquitetura, protótipo ou implementação.
- Não alterar as 50 análises originais nesta etapa.
- Não declarar autoria, licença, concepção vertical nativa ou direito de reutilização sem evidência.
- Não confundir conta oficial/publicação legítima com autoria comprovada da edição.
- Não resolver divergências apenas mudando a definição para acomodar classificações existentes; a regra deve ser justificada e aplicada igualmente aos 50 casos.
- Não ocultar incerteza: usar indeterminado/pendente quando a evidência não sustentar conclusão.
- Não declarar aprovação do corpus ou dos gates.
- Ao concluir, parar para revisão independente; não iniciar a etapa seguinte por conta própria.

## Critério de conclusão

A tarefa só estará concluída quando houver uma regra única, justificável e aplicada aos 50 IDs; os cinco achados de alta gravidade tiverem respostas explícitas; a matriz e as contagens forem reproduzíveis; e todas as mudanças propostas estiverem rastreadas. Se a documentação não permitir decidir algum caso, registrar a pendência e a evidência necessária, sem inventar certeza.
