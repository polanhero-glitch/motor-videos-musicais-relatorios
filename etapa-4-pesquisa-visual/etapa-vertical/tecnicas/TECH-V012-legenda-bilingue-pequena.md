# TECH-V012 — Legenda bilíngue pequena em ponto fixo
Referência: [ANALISE-V012](../lote-v1/V012/ANALISE-V012.md).
- **O que acontece:** duas linhas pequenas (persa acima, inglês abaixo) no mesmo ponto do peito, trocando por corte de texto dentro do plano (2,0; 3,25; 7,0; 10,25 s), inclusive sem trocar o plano (7,0 s). Screen-space: quando há push-in, o texto não acompanha o corpo.
- **Por que funciona:** o texto é pequeno o bastante para não competir com o rosto e fixo o bastante para o olho saber onde ler; a troca de frase vira o único "corte" dentro do plano longo.
- **Limite observado:** em tela pequena a legenda some; contraste depende do fundo (sobre a gola de pele, 3,25 s, lê pior).
- **Implementação no motor:** camada de texto com posição/tamanho relativos à altura, troca por keyframe de conteúdo, sombra leve para legibilidade — sem fingir tracking.
