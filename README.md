# Motor de vídeos musicais — relatórios

Relatórios de investigação e planejamento do motor de criação e renderização de vídeos musicais, com foco em edits elaborados de MPB para TikTok.

## Relatórios
**Documento principal:** [Plano-mestre — roadmap para qualidade audiovisual profissional](PLANO-MESTRE-ROADMAP-QUALIDADE-PROFISSIONAL.md) — direção central, estado comprovado, gates, validação, arquitetura e caminho até vídeos profissionais.
**Estado atual:** [ESTADO-ATUAL-DO-PROJETO.md](ESTADO-ATUAL-DO-PROJETO.md) — próxima ação autorizada, pendências e atividades bloqueadas.
**Últimos resultados:** corpus M001–M250 fechado com ressalvas; [parecer independente V001–V050](PARECER-INDEPENDENTE-AUDITORIA-VISUAL-V001-V050.md) emitido com ressalvas no escopo visual amostrado; [resposta da Muse](etapa-4-pesquisa-visual/etapa-vertical/RESPOSTA-MUSE-PARECER-VISUAL-V001-V050.md) publicada (50/50 achados aceitos, 0 contestados). **Especificação Integrada v1 publicada e revisada independentemente com aprovação e ressalvas**: [especificação](ESPECIFICACAO-INTEGRADA-V1.md), [rastreabilidade](MATRIZ-REQUISITOS-RASTREABILIDADE.md), [validação e gates](MATRIZ-VALIDACAO-E-GATES.md), [decisões em aberto](REGISTRO-DECISOES-EM-ABERTO-ANGELO.md), [parecer independente](PARECER-INDEPENDENTE-ESPECIFICACAO-INTEGRADA-V1.md). Preparação documental do E4 concluída para revisão independente: [protocolo](PROTOCOLO-E4-SINCRONIZACAO-MUSICAL.md), [plano do piloto](PLANO-PILOTO-E4-SILABA-CANTADA.md), [matriz de anotação humana](MATRIZ-ANOTACAO-HUMANA-E4.md) e [manifesto do corpus](MANIFESTO-CORPUS-E4.md) (modelo vazio, nenhum áudio inserido). Execução do piloto E4, E3/E5, arquitetura e implementação seguem sem autorização.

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

**Último parecer independente:** [Auditoria visual V001–V050](PARECER-INDEPENDENTE-AUDITORIA-VISUAL-V001-V050.md) — concluída no escopo amostrado, aprovada com ressalvas como corpus de referências visuais; não valida integralmente vídeos-fonte, áudio, sincronismo, autoria, licenças, métricas ou mecanismos internos. Nenhuma classificação FORTE/FRACO foi alterada. A Muse respondeu aos achados em [RESPOSTA-MUSE-PARECER-VISUAL-V001-V050.md](etapa-4-pesquisa-visual/etapa-vertical/RESPOSTA-MUSE-PARECER-VISUAL-V001-V050.md) (50/50 aceitos, 0 contestados, correções propostas sem sobrescrever originais). A Especificação Integrada v1 foi revisada independentemente com aprovação e ressalvas ([parecer](PARECER-INDEPENDENTE-ESPECIFICACAO-INTEGRADA-V1.md)); a preparação documental do E4 foi produzida a partir das ressalvas R1/R2 e aguarda revisão independente, sem execução do piloto.