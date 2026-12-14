# TECH-V022 — Generativo espelhado com colapso/expansão e inversão
Referência: V022 (TouchDesigner declarado; diff mediano 9,57, p90 28,82).
- **Sistema de fios:** curvas generativas densas geram textura e forma ao mesmo tempo; o crop de 5,0 s mostra grão e fios individuais, não vetor limpo.
- **Espelhamento em screen-space:** kaleidoscópio sobre o desenho 2D; não é 3D construído nem tracking.
- **Dois gestos rítmicos:** colapso (rede vira feixe/nó) e expansão (estrela toca as bordas), alternando em frações de segundo.
- **Inversão de polaridade:** preto↔branco sem dissolve, confirmada a 12 fps (12,48→12,57 s). Exige teto de frequência por segurança fotossensível.
- **Para o motor:** parametrizar densidade de fios, simetria, raio de expansão e inversão pelo envelope/onsets medidos do áudio, renderizando a 60 fps para o fio fino não aliasar.
