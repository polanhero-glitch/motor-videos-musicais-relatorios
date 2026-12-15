# Proposta de próximo passo sem contratação — conformidade documental 3G-R6

Data: 15/12/2026. Estado: **PROPOSTA PARA DECISÃO DE ANGELO — NÃO INICIAR**.

## Por que este é o próximo passo recomendado

A Opção B foi cancelada. Não existe conjunto humano independente elegível nas referências atuais e não devemos chamar os quatro tempos já conhecidos de teste cego. Ainda assim, o trabalho de engenharia pode avançar sem contratar ninguém: transformar a especificação 3G-R5 em cenários de conformidade claros, sintéticos e auditáveis, antes de escolher arquitetura ou implementar.

Isso reduz o risco de implementar contratos ambíguos e mantém separada a validação da precisão musical, que continuará pendente.

## Escopo proposto

Preparar apenas uma matriz documental com casos positivos, negativos e inconclusivos para:

1. **Manifesto e aprovação:** manifesto imutável `M`; evento append-only `A`; `manifest_hash`; aprovação vinculada ao manifesto exato; revisão cria novo manifesto/evento.
2. **Mudança e invalidação:** alteração de áudio, letra, normalização, parâmetros, trecho ou derivação invalida as aprovações/preflights aplicáveis.
3. **Preflight:** distinção inequívoca entre `PREFLIGHT_PASS`, `PREFLIGHT_INCONCLUSIVE` e `PREFLIGHT_BLOCKED`; nenhum deles substitui `SYNC_APPROVED`.
4. **Censura à direita:** evidência positiva com suporte temporal válido até a borda; ausência de evidência, lacunas e conflito resultam em `unknown`, não em censura presumida.
5. **Incerteza temporal:** margem ausente, inválida, incompatível, não quantificável ou não calibrada não pode virar zero nem produzir `right_censored` aprovável.
6. **Exceção editorial:** `display_end` anterior ao limite fonético inferior exige registro editorial explícito e nunca libera sincronização aprovada ou render final.
7. **Render e pré-edit:** preview diagnóstico não é render final; `FINAL_EDIT_RENDER` depende da aprovação de sincronismo do manifesto exato e de gates independentes de direitos/visuais/publicação.

## Entregáveis documentais sugeridos

- `MATRIZ-CENARIOS-CONFORMIDADE-3G-R6.md` — IDs, pré-condições, dados sintéticos, resultado esperado e justificativa.
- `ORACULOS-E-CRITERIOS-ACEITACAO-3G-R6.md` — regras decisórias, estados e invariantes sem código.
- Atualizações do README, estado atual e Plano-mestre, preservando histórico.

## Exclusões explícitas

Sem arquitetura/framework, código, protótipo, implementação, execução ou teste automatizado; sem áudio, stem, música, vídeo, prévia, edit, instalação/download, anotadores, contratação, contato, envio de material, pagamento ou gasto. Não modificar E4 humano REV2. Não declarar REQ-SIN-06/G1/G2/G3 validados.

## Critério de encerramento

A Muse entregaria os documentos e pararia para revisão independente e decisão de Angelo. A aprovação documental não autorizaria automaticamente arquitetura, código, testes, execução de áudio ou validação humana.

## Decisão necessária

Angelo precisa autorizar explicitamente esta preparação documental antes de qualquer trabalho. Até lá, a cotação continua cancelada e a Muse permanece parada.