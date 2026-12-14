# TECH-V013 — Câmera virtual sobre painel estático (pan/zoom de leitura)
Referência: [ANALISE-V013](../lote-v1/V013/ANALISE-V013.md).
- **O que acontece:** pan lento descendo/acompanhando o personagem e zoom de aproximação sobre arte estática (ex.: 15,5–17,25 s, janela 8 fps), com troca de painel a cada ~2 s. Quem se move é a câmera; parallax entre camadas não foi demonstrado nas folhas.
- **Defeito instrutivo:** zoom apertado demais vira faixa com preto em cima/embaixo (celular "FRIENDS", 3,88–5,75 s) e corta balões (29–31,75 s) — o limite do método é a resolução/enquadramento do painel.
- **Parâmetros observados:** velocidade de pan baixa e constante; cortes de painel secos; nenhum elemento animado dentro do painel além da câmera.
- **Implementação no motor:** câmera 2D com pan/zoom keyframed sobre arte em camadas; se houver separação personagem/fundo, declarar parallax só com deslocamento mensurável entre camadas.
