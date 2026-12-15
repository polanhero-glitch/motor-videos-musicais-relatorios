# Parecer independente — revisão da Fase 3F e próximo passo Fase 3G

Data: 2026-12-15  
Commit revisado: 5c0b8b803d76b5ee0e083d2ab33ba6658326b969

## 1. Veredito

**Fase 3F aprovada com ressalvas leves.** O protocolo formaliza corretamente a regra permanente de Angelo: toda edit depende de aprovação explícita, específica e versionada do teste de sincronia com áudio da música/gravação/trecho exatos. Silêncio não aprova; alterações materiais invalidam a aprovação; aprovação de sincronia não concede direitos de publicação nem aprovação visual.

O documento separa corretamente três coisas que não podem ser confundidas: aprovação perceptiva do método por Angelo em três vozes; validação científica/estatística geral; e aprovação dos gates formais. Apenas a primeira ocorreu. REQ-SIN-06 e G1/G2/G3 continuam pendentes.

## 2. Achados

### Aprovados

- C1 corrige o status histórico da Fase 3E sem apagar o documento original.
- C2 declara com clareza que a trava fail-closed ainda não existe como código testado e que os pilotos usaram checklist manual.
- C3 impede que score CTC ou divergência mixagem×stem sejam tratados como verdade, veredito de acurácia ou seleção automática da fonte correta.
- A máquina de estados pré-edit impede iniciar a edit antes de aprovação explícita vinculada ao artefato exato.
- O pacote pré-edit inclui identidade da gravação, recorte, áudio, letra/repetições, tempos, incertezas, curadoria e versão/hash.
- Os limites de direitos, privacidade e separação entre aprovação de sincronia, visual e publicação estão corretamente preservados.

### Ressalvas leves / melhorias necessárias

**R1 — Estado atual desatualizado.** O arquivo ESTADO-ATUAL-DO-PROJETO.md ainda se identifica como atualizado em 14/12 e conserva blocos históricos que, isoladamente, parecem descrever a situação atual antes dos pilotos posteriores. A Fase 3F não está errada por isso, mas a fonte de continuidade precisa de um snapshot vigente e de uma regra explícita de precedência cronológica.

**R2 — Contrato ainda documental e manual.** A máquina de estados e o checklist são regras operacionais, não bloqueios automáticos do render. A próxima especificação deve preservar essa distinção e definir como comprovar futuramente que um bloqueio real impede a edição/renderização sem aprovação.

**R3 — Palavra aprovada não equivale a sílaba validada.** Os testes e a aprovação perceptiva em três vozes sustentam utilidade qualitativa de sincronização assistida de palavras. Não demonstram fronteiras fonéticas de sílabas, alinhamento universal, precisão estatística ou REQ-SIN-06 completo. A especificação deve manter palavra e sílaba como unidades distintas e impedir que agrupamentos ortográficos sejam apresentados como medição acústica silábica.

**R4 — Integridade da aprovação.** A identidade do teste precisa cobrir não só o hash do vídeo/artefato, mas também os insumos que alteram a sincronia: arquivo/edição de áudio, recorte, letra normalizada e ocorrências, parâmetros/modelos e versão do procedimento. A aprovação deve apontar para um manifesto imutável desses elementos; qualquer alteração relevante cria nova versão pendente.

## 3. Próximo passo recomendado: Fase 3G

Recomendo uma etapa exclusivamente documental para converter o método aprovado e a regra pré-edit em uma **especificação de engenharia implementável, independente de tecnologia**.

A Fase 3G deverá definir:

1. contrato de dados por evento e ocorrência, incluindo IDs estáveis, palavra, unidade silábica apenas quando realmente anotada, início/fim, base temporal, incerteza, censura, origem e proveniência;
2. identidade imutável do pacote de teste e manifesto de insumos;
3. fluxo conceitual de alinhamento: letra/repetições verificadas, baseline CTC, vistas mixagem/stem, candidatos acústicos auxiliares, resolução explícita de conflitos e curadoria humana versionada;
4. separação entre proposta automática, decisão manual, evento aprovado e evento inconclusivo;
5. máquina de estados pré-edit e condições de invalidação da aprovação;
6. invariantes de integridade textual, ocorrência, tempo, bordas, não sobreposição de exibição e preservação de baseline;
7. interfaces conceituais entre sincronização, timeline, texto shaped e render, sem escolher framework ou arquitetura;
8. catálogo de falhas e respostas fail-closed;
9. plano de testes unitários, integração, regressão e auditoria que provaria futuramente os contratos;
10. matriz requisito→contrato→evidência→teste→limitação.

Não converter tolerâncias candidatas em critérios aprovados. Não afirmar que o sistema detecta sílabas fonéticas enquanto isso não for demonstrado. Não usar concordância mixagem×stem como ground truth.

## 4. Limites da Fase 3G

Permitido: leitura documental e inspeção de código já versionado sem execução, para rastrear interfaces e contratos existentes; redação de especificação, diagramas, tabelas, schemas ilustrativos e plano de testes; atualização do README e do estado.

Não permitido nesta etapa: escolher arquitetura/framework, criar protótipo, escrever ou executar código, implementar a trava, abrir/processar/baixar áudio, gerar stem, instalar/atualizar dependências ou modelos, executar teste acústico, ampliar corpus, criar vídeo ou edit, contatar/contratar anotadores, gastar, alterar E4 humano REV2 ou declarar REQ-SIN-06/G1/G2/G3 aprovados.

Nenhuma nova música, teste ou edit está autorizada por este parecer. A regra pré-edit permanente continua valendo para qualquer futura edit solicitada.

## 5. Decisão

**Aprovar a Fase 3F com as ressalvas R1–R4 e autorizar somente a Fase 3G documental**, nos limites acima. Ao publicar especificação, matriz de rastreabilidade, README e estado atualizado, Muse deve parar para nova revisão independente e decisão de Angelo.

Fontes examinadas: commit 5c0b8b8; FASE3F-PROTOCOLO-PRE-EDIT-APROVACAO-SINCRONIA-REQ-SIN-06.md; ESTADO-ATUAL-DO-PROJETO.md; PLANO-MESTRE-ROADMAP-QUALIDADE-PROFISSIONAL.md; MATRIZ-REQUISITOS-RASTREABILIDADE.md; MATRIZ-VALIDACAO-E-GATES.md; ESPECIFICACAO-INTEGRADA-V1.md.
