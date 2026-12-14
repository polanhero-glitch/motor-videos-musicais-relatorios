# M247 — "drunk text" (Henry Moodie) — icatk (AMV tipográfico, palavra 3D ocluída e partículas)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — AMV Typography (44,7 s) em que cada verso é palavra-objeto 3D com brilho, raio e partículas, atravessada pela câmera e ocluída por personagens recortados. Sem duplicar obra/editor do corpus M001–M240/extras (grep no staging).

## Identificação e acesso
- Obra: fan edit de "drunk text", de Henry Moodie (versos exibidos conferem: "more than just someone / walked by", "destroy myself to keep a friend", "hiding away 'cause I was afraid / you said no"). **Editor/uploader: icatk (@icatk)** — descrição declara retorno após 2 anos, redes do editor e "Rm: @Eren-pk2do" (remake/inspiração creditada); assinatura "EDIT BY ICATK" dentro do vídeo (27,5–28,5 s) — **confiança de autoria: ALTA para a edição (conta + assinatura interna + crédito de remake declarado); faixa e anime de terceiro sem licença**.
- Fonte direta: https://www.youtube.com/watch?v=oz1CJoCGxkU — cópia local baixada sem login/conta (yt-dlp público) em 2026-12-14; publicado em 2024-04-08 (data da plataforma, ano conferido). **Status: LOCAL_COMPLETO** (44,654 s). Vídeo protegido **não redistribuído**.
- Licença: nenhuma de reutilização. Download não é licença.
- Arquivo: 1280×720 (16:9 cheio), 29,97 fps, H.264, 1.338 frames, SHA-256 `c98e097518671de821fb603465b7db247220d6bc96b6511e6f13d869c7841b61`. Área ativa y 0,00–0,99/x 0,00–0,99 nos instantes amostrados — conteúdo cheio, sem letterbox.
- Popularidade observada em 2026-12-14: 28.628 visualizações, 1.228 curtidas, 103 comentários. Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON) + contato 1 fps (45), **4 fps 100%** em folhas de 6 s (179), **8 fps em 3 janelas** (2,0–4,5; 15,0–17,5; 26,0–28,5 s — 60) e **12 fps em microevento** (27,0–28,5 s, 18; justificativa: o "NO" vermelho entra e a assinatura se monta em 1,5 s). **Total gerado e inspecionado: 302 thumbs** (+ capturas e crop). Inventário dos 1.338 frames é medição separada.

## Inventário temporal (observado/medido)
- Diff mediano 13,8, p90 24,41; 86 grupos diff ≥ 10, 6 cortes candidatos — movimento de câmera 3D contínuo com flashes. Áudio: RMS mediano 0,273, silêncio 0,2%, 13 onsets, sem escuta — sincronismo fino é hipótese.
1. **0–11 s — apresentação.** Céu de pôr-do-sol, vidro quebrando (1 s), "more than just someone" em arco ao redor do rosto recortado (2–3,5 s, 8 fps), "WALKED BY" cromado com raio azul (4–5 s), polaroid girando (7 s), personagem de cachecol com "be honest" (8 s).
2. **11–20 s — coração.** "oh" gigante, casal recortado entre nuvens (16–17 s), coração rosa crescendo e explodindo em fragmentos (18–19,5 s).
3. **20–29 s — negação.** Fundo branco, silhueta oclui "MYSELF" vermelho fragmentado (20,25–20,75 s), "TO KEEP" em perspectiva de chão (21,5 s), "AFRAID" com raios (22,5 s), porta com "HIDING" (23,5 s), "YOU SAID NO" com NO em vermelho e assinatura (27–28,5 s, 12 fps).
4. **29–44,7 s — retorno.** Polaroid "you said no" (29 s), lua/nuvens, coração "cross" entre o casal (33 s), closes dos personagens e grupo final (42–44 s).

## Análise de movimento por evento
- **Palavra-objeto 3D:** extrusão, cromo e glow; a câmera orbita e atravessa, gerando foreshortening e saída pelas bordas (4,0 s, 22,0 s). Refinamento 8 fps: "just someone" se escreve em arco letra a letra ao redor do rosto (2,75–3,5 s) — trajetória curva, não fade.
- **Máscara/oclusão:** personagens recortados na frente da palavra (20,5 s crop; 16–17 s) e palavra na frente do personagem — z-order alternado por verso. Partículas de neve/luz e raios como matéria de transição.
- **Tracking:** footage é anime recortado composto; a aderência palavra↔rosto é composição/keyframe em cena montada, não tracking de footage móvel. Não chamar de tracking.

## Técnica/visual
- Azul elétrico + branco + um único vermelho reservado à negação; fonte condensada itálica como sistema.
- Cada verso ganha um objeto (coração, porta, polaroid) — tipografia ancorada em coisa, não legenda.

## Leitura humanizada
Sensação de ler uma carta que explode em neon. Momento memorável: o coração fragmentando (19,25 s) e o NO vermelho (27,42 s). Defeitos: excesso de glow em trechos; cauda de closes sem tipografia (34–44 s).

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M247-negacao-em-vermelho](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M247-negacao-em-vermelho.md). Style: [STYLE-M247-azul-eletrico-coracao](../../BIBLIOTECA-DE-ESTILOS/STYLE-M247-azul-eletrico-coracao.md). Técnica: [TECH-M247-palavra-3d-ocluida-particulas](../../BIBLIOTECA-DE-TECNICAS/TECH-M247-palavra-3d-ocluida-particulas.md). Ideia original: num edit MPB, cada verso é palavra-objeto do motor ocluída por recorte, com uma única cor reservada à palavra de negação, sem objetos desta obra.

## Veredito
**ANALISADA_COMPLETA** (fan edit internacional, AMV tipográfico). Vertical: não (16:9 cheio). Limitações: sem escuta; anime de origem não identificado com certeza a partir dos metadados (não afirmado).

## Registro da passagem integral
Chrome sobre Xvfb, velocidade normal, muted, sem seek — `log-reproducao-integral-M247.json` (ended=true); player `player-passagem-integral-M247.html`; capturas `evidencias/M247/capturas-passagem-integral-M247.jpg`. Inspeção: contato 45 + 4 fps 179 + 8 fps 60 + 12 fps 18 = 302 thumbs em `~/workspace/motor-validacao/etapa-4-lote17/evidencias/M247/`.
