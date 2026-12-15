# Matriz comparativa de alternativas de arquitetura — 3G-R7 (documental)

Companheira de [DECISAO-ARQUITETURA-E-PRONTIDAO-3G-R7.md](DECISAO-ARQUITETURA-E-PRONTIDAO-3G-R7.md). Nenhuma alternativa está aprovada; a recomendação não substitui a decisão de Angelo nem os gates G1/G2/G3. Sem código, protótipo ou teste executado nesta etapa.

Contratos comuns às três alternativas (não negociáveis): manifesto M congelado/hash antes do evento A; eventos append-only com ciclo de vida da 3G-R6-R3; `PREFLIGHT_PASS/INCONCLUSIVE/BLOCKED` distintos de `SYNC_APPROVED`; preview diagnóstico ≠ `FINAL_EDIT_RENDER`; mix primária, stem auxiliar; shaping único, cluster como unidade mínima, repouso diff 0; `display_end <= next_start` (última ocorrência por `terminal_boundary`); censura à direita/incerteza sem default fabricado; D-01 sem teto de render, com medição de recursos; gate pré-edit com aprovação explícita de Angelo no manifesto exato; direitos separados de aprovação de sincronismo.

## Alternativa A — Modular local, pipeline por etapas com artefatos (recomendada)

```mermaid
flowchart LR
  Assets --> Manifesto[M congelado + hash]
  Manifesto --> Sincronismo[Tempos + proveniência + incerteza]
  Sincronismo --> Preflight
  Preflight --> Preview[Prévia diagnóstica privada/local]
  Preview --> Aprovacao[SYNC_APPROVED explícito de Angelo no manifesto exato]
  Aprovacao --> Gates[Gates de direitos e visuais]
  Gates --> Cena[Tipografia + composição + efeitos]
  Cena --> Render[FINAL_EDIT_RENDER determinístico + cache]
  Render --> Exportacao[Exportação verificada]
  Manifesto -. auditoria .-> Auditoria[Hashes, logs, regressão]
  Render -. auditoria .-> Auditoria
```

- **Fluxo/estados (corrigido na 3G-R7-R1):** etapas sequenciais; cada uma lê artefato congelado da anterior e grava novo artefato versionado; falha para na etapa, retomada reaproveita artefatos válidos por hash. A prévia diagnóstica privada/local pode ser gerada antes da aprovação, para Angelo inspecionar o teste exato de sincronismo, sem status de edição final/publicável nem direitos de distribuição; `FINAL_EDIT_RENDER` fica bloqueado até `SYNC_APPROVED` explícito vinculado ao manifesto M congelado e aos gates independentes de direitos e visuais. `PREFLIGHT_PASS` não libera render final, e `PREFLIGHT_INCONCLUSIVE/BLOCKED` também não; alteração do manifesto invalida a aprovação; decisão editorial/aceite de apresentação não equivale a aprovação de sincronismo.
- **Interfaces:** contratos de dados entre módulos (manifesto, tempos por ocorrência, cena, plano de render); fronteiras internas substituíveis sem mudar o formato dos artefatos.
- **Vantagens:** menor complexidade operacional; determinismo e auditoria diretos; retomada natural; depuração simples; custo qualitativo baixo; reversível para B.
- **Desvantagens/riscos:** falha de processo derruba a execução corrente (mitigado por artefatos); paralelismo limitado; módulo pesado (tracking/GPU) pode exigir isolamento futuro.
- **Requisitos:** atende por desenho CORE/MID/eventos/preflight/REN; TIP/SIN/COM/EFE dependem de E3/E4/E5, não da forma do programa.
- **Falha/recuperação/auditoria:** erro explícito sem substituição silenciosa (REQ-CORE-05); hash divergente invalida artefato e descendentes; trilha completa por artefato.
- **Evidência:** Etapas 3/3B e fases de sincronismo já operaram como pipeline local por etapas com artefatos; gargalo medido foi captura/encode, não orquestração.
- **Aprisionamento:** baixo; formatos de artefato são do projeto.

## Alternativa B — Processos separados com fila (reserva)

```mermaid
flowchart LR
  Fila[Fila local de trabalhos] --> Sinc[Sincronismo]
  Fila --> Track[Tracking/efeitos pesados]
  Fila --> Rend[Render]
  Sinc --> Artefatos[Artefatos congelados + hash]
  Track --> Artefatos
  Rend --> Artefatos
  Artefatos --> Gate[Preflight + evento A + auditoria]
```

- **Fluxo/estados:** trabalhos enfileirados com identidade, tentativa e artefato de saída; ordenação/replay seguem as regras de cadeia da 3G-R6-R3.
- **Interfaces:** mensagens de trabalho + artefatos; cada processo pode ter ambiente próprio (ex.: GPU).
- **Vantagens:** isolamento de falha e de dependências; paralelismo; troca de um processo sem tocar nos outros.
- **Desvantagens/riscos:** complexidade operacional alta para um usuário; depuração distribuída; risco de duplicidade/fora de ordem virar bug real; custo qualitativo alto sem benefício demonstrado hoje.
- **Requisitos:** mesmos contratos; atende melhor isolamento futuro, pior simplicidade/auditoria imediata.
- **Falha/recuperação/auditoria:** retry por trabalho exige idempotência provada; auditoria precisa correlacionar fila, tentativas e artefatos.
- **Evidência:** nenhuma necessidade medida até aqui; VM atual sustentou os escopos testados.
- **Condição de preferência:** E3/E5 demonstrarem tracking/GPU/paralelismo indispensáveis ou instabilidade de processo único.

## Alternativa C — Cena declarativa em navegador (não recomendada como núcleo)

```mermaid
flowchart LR
  CenaHTML[Cena HTML/CSS/JS] --> Captura[Captura frame a frame]
  Captura --> Encode[Encode]
```

- **Vantagens:** prototipagem visual rápida; ecossistema gráfico amplo.
- **Desvantagens/riscos:** Exp.1: captura PNG é gargalo, WebGL via SwiftShader em CPU; shaping do navegador não garante cluster/glyph-ID nem repouso diff 0 do Exp.2; determinismo frame a frame frágil.
- **Requisitos:** risco direto a REQ-TIP-02/03 e REQ-REN-01; aceitável, no máximo, como ferramenta auxiliar de prévia visual descartável, nunca fonte do render final.
- **Evidência:** contrária ao uso como núcleo nos escopos medidos.

## Comparação resumida

| Critério | A modular local | B processos/fila | C navegador |
|---|---|---|---|
| Determinismo/auditoria | forte por artefato | forte se idempotência provada | frágil |
| Retomada | natural por etapa | por trabalho | fraca |
| Isolamento pesado/GPU | limitado | forte | médio |
| Complexidade operacional | baixa | alta | média |
| Risco tipográfico | baixo (núcleo Exp.2) | baixo (idem) | alto |
| Custo qualitativo | baixo | alto | médio |
| Reversibilidade | alta (→B reaproveita artefatos) | média | baixa como núcleo |
| Evidência atual | favorável parcial | sem necessidade demonstrada | contrária parcial |

Decisões caras/difíceis de reverter em qualquer alternativa: formato dos artefatos/manifesto, modelo de eventos, representação tipográfica por cluster e semântica de tempos/proveniência. Por isso elas ficam congeladas como contrato antes de qualquer implementação, e a escolha final é de Angelo após revisão e gates.

## Correção 3G-R7-R1 (15/12/2026)

Diagrama e fluxo da Alternativa A corrigidos conforme [parecer](PARECER-INDEPENDENTE-REVISAO-3G-R7-ARQUITETURA-E-PRONTIDAO.md) (`d3d6190`) e [instrução](INSTRUCAO-MUSE-3G-R7-R1-CORRECAO-E4-E-FLUXO-PREVIEW.md) (`2d6c58b`): prévia diagnóstica antes da aprovação, render final só após aprovação explícita e gates. O X1/E4 foi adequado ao REV2 no plano de experimentos, sem contratação/contato/gasto e sem transformar a avaliação perceptiva de Angelo em validação independente. Alternativa A segue direção preferencial reversível, B reserva, C fora do núcleo; arquitetura definitiva não congelada. Parado para revisão independente.
