# Matriz de anotação humana E4 (revisão 1)

**Estado:** esquema revisado para nova revisão independente. Nenhuma anotação real foi feita. Substitui para uso futuro a [matriz original](MATRIZ-ANOTACAO-HUMANA-E4.md), preservada como evidência. Convenções: [protocolo REV1](PROTOCOLO-E4-SINCRONIZACAO-MUSICAL-REV1.md) §§3–6.

## 1. Regras de preenchimento

- Uma linha por ocorrência (palavra cantada), sub-linha por sílaba cantada; repetições são ocorrências distintas.
- Tempos em segundos da origem do recorte; frame derivado, nunca verdade primária. Escuta no mix; forma de onda só como apoio.
- **Toda fronteira tem `t_min`/`t_max` obrigatórios**; `t_ponto` derivado pela regra do protocolo REV1 §4; `confiança` qualitativa opcional em campo separado. Não forçar timestamp exato em áudio ambíguo.
- Fronteira pela convenção REV1 §3: início primário inclui ataque consonantal/aspiração audível; submarcas `ataque`/`núcleo`/`cauda` registradas quando discerníveis; reverb após a fonação em campo próprio; sobreposições permitidas entre camadas e vizinhas.
- A e B preenchem cópias separadas, sem acesso um ao outro nem a automação. Adjudicação só depois, pelo procedimento pré-registrado (protocolo REV1 §5), com decisão e motivo.
- Dúvida de letra registrada como dúvida; fenômeno ausente = “não observado”, não “não existe”.

## 2. Papéis (correção R5 — preencher só com confirmação de Angelo)

| Papel | Nome | Confirmado por Angelo em | Observação |
|---|---|---|---|
| Anotador A | _a confirmar_ | — | escuta independente |
| Anotador B | _a confirmar_ | — | escuta independente |
| Adjudicador | _a confirmar_ | — | preferencialmente terceira pessoa; se for A ou B, declarar a limitação aqui e nos relatórios |

## 3. Campos por ocorrência (palavra)

| Campo | Conteúdo |
|---|---|
| ID da ocorrência | Persistente: `E4-<conjunto>-<item>-<camada>-<sequência>` (protocolo REV1 §6); timestamp não é chave |
| Conjunto / item | Piloto ou avaliação reservada; ID do manifesto |
| Seção / frase / camada | Estrutura e camada vocal (principal/backing/coro) |
| Palavra cantada | Como ouvida; divergência da letra publicada ao lado |
| Início | `t_min`, `t_max`, `t_ponto` derivado, `confiança` opcional |
| Fim | Idem; inclui melisma/prolongamento inteiro, exclui reverb posterior |
| Submarcas | `ataque`, `núcleo`, `cauda` quando discerníveis; `não discernível` com motivo quando não |
| Reverb após | Sim/não + extensão percebida |
| Fenômenos | Melisma, elisão, síncope, prolongamento, rubato, pausa/respiro, pronúncia divergente, sobreposição/backing, repetição improvisada |
| Dúvida de letra / ambiguidade | Sim/não + alternativas/motivo; ambíguo reportado à parte |
| Anotador / sessão | Papel A/B e quando |
| Adjudicação | Valores A/B, decisão, motivo, papel de quem adjudicou; não resolvido vira intervalo-união e ambíguo |

## 4. Campos por sílaba cantada

| Campo | Conteúdo |
|---|---|
| ID da sílaba | ID da ocorrência + `-S<ordem>` |
| Sílaba linguística / cantada | Escrita PT-BR (exceções registradas) × unidade articulada; fusão por elisão declarada, inclusive entre palavras |
| Início / fim | `t_min`, `t_max`, `t_ponto`, `confiança` opcional, por fronteira |
| Submarcas | `ataque`, `núcleo`, `cauda` ou `não discernível` + motivo |
| Tônica | Sim/não conforme o canto |
| Clusters tipográficos | Agrupamento do shaping único; ligadura/marca nunca quebrada, agrupamento declarado |
| Fenômenos / adjudicação | Como na ocorrência |

## 5. Divergências, concordância e congelamento

- Dispersão A×B medida por fronteira (ms e frames) e tipo de caso, reportada antes da adjudicação como piso da referência.
- Adjudicação somente pelo procedimento pré-registrado (protocolo REV1 §5): qualitativa e temporal com escuta sem identificação de autoria da marcação, motivo registrado, intervalos originais preservados, nunca média silenciosa, nunca saída automática. Tolerância calibrada no piloto vale só para rodadas futuras.
- Referência adjudicada é congelada (versão + hash + item/edição/sample rate/mix/recortes/timebase/offsets) antes de revelar automação; correção posterior = nova versão declarada.
- Tabela de correspondência ID persistente ↔ recortes/reanálises acompanha a referência (protocolo REV1 §6).

## 6. Modelo vazio (ilustrativo, sem dados reais)

| ID ocorrência | Conjunto | Item | Camada | Palavra | Início t_min/t_max/t_ponto | Fim t_min/t_max/t_ponto | Ataque/núcleo/cauda | Reverb | Fenômenos | Dúvida | Ambíguo | Anotador | Adjudicação |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — | — | — | — | — | — | — | — |

| ID sílaba | Ocorrência | Linguística | Cantada | Início t_min/t_max/t_ponto | Fim t_min/t_max/t_ponto | Ataque/núcleo/cauda | Tônica | Clusters | Fenômenos | Adjudicação |
|---|---|---|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — | — | — | — | — |

Nenhuma linha real existe: preencher exige pessoas confirmadas, corpus autorizado e autorização de execução.
