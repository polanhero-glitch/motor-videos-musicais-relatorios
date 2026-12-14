# TECH-V039 — onomatopeia como quadro
Referência: [ANALISE-V039](../lote-v2/V039/ANALISE-V039.md).
- **O que acontece:** painéis parados com trocas secas frequentes (24 grupos em 16,8 s); a onomatopeia substitui o efeito animado.
- **Defeito instrutivo:** troca rápida + balão pequeno = ilegível; horror não pode custar a leitura.
- **Parâmetros observados:** diff mediano 0,07, p90 18,69.
- **Implementação no motor:** quadros com duração mínima de leitura e letra-efeito em camada própria.
