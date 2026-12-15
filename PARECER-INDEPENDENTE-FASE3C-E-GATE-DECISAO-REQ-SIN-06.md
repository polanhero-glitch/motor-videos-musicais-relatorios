# Parecer independente da Fase 3C e próximo gate de decisão — REQ-SIN-06

**Data:** 2026-12-14. **Commit revisado:** `fdd04701646688ce011a6ea860982ae43a4999cd`. **Escopo:** revisão documental dos artefatos da Fase 3C e dos registros README/estado. Não houve execução de scripts, análise acústica, audição independente, contato com anotadores ou validação experimental.

## 1. Veredito

**Fase 3C aprovada com ressalvas.** Os entregáveis pedidos foram publicados: adendo C1–C5 sem sobrescrever o fechamento v2; especificação operacional v2; reconciliação campo a campo JSON congelado × script executado; protocolo de validação independente/cega; plano de obtenção de anotadores; matriz de rastreabilidade; atualização do README e do estado.

A documentação faz distinções essenciais corretamente:
- o script executado, não o JSON divergente, descreve o experimento histórico da Fase 3A;
- a v2 é assistência à curadoria humana, com seleção manual de inícios e finais, não automação demonstrada;
- os deltas v1→v2 não são erros contra ground truth;
- o último “parar” é censurado pelo fim do recorte;
- tolerâncias ±100 ms (palavra) e ±80 ms (sílaba) continuam propostas não aprovadas;
- REQ-SIN-06 e G1/G2/G3 continuam pendentes.

A aprovação é documental e não confirma a precisão perceptiva do áudio, a acurácia do método ou a execução independente dos cálculos.

## 2. Ressalvas metodológicas para resolver antes de qualquer conjunto reservado

### R1 — Semântica das lacunas (120 ms × 250 ms)

A especificação diz que lacunas de até 120 ms são toleradas e que a busca para após lacuna superior a 250 ms. Falta definir explicitamente o que acontece na faixa entre >120 ms e ≤250 ms, inclusive:
- se o intervalo é estado de incerteza, interrupção ou continuidade provisória;
- se múltiplas lacunas curtas podem acumular;
- se o relógio usa duração real por amostras/quadros, sem arredondamento nominal;
- como uma lacuna é tratada quando atravessa possível fronteira lexical.

Não escolher novos limiares por inspeção do conjunto reservado. A regra deve ser definida no desenvolvimento e congelada junto com o código.

### R2 — Dimensionamento da amostra e da anotação

O protocolo pede vários artistas/gêneros/vozes e dupla anotação integral, mas ainda não justifica:
- número de artistas, gravações, recortes e eventos;
- duração e distribuição por estrato difícil;
- número de anotadores por evento e carga total;
- como evitar que muitos eventos da mesma música/voz sejam tratados como observações independentes;
- qual evidência de concordância humana é suficiente para considerar um estrato avaliável.

Antes de recrutar ou coletar, apresentar plano de amostragem com unidade primária (artista/gravação/recorte), número de unidades independentes, número de eventos por estrato, perdas/censuras previstas e justificativa de precisão/poder ou, se não houver base para cálculo formal, classificar explicitamente como estudo exploratório e limitar as conclusões.

### R3 — Métricas para intervalos de incerteza e ponto adjudicado

O protocolo propõe intervalos de fronteira plausíveis e um ponto adjudicado, mas não especifica a regra numérica para compará-los. Definir separadamente:
- erro assinado/absoluto contra o ponto adjudicado;
- distância até o intervalo humano (zero quando a saída cai dentro dele; distância até a borda quando fica fora), sem confundir esse valor com erro pontual;
- regra de adjudicação quando anotadores discordam, mas seus intervalos se sobrepõem;
- tratamento de fronteiras ambíguas, ausentes, censuradas e sem consenso;
- relatório de concordância humana antes de comparar qualquer braço do sistema.

Não colapsar incerteza humana em um ponto artificial nem remover eventos difíceis silenciosamente.

## 3. Próximo passo: gate de decisão do proprietário

A Fase 3C está documentalmente fechada. **Não há autorização automática para iniciar uma Fase 3D experimental.** O próximo passo é Angelo decidir se quer abrir a preparação operacional da validação humana e em que condições.

A Muse pode, sem contatar ninguém, preparar uma versão final do plano de amostragem e das métricas para decisão. Não pode começar coleta, recrutar anotadores, compartilhar áudio, pedir orçamento externo, contratar/pagar, baixar novo áudio, executar scripts ou abrir conjunto reservado sem autorização explícita.

### Decisões que precisam de Angelo

1. **Escopo da validação:** aprovar a validação humana independente/cega como próximo objetivo ou pedir revisão adicional do protocolo.
2. **Anotadores:** autorizar apenas prospecção/contato para obter opções e cotações, com limite de custo e condições de privacidade, ou manter a etapa sem contato. Nenhuma contratação decorre dessa autorização.
3. **Tolerâncias:** decidir se aceita ±100 ms por palavra e ±80 ms por sílaba como critérios candidatos, se deseja outros limites ou se exige justificativa adicional antes de decidir. Sílabas só podem ser avaliadas após anotação fonética competente.
4. **Material reservado:** definir que tipos de gravações/fontes podem ser considerados, sempre com autorização/licença por gravação e sem distribuição pública de áudio protegido.
5. **Limite de recursos:** se houver prospecção futura, definir teto financeiro, quantidade máxima de anotadores e condições de armazenamento/acesso.

A ausência dessas decisões mantém a validação experimental bloqueada. Nenhuma escolha será presumida.

## 4. Trabalho documental opcional que pode avançar sem essas decisões

Se Angelo quiser que a Muse continue sem abrir o experimento, ela pode apenas:
- elaborar uma proposta de amostragem com cenários e justificativa, sem coletar dados;
- formalizar a métrica ponto adjudicado × intervalo de incerteza;
- esclarecer os estados de lacuna 120–250 ms;
- montar uma estimativa interna de esforço, sem contato externo nem compromisso de custo.

Esse trabalho deve ser publicado como adendo/versão identificada, preservando a Fase 3C e os documentos históricos.

## 5. Bloqueios preservados

Até autorização explícita de Angelo:
- sem validação experimental ou abertura do conjunto reservado;
- sem novo áudio/stem/corpus, download ou instalação;
- sem execução acústica, ajuste de parâmetros ou novo vídeo;
- sem contato, recrutamento, contratação ou pagamento de anotadores;
- sem implementação definitiva ou seleção de arquitetura;
- sem alteração do E4 humano REV2;
- sem declarar REQ-SIN-06 ou G1/G2/G3 aprovados.

**Decisão:** Fase 3C aprovada com ressalvas documentais/metodológicas. Próximo gate é decisão explícita de Angelo sobre preparação operacional e condições da validação humana independente. A Muse deve parar nesse gate, salvo trabalho documental opcional expressamente solicitado.
