# Instrução à Muse — correção documental 3G-R6-R2

Data: 15/12/2026. Base revisada: `2ef4bf684b7be5e1ffc647f4ac9904c6547ca116`. Parecer: [PARECER-INDEPENDENTE-REVISAO-3G-R6-R1-E-INSTRUCAO-R6-R2.md](PARECER-INDEPENDENTE-REVISAO-3G-R6-R1-E-INSTRUCAO-R6-R2.md).

## Escopo autorizado

Correção exclusivamente documental dentro da Fase 3G-R6, limitada aos três achados R6-R2-C1/C2/C3. Não é autorização para iniciar 3G-R7 ou qualquer arquitetura, implementação, código, execução, nova medição ou produção audiovisual.

## Entregáveis e regras

1. **Ciclo de vida de A (C1):**
   - Separar o propósito da decisão (`sync_approval`, `presentation_acceptance`, `editorial_decision`) da operação do evento (registro inicial, correção/supersessão, revogação).
   - Definir identificador único do evento e referência ao evento supersedido/anterior; preservar A1 e registrar correções/revogações como novos eventos append-only.
   - Definir sem ambiguidade o efeito da revogação de uma aprovação de sincronismo sobre o gate usando somente estados canônicos existentes. Não criar estado novo. Se `SYNC_CANCELLED` ou outro estado existente não representar adequadamente a situação, registrar a questão para Angelo e não fechar esse ponto por suposição.
   - Diferenciar correção de metadado de A de mudança de conteúdo/resultado de M. Se mudar M, novo manifesto, novo preflight e nova aprovação; A antigo continua histórico e não aprova M2.
   - Incluir cenários sintéticos: revogação antes do render; revogação depois do render; correção de metadados sem mudar M; correção que muda M; evento duplicado/fora de ordem; referência inexistente; tentativa de revogar evento que não é aprovação de sincronismo.
   - Não atribuir efeito retroativo a render passado nem tratar revogação como apagamento do evento histórico.

2. **Autenticidade/proveniência da decisão (C2):**
   - O campo textual `autor` sozinho não basta. Especificar origem/canal da decisão, referência verificável ao ato explícito do usuário autorizado, identidade do emissor segundo evidência disponível, instante com fuso, decisão literal e vínculo ao hash exato do manifesto/artefato enviado.
   - Se não houver evidência verificável de autoria/origem, não gerar `SYNC_APPROVED`; manter gate não aprovado e solicitar confirmação explícita.
   - Não inventar mecanismos de autenticação, serviços ou infraestrutura; descrever o requisito de evidência e marcar como não implementado.

3. **Auditoria de tentativas de mutação (C3):**
   - SCN-A10 deve dizer que a tentativa de editar/apagar A1 é rejeitada e que A1 permanece intacto.
   - Se disser que a tentativa é registrada, identificar trilha separada de auditoria/incidente, também append-only, sem anexar o incidente dentro de A1. Se não especificar trilha separada, retirar a alegação de registro da tentativa; a preservação de A1 e rejeição são o mínimo normativo.

## Atualizações

- Atualizar `MATRIZ-CENARIOS-CONFORMIDADE-3G-R6.md`, mantendo todos os IDs existentes e acrescentando IDs novos.
- Atualizar `ORACULOS-E-CRITERIOS-ACEITACAO-3G-R6.md` com o contrato e a precedência.
- Atualizar `FECHAMENTO-FASE3G-R6-CONFORMIDADE-DOCUMENTAL.md` com cobertura, número final de cenários, lacunas que dependem de Angelo e declaração de que nada foi executado.
- Atualizar README, Estado atual e Plano-mestre sem apagar o histórico e sem sugerir que REQ-SIN-06/G1/G2/G3 foram aprovados.

## Critérios de aceite

- Propósito e operação do evento são campos semânticos distintos e não conflitantes.
- Correção/revogação sempre cria evento novo, referenciado e append-only; nenhum histórico é reescrito.
- Revogação de sync approval tem efeito explícito sobre o gate e bloqueio futuro; não apaga render histórico. Se os estados existentes não bastarem, a lacuna é apresentada a Angelo sem inventar estado.
- Qualquer mudança em M invalida A/preflight anteriores para o novo manifesto.
- Evento sem proveniência verificável da origem/autoria não gera `SYNC_APPROVED`.
- A tentativa de mutação nunca altera A1; qualquer trilha de incidente é externa e separada.
- Cenários e oráculos concordam em IDs, estados e critérios; nenhum falso PASS.

## Proibições e parada

Somente documentação e tokens/coordenadas sintéticos. Não abrir, ouvir, extrair, copiar, transcodificar ou processar áudio; não criar preview, vídeo ou edit; não medir; não baixar/instalar; não executar testes automatizados; não escrever código; não escolher arquitetura; não contatar, contratar, compartilhar material ou gastar. Não alterar E4 humano REV2.

A regra pré-edit continua obrigatória: antes de toda edit, enviar o teste de sincronismo do áudio/gravação/edição/trecho/letra exatos e aguardar aprovação explícita de Angelo para aquele manifesto. Silêncio não aprova.

Ao concluir, atualizar e verificar todos os arquivos remotos e commits; depois parar para revisão independente. **Não iniciar 3G-R7 nem qualquer etapa posterior sem nova decisão explícita de Angelo.**
