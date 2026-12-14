# TECH-V038 — slideshow painel 2s
Referência: [ANALISE-V038](../lote-v2/V038/ANALISE-V038.md).
- **O que acontece:** slideshow de painéis de ~2 s com troca curta; diff mediano 0,01 prova a imobilidade.
- **Defeito instrutivo:** sem pan/zoom, a duração de cada painel é o único ritmo — 2 s é o teto antes de cansar.
- **Parâmetros observados:** 8 painéis em 16 s.
- **Implementação no motor:** sequência de quadros com duração keyframed e micro-zoom opcional declarado, sem fingir animação.
