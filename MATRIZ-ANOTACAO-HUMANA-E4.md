# Matriz de anotação humana E4

**Estado:** esquema documental para revisão independente. Nenhuma anotação de corpus real foi feita nesta etapa. Uso futuro conforme [protocolo E4](PROTOCOLO-E4-SINCRONIZACAO-MUSICAL.md) e [plano do piloto](PLANO-PILOTO-E4-SILABA-CANTADA.md): dois anotadores independentes, adjudicação documentada, referência congelada antes de qualquer saída automática, piloto e avaliação reservada em conjuntos separados.

## 1. Regras de preenchimento

- Uma linha por ocorrência (palavra cantada) e, dentro dela, uma sub-linha por sílaba cantada. Repetições são ocorrências distintas com IDs próprios.
- Tempos em segundos a partir da origem do recorte (offset registrado no [manifesto](MANIFESTO-CORPUS-E4.md)); frame a 30 fps é derivado, nunca a verdade primária.
- Incerteza é obrigatória: intervalo plausível ou classe de confiança. Não forçar timestamp exato em áudio ambíguo.
- Fenômeno presente é marcado explicitamente; ausência de marca significa “não observado”, não “não existe”.
- Anotador A e B preenchem cópias separadas, sem acesso um ao outro nem a saída automática. A coluna de adjudicação só é preenchida depois, com decisão e motivo.
- Dúvida de letra é registrada como dúvida; nunca resolvida por chute nem pela letra publicada contra o canto ouvido.

## 2. Campos por ocorrência (palavra)

| Campo | Conteúdo |
|---|---|
| ID da ocorrência | Estável, único, reutilizado por override e comparação automática |
| Conjunto | Piloto/calibração ou avaliação reservada |
| Item do manifesto | ID do trecho/arquivo autorizado |
| Seção / frase | Seção estrutural e frase a que pertence |
| Camada vocal | Principal, backing/apoio ou coro |
| Palavra cantada | Como ouvida; divergência da letra publicada registrada ao lado |
| Início (s) + incerteza | Instante percebido no mix e intervalo plausível |
| Fim (s) + incerteza | Inclui prolongamento/melisma inteiro |
| Fenômenos | Melisma, elisão, síncope, prolongamento, rubato, pausa/respiro, pronúncia divergente, sobreposição/backing, repetição improvisada |
| Dúvida de letra | Sim/não + alternativas ouvidas |
| Ambiguidade | Caso ambíguo declarado, com motivo; reportado à parte nas métricas |
| Anotador / sessão | Quem marcou (papel A/B) e quando |
| Adjudicação | Decisão final, motivo e quem adjudicou; divergência não resolvida vira intervalo |

## 3. Campos por sílaba cantada

| Campo | Conteúdo |
|---|---|
| ID da sílaba | Ligado ao ID da ocorrência |
| Sílaba linguística | Silabificação escrita PT-BR, com exceção registrada se houver |
| Sílaba cantada | Unidade efetivamente articulada; fusão por elisão declarada, inclusive entre palavras |
| Início (s) + incerteza | Onset articulado percebido |
| Fim/extensão | Fim percebido; em melisma, extensão sobre as notas sem confundir nota com sílaba |
| Tônica | Sim/não, conforme o canto |
| Clusters tipográficos | Agrupamento de clusters do shaping único que a sílaba seleciona; ligadura/marca combinante nunca quebrada — agrupamento declarado quando a sílaba cruza a unidade tipográfica |
| Fenômenos | Melisma, elisão, prolongamento, pronúncia, sobreposição |
| Adjudicação | Como na ocorrência |

## 4. Divergências e concordância

- Divergência A×B é medida por fronteira (início/fim de palavra e sílaba) em ms e frames, por tipo de caso, e reportada como dispersão da referência.
- Acima da tolerância de leitura definida a partir do piloto: escuta conjunta e adjudicação com motivo registrado. Abaixo dela: mantém-se o valor adjudicado com a dispersão declarada.
- Divergência de letra, de camada vocal ou de fenômeno é divergência qualitativa: adjudica-se com motivo ou permanece registrada como dúvida/ambiguidade.
- Nenhuma divergência é resolvida por média silenciosa nem pela saída automática.

## 5. Congelamento e versionamento

Referência concluída e adjudicada é congelada com: versão, hash do arquivo de anotação, IDs do manifesto, versão/edição do áudio, sample rate, canal/mix, recortes, timebase e offsets. Só depois do congelamento saídas automáticas são reveladas e comparadas. Correção posterior gera nova versão e reavaliação declarada.

## 6. Modelo vazio (ilustrativo, sem dados reais)

| ID ocorrência | Conjunto | Item | Seção/frase | Camada | Palavra cantada | Início (s) ± | Fim (s) ± | Fenômenos | Dúvida | Ambíguo | Anotador | Adjudicação |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — | — | — | — | — | — | — |

| ID sílaba | Ocorrência | Linguística | Cantada | Início (s) ± | Fim/extensão | Tônica | Clusters | Fenômenos | Adjudicação |
|---|---|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — | — | — | — |

Nenhuma linha real existe ainda: preencher exige corpus autorizado, anotadores definidos e autorização de execução.
