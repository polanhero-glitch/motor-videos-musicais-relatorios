# M239 — "RUDE!" (Hearts2Hearts) — mosyenboy (mograph de desktop: nuvem, balão e jogo pixel)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — kinetic typography mograph (17,1 s) que encena o verso em interfaces: céu com nuvem-letra, balões de fala, área de trabalho antiga, jogo pixel tipo dinossauro e player de mídia. Sem duplicar obra/editor do corpus M001–M230/extras.

## Identificação e acesso
- Obra: fan edit de "RUDE!", de Hearts2Hearts (legenda declara). **Editor/uploader: noel (@mosyenboy)** — legenda: "here's some low cortisol kinetic typography / RUDE! by Hearts2Hearts / #kpop #motiondesign #aftereffects" — **confiança de autoria: ALTA (conta do editor + software declarado); faixa e fotos de terceiros**.
- Fonte direta: https://www.instagram.com/reel/DVdFKKkk84J/ — cópia local sem login em 2026-12-14; publicado em 2026-03-04 (ano conferido). **Status: LOCAL_COMPLETO** (17,067 s). Não redistribuído.
- Licença: nenhuma. Download não é licença.
- Arquivo: 1348×1078 (**~5:4 cheio, não vertical**; conteúdo preenche o quadro, área ativa x 0–1/y 0–1 nos momentos de céu/desktop), 30 fps, VP9, 511 frames, SHA-256 `4b25d6019d5e9df2d33f3286fecaa6b794c514bddb0a744f551c122f48129f5b`.
- Popularidade em 2026-12-14: 131.908 curtidas, 171 comentários. Separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted (log JSON) + contato 1 fps (17), **4 fps 100%** (68), **8 fps 3 janelas** (0,0–2,5; 4,0–6,5; 12,0–14,5 s — 60), **12 fps microevento** (4,5–6,0 s, 18; justificativa: a palavra "Attitude" se multiplica em pílulas pela tela). **Total gerado e inspecionado: 163 thumbs** (+ capturas e crop).

## Inventário temporal (observado/medido)
- Diff mediano 6,51, p90 18,47; 31 grupos diff ≥ 10, 3 cortes candidatos (6,63; 13,0; 13,97 s). Áudio RMS mediano 0,133, silêncio 3,5%, sem escuta.
1. **0–4 s — céu e balões.** Pílula "acting" sobre branco (0 s); colina verde e nuvem em forma de letra (1 s); foto circular com balão de fala coreano (2–3 s); caractere coreano com alças de seleção de editor de imagem (4 s) — a tipografia é tratada como objeto selecionável.
2. **4–7 s — multiplicação.** "Attitude" em pílulas de tamanhos variados cobre a tela como ícones de desktop (5 s, 12 fps); janela de mensagem com foto e "I'm not bad..." (6 s).
3. **7–11 s — jogo e player.** Janela de jogo pixel com "YOU CAN MAKE ME ACT RIGHT" e cactos (7–8 s); nuvem "RUDE!" sobre player de mídia (9 s); foto circular com balão (10 s); céu com caractere solto (11 s).
4. **11–17 s — repetição e fecho.** Pílulas coreanas multiplicadas (12 s), janela de mensagem "Stella..." (13 s), jogo pixel ampliado "YOU CAN M / MAKE ME ACT" (14–15 s), ícone solitário no céu (16 s).

## Análise de movimento por evento
- **Interface como cenografia:** cada verso mora num elemento de UI (balão, pílula, janela, jogo, player) — sistema coerente, trocas por zoom/pan de "câmera de desktop".
- **Multiplicação:** a palavra-pílula se replica em escala variada até virar textura de ícones (5 s e 12 s).
- **Tracking:** sem footage móvel; fotos circulares são recortes compostos. Não demonstrado.

## Técnica/visual
- Azul céu/branco/verde colina, estética de desktop antigo e papelaria digital; coreano e inglês misturados como grafismo.
- Ritmo "low cortisol" declarado: movimentos suaves, sem glitch — contraste com o velocity dominante do bloco.

## Leitura humanizada
Sensação de abrir um computador antigo fofo onde a música mora nas janelas. Momento memorável: a nuvem "RUDE!" sobre o player (9 s). Defeitos: versos em coreano sem tradução para quem não lê; abertura branca quase vazia.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M239-o-verso-mora-na-interface](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M239-o-verso-mora-na-interface.md). Style: [STYLE-M239-ceu-desktop-antigo](../../BIBLIOTECA-DE-ESTILOS/STYLE-M239-ceu-desktop-antigo.md). Técnica: [TECH-M239-palavra-pilula-multiplicada](../../BIBLIOTECA-DE-TECNICAS/TECH-M239-palavra-pilula-multiplicada.md). Ideia original: edit MPB em que cada verso mora num objeto de interface desenhado pelo motor (janela, balão, player), sem copiar este desktop.

## Veredito
**ANALISADA_COMPLETA** (fan edit internacional, mograph). Vertical: não (~5:4). Tracking: não demonstrado. Limitações: sem escuta.

## Registro da passagem integral
Chrome/Xvfb, velocidade normal, muted, sem seek — log `ended=true`. Inspeção: 17 + 68 + 60 + 18 = 163 thumbs em `~/workspace/motor-validacao/etapa-4-lote16/evidencias/M239/`.
