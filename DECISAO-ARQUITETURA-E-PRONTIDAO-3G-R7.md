# Decisão de arquitetura e prontidão — 3G-R7 (documental)

Data: 15/12/2026. Autorização: Angelo — “Vocês decidem o melhor, confio em vocês” — registrada na [instrução](INSTRUCAO-MUSE-ETAPA-DECISAO-ARQUITETURA-E-PRONTIDAO-SEM-IMPLEMENTACAO.md), commit `03e9e046e74a213b85264d90186b1f4b2ae49b01`. Companheiros: [matriz comparativa](MATRIZ-COMPARATIVA-ALTERNATIVAS-ARQUITETURA-3G-R7.md) e [plano de experimentos e gates](PLANO-EXPERIMENTOS-E-GATES-PRE-IMPLEMENTACAO-3G-R7.md).

**Natureza desta entrega:** análise, comparação e recomendação. Nenhuma arquitetura definitiva foi escolhida em nome de Angelo; nenhum código, protótipo, teste, render, áudio/vídeo, instalação, contratação ou gasto foi executado. Documentação não é evidência de implementação. REQ-SIN-06 e G1/G2/G3 continuam pendentes; precisão independente não demonstrada; N=4 conhecido/contaminado não é conjunto cego; aprovação perceptiva de Angelo em três vozes não é ground truth temporal. E4 humano REV2 intacto.

## 1. Recomendação em linguagem simples

Recomendamos, para decisão de Angelo, a **Alternativa A — núcleo modular local, pipeline por etapas com artefatos intermediários congelados por hash**: um único programa local, dividido em módulos com fronteiras claras (assets/manifesto, sincronismo, tipografia, composição/efeitos, render, auditoria), executando etapas em sequência e guardando o resultado de cada etapa como artefato versionado e verificável. A **Alternativa B — processos separados com fila** fica como reserva para quando (e se) experimentos demonstrarem necessidade de isolamento pesado (tracking, GPU externa, paralelismo). A **Alternativa C — cena declarativa em navegador** não é recomendada como núcleo, pelas evidências de captura/gargalo e risco ao repouso tipográfico.

Confiança: média-alta na direção (modular local + artefatos), baixa em qualquer detalhe de backend gráfico/tracking/sílaba — esses dependem de E3/E4/E5 ainda não executados. A recomendação é reversível: contratos de dados (manifesto M, evento A, preflight, proveniência temporal) valem nas três alternativas; trocar de A para B depois reaproveita os artefatos.

## 2. Mapa de requisitos, restrições e dependências

Fontes: [Especificação Integrada v1](ESPECIFICACAO-INTEGRADA-V1.md), [matriz de requisitos](MATRIZ-REQUISITOS-RASTREABILIDADE.md) (46 requisitos), [matriz de validação e gates](MATRIZ-VALIDACAO-E-GATES.md), [decisões em aberto](REGISTRO-DECISOES-EM-ABERTO-ANGELO.md), [matriz de cenários 3G-R6](MATRIZ-CENARIOS-CONFORMIDADE-3G-R6.md) (101 cenários), [oráculos](ORACULOS-E-CRITERIOS-ACEITACAO-3G-R6.md), experimentos 1/2 e Etapas 3/3B, fases REQ-SIN-06 1–3G-R6.

| Domínio / IDs | Classe | Evidência existente (força) | Componentes afetados | Dependências | Gate | Situação | Consequência arquitetural se não atendido |
|---|---|---|---|---|---|---|---|
| Produto: REQ-PROD-01..03 (materiais existentes, liberdade sem preset, 1080×1920/30) | obrigatório (decisão Angelo) | direção registrada; Etapa 3/3B na saída (forte no escopo) | todos | — | E5/G3 | decisão + demonstrado no escopo | arquitetura que dependa de imagem gerada ou preset fechado viola decisão do proprietário |
| Núcleo: REQ-CORE-01..06 (determinismo, cena/efeitos/sinais, propriedades animáveis, prévia=final, erro explícito, arte sem código) | obrigatório | Etapa 3: 300/300 frames idênticos; wrapper 22/22 erros (parcial) | núcleo, timeline, render | assets, tipografia | E3/E5, G3 | parcial/hipótese | sem render(t) determinístico não há cache, retomada nem regressão confiáveis |
| Assets/manifesto: REQ-MID-01..03 + manifesto M/hash (3G) | obrigatório | dossiês P/E/L; licença 0/50 em V (documental forte, operacional parcial) | importação, manifesto, direitos | proveniência | G2 | parcial | asset sem hash/licença verificada não pode entrar em produção; M congelado precede A |
| Eventos/aprovação: cadeia append-only, autenticidade documental, ciclos, revogação, correção, replay (3G-R6-R3, 101 cenários) | obrigatório | especificação + cenários/oráculos aprovados documentalmente; zero teste executado | eventos, gate pré-edit, auditoria | manifesto M | revisão documental; teste futuro | apenas especificado | aprovação sem origem verificável ou mutável invalida o gate pré-edit inteiro |
| Preflight × SYNC_APPROVED × decisão editorial (3G-R4/R6) | obrigatório | estados canônicos especificados; checklist manual nos testes | preflight, gate, render final | sincronismo, eventos | teste futuro | apenas especificado | confundir preflight com aprovação libera render final sem aprovação de Angelo |
| Sincronismo: REQ-SIN-01..06 (eventos editáveis, sílaba cantada, sílaba→clusters, sem pulso automático, validação humana, multimodal) | obrigatório | método aprovado perceptivamente em 3 vozes; CTC+continuidade exploratórios; erro início CTC 0,110 s médio N=4 contaminado; sílaba fonética não medida | alinhamento, letra, revisão humana | mix primária, stem auxiliar, tipografia | E4/G1 | parcial/não demonstrado | sem sílaba demonstrada, stagger silábico é agrupamento ortográfico declarado, não medição |
| Proveniência temporal, censura à direita, incerteza (3G-R2..R5) | obrigatório | contratos documentais aprovados com ressalvas | sincronismo, exibição, manifesto | alinhamento | teste futuro | apenas especificado | substituir fim censurado/incerto por default fabrica tempo e quebra display_end ≤ next_start |
| Tipografia: REQ-TIP-01..10 (shaping único, clusters, glyph-ID, kerning/ligaduras/NFC-NFD, seletor/stagger, fonte variável, gate de fonte, texto-matéria, legibilidade L3, RTL/vertical) | obrigatório (TIP-10 desejável; TIP-09 + decisão) | Exp.2: repouso diff 0, 36/36 glyph-ID, NFC=NFD 28/28, HB=FT 1.901/1.901 (forte no escopo) | núcleo tipográfico, animação | fontes com pin SHA-256 | G1 (metade demonstrada) | demonstrado no escopo/parcial | re-shaping de substring ou cluster quebrado reprova o critério eliminatório tipográfico |
| Composição/efeitos/tracking: REQ-COM-01..09, REQ-EFE-01..04 | obrigatório | Etapa 3/3B parcial; tracking fotográfico não demonstrado em 300 referências; flash sem medição normativa | composição, máscaras, câmera, efeitos | mídia autorizada | E3/G2 | parcial/não demonstrado | G2 não passa sem tracking demonstrado por rota válida; refutar rota não satisfaz REQ-COM-04 |
| Render: REQ-REN-01..05 (determinismo, estratégia por efeito, desempenho medido D-01, exportação retomável, regressão visual) | obrigatório (REN-03 + decisão) | 300/300 idênticos; cache −7,3% em 3B; ~2,59 fps cena Etapa 3 VM (parcial) | render, cache, encode, QA | núcleo, composição | E5/G3 | parcial | sem retomada/determinismo, render longo vira risco de perda total; demora isolada não reprova (D-01) |
| Direitos/privacidade/segurança/portabilidade/distribuição | obrigatório | uso pessoal ≠ licença; publicação≠autoria≠licença demonstrado documentalmente | assets, exportação, compartilhamento | manifesto, eventos | G2/produção | parcial | compartilhar áudio/vídeo protegido ou publicar sem direitos separados viola limite do proprietário |
| Testes/observabilidade/auditoria | obrigatório | cenários sintéticos especificados; regressão visual definida, não executada | QA, logs, hashes | todos | E3–E5 | apenas especificado | sem regressão sem média escondendo falha, defeito eliminatório passa despercebido |

Dependências críticas herdadas: REQ-SIN-03 depende de REQ-TIP-02 + REQ-SIN-02; REQ-COM-02 de REQ-COM-03; REQ-REN-04 de REQ-CORE-01; E5 depende de mínimos de E3+E4; arquitetura definitiva, pela matriz de gates, só após G3 — esta etapa recomenda direção, não a congela.

## 3. Alternativas (resumo; detalhe na matriz comparativa)

- **A — Modular local, pipeline por etapas/artefatos (recomendada).** Um programa, módulos internos, cada etapa grava artefato congelado (manifesto, tempos, cena, frames) com hash; retomada natural; determinismo auditável; menor custo operacional; isolamento de falha por etapa, não por processo.
- **B — Processos separados com fila (reserva).** Serviços locais independentes (sincronismo, tracking, render) trocando artefatos por fila; isolamento e paralelismo fortes; complexidade operacional, ordenação/replay e depuração mais caras; justificável só com evidência de necessidade.
- **C — Cena declarativa em navegador (não recomendada como núcleo).** HTML/CSS/JS + captura; rápida para prototipar visual, mas Exp.1 mostrou captura PNG como gargalo e WebGL em SwiftShader CPU; risco ao repouso tipográfico e ao determinismo frame a frame.

Nas três, valem os mesmos contratos: M antes de A, eventos append-only, preflight ≠ SYNC_APPROVED, mix primária/stem auxiliar, shaping único/cluster mínimo, display_end ≤ next_start, D-01 sem teto de render, gate pré-edit de Angelo. Fluxo corrigido na 3G-R7-R1: manifesto M congelado/hash → preflight → prévia diagnóstica privada/local (permitida antes da aprovação, para Angelo inspecionar o teste exato; sem status final/publicável nem direitos de distribuição) → `SYNC_APPROVED` explícito vinculado ao manifesto exato → gates independentes de direitos e visuais → `FINAL_EDIT_RENDER`. `PREFLIGHT_PASS/INCONCLUSIVE/BLOCKED` nunca libera render final por si só; alteração do manifesto invalida a aprovação; decisão editorial/aceite de apresentação não é aprovação de sincronismo.

## 4. Prontidão por domínio e bloqueadores

| Domínio | Prontidão | Base |
|---|---|---|
| Requisitos/rastreabilidade | alta documental | 46 requisitos + 101 cenários + gates |
| Sincronismo/validação independente | baixa-média | método perceptivo aprovado; precisão independente e sílaba não demonstradas |
| Tipografia/shaping | média-alta no escopo | Exp.2 forte; cena longa/legibilidade L3 pendentes |
| Animação/efeitos/tracking | baixa | tracking não demonstrado; combinação de efeitos não testada |
| Composição/render | média-baixa | Etapa 3/3B parcial; escala/retomada não demonstradas |
| Manifesto/eventos/preflight/gate | média documental, zero executado | contratos aprovados; trava automática não implementada |
| Direitos/proveniência | média documental | eixos separados; licenças de produção a verificar por asset |
| Ambiente/infraestrutura | média | VM viável nos escopos testados; GPU não demonstrada como necessária |
| Testes/regressão | baixa | especificados, não executados |
| Operação/observabilidade/recuperação | baixa | desenhada nesta etapa, sem prova |

Bloqueadores: **(1) qualquer protótipo** — autorização específica da etapa e assets autorizados; **(2) protótipo limitado** — limiares pré-registrados (D-02/D-03 quando aplicáveis) e protocolo do experimento; **(3) arquitetura definitiva** — G1/G2/G3 com evidência (tracking, sílaba, cena representativa) e decisão de Angelo; **(4) produção/publicação** — direitos por asset, gate pré-edit aprovado no manifesto exato, segurança de flash medida, regressão aprovada. Documentação existente não remove nenhum deles.

## 5. Decisões que continuam de Angelo

D-02 limiar de legibilidade L3; D-03 limiares eliminatórios de sincronismo; D-04 política de flash além da régua adotada; D-05 GPU/ambiente além da VM (só com medidas); D-06 autorizar E3/E4 e depois E5; escolha final da arquitetura (A recomendada, B reserva); escopo, recursos, direitos, testes com áudio/vídeo e implementação. Nenhuma foi decidida por inferência nesta etapa. Sequência proposta de gates no [plano de experimentos](PLANO-EXPERIMENTOS-E-GATES-PRE-IMPLEMENTACAO-3G-R7.md), sem iniciar a etapa seguinte.

## 6. Limites e parada

Sem implementação, protótipo, teste, render, audiovisual, instalação, contratação ou gasto. Parado para revisão independente do ChatGPT e decisão de Angelo. Não iniciar 3G-R8 automaticamente.

## Correção 3G-R7-R1 (15/12/2026)

Conforme [parecer](PARECER-INDEPENDENTE-REVISAO-3G-R7-ARQUITETURA-E-PRONTIDAO.md) (`d3d6190`) e [instrução](INSTRUCAO-MUSE-3G-R7-R1-CORRECAO-E4-E-FLUXO-PREVIEW.md) (`2d6c58b`): o X1 do [plano de experimentos](PLANO-EXPERIMENTOS-E-GATES-PRE-IMPLEMENTACAO-3G-R7.md) foi adequado ao E4 humano REV2 (A/B independentes, adjudicação separada, Fases A–D, referência congelada com hash antes da automação, corpus autorizado/documentado e três bloqueios do checklist), sem substituir validação independente pela avaliação perceptiva de Angelo e sem contratar, contatar ou gastar — Angelo cancelou a contratação de anotadores e a medição interna continua com a Muse como já fazemos. X1 permanece bloqueado/não autorizado. O fluxo de prévia diagnóstica × render final foi explicitado na seção 3 e na matriz. Alternativa A segue direção preferencial reversível, sem congelar arquitetura definitiva. Sem implementação/protótipo/experimento executado/áudio/vídeo/edit/gasto. REQ-SIN-06/G1/G2/G3 pendentes; parado para revisão independente.
