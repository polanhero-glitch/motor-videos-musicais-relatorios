# Matriz de anotação humana E4 (revisão 2 — fechamento pontual A1)

**Estado:** esquema revisado para nova revisão independente. Nenhuma anotação real foi feita. Substitui para uso futuro a [matriz REV1](MATRIZ-ANOTACAO-HUMANA-E4-REV1.md) e a [matriz original](MATRIZ-ANOTACAO-HUMANA-E4.md), ambas preservadas como evidência. Convenções: [protocolo REV2](PROTOCOLO-E4-SINCRONIZACAO-MUSICAL-REV2.md) §§3–6. Correção A1 do [parecer independente da REV1](PARECER-INDEPENDENTE-CORRECAO-E4-REV1-E320478.md), conforme [instrução de fechamento pontual](INSTRUCAO-MUSE-FECHAMENTO-PONTUAL-E4-REV1.md).

## 1. Regras de preenchimento

- Uma linha por ocorrência (palavra cantada), sub-linha por sílaba cantada; repetições são ocorrências distintas.
- Tempos em segundos da origem do recorte; frame derivado, nunca verdade primária. Escuta no mix; forma de onda só como apoio.
- **Toda fronteira tem `t_min`/`t_max` obrigatórios em cada registro** — no de A, no de B e no adjudicado, separadamente (A1). Não existe um único `t_min/t_max/t_ponto` compartilhado que apague quem marcou o quê.
- **Marcações originais de A e de B são registros distintos e imutáveis após a entrega:** cada anotador entrega, por fronteira, seu próprio `t_min`, `t_max` e `t_ponto` individual (sua estimativa dentro do próprio intervalo; se não fornecer ponto, usa-se o ponto médio do seu intervalo, sinalizado como `derivado`), sua `confiança` opcional, suas submarcas e seus campos qualitativos, com autoria (papel A/B), sessão e versão do arquivo de marcação. Correção posterior de uma marcação original é nova versão declarada, nunca edição silenciosa da entregue.
- **Registro adjudicado é um terceiro registro, distinto:** `adj_t_min`, `adj_t_max`, `adj_t_ponto`, decisão, motivo, papel de quem adjudicou e data/sessão. Ele referencia os valores originais de A e B sem sobrescrevê-los; divergência não resolvida vira intervalo-união adjudicado e caso ambíguo, com os originais intactos ao lado.
- `confiança` qualitativa opcional em campo separado, por anotador e, se aplicável, no adjudicado. Não forçar timestamp exato em áudio ambíguo.
- Fronteira pela convenção REV2 §3: início primário inclui ataque consonantal/aspiração audível; submarcas `ataque`/`núcleo`/`cauda` registradas quando discerníveis; reverb após a fonação em campo próprio; sobreposições permitidas entre camadas e vizinhas.
- A e B preenchem cópias separadas, sem acesso um ao outro nem a automação. Adjudicação só depois, pelo procedimento pré-registrado (protocolo REV2 §5), gerando o registro adjudicado distinto descrito acima, com decisão e motivo.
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
| ID da ocorrência | Persistente: `E4-<conjunto>-<item>-<camada>-<sequência>` (protocolo REV2 §6); timestamp não é chave |
| Conjunto / item | Piloto ou avaliação reservada; ID do manifesto |
| Seção / frase / camada | Estrutura e camada vocal (principal/backing/coro) |
| Palavra cantada | Como ouvida; divergência da letra publicada ao lado |
| Início — marcação original A | `A_t_min`, `A_t_max`, `A_t_ponto` individual (ou `derivado` = ponto médio do intervalo de A), `A_confiança` opcional |
| Início — marcação original B | `B_t_min`, `B_t_max`, `B_t_ponto` individual (ou `derivado`), `B_confiança` opcional |
| Início — registro adjudicado | `adj_t_min`, `adj_t_max`, `adj_t_ponto`, decisão e motivo; distinto dos originais, que permanecem preservados |
| Fim — marcações originais A e B | Idem ao início, por anotador; inclui melisma/prolongamento inteiro, exclui reverb posterior |
| Fim — registro adjudicado | `adj_t_min`, `adj_t_max`, `adj_t_ponto`, decisão e motivo |
| Submarcas | `ataque`, `núcleo`, `cauda` quando discerníveis, registrados por anotador (A e B separadamente) e no registro adjudicado; `não discernível` com motivo quando não |
| Reverb após | Sim/não + extensão percebida |
| Fenômenos | Melisma, elisão, síncope, prolongamento, rubato, pausa/respiro, pronúncia divergente, sobreposição/backing, repetição improvisada |
| Dúvida de letra / ambiguidade | Sim/não + alternativas/motivo; ambíguo reportado à parte |
| Autoria das marcações originais | Papel A/B, sessão e versão de cada arquivo de marcação entregue; valores originais imutáveis após a entrega |
| Adjudicação | Referência aos valores originais A/B (sem sobrescrevê-los), `adj_t_min/adj_t_max/adj_t_ponto` por fronteira, decisão, motivo, papel de quem adjudicou e data/sessão; não resolvido vira intervalo-união adjudicado e ambíguo |

## 4. Campos por sílaba cantada

| Campo | Conteúdo |
|---|---|
| ID da sílaba | ID da ocorrência + `-S<ordem>` |
| Sílaba linguística / cantada | Escrita PT-BR (exceções registradas) × unidade articulada; fusão por elisão declarada, inclusive entre palavras |
| Início / fim — originais A e B | Por fronteira e por anotador: `A_t_min/A_t_max/A_t_ponto` e `B_t_min/B_t_max/B_t_ponto` (ponto individual ou `derivado`), `confiança` opcional de cada um |
| Início / fim — adjudicado | Por fronteira: `adj_t_min/adj_t_max/adj_t_ponto`, decisão e motivo, em registro distinto dos originais |
| Submarcas | `ataque`, `núcleo`, `cauda` ou `não discernível` + motivo, por anotador e no adjudicado |
| Tônica | Sim/não conforme o canto |
| Clusters tipográficos | Agrupamento do shaping único; ligadura/marca nunca quebrada, agrupamento declarado |
| Fenômenos / adjudicação | Como na ocorrência |

## 5. Divergências, concordância e congelamento

- Dispersão A×B medida por fronteira (ms e frames) e tipo de caso, reportada antes da adjudicação como piso da referência.
- Adjudicação somente pelo procedimento pré-registrado (protocolo REV2 §5): qualitativa e temporal com escuta sem identificação de autoria da marcação, motivo registrado, intervalos e pontos originais de A e B preservados e imutáveis, registro adjudicado distinto, nunca média silenciosa, nunca saída automática. Tolerância calibrada no piloto vale só para rodadas futuras.
- Referência adjudicada é congelada (versão + hash + item/edição/sample rate/mix/recortes/timebase/offsets) antes de revelar automação; correção posterior = nova versão declarada.
- Tabela de correspondência ID persistente ↔ recortes/reanálises acompanha a referência (protocolo REV2 §6).

## 6. Modelo vazio (ilustrativo, sem dados reais)

Marcações originais (uma linha por anotador e ocorrência; sílaba em sub-linha com os mesmos campos por fronteira):

| ID ocorrência | Conjunto | Item | Camada | Palavra | Anotador | Início t_min/t_max/t_ponto | Fim t_min/t_max/t_ponto | Ataque/núcleo/cauda | Reverb | Fenômenos | Dúvida | Ambíguo | Sessão/versão |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| — | — | — | — | — | A | — | — | — | — | — | — | — | — |
| — | — | — | — | — | B | — | — | — | — | — | — | — | — |

Registro adjudicado (distinto; referencia os originais sem sobrescrevê-los):

| ID ocorrência/sílaba | Início adj_t_min/adj_t_max/adj_t_ponto | Fim adj_t_min/adj_t_max/adj_t_ponto | Decisão | Motivo | Papel de quem adjudicou | Data/sessão |
|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — |

Nenhuma linha real existe: preencher exige pessoas confirmadas, corpus autorizado e autorização de execução.
