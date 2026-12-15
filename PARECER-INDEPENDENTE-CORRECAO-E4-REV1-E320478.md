# Parecer independente — correção documental E4 REV1 (commit e320478)

**Data:** 14/12/2026  
**Objeto:** revisão do pacote E4 REV1 e do checklist de prontidão publicados no commit `e32047868339c20d100e4159fdf2c79b89146b05`.  
**Escopo:** protocolo, plano do piloto, matriz de anotação, manifesto vazio, checklist, README e estado do projeto. Esta revisão não executa áudio, não valida ferramentas e não autoriza o piloto.

## Veredito

**APROVADO COM RESSALVAS para prontidão documental, exclusivamente.** As sete correções solicitadas na revisão anterior foram incorporadas de forma material e rastreável. O pacote está significativamente mais claro e preserva corretamente a separação entre preparação, piloto e avaliação. Ainda há pontos de operacionalização que devem ser resolvidos antes de considerar o protocolo pronto para anotação real.

A aprovação não significa que E4 foi executado, que existe corpus, que a referência humana está validada ou que G1 foi aprovado.

## Verificação dos sete achados anteriores

| Achado | Resultado | Observação |
|---|---|---|
| R1 — fronteiras fonéticas | Atendido | Início inclui ataque/aspiração audível; núcleo e cauda são submarcas; reverb separado; sobreposição permitida. |
| R2 — incerteza | Atendido com ressalva | `t_min/t_max` obrigatórios e confiança separada. Falta explicitar como A e B registram seus próprios `t_ponto` antes da adjudicação, sem confundir esses valores com o ponto final adjudicado. |
| R3 — adjudicação pré-registrada | Atendido | Procedimento fixado antes da anotação; preserva intervalos originais, proíbe média silenciosa e mudança retroativa. |
| R4 — amostragem | Atendido com ressalva | Há pisos, diversidade, racional, limite de concentração e regra de insuficiência. O plano deve tornar explícito que os pisos do piloto e da avaliação reservada não podem ser somados ou tratados como corpus já disponível; a avaliação reservada só será montada após a calibração, mantendo separação e sem reutilizar trechos do piloto. O corte de “mais de 1/3 ambíguo” precisa ser identificado como regra operacional provisória ou receber justificativa; não deve parecer um limiar estatístico validado. |
| R5 — papéis humanos | Atendido | Campos permanecem vazios até confirmação de Angelo; Muse corretamente excluída da anotação auditiva. |
| R6 — fases A–D | Atendido com ressalva | Ordem e parada após A instável estão claras. Falta um critério operacional mínimo de saída da Fase A: quais evidências tornam o esquema “operável/estável”, sem inventar agora limiar de sincronismo ou desempenho automático. |
| R7 — IDs persistentes | Atendido | ID não depende do timestamp; há mapeamento para recortes e regra para fusão/divisão e overrides. |

## Achados adicionais

### A1 — separar valores individuais e valor adjudicado

A matriz apresenta `t_min`, `t_max` e `t_ponto` por fronteira, mas não diferencia claramente os valores anotados independentemente por A e B do valor final adjudicado. Acrescentar campos/colunas separados, ou definir explicitamente que cada anotador entrega seu próprio intervalo e ponto; a adjudicação gera um registro final distinto. Não sobrescrever as marcações originais.

### A2 — tornar a saída da Fase A auditável

“Esquema instável” é uma boa regra de parada, mas precisa de uma lista curta de sinais observáveis: campos que anotadores não conseguem aplicar consistentemente; divergências sistemáticas causadas pela definição; categorias recorrentes sem decisão reproduzível; ou adjudicação que não consegue produzir referência defensável. Registrar evidência e decisão de parar/continuar. Não fixar limiar de erro automático nesta fase.

### A3 — amostragem e avaliação reservada

O racional dos pisos é aceitável como proposta de cobertura descritiva, não como poder estatístico. A redação deve deixar inequívoco que os pisos do conjunto reservado são uma necessidade futura e independente, não uma obrigação para iniciar o piloto, e que a falta de material autorizado deve ser reportada como lacuna, nunca compensada com repetição de trecho ou contagem duplicada. A regra de ambiguidade acima de 1/3 deve ser rotulada como gatilho operacional provisório sujeito a revisão antes da seleção, ou ter racional documentado.

### A4 — inconsistência antiga de G2 permanece

A matriz ainda diz que G2 exige “E3 executado, incluindo tracking ou sua refutação medida”. Isso não satisfaz a ressalva já registrada na revisão da Especificação Integrada: REQ-COM-04 é obrigatório; refutar uma rota de tracking não demonstra o requisito. G2 só pode passar com tracking demonstrado por uma rota tecnicamente válida, ou após Angelo alterar formalmente o requisito. A simples refutação de uma abordagem não fecha o requisito.

## Decisão D-01

A decisão de Angelo permanece representada corretamente: não há teto de tempo de prévia/render nem reprovação por demora isolada; continuam exigidos conclusão confiável, estabilidade, integridade e determinismo, com medições de recursos. Nenhuma correção de D-01 é necessária nesta rodada.

## Bloqueios e limites preservados

O checklist está correto ao exigir cumulativamente:
1. dois anotadores humanos independentes e um adjudicador confirmados por Angelo;
2. corpus/trechos autorizados e documentados por item;
3. autorização explícita e separada de Angelo para executar o piloto.

O manifesto permanece vazio. A aprovação documental não autoriza escuta, anotação, downloads, instalações, benchmarks, E3/E5, arquitetura, implementação ou declaração de G1/G2/G3.

## Conclusão e próximo passo

Muse deve fazer uma rodada documental curta para resolver A1–A3 e atualizar a redação de G2 conforme A4. Preservar todos os documentos originais e a REV1; publicar REV2/adenda, atualizar README e estado e parar para nova conferência. Não executar o piloto nem iniciar outra experiência.

Após essa correção, a etapa deixa de ser trabalho documental da Muse e passa a depender das decisões reais de Angelo sobre pessoas, corpus e autorização. Não criar mais rodadas editoriais sem achado concreto.
