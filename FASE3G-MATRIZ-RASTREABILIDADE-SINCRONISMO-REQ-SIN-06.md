# Fase 3G — Matriz de rastreabilidade do sincronismo (REQ-SIN-06)

Data: 2026-12-15. Documento exclusivamente documental; nenhum teste foi executado nesta fase. Relaciona cada requisito ao contrato da [especificação de engenharia](FASE3G-ESPECIFICACAO-ENGENHARIA-SINCRONISMO-REQ-SIN-06.md), à evidência existente e seu limite, ao teste futuro necessário, ao estado e à decisão ainda necessária de Angelo.

Estados: **demonstrado no escopo** (evidência perceptiva/operacional no escopo citado), **parcial**, **hipótese**, **não testado**, **pendente**.

| # | Requisito | Contrato | Evidência existente e limite | Teste futuro necessário | Estado | Decisão de Angelo |
|---|---|---|---|---|---|---|
| R1 | Ocorrência como unidade, repetições distintas | §2.1, §2.2 | Segundo trecho Jorge Ben: omissão da repetição causou deriva; correção com 45 ocorrências julgada “muito bom”. Um recorte, avaliador não cego | Unitário: repetições não fundem; integração: letra sem repetição bloqueia | Demonstrado no escopo | Nenhuma |
| R2 | Cobertura total do canto no recorte, com guardas | §2.2, §4 etapa 3, §6 | “Único” (Chico) esticado por letra que terminava antes do canto; correção julgada “perfeito” | Integração: letra curta demais bloqueia; borda com guarda e censura | Demonstrado no escopo | Nenhuma |
| R3 | Palavra como unidade suportada; sílaba só anotada | §2.2, §2.5 | Aprovação em três vozes é de palavra; sílabas nunca medidas foneticamente | Anotação fonética própria + validação separada, se um dia autorizada | Parcial (palavra); sílaba não testado | Autorizar ou não frente silábica futura |
| R4 | Fronteiras tipadas sem colapsar timestamp | §2.3 | Ataque, núcleo, continuidade e fim tratados separadamente nos testes aprovados; reverb nem sempre distinguível | Casos com melisma/reverb/backing e referência independente | Parcial | Nenhuma |
| R5 | Conversão tempo/amostra/frame rastreável | §2.3, §6 | Conversões registradas nos pilotos; grade real ~10 ms e janela ~93 ms auditadas na Fase 3B | Unitário ida-e-volta com offset/padding/fps declarados | Parcial | Nenhuma |
| R6 | Baseline imutável + curadoria versionada | §2.4, §7.2; adendo 3G-R1 R6 | Observação: automático e manual separados nos fechamentos; curadoria registrada no piloto Chico. Isso **não** prova imutabilidade/versionamento implementados | Integração: curadoria não muta baseline; auditoria reconstrói vigente | Contrato especificado; garantia não implementada | Nenhuma |
| R7 | Proveniência de todo valor, incl. texto e derivados | §2.4, §6; adendo 3G-R1 R4 | Origens declaradas nos relatórios; texto/derivados só formalizados na 3G-R1 | Unitário: valor sem origem rejeitado; derivado sem entradas/regra rejeitado | Contrato especificado; garantia não implementada | Nenhuma |
| R8 | Score como compatibilidade, não verdade | §2.6 | Fases 3D/3E corrigiram semântica; limiar −5 rebaixado a sinal de revisão | Calibração contra referência independente, se validação for autorizada | Parcial | Tolerâncias futuras, se houver validação |
| R9 | Divergência mix×stem como sinal de revisão | §2.6, §4 etapa 7 | Trava sinalizou “a flor” e piloto Chico; concordância ≤0,08 s não é erro real | Conflito registrado sem escolha automática; métricas contra referência | Demonstrado no escopo como sinal | Nenhuma |
| R10 | Refino de ataque restrito à janela CTC | §4 | v2 Jorge Ben: começo atrasado corrigido, julgado “MUITO bom” | Regressão fricativa/consoante fraca com referência | Parcial | Nenhuma |
| R11 | Fim prolongado por continuidade vozeada limitada | §4 | “Chuva” até 5,62 s e “paraaaaaaaar” recuperados; Gal sem correção manual | Melisma/rubato/backing/reverb por estrato | Parcial | Nenhuma |
| R12 | Invariante `display_end <= next_start` + três grandezas terminais independentes: `terminal_boundary` (teto por guarda/fim do recorte), `phonetic_end`/`phonetic_end_lower_bound` com estados `observed`/`right_censored`/`unknown`, e `display_end` (fim visual derivado/curado, nunca cópia automática do teto) | §2.3, §6; adendos 3G-R1 R3, 3G-R2 (R7) e 3G-R3 (R8–R9) | Observação: zero sobreposições no recorte Gal; correção do “único”. Não é teste geral do invariante nem medição de censura à direita | Unitário/integração futuros: guarda; fim observado com silêncio/cauda; voz ativa até a borda (`right_censored` com limite inferior observado); cortada sem evidência (`unknown`, sem limite fabricado); curadoria `display_end = terminal_boundary` sinalizada; `display_end` antes do limite inferior; legenda não prova atividade; transições de estado com novo manifesto; ocorrência única; canto posterior sem guarda | Contrato especificado; garantia não implementada; nenhum teste automatizado executado | Nenhuma |
| R13 | Manifesto imutável `M` + evento de aprovação externo `A` | §3; adendo 3G-R1 R1 | Hashes/versões registrados nos fechamentos; circularidade da §3 original corrigida na 3G-R1 | Mutação de insumo muda `hash(M)`; `A` com `manifest_hash` divergente invalida | Contrato especificado; garantia não implementada | Nenhuma |
| R14 | Gate pré-edit por estados + preflight independente | §5; adendo 3G-R1 R2, R5 | Regra permanente de Angelo formalizada na Fase 3F; operação manual; prévia diagnóstica separada do render final na 3G-R1 | Integração: `FINAL_EDIT_RENDER` bloqueado fora de `SYNC_APPROVED` exato; `DIAGNOSTIC_PREVIEW` permitido antes; preflight bloqueado não enviável | Parcial (manual); garantia não implementada | Nenhuma; regra já decidida por Angelo |
| R15 | Trava automática fail-closed em código | §5, §6, §8 | Não implementada; pilotos usaram checklist manual (Fase 3F C2) | Implementação + testes de bloqueio real, só com autorização própria | Não testado | Autorizar implementação futura ou não |
| R16 | Interfaces sincronização/timeline/tipografia/render | §7 | Shaping/clusters demonstrados no Experimento 2; integração com timeline não implementada | Contratos testados sem presumir sílaba→clusters | Hipótese especificada | Arquitetura só em fase própria |
| R17 | Falha de evidência = inconclusivo/bloqueado | §6 | Inconclusivo usado em vez de render silencioso nos testes | Negativos: score ausente, sem pareamento, sem escopo, hash divergente | Parcial | Nenhuma |
| R18 | Métricas sem tolerância inventada | §8.3 | ±100/±80 ms são propostas históricas não aprovadas | Referência independente/cega com N, P90/P95, cobertura, estratos | Pendente | Autorizar validação, anotadores, corpus e gastos, se quiser |
| R19 | Separação sincronia/licença/visual/publicação | §1, §5 | Preservada na Fase 3F e nos fechamentos | Auditoria documental e de fluxo por edit | Demonstrado no escopo documental | Por edit, nos gates próprios |
| R20 | REQ-SIN-06/G1/G2/G3 formais | §0, §9 | Aprovação perceptiva em três vozes não os aprova | Validação formal desenhada e autorizada | Pendente | Decisão de Angelo após revisão |

## Leitura da matriz

- O que Angelo aprovou sustenta utilidade prática do método assistido de palavras e a regra pré-edit. Não sustenta sílaba fonética, acurácia estatística, trava automática ou gates formais.
- Nenhum requisito acima autoriza, por si só, código, arquitetura, novo teste, nova música, edit, corpus, anotadores ou gastos.
- Próximo passo: revisão independente desta matriz e da especificação; depois, decisão de Angelo.


## Revisão 3G-R1 — observação, contrato, teste e garantia (15/12/2026)

Adendo corretivo: [FASE3G-R1-CORRECOES-ENGENHARIA-SINCRONISMO-REQ-SIN-06.md](FASE3G-R1-CORRECOES-ENGENHARIA-SINCRONISMO-REQ-SIN-06.md), que prevalece sobre a especificação histórica onde divergirem. Para **todas** as linhas acima vale a separação:

- **Observação qualitativa**: o que foi visto nos pilotos aprovados por Angelo (três vozes, recortes específicos, avaliador não cego, sem referência independente). Sustenta utilidade prática do método assistido de palavras; não sustenta acurácia estatística nem comportamento geral.
- **Contrato especificado**: o que a Fase 3G + adendo 3G-R1 exigem documentalmente (manifesto `M` sem circularidade e evento `A` externo; `DIAGNOSTIC_PREVIEW` ≠ `FINAL_EDIT_RENDER`; `terminal_boundary`; proveniência de texto/derivados; preflight `PASS`/`BLOCKED`/`INCONCLUSIVE` sem aprovação automática).
- **Teste automatizado executado**: nenhum, até aqui, para os contratos de engenharia desta matriz. Os testes citados são futuros e exigem autorização própria.
- **Garantia implementada**: nenhuma. Trava, gate, manifesto e render seguem manuais/documentais; nenhuma linha desta matriz afirma bloqueio automático em código.

Correções pontuais: R6 e R12 rebaixados de “demonstrado” para contrato especificado sem garantia implementada; R7, R13 e R14 atualizados com as definições da 3G-R1. Histórico anterior preservado acima. REQ-SIN-06/G1/G2/G3 pendentes; parado para revisão independente.

## Revisão 3G-R2 — fronteira terminal sem duração visual automática (15/12/2026)

Adendo corretivo: [FASE3G-R2-FRONTEIRA-TERMINAL-SINCRONISMO-REQ-SIN-06.md](FASE3G-R2-FRONTEIRA-TERMINAL-SINCRONISMO-REQ-SIN-06.md), que prevalece sobre a Fase 3G e o adendo 3G-R1 onde divergirem, em especial sobre o item R3 do 3G-R1. Histórico anterior preservado acima.

- **R12 atualizado**: a invariante passa a distinguir `terminal_boundary` (teto imposto por guarda ou fim do recorte), `phonetic_end` (fim vocal observado, ou `null` censurado/desconhecido) e `display_end` (fim visual derivado por regra versionada ou curadoria explícita, com proveniência própria). É proibida a atribuição automática `display_end = terminal_boundary` por censura, ausência de guarda ou fim do recorte; silêncio/cauda instrumental nunca prolongam a palavra por inferência; *hold* após o fim fonético só declarado. Sem base defensável, `display_end` é `null` e o preflight fica `PREFLIGHT_INCONCLUSIVE` (curadoria sinalizada) ou `PREFLIGHT_BLOCKED` (canto posterior sem guarda, violação, censura apresentada como medição), com critérios de reentrada e novo manifesto. Prévia diagnóstica com censura exige sinalização visual inequívoca de que o fim fonético não foi medido.
- **Observação qualitativa**: correção do “único” e fechamento sem sobreposições no recorte Gal sustentam a necessidade da distinção; não provam comportamento geral.
- **Contrato especificado**: Fase 3G + 3G-R1 + 3G-R2, incluindo regra por caso (guarda; fim observado; silêncio/cauda; palavra cortada; canto posterior sem guarda; ocorrência única; fim desconhecido com duração visual curada) e casos de teste futuros documentais.
- **Teste automatizado executado**: nenhum, para estes contratos. Os casos da R7.5 são futuros e exigem autorização própria.
- **Garantia implementada**: nenhuma. Trava, preflight e gate seguem manuais/documentais.

REQ-SIN-06/G1/G2/G3 pendentes; E4 humano REV2 inalterado; parado para revisão independente.

## Revisão 3G-R3 — censura à direita e linha R12 corrigida (15/12/2026)

Adendo corretivo: [FASE3G-R3-CENSURA-DIREITA-SINCRONISMO-REQ-SIN-06.md](FASE3G-R3-CENSURA-DIREITA-SINCRONISMO-REQ-SIN-06.md), que prevalece sobre a Fase 3G, o 3G-R1 e o 3G-R2 onde divergirem, em especial sobre o estado genérico `censored` do 3G-R2. Histórico anterior preservado acima.

- **R8 fechada documentalmente**: o fim fonético tem três estados mutuamente exclusivos — `observed` (valor pontual com origem/timebase/incerteza), `right_censored` (voz observada ativa até a borda; `phonetic_end` nulo e `phonetic_end_lower_bound` obrigatório com origem/timebase/incerteza/evidência, provando apenas atividade até o limite observado) e `unknown` (sem evidência de atividade na borda; nenhum limite inferior fabricado). A legenda/`display_end` nunca comprova atividade vocal. `terminal_boundary`, fim fonético e `display_end` seguem independentes; igualdade `display_end = terminal_boundary` só como curadoria explícita, justificada e sinalizada visualmente de forma persistente.
- **R9 fechada documentalmente**: a própria linha normativa R12 da tabela principal foi reescrita acima (três grandezas e estados de censura, referências 3G-R2/3G-R3, casos de teste futuros atualizados, "contrato especificado; garantia não implementada" e "nenhum teste automatizado executado"). Linha antiga preservada apenas como histórico, sem valor normativo: *"| R12 | Invariante `display_end <= next_start` + `terminal_boundary` | §2.3, §6; adendo 3G-R1 R3 | Observação: zero sobreposições no recorte Gal; correção do “único”. Não é teste geral do invariante | Unitário: guarda, sem guarda, última censurada, ocorrência única, canto posterior sem guarda | Contrato especificado (fronteira terminal definida na 3G-R1); garantia não implementada | Nenhuma |"*.
- **Contrato especificado**: Fase 3G + 3G-R1 + 3G-R2 + 3G-R3, incluindo regra por caso (fim observado; voz ativa na borda; cortada sem evidência; silêncio/cauda pós-vocal; fim desconhecido com curadoria; canto posterior sem guarda; ocorrência única), preflight `PREFLIGHT_INCONCLUSIVE`/`PREFLIGHT_BLOCKED`, prévia diagnóstica sinalizada e casos de teste futuros documentais.
- **Teste automatizado executado**: nenhum, para estes contratos.
- **Garantia implementada**: nenhuma. Trava, preflight e gate seguem manuais/documentais.

REQ-SIN-06/G1/G2/G3 pendentes; E4 humano REV2 inalterado; parado para revisão independente.
