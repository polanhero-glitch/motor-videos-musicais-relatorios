# V023 — "Midweek Mood" (Motion Mami) — animação 2D flat de dança vertical (9:16)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — animação 2D flat (34,7 s, 15 fps) de dois dançarinos azuis sem rosto alternando em fundos azul/vermelho-escuro, corpo inteiro ocupando a coluna. Categoria da frente: animação 2D/3D vertical. Sem duplicar obra/editor do corpus M001–M250/extras (grep por "motionmami"/"Motion Mami" sem hits).

## Identificação e acesso
- Obra: "Midweek Mood 🪩", animação de dança publicada por **@motionmami (Motion Mami)**; legenda credita o áudio como mix "XXX Tentacion x Modjo" de @sanfrandiego e declara #motiongraphics #animation #dance. Marca d'água "@motionmami" visível no piso dos quadros (crop de 6,0 s). **Confiança de autoria: ALTA para a animação** (conta da animadora + watermark no quadro); música de terceiros sem licença demonstrada.
- Fonte direta: https://www.instagram.com/reel/DG1ZGX7vLQy/ — cópia local de análise interna baixada sem login/conta (yt-dlp público) em 2026-12-14; publicado em 2025-03-05 (upload_date dos metadados, ano conferido). **Status: LOCAL_COMPLETO** (34,733 s). Vídeo **não redistribuído**; evidências só em escala de análise.
- Licença: nenhuma de reutilização demonstrada. Download não é licença.
- Arquivo: 1080×1920 (**9:16**), 15 fps, VP9, 521 frames, SHA-256 `426bdc441099b7ab9baf5b0fb2cd1d42a7fd17741a3023a7b5b2ba8dcfb5d372`.
- **Vertical (medição): FORTE.** Área ativa a 1 fps (35 amostras): altura ativa mínima, mediana e máxima de 100%; cropdetect `1080:1920:0:0` em 33 de 33 amostras. Exemplos: 1,5 s y 0,00–1,00 (ativo 94,4%); 6,5 s y 0,00–1,00 (99,2%); 11,5 s y 0,00–1,00 (98,4%). Fundo chapado de duas faixas (parede/piso) preenche a coluna e o corpo inteiro dança entre o respiro superior e o piso baixo — composição nascida vertical, sem barras nem crop.
- Popularidade observada em 2026-12-14: 1.698 curtidas, 32 comentários (metadados públicos; visualizações não expostas). Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas com timestamp: contato 1 fps (35), **4 fps 100%** (139), **8 fps em 3 janelas** (8,5–11,0; 18,8–21,3; 22,8–25,3 s — 60) e **12 fps em microevento** (2,0–3,5 s, 18; justificativa: a primeira troca de dançarino/fundo e o zoom de escala acontecem em <0,5 s) + 2 crops (6,0 s e 28,0 s). **Total gerado e inspecionado: 254 thumbs** (manifesto amostragem-E.json). Inventário computacional dos 521 frames é medição separada; sem escuta de áudio — relação passo/batida é hipótese visual, não sincronismo medido.

## Inventário temporal (observado/medido)
- Diff mediano 4,48, p90 8,67; 3 cortes candidatos pelo limiar (9,53; 19,80; 23,73 s) e 23 grupos diff ≥ 10 — as trocas de dançarino são os eventos. Áudio (medição, sem escuta): RMS mediano 0,134, silêncio 0,9%, 74 onsets regulares (~0,47 s entre eles), compatível com batida de house, sem prova de sincronismo fino. Dois personagens: **A** = jaqueta rosa, camiseta creme, calça preta, fundo azul vivo; **B** = conjunto rosa/vermelho, fundo azul-marinho quase preto. Ambos de pele azul, sem rosto, tênis branco.
1. **0–3,0 s — dançarino A abre.** Passos laterais e giro de tronco no fundo azul (0–2,25 s); a escala encolhe de repente (2,33 s, janela 12 fps) como se a câmera recuasse, e ele segue dançando menor (2,42–3,0 s).
2. **3,0–4,2 s — entra B no escuro.** Corte de fundo/personagem (3,08 s): B dança de perfil no azul-marinho, braços abertos (3,5 s).
3. **4,2–5,0 s — A pequeno.** A volta miniaturizado no centro do azul vivo (4,25–5,0 s) — respiro cômico de escala.
4. **5,0–9,5 s — B grande.** B ocupa quase a altura toda, de costas e de perfil, braço erguido (5,25–6,25 s; crop de 6,0 s mostra silhueta limpa e watermark no piso); depois encolhe e dança menor até a troca (6,5–9,38 s, janela 8 fps).
5. **9,5–12,4 s — A em close de corpo.** A volta grande, inclina o tronco e aponta (9,5–10,5 s), recua de escala (10,75 s) e dança menor (11–12,25 s).
6. **12,4–15,4 s — B alterna escala.** B pequeno (12,5 s), grande de perfil (12,75–13,75 s), pequeno de novo (14–14,5 s) e gigante de costas com braço erguido (14,75–15,25 s).
7. **15,4–19,8 s — A sustenta.** Sequência mais longa de A: joelho erguido, passos cruzados e giros (15,5–18,0 s); B faz uma entrada curta com chute e braço alto (18,25–19,68 s, janela 8 fps).
8. **19,8–23,7 s — A, depois B.** A dança de frente com passos marcados (19,8–21,75 s); B responde com giros e braços abertos no escuro (22,0–23,55 s, janela 8 fps).
9. **23,7–34,7 s — alternância final.** A (23,68–24,68 s), B grande e pequeno (24,8–27,75 s; crop de 28,0 s já é B em pose aberta), A em passos largos (28,25–31,5 s) e B fechando com braço erguido e giro (31,75–34,5 s), sem pose final congelada — corta no movimento, pronto para loop.

## Análise de movimento por evento
- **Troca de dançarino = corte de fundo:** antes/durante/depois a 8 fps (9,38 s B no escuro → 9,50 s A no azul; 19,68 s B → 19,80 s A; 23,55 s B → 23,68 s A) mostram corte seco simultâneo de personagem, paleta e luz — a alternância é a estrutura, como verso/resposta.
- **Escala como gag e ritmo:** o mesmo dançarino aparece gigante (preenche a coluna), médio e miniatura no centro (4,25 s; 10,75 s; 30,0 s) sem mudar o cenário de duas faixas; a 12 fps a redução de 2,25→2,33 s é salto de escala entre quadros amostrados, não zoom suave — método exato (corte vs. escala animada rápida) indeterminado nesta amostragem.
- **Animação a 15 fps:** poses-chave legíveis, sem borrão; o corpo flat deforma pouco (jaqueta e calça são massas de cor), e o tênis branco funciona como marcador de passo.
- **Tracking:** não há footage; nada a rastrear. Não chamar de tracking.

## Técnica/visual
- Flat design radical: 4–5 cores por cena, sem contorno, sem rosto, sem sombra além da faixa do piso.
- Cenário mínimo de duas faixas horizontais (parede/piso) que ancora o corpo e deixa a altura para o gesto.
- Watermark discreta no piso, integrada à cena em vez de sobreposta no centro.

## Leitura humanizada
Sensação de festa de quarta-feira no quarto: dois amigos se revezando na pista imaginária, um no azul do dia e outro no escuro da balada. Gancho: o corpo azul sem rosto já dançando no primeiro segundo, estranho e simpático. Momento memorável: B gigante de costas com o braço erguido (6,0 s) e o A miniatura perdido no azul (4,5 s). Defeitos: repetição de passos ao longo de 34,7 s, fundo vazio que pode cansar, e 15 fps que em tela grande mostra o passo da animação.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-V023-corpo-inteiro-eixo](../../principios/PRINCIPIO-V023-corpo-inteiro-eixo.md). Style: [STYLE-V023-flat-azul-vermelho](../../estilos/STYLE-V023-flat-azul-vermelho.md). Técnica: [TECH-V023-alternancia-dois-dancarinos](../../tecnicas/TECH-V023-alternancia-dois-dancarinos.md). Ideia original: no motor, personagens flat próprios alternando por corte de paleta/fundo, com escala variável do corpo na coluna e piso de duas faixas — sem reutilizar os dançarinos, a paleta exata ou a música desta obra.

## Veredito
**ANALISADA_COMPLETA** (animação 2D vertical de dança). **Vertical 9:16 de verdade: SIM, FORTE** (medição acima; arquivo 1080×1920). Limitações: sem escuta; método da mudança de escala indeterminado na amostragem.

## Registro da passagem integral
Chrome sobre Xvfb, velocidade normal, muted, sem seek — `log-reproducao-integral-V023.json` (ended=true, posição final 34,733 s = duração). Inspeção: contato 35 + 4 fps 139 + 8 fps 60 + 12 fps 18 + 2 crops = 254 thumbs em `~/workspace/motor-validacao/etapa-vertical-v1/evidencias/V023/`.
