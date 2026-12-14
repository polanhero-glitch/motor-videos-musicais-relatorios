# M249 — "On My Way" (Alan Walker, Sabrina Carpenter & Farruko) — subz.motion (mograph de interface, jornal e mapa)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — mograph quadrado (33,9 s) em que a letra atravessa interfaces reais compostas: agenda, notas, busca, rede social, jornal impresso e mapa com pin ancorado. Sem duplicar obra/editor do corpus M001–M240/extras (grep no staging).

## Identificação e acesso
- Obra: fan edit de "On My Way", de Alan Walker, Sabrina Carpenter & Farruko (declarado na legenda; versos exibidos conferem). **Editor/uploader: Subz Motion (@subz.motion)** — legenda declara "Mograph Edit #aftereffects #motiongraphics" — **confiança de autoria: ALTA para a edição (conta do editor + software declarado); faixa, fotos e interfaces de terceiro sem licença**.
- Fonte direta: https://www.tiktok.com/@subz.motion/video/7693868831432887553 — cópia local baixada sem login/conta (yt-dlp público) em 2026-12-14; publicado em 2026-10-07 (timestamp da plataforma, ano conferido). **Status: LOCAL_COMPLETO** (33,924 s). Vídeo protegido **não redistribuído**.
- Licença: nenhuma de reutilização. Download não é licença.
- Arquivo: 720×720 (1:1 quadrado cheio), 24 fps, HEVC, 815 frames, SHA-256 `bdd3fa9aabff824d279208fa531d14146fa0144de2559d7049c4788315d01193`. Área ativa y/x 0,00–0,99 nos instantes amostrados — quadrado cheio, não é canvas 9:16 com letterbox.
- Popularidade observada em 2026-12-14: 2,7 milhões de visualizações, 443.600 curtidas, 2.483 comentários (metadados públicos arredondados pela plataforma). Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON) + contato 1 fps (34), **4 fps 100%** (136), **8 fps em 3 janelas** (11,0–13,5; 19,0–21,5; 30,0–32,5 s — 60) e **12 fps em microevento** (19,5–21,0 s, 18; justificativa: o rótulo do pin se escreve enquanto o mapa se move). **Total gerado e inspecionado: 248 thumbs** (+ capturas e crop). Inventário dos 815 frames é medição separada.

## Inventário temporal (observado/medido)
- Diff mediano 14,24, p90 31,12; 60 grupos diff ≥ 10, 3 cortes candidatos — câmera virtual quase contínua sobre superfícies. Áudio: RMS mediano 0,094, silêncio 0,0%, 2 onsets pelo limiar (envelope comprimido), sem escuta — sincronismo fino é hipótese.
1. **0–8,5 s — agenda e notas.** Cartão de agenda "So then, 2:30–3:30pm" vira lista de tarefas com os versos; a câmera mergulha na nota azul e a letra ganha escala de parede (6,25–8,0 s).
2. **8,5–17 s — busca e jornal.** Interface de busca/rede social com avatares e balões "CAN'T BE EVERYONE'S / FAVORITE GIRL" (8,75–11 s); a tela vira página de jornal "THE DAILY DROP" sobre mesa de madeira, manchete se escrevendo "SO TAKE AIM AND FIRE" (11,25–14 s), busca "blood moon" (17–18,5 s).
3. **19–23,5 s — mapa com pin (8/12 fps).** Mapa de jogo (Pochinki) com avatar circular e rótulo amarelo que se escreve "CAN KEEP ME SAFE?" enquanto a câmera panorâmica/zoom se move sobre o mapa; segundo avatar entra com "AND I'M" (21–21,38 s).
4. **23,5–33,9 s — jornal e mapa urbano.** "THE DAILY HERALD / THE FIRE BURNING IN MY…" com foto de olhos e lua de sangue, câmera orbitando a folha sobre a mesa (25–28 s); mapa urbano claro com avatar e balão "Nobody but me can keep me safe" (28,5–33,9 s).

## Análise de movimento por evento
- **Câmera sobre interface:** cada superfície (nota, feed, jornal, mapa) é um plano composto; a câmera mergulha, orbita e atravessa, e a letra mora dentro da interface (tarefa, balão, manchete, rótulo de pin), não sobre ela.
- **Pin ancorado — distinção de tracking:** no mapa (19,25–21,38 s), avatar+rótulo mantêm posição relativa ao terreno enquanto o mapa se desloca sob a câmera composta: antes (19,25 s) o conjunto está à esquerda do rótulo "Pochinki", durante (20,0–20,5 s) o rótulo cresce e o conjunto deriva para a direita com o pan, depois (21,12 s) estabiliza com o segundo avatar entrando embaixo. Isto é **parenting/keyframe em cena composta** (mapa e pin são camadas do editor), **não** tracking de footage fotográfico móvel — o método é esclarecido pela própria natureza composta, mas não prova tracker automático. Comparado a M238 (palavra plantada em footage de jogo com câmera do jogo), aqui a câmera é do editor; a evidência de tracking sobre footage segue sendo M238, método indeterminado.
- **Oclusão/z-order:** folha de jornal sobre mesa com sombra, avatar sobre mapa, balão sobre foto — profundidade por camadas compostas e perspectiva, sem máscara sobre footage móvel.

## Técnica/visual
- Interfaces reconhecíveis como cenário; serifada de jornal contra sans de aplicativo; um amarelo de destaque para o pin.
- A letra muda de estatuto a cada superfície: tarefa → balão → manchete → rótulo de mapa.

## Leitura humanizada
Sensação de folhear o celular de alguém e a música estar escrita em tudo. Momento memorável: a manchete se escrevendo no jornal sobre a mesa (13–14 s). Defeitos: interfaces com texto miúdo ilegível; marcas/fotos de terceiros em destaque.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M249-letra-que-vira-noticia](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M249-letra-que-vira-noticia.md). Style: [STYLE-M249-interface-jornal-mapa](../../BIBLIOTECA-DE-ESTILOS/STYLE-M249-interface-jornal-mapa.md). Técnica: [TECH-M249-camera-sobre-interface-pin-ancorado](../../BIBLIOTECA-DE-TECNICAS/TECH-M249-camera-sobre-interface-pin-ancorado.md). Ideia original: num edit MPB, a letra atravessa superfícies desenhadas pelo motor (caderno, jornal fictício, mapa fictício com pin), sem interfaces/marcas desta obra.

## Veredito
**ANALISADA_COMPLETA** (fan edit internacional, mograph de interface). Vertical: não (1:1 cheio). Tracking: pin ancorado em cena composta demonstrado; tracking de footage fotográfico **não** demonstrado. Limitações: sem escuta.

## Registro da passagem integral
Chrome sobre Xvfb, velocidade normal, muted, sem seek — `log-reproducao-integral-M249.json` (ended=true); player `player-passagem-integral-M249.html`; capturas `evidencias/M249/capturas-passagem-integral-M249.jpg`. Inspeção: contato 34 + 4 fps 136 + 8 fps 60 + 12 fps 18 = 248 thumbs em `~/workspace/motor-validacao/etapa-4-lote17/evidencias/M249/`.
