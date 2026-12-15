# Instrução à Muse — correções documentais 3G-R6-R1

Data: 15/12/2026. Base: commit Muse `d5e9797af6d95707463c07de50fe8122a6a015e2`. Parecer: [PARECER-INDEPENDENTE-REVISAO-FASE3G-R6-E-INSTRUCAO-R6-R1.md](PARECER-INDEPENDENTE-REVISAO-FASE3G-R6-E-INSTRUCAO-R6-R1.md).

## Autorização e escopo

Esta instrução autoriza somente uma correção documental pontual da Fase 3G-R6, para fechar R6-C1, R6-C2 e R6-C3 do parecer. Não é autorização para iniciar 3G-R7 nem qualquer arquitetura, implementação, código ou execução.

## Entregáveis

1. Atualizar `MATRIZ-CENARIOS-CONFORMIDADE-3G-R6.md`:
   - completar SCN-A01 com todos os campos obrigatórios de A definidos em 3G-R1;
   - adicionar cenários para campo obrigatório ausente, A append-only/imutável e tentativa de mutação/reutilização;
   - adicionar cenários para os tipos de decisão e proibir que aceite editorial/apresentação gere `SYNC_APPROVED`;
   - explicitar os casos de limite da última ocorrência conforme 3G-R1 R3: guarda, fim do recorte sem canto posterior e canto posterior sem guarda;
   - manter IDs estáveis existentes; novos cenários recebem IDs novos, sem renumerar nem apagar histórico.
2. Atualizar `ORACULOS-E-CRITERIOS-ACEITACAO-3G-R6.md`:
   - declarar o esquema mínimo do evento A: decisão/feedback literal, autor, instante com fuso/timezone, escopo, `manifest_hash` e tipo/propósito da decisão;
   - declarar append-only: não editar nem excluir evento; correção/revogação, se aplicável, é novo evento vinculado ao anterior;
   - declarar que apenas aprovação explícita de sincronismo, sobre manifesto exato elegível e com preflight compatível, pode gerar `SYNC_APPROVED`; aceite de apresentação e decisão editorial não mudam preflight, não geram esse gate e não liberam `FINAL_EDIT_RENDER`;
   - formalizar o limite de exibição: ocorrência com sucessora usa `next_start`; última ocorrência usa `terminal_boundary` válido conforme 3G-R1 R3; não copiar teto automaticamente para `display_end` ou `phonetic_end`.
3. Atualizar `FECHAMENTO-FASE3G-R6-CONFORMIDADE-DOCUMENTAL.md` com os três achados, suas resoluções, cobertura revisada e número final de cenários.
4. Atualizar README, estado atual e Plano-mestre, sem sobrescrever o histórico e sem sugerir aprovação de REQ-SIN-06/G1/G2/G3.

## Critérios de aceite

- A sem os campos obrigatórios nunca é válido para `SYNC_APPROVED`.
- A não pode ser alterado nem apagado; correções são novos eventos e preservam a trilha.
- Decisão editorial/aceite de apresentação é tipada e escopada, mas nunca produz `SYNC_APPROVED`.
- Para última ocorrência, `terminal_boundary` é obrigatório e sua origem segue exatamente 3G-R1 R3; não há `next_start` implícito.
- Guarda, ausência de canto posterior e canto posterior sem guarda têm resultados explícitos e não contraditórios.
- Matriz, oráculos e fechamento concordam em IDs, estados e critérios; cenários antigos preservados.

## Proibições e parada

Somente dados sintéticos e edição documental. Não abrir, reproduzir, extrair, copiar, transcodificar ou processar áudio; não criar preview/vídeo/edit; não medir; não baixar/instalar; não executar testes automatizados; não escrever código; não escolher arquitetura; não contratar, contatar, compartilhar material ou gastar. Não alterar E4 humano REV2.

A regra permanente pré-edit permanece inalterada: antes de cada edit, enviar teste de sincronismo do áudio/gravação/edição/trecho/letra exatos e aguardar aprovação explícita de Angelo para aquele manifesto. Silêncio não aprova.

Ao terminar, atualizar documentação, verificar os arquivos remotos e commits, e parar para revisão independente. **Não iniciar 3G-R7 nem qualquer etapa seguinte sem nova decisão explícita de Angelo.**
