# TECH-V011 — Flash de cor + corte seco (e retângulo que toma a tela)
Referência: [ANALISE-V011](../lote-v1/V011/ANALISE-V011.md).
- **O que acontece:** sobre o mesmo plano do sorriso forçado, uma camada vermelha com textura de meio-tom pulsa com dois picos de exposição (17,17 e 17,67 s, janela 12 fps 17,0–18,0 s); em ~17,8 s, corte seco para o corpo inteiro na escada. O flash prepara o corte sem ser transição suave.
- **Segunda transição:** um retângulo de vídeo inclinado em screen-space escala/gira sobre o palco e cobre o quadro (23,12–23,88 s, 8 fps) — z-order simples, sem tracking.
- **Parâmetros observados:** flash de ~0,65 s total; picos de ~0,1 s; retângulo leva ~0,75 s para cobrir a tela.
- **Implementação no motor:** camada de cor+textura com envelope de opacidade em dois picos sincronizável ao onset medido; plano inclinado com escala/rotação keyframed como wipe. Declarar como screen-space, não tracking.
