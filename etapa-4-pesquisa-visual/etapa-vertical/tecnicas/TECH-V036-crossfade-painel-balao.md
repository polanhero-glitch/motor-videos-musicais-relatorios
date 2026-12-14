# TECH-V036 — crossfade painel balao
Referência: [ANALISE-V036](../lote-v2/V036/ANALISE-V036.md).
- **O que acontece:** painéis quase parados ligados por crossfade curto (~0,4 s, ex. 16,0–16,38 s) e um corte seco no impacto (14,167 s).
- **Defeito instrutivo:** painel parado por ~5 s na abertura cansa; o crossfade salva a troca, não a duração.
- **Parâmetros observados:** diff mediano 2,85; 10 trocas em 24 s.
- **Implementação no motor:** dissolução keyframed entre quadros em camadas + corte seco reservado ao acento; declarar parallax só com deslocamento mensurável.
