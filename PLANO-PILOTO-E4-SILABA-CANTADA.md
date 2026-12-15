# Plano do piloto E4 — sílaba cantada (preparação, sem execução)

**Estado:** plano documental para revisão independente. **O piloto não foi executado**: nenhum áudio foi ouvido, anotado, baixado ou processado nesta etapa; nenhuma dependência instalada; nenhum modelo baixado; nenhum benchmark rodado. Execução só após [protocolo](PROTOCOLO-E4-SINCRONIZACAO-MUSICAL.md) aprovado, corpus autorizado no [manifesto](MANIFESTO-CORPUS-E4.md) e autorização explícita de Angelo.

## 1. Para que serve o piloto (e para que não serve)

Serve para: testar se o protocolo de anotação é operável por dois anotadores reais; medir a dispersão da própria referência humana; expor os casos em que palavra/sílaba cantada é ambígua; dar a Angelo/revisor material ouvido para propor e congelar limiares eliminatórios antes da rodada completa; e revelar custo real de anotação e correção por trecho.

Não serve para: declarar desempenho final de nenhuma ferramenta, aprovar G1, escolher arquitetura ou fixar limiar por conveniência. Resultado de piloto é calibração, não avaliação.

## 2. Desenho do piloto

- **Conjuntos separados desde a seleção:** piloto/calibração (este plano) e avaliação reservada (trechos distintos, mesma cobertura de casos, intocados até a rodada completa). Nenhum trecho migra de um conjunto ao outro sem registro e perda do status de avaliação.
- **Cobertura mínima por caso**, com trechos curtos autorizados (seleção final só no manifesto, com direitos verificados): voz MPB com fraseado claro; ataque suave/arranjo esparso; frase densa/rápida; melisma/prolongamento; elisão; síncope/rubato; pausa/respiro interno; mixagem densa; backing vocal audível; repetição de palavra/frase; instrumental claro como controle de onset/beat. Caso indisponível no material autorizado é registrado como lacuna do piloto, não substituído por material sem autorização.
- **Ordem obrigatória das etapas:**
  1. Corpus do piloto autorizado e registrado no manifesto (hash, edição, codec, sample rate, canais, duração, recorte, offset/timebase, licença).
  2. Letra cantada conferida por escuta, ocorrência a ocorrência, com divergências e dúvidas registradas.
  3. **Dupla anotação independente** (anotadores A e B, sem ver um ao outro nem saída automática), no esquema da [matriz de anotação](MATRIZ-ANOTACAO-HUMANA-E4.md), com incerteza e fenômenos por ocorrência.
  4. Adjudicação documentada das divergências; casos ambíguos preservados como ambíguos.
  5. **Congelamento da referência** (versão + hash) antes de revelar qualquer saída automática.
  6. Só então, rotas automáticas candidatas rodam sobre o mesmo material, com inventário de versão/licença/custo/dependências/parâmetros e entrada declarada (mix/stem).
  7. Comparação pareada por ID de ocorrência; exercício de correção cronometrado; teste de sobrevivência de override em reanálise e troca de recorte.
  8. Demonstração mínima de mapeamento sílaba→clusters sem re-shaping e repouso diff 0, apenas se a etapa de execução for autorizada até esse ponto; caso contrário, fica registrada como etapa seguinte.
  9. Escuta do piloto por Angelo/revisor e proposta de limiares eliminatórios com evidência, congelados antes da rodada completa.

## 3. O que será medido no piloto

Conforme §6 do protocolo, sempre separados: qualidade da referência (concordância A×B, dispersão, nº de casos ambíguos, tempo de anotação por trecho), desempenho automático (erro com sinal em ms e frames por unidade e tipo de caso, mediana/percentis/falhas, falsos e perdidos, erro de letra × erro de tempo) e eficiência editorial (taxa e tempo de correção, overrides preservados/perdidos, custo de máquina por minuto de música).

Sem limiar prévio inventado: o piloto reporta distribuições e falhas nomeadas. Qualquer número de literatura citado é leitura de contexto, não meta.

## 4. Riscos do piloto e como o desenho responde

- **Referência fraca contaminando tudo:** dupla anotação independente + adjudicação + dispersão reportada; erro automático abaixo da dispersão não vira “acerto”.
- **Ajustar e avaliar no mesmo trecho:** conjuntos separados desde a seleção; piloto é calibração declarada.
- **Automação ancorando o anotador:** referência congelada antes de revelar saída automática.
- **Letra publicada divergindo do canto:** letra cantada conferida por escuta; dúvida registrada, nunca chutada.
- **Melisma/elisão/backing forçados a um número:** fenômenos e incerteza são campos da ocorrência; ambíguo permanece ambíguo.
- **Direitos:** nenhum trecho entra sem autorização documentada no manifesto; material do acervo do projeto só entra se o direito de uso no experimento for verificado e registrado.
- **Contenção de medição:** execuções pesadas sequenciais na VM; tempos sob concorrência não comparáveis.

## 5. Entregáveis futuros do piloto (quando autorizado)

Referência humana congelada e versionada; relatório de concordância e adjudicação; saídas automáticas inventariadas por rota; métricas por caso com falhas nomeadas; registro de correção cronometrada e overrides; proposta de limiares para decisão de Angelo/revisor; lista de lacunas que o piloto não cobriu. Nenhum desses itens existe ainda.

## 6. Parada e decisão necessária

Este plano para aqui, para revisão independente. Para o piloto começar faltam, nesta ordem: aprovação do protocolo e deste plano; corpus autorizado preenchido no manifesto; anotadores definidos; autorização explícita de Angelo para executar. Sem isso, nada roda.
