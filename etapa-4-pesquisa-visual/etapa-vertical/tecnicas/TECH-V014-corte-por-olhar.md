# TECH-V014 — Corte escondido em massa de cor / por olhar
Referência: [ANALISE-V014](../lote-v1/V014/ANALISE-V014.md).
- **O que acontece:** a troca de personagem acontece dentro de um quadro cheio de cabelo rosa (5,92 s, janela 12 fps 5,5–6,8 s): antes olhar frontal, depois perfil em outra luz. A massa de cor semelhante esconde o corte seco; morph não demonstrável.
- **Variantes na mesma peça:** corte do salto para o perfil (2,37 s) e do picolé para o uniforme (12,45 s) — sempre de um detalhe grande para o próximo retrato.
- **Parâmetros observados:** cada presença dura 3–5 s; o quadro-ponte é 1 frame de cor cheia.
- **Implementação no motor:** escolher o frame de maior cobertura de cor dominante como ponto de corte entre cenas; declarar corte seco, não transição.
