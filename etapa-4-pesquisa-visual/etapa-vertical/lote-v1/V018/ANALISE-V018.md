# V018 — "Training Season" (Dua Lipa) — Tri Andika (tipografia 3D/HUD em anéis cilíndricos)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — frente D (V016–V020), etapa extra vertical do motor de vídeos musicais. Sem duplicar obra/editor do corpus M001–M250 nem dos 19 extras (grep nos títulos das análises antes de fechar a escolha).

## Identificação e acesso
- Obra: trecho de "Training Season", de Dua Lipa (versos exibidos "you know you should be someone deeper than I've ever known… hold me close like a rodeo… conversation overload… 'cause training season's over" conferem com a faixa; título exibido na peça).
- Editor/uploader: Tri Andika (conta do editor; legenda vazia nos metadados) — **confiança de autoria: MÉDIA-ALTA para a edição (publicado na conta pessoal do editor, peça de portfólio); MÉDIA para a identificação da obra (inferida dos versos e do título exibido, sem legenda); faixa de terceiro sem licença**.
- Fonte direta: https://www.instagram.com/reel/Dfmp0MPTpZz/ — cópia local de análise interna baixada sem login/conta (yt-dlp público) em 2026-12-14; publicado em 2026-11-11 (data dos metadados baixados, ano conferido). **Status: LOCAL_COMPLETO** (30,000 s). Vídeo protegido **não redistribuído**; evidências só em escala de análise.
- Licença: nenhuma de reutilização demonstrada. Download não é licença.
- Arquivo: 1076×1914, 60 fps, VP9, 1800 frames, SHA-256 `bdbaf0059d4ca331317226d83abf8fa3cf1df346b2dee043be4fa0f8b8dc3c05`.
- **Verificação vertical — FORTE:** arquivo 1076×1914 (razão 0,5622 contra 0,5625 do 9:16 — diferença de ~0,06%, poucos pixels, compatível com recorte da plataforma; registrado com transparência). Área ativa a 1 fps: altura 97–100% em todas as amostras de 0,5–28,5 s, x 0,00–1,00. A composição usa a altura: régua 3D de altura inteira (2–3 s), anéis empilhados ao longo da coluna (5–16 s), balões de conversa distribuídos em profundidade e objetos flutuando sobre grade até a base (25–29 s). Não é crop de horizontal nem letterbox.
- Popularidade observada em 2026-12-14: 3 curtidas, 0 comentários (metadados públicos baixados; visualizações não expostas). Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas com timestamp: contato 1 fps (30), **4 fps 100%** em folhas de 8 s (120), **8 fps em 3 janelas** (0.2–1.4 s (10); 17.3–18.7 s (11); 20.3–21.9 s (13)) e **12 fps em microevento** (5.0–6.0 s (12)), mais 2 crops de detalhe. **Total gerado e inspecionado: 198 thumbs** (contagem do manifesto de amostragem). Inventário computacional dos 1800 frames é medição separada — amostragem visual não é "frame a frame". Sem escuta de áudio: envelope/onsets são medição computacional (RMS mediano 0.116, silêncio 0.0%, 19 onsets pelo limiar); sincronismo fino não alegado.

## Inventário temporal (observado/medido)
Diff mediano 6.8, p90 19.81; cortes candidatos em 17.85, 18.617, 20.333, 20.933, 21.683 s.
1. **0–1,9 s** grade técnica branca/azul: "YOU" gigante dentro de círculo HUD, dissolve para "KNOW / SHOULD" (0,82–1,32 s, 8 fps) com linhas de cota e pontos de ancoragem.
2. **1,9–4,5 s** régua/medidor 3D azul ocupando a altura inteira, câmera subindo até "+16.8 M" e "15" — a coluna vira instrumento de medida.
3. **4,5–16,5 s** anéis cilíndricos HUD azuis empilhados: faixas curvas com "someone deeper than I've ever known", "hold me close", "like a rodeo", "control", chevrons e microtexto "NO.02 · 8TH · 123 BPM"; a câmera orbita/atravessa os anéis (12 fps 5,0–6,0 s mostra a aproximação e a curvatura das faixas).
4. **16,5–18,6 s** mergulho azul e cubos com letras voando (17,3–18,7 s, 8 fps) — transição por objetos.
5. **18,6–19,6 s** "He's straight" em caligrafia sobre grade, com lápis/marcador riscando — quebra de registro.
6. **19,6–22,0 s** balões de conversa 3D ("conversation", "…") multiplicando-se em profundidade até "overload" (20,3–21,9 s, 8 fps) — a palavra vira objeto que lota o espaço.
7. **22,0–25,0 s** "'cause TRAINING Season" gigante dentro de círculo sobre grade pontilhada, com "123 BPM" miúdo.
8. **25,0–30,0 s** objetos 3D azuis/brancos/amarelos (esferas, estrelas, cubos) flutuando e caindo sobre grade com círculos — fecho abstrato sem letra.

## Eventos antes/durante/depois
| Janela | Antes | Durante | Depois |
|---|---|---|---|
| 0,7–1,32 s | "YOU" no círculo HUD | dissolve/morph | "KNOW / SHOULD" assentados |
| 5,0–6,0 s | anéis vistos de fora | câmera aproxima e orbita (12 fps) | faixas curvas legíveis de perto |
| 20,3–21,9 s | um balão "conversation" | multiplicação em profundidade | enxame + "overload" |
| 17,3–18,7 s | anéis/"control" | mergulho + cubos de letras | cena caligráfica branca |

## Refinamento 8/12 fps + crops
8 fps: morph "YOU"→"KNOW/SHOULD" dentro do mesmo círculo (0,2–1,4 s); cubos de letras como transição (17,3–18,7 s); multiplicação dos balões com escala por profundidade (20,3–21,9 s). 12 fps (5,0–6,0 s, microevento: a entrada nos anéis): as faixas de texto curvam com o cilindro e os chevrons acompanham a rotação — texto mapeado em superfície curva, não plano inclinado. Crops (10,0 e 23,0 s): glow azul nas letras brancas, microtexto técnico nas faixas e grão de grade; a letra grande tem sombra azul deslocada.

## Tracking e construção espacial
Sem footage fotográfico: nada a rastrear no sentido de tracking. Há, porém, 3D construído demonstrado: texto enrolado em cilindros com curvatura e oclusão entre faixas (5–16 s), balões com escala/oclusão por profundidade (20–22 s) e objetos com sombra sobre grade (25–29 s). Distinção: não é só parallax de camadas planas — as superfícies curvas e a oclusão mútua indicam cena 3D; software indeterminado.

## Leitura humanizada
Sensação de entrar num instrumento de precisão que canta: a letra mora em anéis de relógio/mira. Gancho: "YOU" no círculo HUD já no primeiro segundo. Momento memorável: os balões "conversation" lotando o espaço até virar "overload" — a palavra encena o próprio sentido (20–22 s). Defeitos: trechos de anéis têm legibilidade parcial (texto curvado sai do quadro); o fecho de objetos (25–30 s) abandona a letra por 5 s; resolução 1076×1914 foge poucos pixels do 9:16 exato.

## Transferência para o motor de vídeos musicais (sem copiar obra/personagem/asset)
texto mapeado em superfícies curvas empilhadas na coluna (anéis/faixas cilíndricas com microtexto técnico), palavra-objeto que se multiplica em profundidade para encenar o sentido e régua/instrumento vertical como cena — sem copiar HUD azul, balões ou objetos desta peça.
- Style: [STYLE-V018-aneis-hud-3d-azuis](../../estilos/STYLE-V018-aneis-hud-3d-azuis.md)
- Técnica: [TECH-V018-aneis-hud-3d-azuis](../../tecnicas/TECH-V018-aneis-hud-3d-azuis.md)
- Princípio: [PRINCIPIO-V018-aneis-hud-3d-azuis](../../principios/PRINCIPIO-V018-aneis-hud-3d-azuis.md)

## Veredito
**ANALISADA_COMPLETA**. **Vertical 9:16 de verdade: SIM, FORTE** (medição acima). Limitações: sem escuta; autoria individual conforme a confiança declarada.
