# TECH-V023 — Alternância por corte de paleta e escala do corpo
Referência: V023 (34,7 s, 15 fps, trocas confirmadas a 8/12 fps).
- **Corte de mundo:** personagem, fundo e luz trocam no mesmo quadro (9,38→9,50 s; 19,68→19,80 s) — estrutura de verso/resposta sem transição.
- **Escala como evento:** saltos de tamanho do corpo (gigante→miniatura em 2,25→2,33 s) funcionam como acento rítmico e gag; método exato indeterminado na amostragem, efeito claro.
- **15 fps legível:** poses-chave espaçadas, massas de cor sem deformação complexa; funciona porque a silhueta é simples.
- **Âncora de piso:** faixa inferior fixa dá referência para o passo e para a watermark discreta.
- **Para o motor:** gerar personagens flat parametrizados (paleta, escala, pose) alternando por corte seco sincronizado a onsets medidos, com cenário mínimo de duas faixas.
