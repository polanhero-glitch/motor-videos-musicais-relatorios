# Instrução à Muse — 3G-R6-R3: semântica de correção, reaprovação, autenticidade e ordenação de A

Data: 15/12/2026. Base: parecer independente da revisão do commit `edbcf7027bcfb9b341e837c6af681b256d24f15f`.

## Objetivo

Corrigir exclusivamente quatro ambiguidades residuais do ciclo de vida do evento A (R6-R3-A–D). Trabalho documental/sintético. Não iniciar 3G-R7.

## Trabalho obrigatório

### 1. Correção de metadado (R6-R3-A)
- Definir quais campos de A são metadados corrigíveis sem alterar M nem o significado do ato.
- Novo evento `correct` deve registrar, sem editar A1: campo corrigido, valor original conforme A1, valor corrigido, justificativa, evidência/proveniência da correção, autor/origem verificáveis, instante, escopo, hash e referência `supersedes_event_id`.
- Não permitir `correct` para mudar decisão literal/semântica, identidade ou autoria, origem, referência ao ato, escopo, `purpose` ou `manifest_hash`. Definir tratamento fail-closed desses casos: sem alteração do evento antigo; revogação quando aplicável e novo ato verificável para nova decisão.
- Atualizar SCN-A14 e adicionar variantes para correção de campo crítico e correção sem evidência.

### 2. Reaprovação após revogação (R6-R3-B)
- Definir como um novo ciclo de teste/aprovação é representado após `SYNC_CANCELLED`, sem criar estado de gate novo.
- Cobrir reaprovação do mesmo manifesto e cenário em que a alteração do conteúdo exige novo M.
- Definir se o novo evento é novo `record`, como se relaciona à cadeia anterior e como identificar inequivocamente o ciclo. Se um identificador adicional for necessário, justificar e documentar como contrato, sem alegar implementação.
- A revogação permanece eficaz para o ciclo revogado. Replay, duplicação, reordenação ou referência a evento antigo não reativa a aprovação.
- Se não for possível resolver sem decisão de produto de Angelo, documentar a pergunta exata e parar; não escolher em nome dele.

### 3. Critério verificável de autenticidade (R6-R3-C)
- Definir evidência mínima observável para origem/canal, referência ao ato explícito e identidade do emissor, preservando o hash e escopo exatos que foram apresentados.
- Distinguir `VERIFIED`, `UNVERIFIABLE` e `CONFLICTING` apenas se forem rótulos documentais de avaliação, não novos estados de gate. Se preferir outra taxonomia, explicitar.
- Nome de usuário, campo `autor`, texto declarativo ou referência não recuperável, isoladamente, não bastam.
- Sem evidência verificável: não gerar `SYNC_APPROVED`; solicitar confirmação explícita por canal cuja evidência possa ser preservada.
- Não inventar, instalar ou implementar autenticação; não alegar que o sistema já autentica.

### 4. Ordenação, duplicidade e colisão (R6-R3-D)
- Definir precedência determinística baseada na cadeia de eventos e referências válidas; timestamp com fuso é metadado temporal, não única autoridade de ordenação.
- Separar: mesmo ID/conteúdo idêntico (idempotência); mesmo ID/conteúdo divergente (colisão rejeitada); IDs diferentes para mesmo ato (duplicidade semântica a rejeitar/inconcluir); cadeia válida recebida fora de ordem (não aplicar até reconstrução íntegra).
- Nenhum evento conflitante ou incompleto pode alterar o efeito vigente.
- Adicionar cenários sintéticos positivos, negativos e inconclusivos.

## Entregáveis e parada

- Preservar os 89 IDs existentes e acrescentar novos IDs estáveis.
- Atualizar `MATRIZ-CENARIOS-CONFORMIDADE-3G-R6.md`, `ORACULOS-E-CRITERIOS-ACEITACAO-3G-R6.md`, `FECHAMENTO-FASE3G-R6-CONFORMIDADE-DOCUMENTAL.md`, README, `ESTADO-ATUAL-DO-PROJETO.md` e `PLANO-MESTRE-ROADMAP-QUALIDADE-PROFISSIONAL.md`.
- Conferir contagem, IDs, critérios, estados e referências cruzadas entre todos os documentos.
- Registrar claramente que são cenários/oráculos documentais, não testes executados nem garantias implementadas.
- Ao terminar, parar para revisão independente. Não iniciar 3G-R7 nem qualquer trabalho além desta correção.

## Proibições

Sem áudio/vídeo/preview/edit/medição nova, código, arquitetura, implementação, testes executados, instalação/download, contato, contratação, compartilhamento ou gasto. Cotação Opção B continua cancelada. Não modificar E4 humano REV2. REQ-SIN-06/G1/G2/G3 pendentes; precisão independente não demonstrada; N=4 conhecido/contaminado não é conjunto cego. A regra pré-edit continua obrigatória: antes de cada edit, enviar teste de sincronismo da gravação/edição/trecho/letra exatos e aguardar aprovação explícita de Angelo para aquele manifesto. Silêncio não aprova.
