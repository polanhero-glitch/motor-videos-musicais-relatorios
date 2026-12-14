# TECH-V015 — Dissolve de expressão com rosto parado
Referência: [ANALISE-V015](../lote-v1/V015/ANALISE-V015.md).
- **O que acontece:** duas expressões se fundem com o rosto na mesma posição/escala (12,33–12,42 s, janela 12 fps: olhos duplicados durante a fusão); antes sorriso contido, depois sorriso aberto. A emoção troca sem o quadro se mover.
- **Apoio:** fades ao preto (4,0–4,88; 8,75–9,75 s) como respiro entre blocos de emoção; zoom lento contínuo dentro de cada expressão.
- **Parâmetros observados:** dissolve de ~0,2 s; fades de ~0,9 s; vinheta de assinatura de ~3,7 s (longa demais).
- **Implementação no motor:** crossfade entre estados de um mesmo rosto desenhado, alinhados por posição dos olhos; declarar dissolve, não morph, se não houver deformação demonstrável.
