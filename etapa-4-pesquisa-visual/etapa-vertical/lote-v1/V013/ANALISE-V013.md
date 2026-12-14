# V013 — Solo Leveling (manhwa) — @eren_44.fx (manga/manhwa animation vertical, 9:16)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — animação de painéis de manhwa (39,7 s): a câmera lê a página vertical descendo, com balões de fala como parte da composição. Sem duplicar obra/editor do corpus M001–M250/extras (grep nos títulos em 2026-12-14, sem ocorrência de Solo Leveling).

## Identificação e acesso
- Obra: fan edit do manhwa *Solo Leveling* (Chugong; arte de Jang Sung-rak/Dubu, creditados na legenda). **Editor/uploader: @eren_44.fx (E F X)** — marca "EREN.44.FX" visível nos painéis (ex.: 38–39,5 s) e legenda com sinopse/créditos da obra — **confiança de autoria: MÉDIA-ALTA para a edição** (marca no vídeo + conta do editor; a legenda é informativa, não declara software); painéis sem licença.
- Fonte direta: https://www.instagram.com/reel/DZM3dD8PUxZ/ — cópia local baixada sem login (yt-dlp público) em 2026-12-14; publicado em **2026-06-05** (upload_date 20260605, ano conferido). **Status: LOCAL_COMPLETO** (39,733 s). Não redistribuído.
- Licença: nenhuma de reutilização demonstrada. Download não é licença.
- Arquivo: 1080×1920 (**9:16**), 30 fps, VP9, 1192 frames, 3.990.861 bytes, SHA-256 `fb6d41d28567fc74cadb2f42204c48e1f664f2b8b9dcb672674f202440725a3f`.
- **Vertical FORTE com ressalva (medição):** área ativa mediana **100% da altura** (40 amostras 1 fps, cropdetect 1080:1920:0:0 em 38), mas mín. de 31%: em trechos de zoom num detalhe do painel (celular "FRIENDS", 3,88–5,75 s; perfis recortados, 21,25–23,0 s; balões, 29–31,75 s) o conteúdo vira faixa com preto em cima/embaixo. Não é a maior parte — a leitura dominante é a coluna cheia do webtoon (personagem de corpo inteiro descendo a página, 15,5–19,0 s) — por isso **FORTE**, declarando os trechos em faixa em vez de escondê-los. Não é crop de horizontal: a fonte é página vertical de webtoon.
- Popularidade observada em 2026-12-14 (metadados baixados): **3 curtidas, 19 comentários**; visualizações não expostas. Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas: contato 1 fps (40), **4 fps 100%** (159), **8 fps em 3 janelas** (3,0–5,0; 15,0–17,0; 28,0–30,0 s — 48) e **12 fps** (31,2–32,5 s, 16; justificativa: o corte do painel largo para o close do sorriso, ~31,87 s). **Total gerado e inspecionado: 265 thumbs** (+ 2 crops). Inventário computacional dos 1192 frames é medição separada. Sem escuta de áudio.

## Inventário temporal (observado/medido)
- Diff mediano 2,98, p90 7,59; 6 cortes candidatos, mas 29 grupos diff ≥ 10 — o ritmo real é o pan/zoom contínuo sobre painéis, com trocas de painel a cada ~2 s. Áudio: RMS mediano 0,124, silêncio 2,3%, 31 onsets (medição, sem escuta).
1. **0–3,88 s — telhado e celular.** Jinwoo sentado na beirada do prédio ao entardecer roxo (0,25–1,75 s); corte para a tela do celular com a lista de contatos (2,0–3,75 s), balão de pensamento no topo.
2. **3,88–7,73 s — zoom no "FRIENDS" e a loira de preto.** O zoom entra na palavra FRIENDS virando faixa (3,88–5,75 s); corte para personagem loira de terno preto segurando espada, corpo ocupando a coluna (5,75–7,5 s).
3. **7,73–15,5 s — conversa em painéis.** Homem de terno falando ("SWORD RECENTLY.", 8–9,5 s), a loira de perfil com a espada sobre a mesa (10–11,5 s), close dela sorrindo diante de um perfil gigante (11,75–13,25 s), multidão surpresa (13,5–15,25 s).
4. **15,5–23,25 s — o casal no parque.** Jinwoo de sobretudo preto e a loira de casaco marrom caminhando entre a multidão (15,5–17,25 s, balão "AND WHO'S THE WOMAN NEXT TO HIM?"), aproximação até os dois de frente (17,5–19,0 s), perfis dela (19,25–21,0 s) e dele (21,25–23,0 s) em faixa.
5. **23,25–31,87 s — diálogo com balões.** "EH?" (23,25–25,0 s), ela rindo encostada nele ("LISTENING?", 25,25–26,75 s), multidão de fãs em silhueta roxa (27–28,88 s), close dela com balões em cima e embaixo (29–30,75 s), painel largo do parque (31–31,78 s, faixa).
6. **31,87–39,73 s — sorriso e fecho.** Close dela rindo de olhos fechados enchendo a coluna (31,87–32,75 s, 12 fps), perfil dele (33–33,5 s), montanha-russa (33,75–35,5 s), os dois na fila com esqueletos ao fundo (35,75–36,75 s), ela com copo (37–37,5 s), ele apoiando o rosto na mão (37,75–38,5 s) e o rosto dela em close final com fade (38,75–39,73 s).

## Análise de movimento por evento
- **Câmera sobre painel (antes/durante/depois):** antes, painel inteiro legível (15,5 s); durante, pan lento descendo/acompanhando o personagem enquanto o balão entra pela base (15,5–17,25 s, 8 fps); depois, o próximo painel já nasce enquadrado (17,5 s). O movimento é de câmera virtual sobre arte estática — parallax não demonstrado (camadas não se separam de forma mensurável nas folhas); método exato (pan+zoom vs. recorte animado) indeterminado além disso.
- **Balões como tipografia da cena:** os balões de fala ocupam topo e base da coluna e guiam a leitura vertical; quando o zoom aperta demais, eles são cortados (29–31,75 s) — defeito e prova do método.
- **Tracking:** ausente; nada adere a footage — a arte é estática e quem se move é a câmera.

## Técnica/visual
- Webtoon como matéria: painéis coloridos, onomatopeias coreanas, balões brancos; pan/zoom lento, cortes de painel no ritmo da leitura.
- Vertical é a forma nativa da fonte: a página de webtoon já nasce coluna; o edit só decide a velocidade da descida.

## Leitura humanizada
Sensação de ler um capítulo com alguém virando a página por você — romance leve disfarçado de edit de ação. Momento memorável: o sorriso de olhos fechados enchendo a tela (32,0 s). Defeitos: zooms que viram faixa preta (3,88–5,75 s) quebram a imersão; balões cortados exigem pausar para ler; 39,7 s é longo para o gênero.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V013-ler-descendo](../../principios/PRINCIPIO-V013-ler-descendo.md). Style: [STYLE-V013-manhwa-vertical](../../estilos/STYLE-V013-manhwa-vertical.md). Técnica: [TECH-V013-camera-sobre-painel](../../tecnicas/TECH-V013-camera-sobre-painel.md). Ideia original: lyric vertical como página desenhada pelo motor — painéis originais empilhados, câmera descendo, balões com a letra entrando pelo topo/base — sem personagens, arte ou balões desta obra.

## Veredito
**ANALISADA_COMPLETA** (fan edit internacional de manhwa). **Vertical 9:16: FORTE com ressalva** (mediana 100%; trechos em faixa declarados). Limitações: sem escuta; parallax não demonstrado.

## Registro da passagem integral
Chrome sobre Xvfb, velocidade normal, muted — log (ended=true, posição final 39,733 s, 49 amostras); player `player-passagem-integral-V013.html`; capturas em `~/workspace/motor-validacao/etapa-vertical-v1/evidencias/V013/`. Inspeção: contato 40 + 4 fps 159 + 8 fps 48 + 12 fps 16 = 265 thumbs.
