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
| R6 | Baseline imutável + curadoria versionada | §2.4, §7.2 | Automático e manual separados nos fechamentos; curadoria registrada no piloto Chico | Integração: curadoria não muta baseline; auditoria reconstrói vigente | Demonstrado no escopo documental | Nenhuma |
| R7 | Proveniência de todo valor | §2.4, §6 | Origens declaradas nos relatórios; reconstruções não reproduzidas declaradas na Fase 3E | Unitário: valor sem origem rejeitado | Parcial | Nenhuma |
| R8 | Score como compatibilidade, não verdade | §2.6 | Fases 3D/3E corrigiram semântica; limiar −5 rebaixado a sinal de revisão | Calibração contra referência independente, se validação for autorizada | Parcial | Tolerâncias futuras, se houver validação |
| R9 | Divergência mix×stem como sinal de revisão | §2.6, §4 etapa 7 | Trava sinalizou “a flor” e piloto Chico; concordância ≤0,08 s não é erro real | Conflito registrado sem escolha automática; métricas contra referência | Demonstrado no escopo como sinal | Nenhuma |
| R10 | Refino de ataque restrito à janela CTC | §4 | v2 Jorge Ben: começo atrasado corrigido, julgado “MUITO bom” | Regressão fricativa/consoante fraca com referência | Parcial | Nenhuma |
| R11 | Fim prolongado por continuidade vozeada limitada | §4 | “Chuva” até 5,62 s e “paraaaaaaaar” recuperados; Gal sem correção manual | Melisma/rubato/backing/reverb por estrato | Parcial | Nenhuma |
| R12 | Invariante `display_end <= next_start` | §2.3, §6 | Zero sobreposições no teste Gal; correção do “único” | Unitário incluindo última exibida, guarda e censura | Demonstrado no escopo | Nenhuma |
| R13 | Manifesto imutável do teste aprovado | §3 | Hashes/versões registrados nos fechamentos; manifesto completo ainda é contrato, não sistema | Mutação de insumo muda hash e invalida aprovação | Hipótese especificada | Nenhuma |
| R14 | Gate pré-edit por estados, silêncio não aprova | §5 | Regra permanente de Angelo formalizada na Fase 3F; operação manual | Integração: edit bloqueada fora de `SYNC_APPROVED` exato | Parcial (manual) | Nenhuma; regra já decidida por Angelo |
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
