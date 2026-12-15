# Motor de vídeos musicais — relatórios

Relatórios de investigação e planejamento do motor de criação e renderização de vídeos musicais, com foco em edits elaborados de MPB para TikTok.

## Relatórios
**Documento principal:** [Plano-mestre — roadmap para qualidade audiovisual profissional](PLANO-MESTRE-ROADMAP-QUALIDADE-PROFISSIONAL.md) — direção central, estado comprovado, gates, validação, arquitetura e caminho até vídeos profissionais.
**Estado atual:** [ESTADO-ATUAL-DO-PROJETO.md](ESTADO-ATUAL-DO-PROJETO.md) — próxima ação autorizada, pendências e atividades bloqueadas.
**Último resultado da Muse:** [Resolução do critério de proveniência V001–V050](etapa-4-pesquisa-visual/etapa-vertical/RESOLUCAO-CRITERIO-PROVENIENCIA-V001-V050.md) — regra P/E/L aplicada aos 50 IDs; ainda requer validação independente. **Próxima tarefa da Muse:** [Validar independentemente a matriz P/E/L](INSTRUCAO-MUSE-VALIDACAO-INDEPENDENTE-MATRIZ-PROVENIENCIA-V001-V050.md) — auditar evidência dos 20 casos E comprovado, conferir matriz/contagens e propor correções sem editar o dossiê.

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
