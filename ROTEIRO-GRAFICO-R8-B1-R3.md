# Roteiro gráfico completo — R8-B1-R3-A (aguardando aprovação de Angelo)

Data: 15/12/2026 · Status: `WAITING_FOR_STORYBOARD_APPROVAL` · **Nenhum render autorizado.**
Manifesto imutável: `R8-B1-R1-M1` — “Chove Chuva”, Jorge Ben (1963), recorte 28,0–42,2 s, 14,2 s, 1080×1920, 30 fps, 426 quadros. Áudio, letra e tempos aprovados não mudam.

## 1. Conceito autoral — “A palavra é a rua”

**Ideia central:** a voz constrói uma rua fotográfica em profundidade e a câmera atravessa a própria palavra; Jorge não ilustra a chuva — ele ocupa, oclui e empurra a tipografia como quem atravessa a cena.

**Sinopse visual:** abre no escuro azul-petróleo com o título como janela fotográfica (foto dentro das letras). A primeira palavra vira arquitetura atrás do Jorge com violão. A palavra sustentada tomba em plano 3D, enche de tinta/refração e ganha ecos. No respiro, a câmera mergulha pelo “O” e sai num corredor de colagem fotográfica. A segunda frase volta maior: faixa tipográfica atravessa atrás e à frente dos recortes, túnel de ecos, zoom que estoura o quadro e fecho com a palavra esticada como borracha até revelar a composição inteira.

**Tese estética:** impacto de edit profissional vem de profundidade, oclusão e transformação causal — não de forma bonitinha flutuando. Cada efeito nasce do anterior: máscara → arquitetura → plano 3D → travessia → eco → estouro.

**Diferença da versão rejeitada:** nada de cartaz, arco, sol, nuvens geométricas, chuva decorativa, poça, placa, palavra caindo ou deriva lenta. Aqui há foto real recortada, preto/azul profundo, coral e amarelo elétrico, câmera que nunca assenta, palavra-objeto em 3D e transições por máscara/travessia.

**Paleta/materiais:** fundo preto-azulado `#06121c`, azul-petróleo `#0b3b4a`, coral `#ff4a2d`, amarelo `#ffd21f`, branco quente `#fff4e0`, ciano `#19c3d6`. Fotos de época tratadas em duotone/retícula fina, recortes com sombra real e contorno de separação, grão fotográfico sutil (não papel), vinheta só nas bordas.

**Tipografia:** Dela Gothic One (OFL, já na biblioteca) para palavras protagonistas — pesada, arquitetônica, aguenta máscara e extrusão; Anton (OFL) para título/assinatura e `@tchelo.mp4`. Shaping único por palavra, clusters preservados, deformação só em máscara/plano, nunca glitch.

## 2. Roteiro plano a plano (sem lacunas)

Tempos relativos ao recorte aprovado. Palavra visível no ataque exato; nenhuma permanece após a próxima começar (`display_end <= next_start`).

### P01 · 0,00–0,45 — Gancho: título-janela
- **Função:** prender em menos de meio segundo e apresentar título completo.
- **Tela:** fundo preto-azulado; “CHOVE” / “CHUVA” gigantes (72% da largura), foto do Jorge jovem com violão **dentro das letras** (máscara tipográfica), contorno branco fino; assinatura “JORGE BEN · 1963” pequena em Anton amarelo, y≈1500.
- **Câmera/movimento:** push-in rápido 1,18→1,04 ease-out, leve rotação −2°→0°; foto interna deriva em sentido oposto (parallax dentro da máscara).
- **Transição:** no ataque de 0,45, flash branco de 2 quadros + corte seco.
- **Referências:** M243 (máscara tipográfica), M001 (câmera que não assenta), M061 (frase-gancho).

### P02 · 0,45–1,69 — “chove” arquitetura
- **Função:** primeira palavra vira cenário; Jorge entra como corpo que oclui.
- **Tela:** fundo azul-petróleo com retícula fotográfica ampliada; “CHOVE” branco quente ocupando 92% da largura, altura ≈38% do quadro, atrás do recorte do Jorge com violão (55% da largura, centro-direita, sombra projetada sobre as letras). Letras nascem uma a uma, stagger 45 ms, de coral translúcido borrado para branco sólido em 150 ms.
- **Câmera:** dolly-out contínuo 1,22→1,08 + pan esquerda→centro; palavra e foto derivam em velocidades distintas (parallax real).
- **Efeito protagonista:** oclusão corpo×palavra — o violão cobre o miolo do “O/V”, pontas legíveis.
- **Referências:** M017 (palavra-cenário, 24,3–25,7 s), M115 (palavra atrás do corpo, 49,5–52 s), M001.

### P03 · 1,69–3,82 — “chuva” sustentada: plano 3D que enche
- **Função:** o sustento vocal vira transformação contínua, sem palavra parada.
- **Tela:** corte seco no ataque; “CHUVA” coral em plano 3D tombado (perspectiva: topo menor, base maior), extrudada com laterais azul-escuras; Jorge menor (38%) em primeiro plano esquerdo ocluindo a primeira letra. Dentro das letras, nível de tinta ciano sobe de 0→85% durante o sustento, com refração leve na borda do nível; ecos translúcidos da palavra surgem atrás a cada ~0,5 s (máx. 3), deslocados para cima.
- **Câmera:** órbita curta esquerda→direita (parallax entre ecos, palavra e Jorge), nunca parada; no fim do sustento, push-in curto +6%.
- **Saída:** tinta cobre a palavra inteira e vira mancha que oclui a troca (sem fade).
- **Referências:** M236 (frase-plano 3D vertical, 5–15 s), M225 (plano 3D ocluído), M014 (eco tipográfico, 61–62 s), M005 (oclusão por mancha, 15,2–16,6 s).

### P04 · 3,82–4,08 — Respiro: mergulho pelo “O”
- **Função:** transição-travessia; o silêncio vira movimento.
- **Tela:** a mancha recua revelando só o “O” gigante de “CHOVE” como portal; câmera mergulha pelo centro do “O” com blur direcional; dentro, corredor de fotos recortadas em camadas (Jorge em épocas diferentes, duotones) passando dos dois lados.
- **Referências:** M159 (zoom através da palavra), M207 (mergulho no “O”, 2,5 s), M102 (câmera entre camadas, 1,8–5 s).

### P05 · 4,08–4,64 — “chove” faixa que atravessa
- **Tela:** sai do corredor para fundo coral; faixa “CHOVE CHOVE CHOVE” maior que o quadro atravessa da direita para a esquerda em translação constante, passando **atrás** do Jorge (centro, terno vermelho) e **à frente** nas bordas por z-order dividido; palavra cantada é a central, branca; repetições laterais em contorno.
- **Câmera:** acompanha a faixa em pan contrário, criando velocidade relativa.
- **Referências:** M241 (faixa tipográfica com oclusão), M097 (palavra-arquitetura).

### P06 · 4,64–5,12 — “sem”: palavra espremida
- **Tela:** dois blocos fotográficos (close do rosto / violão) deslizam das laterais e **espremem** “SEM” amarelo no centro; letras deformam em escala horizontal 1,0→0,72 com squash vertical, sem perder leitura; fundo preto.
- **Função:** conectivo curto vira gesto físico, não legenda.
- **Referências:** M038 (morfose/deformação, 20–30 s), M220 (deformação de borracha, 6,42–7,42 s).

### P07 · 5,12–6,60 — “parar”: borracha e eco congelado
- **Tela:** blocos abrem de repente; “PARAR” branco estica horizontalmente até 118% da largura (letras das pontas saem do quadro), depois recua para 96% com overshoot mínimo; rastro-fantasma das posições anteriores a 18% de opacidade (3 fantasmas); flash de 2 quadros no ataque.
- **Câmera:** push-in curto no ataque, dolly-out no sustento.
- **Referências:** M220, M148 (rastro-fantasma), M001 (flash+blur).

### P08 · 6,60–7,66 — Instrumental: corredor de colagem
- **Função:** respiro sem palavra inventada; mostrar profundidade e preparar a volta maior.
- **Tela:** câmera avança por corredor vertical de fotos recortadas em 4 profundidades (Jorge jovem, palco, perfil, dança), cada camada com sombra e velocidade própria; `@tchelo.mp4` aparece **gravado na lateral de uma foto-cartão** que passa em primeiro plano (diegético, fora da linha da letra), legível por ~0,6 s.
- **Referências:** M140 (câmera atravessa colagem), M231 (colagem vertical em camadas), M121 (através de superfícies).

### P09 · 7,66–8,85 — “chove” volta maior: page-curl
- **Tela:** página fotográfica vira com curl mascarado revelando fundo amarelo elétrico; “CHOVE” preto gigante entra letra a letra (stagger 40 ms) atrás do Jorge dançando (recorte em movimento de deriva + balanço ±1,5°); speed lines fotográficas (retícula ampliada) amplificam velocidade.
- **Referências:** M243 (page-curl), M017, M001.

### P10 · 8,85–11,13 — “chuva” túnel de ecos (clímax)
- **Função:** maior sustento = maior profundidade.
- **Tela:** fundo preto-azulado; “CHUVA” repetida em 5 planos 3D recuando em túnel (cada eco menor, mais azul, mais borrado), câmera voa para dentro do túnel em direção ao ponto de fuga entre o “U” e o “V”; Jorge em primeiro plano direito oclui parte do plano frontal; partículas de tinta ciano (não chuva) derivam entre planos com parallax; palavra frontal coral legível o tempo todo.
- **Câmera:** voo contínuo ease-in-out, rotação acumulada ≤4°, nunca assenta.
- **Referências:** M207 (câmera virtual por tipografia 3D), M236, M247 (palavra 3D ocluída com partículas, 20,5 s), M014.

### P11 · 11,18–11,75 — “chove” estoura o quadro
- **Tela:** sai do túnel com zoom até “CHOVE” branco estourar as bordas (blur de movimento), corte seco no pico para fundo coral.
- **Referências:** M245 (zoom estoura quadro), M159.

### P12 · 11,75–12,29 — “sem” inversão
- **Tela:** “SEM” preto sobre coral, depois inversão instantânea coral sobre preto no meio da palavra (2 quadros de flash); blocos fotográficos voltam a espremer, agora na vertical.
- **Referências:** M140 (inversão de fundo, 13–19 s), M038.

### P13 · 12,29–13,36 — “parar” final: acumulação
- **Tela:** “PARAR” nasce letra a letra em Dela Gothic, cada letra com eco extrudado; palavra inteira acumula 3 instâncias (frontal branca, atrás coral e ciano deslocadas) e estica até as pontas saírem; Jorge pequeno sobre a última letra como escala (miniatura sobre a palavra).
- **Referências:** M014 (acumulação), M207 (miniatura sobre a frase, 19–19,5 s), M220.

### P14 · 13,36–14,20 — Fecho: revelar o conjunto
- **Tela:** dolly-out final revela a composição completa: túnel de ecos ao fundo, “PARAR” frontal, Jorge, título pequeno “CHOVE CHUVA — JORGE BEN · 1963” e `@tchelo.mp4` na base dentro da safe area; movimento continua até o último quadro (sem hold parado, sem fade para preto).
- **Referências:** M001 (dolly-out), M095 (travessia contínua).

## 3. Regras de execução do roteiro

- Safe area: texto essencial entre y 240–1680, margens laterais ≥70 px; `@tchelo.mp4` fora da linha da letra.
- Nenhuma palavra sobre o rosto; oclusão só no corpo/violão e nas pontas da palavra.
- Sem glitch em letra; sem bounce exagerado; flash só 2 quadros e nunca em sequência rápida (segurança fotossensibilidade).
- Câmera nunca assenta: velocidade mínima de escala ≈0,15%/quadro ou deriva ≥2 px/quadro @1080 (medido em M001).
- Cada plano tem um efeito protagonista; o resto serve a ele. Nada de empilhar preset.

## 4. Parada

Este roteiro aguarda aprovação explícita de Angelo do texto exato. Silêncio não é aprovação. Só depois poderá ser autorizada a produção da prévia.
