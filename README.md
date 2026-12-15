# Motor de vídeos musicais — relatórios

Relatórios de investigação e planejamento do motor de criação e renderização de vídeos musicais, com foco em edits elaborados de MPB para TikTok.

## Relatórios
**Documento principal:** [Plano-mestre — roadmap para qualidade audiovisual profissional](PLANO-MESTRE-ROADMAP-QUALIDADE-PROFISSIONAL.md) — direção central, estado comprovado, gates, validação, arquitetura e caminho até vídeos profissionais.
**Estado atual:** [ESTADO-ATUAL-DO-PROJETO.md](ESTADO-ATUAL-DO-PROJETO.md) — próxima ação autorizada, pendências e atividades bloqueadas.
**Último resultado da Muse:** [Dossiê de proveniência V001–V050 — revisão proposta V2](etapa-4-pesquisa-visual/etapa-vertical/DOSSIE-PROVENIENCIA-V001-V050-REVISAO-PROPOSTA-V2.md) — Parte A testou os 3 sobreviventes: V003 e V008 caem para E indício forte, V017 mantém E comprovado com escopo estreitado (vídeo creditado a “Trouman” por heterodeclaração do publicador); contagem proposta **E 1/46/3**, P 50/50 delimitado (não revalidado nesta tarefa), L 50 não localizada. Matriz única de 50 linhas, reconciliação V1→V2 e apêndice histórico sinalizado em cada fragmento. Documentos anteriores intactos. **Pendente de aprovação do proprietário.** Anterior: [auditoria adversarial dos 12 casos](etapa-4-pesquisa-visual/etapa-vertical/AUDITORIA-ADVERSARIAL-12-CASOS-E-CONSISTENCIA-DOSSIE-V001-V050.md) e [revisão proposta V1](etapa-4-pesquisa-visual/etapa-vertical/DOSSIE-PROVENIENCIA-V001-V050-REVISAO-PROPOSTA.md), também pendentes.

1. [Matriz consolidada de riscos e plano de validação](MATRIZ-CONSOLIDADA-DE-RISCOS-E-PLANO-DE-VALIDACAO.md) — 85 riscos estruturados, testes futuros especificados e cenas-padrão de regressão visual.
2. [Plano da Etapa 2 — validação prática](PLANO-ETAPA-2-VALIDACAO-PRATICA.md) — planejamento dos cinco experimentos progressivos de validação.
3. [Relatório do Experimento 1 — capacidade real do ambiente gráfico](RELATORIO-EXPERIMENTO-1-AMBIENTE-GRAFICO.md) — evidências medidas de Chrome headless/CDP, Canvas 2D, WebGL/SwiftShader, WebGPU, CPU e FFmpeg, com [evidências](evidencias/experimento-1/).
4. [Parecer independente — Experimento 1 e próxima etapa](PARECER-CHATGPT-EXPERIMENTO-1-E-PROXIMA-ETAPA.md) — aprovação com ressalvas para avançar ao Experimento 2, correções obrigatórias e estrutura exigida do relatório tipográfico.
5. [Relatório do Experimento 2 — núcleo tipográfico](RELATORIO-EXPERIMENTO-2-NUCLEO-TIPOGRAFICO.md) — shaping HarfBuzz+FreeType, clusters, acentos PT-BR, fonte variável (E6 executado), máscaras, controles negativos e matriz E1–E11, com [evidências](evidencias/experimento-2/) em texto e inventário SHA-256 dos binários não publicados pelo conector.
6. [Parecer independente — Experimento 2](PARECER-CHATGPT-EXPERIMENTO-2-REVISAO-INDEPENDENTE.md) — aprovação condicionada do núcleo de animação granular e complementação pontual obrigatória A–C.
7. [Adendo ao Experimento 2 — rasterização glyph-ID](ADENDO-EXPERIMENTO-2-RASTERIZACAO-GLYPH-ID.md) — prova glyph-ID end-to-end e matriz E1–E11 atualizada.
8. [Relatório — transferência das evidências visuais do Experimento 2](RELATORIO-TRANSFERENCIA-EVIDENCIAS-EXPERIMENTO-2.md) — pacote binário verificável por SHA-256 e pendências de transferência.
9. [Etapa 3 — validação prática integrada (vertical slice)](etapa-3-validacao-pratica/) — plano, relatório, código-fonte, configs, logs, métricas e manifests.

- [Etapa 4 — Pesquisa visual (piloto M001)](etapa-4-pesquisa-visual/README.md)
- [Auditoria cruzada do dossiê V001–V050](etapa-4-pesquisa-visual/etapa-vertical/AUDITORIA-CRUZADA-DOSSIE-V001-V050.md) — 77 achados; não constitui aprovação do corpus.

O motor definitivo ainda não foi implementado.
