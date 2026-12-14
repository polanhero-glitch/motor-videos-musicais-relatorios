# Análise M212 — “Gostava Tanto de Você” — Tim Maia, edit de @igmpbsom (IG MPB SOM)

Status: ANALISADA_COMPLETA · Nível de esforço: PROFUNDA (amostragem ampliada do Lote 14) · Frente brasileira M211–M215.

## Identificação e acesso
- Obra: fan edit de "Gostava Tanto de Você" (Tim Maia, 1973), do verso "nem sei porque você se foi" ao refrão e a "vejo esta querendo / em sonhos".
- Editor: @igmpbsom ("IG MPB SOM"), TikTok. Autoria **média-alta**: conta temática de MPB, marca d'água "IGMPBSOM" no topo do quadro durante toda a peça (confirmada em zoom), sem crédito a terceiro; não há declaração de processo.
- Fonte: https://www.tiktok.com/@igmpbsom/video/7679839464335625490 (pública, sem login; coleta 2026-12-14; publicação 2026-08-30; 366.500 visualizações, 74.500 curtidas e 194 comentários observados na coleta).
- Acesso: LOCAL_COMPLETO, arquivo integral da conta baixado publicamente (yt-dlp), sem contornar restrição. Licença: nenhuma declarada; download não é licença.
- Arquivo: M212.mp4, 1280×720, 30 fps, hevc+aac, 63,72 s, 1.911 frames decodificados, 1.911.923 bytes, SHA-256 e422697ae46fdf9b48b1d70a17fe8c56d6987fd871209795038d66c965b4d66b.
- Formato real: canvas 16:9 com conteúdo em faixa central larga (≈2,3:1, estimativa visual) e bandas pretas; capítulos de fundo preto ocupam o canvas todo — **não é vertical nem 9:16**.

## Método (amostragem ampliada)
Passagem integral muted em velocidade normal com log JSON; contato 1 fps; 4 fps cobrindo 100% em folhas de 8 s com timestamp visível; 8 fps em 3 janelas de alta densidade com antes/durante/depois; 12 fps em microevento rápido; inventário computacional frame a frame separado da inspeção visual. Sem escuta de áudio: envelope é medição e sincronia fina é hipótese.

- FPS original: 30. Taxas de amostragem visual: 1, 4, 8 e 12 fps.
- Contato 1 fps: 64 quadros gerados e inspecionados (0–63.7 s).
- 4 fps (100%): 255 quadros gerados e inspecionados em 8 folhas: 4fps-M212-000-008s.jpg (0–8.0 s, 32 quadros), 4fps-M212-008-016s.jpg (8–16.0 s, 32 quadros), 4fps-M212-016-024s.jpg (16–24.0 s, 32 quadros), 4fps-M212-024-032s.jpg (24–32.0 s, 32 quadros), 4fps-M212-032-040s.jpg (32–40.0 s, 32 quadros), 4fps-M212-040-048s.jpg (40–48.0 s, 32 quadros), 4fps-M212-048-056s.jpg (48–56.0 s, 32 quadros), 4fps-M212-056-064s.jpg (56–63.7 s, 31 quadros).
- 8 fps: 96 quadros gerados e inspecionados nas janelas 1.0–5.0 s (32 quadros); 15.5–19.5 s (32 quadros); 36.0–40.0 s (32 quadros).
- 12 fps: 24 quadros gerados e inspecionados na janela 37.0–39.0 s (24 quadros).
- Total visual gerado e inspecionado: 439 quadros (contato + 4 + 8 + 12 fps), além do inventário computacional de todos os frames.
- Evidências JPG em `~/workspace/motor-validacao/etapa-4-lote14/evidencias/M212/` (contato, folhas 4 fps, janelas 8/12 fps e capturas da passagem).

## Inventário temporal (inspeção visual)
1. **0–1,4 s — preto assinado:** só a marca d'água; flashes breves de imagem (0,25 s).
2. **1,4–4,5 s — silhueta no mar:** mulher de costas ao entardecer; "NEM SEI PORQUE" em condensada alta branca acumula palavra a palavra (1,62–2,62 s) e um script dourado "você se foi" cruza por cima mudando a cor da frase (3,5–4,25 s).
3. **4,5–7,7 s — tiras de filme:** mãos seguram negativos; "quantas saudades eu senti" com "eu senti" em script dourado (4,88–6,5 s).
4. **7,7–10,5 s — olho em P&B:** close de olho com lágrima; "e de tristezas vou viver" empilhado ao centro, "tristezas" em script dourado (7,75–9,25 s).
5. **10,5–13,4 s — metrô:** vagão em movimento; "e aquele adeus NÃO PUDE DAR" com a negação em caixa alta condensada (10,5–12,25 s).
6. **13,4–18,5 s — jornais e foto:** colagem de jornal com foto emoldurada; "você marcou na minha Vida" (13,5–15 s) e a frase dividida "VIVEU / NA MINHA HISTÓRIA / MORREU" com o centro amarelo (16–17,25 s).
7. **18,5–25 s — janela com chuva:** perfil atrás de vidro; "chego a ter medo do futuro" (18,62–20,25 s), "e da SOLIDÃO" (21,25–22,5 s) e "que em minha porta bate" (23–24,75 s).
8. **25–31,5 s — preto e "E EU":** respiro escuro longo; "E EU" pequeno ao centro sobre flashes de paisagem (27,75–31,25 s).
9. **31,5–35,5 s — rosto e frase dividida:** close desfocado; "GOSTAVA / DE VOCÊ / TANTO" em três âncoras horizontais, centro amarelo (31,75–33,5 s).
10. **35,5–40,2 s — starburst:** estrela magenta sobre preto com "GOSTAVA TANTO DE VOCÊ" em condensada dourada acumulando dentro dela (37,5–38,88 s).
11. **40,2–51,7 s — figura rosa:** corpo em contraluz magenta; "eu corro / fujo desta sombra" (45,5–47,25 s) e "vejo esta querendo EM SONHOS" com script cruzando a condensada dourada (48,5–51 s).
12. **51,7–63,7 s — outro escuro:** só flashes breves de paisagem e a marca d'água; ~12 s de cauda quase preta.

## Análise de movimento por evento
- **Acúmulo palavra a palavra (1,62–2,62 s e em toda a peça, 8 fps):** palavras entram por fade curto na posição final; a frase cresce sem deslocar as anteriores. Direção de leitura esquerda→direita, easing de opacidade.
- **Script que tinge a frase (3,5–4,25 s; 48,5–51 s):** a caligrafia dourada entra cruzando a condensada e, ao passar, a frase inteira muda de branco para dourado — hipótese de máscara de cor animada ou troca de camada sincronizada (confiança média; evidência multi-quadro a 8 fps mostra a cor já trocada com o script ainda entrando).
- **Frase dividida em âncoras (16–17,25 s; 31,75–33,5 s, 8 fps):** "VIVEU" fixa à esquerda e "MORREU" à direita antes de o centro amarelo "NA MINHA HISTÓRIA" preencher o meio; a sintaxe vira arquitetura — extremos primeiro, centro depois. Sem tracking: âncoras fixas sobre fundo que se move devagar.
- **Starburst-emblema (37,5–38,88 s, 12 fps):** a estrela magenta aparece vazia (37,5 s), "GOSTAVA" nasce dentro (37,58 s) e as palavras seguintes esticam a frase para fora das pontas da estrela, sem a estrela crescer — o texto transborda o emblema.
- **Flashes de paisagem (25–31,5 s; 51,7–63,7 s):** quadros de paisagem de ~0,25 s interrompem o preto em ritmo irregular; a 4 fps parecem ruído, a 8 fps são pulsos de imagem entre versos.

## Técnica e visual
Tipografia condensada alta (branco/dourado/amarelo) sobre footage escuro em faixa larga; script dourado como segunda voz. Luma médio 20,2 — a peça mais escura do quinteto — com diff p90 10,46 e 71 grupos diff≥10: muito evento de texto sobre fundo quase parado (1.119/1.911 frames quase parados). Cortes candidatos: 7,73; 13,47; 18,47; 21,63; 24,43; 25,07; 35,53 s. Envelope (sem escuta): RMS mediano 0,196, 130 onsets — o maior do lote, compatível com entrada palavra a palavra densa (correlação é hipótese).

## Refinamento por amostragem densa (8/12 fps)
A 4 fps, o starburst já nascia com "GOSTAVA" dentro. A 12 fps (37–39 s): a estrela aparece vazia aos 37,5 s, a primeira palavra entra 0,08 s depois e cada palavra seguinte alarga a frase além das pontas sem a estrela escalar. Refinamento: emblema fixo + texto que transborda, não emblema que cresce com o texto. Também a 8 fps, os "flashes" do outro se confirmam pulsos de paisagem de ~0,25 s, não artefato de amostragem.

## Leitura humanizada
Sensação: cinema de saudade em faixa larga, letra de cartaz antigo. Gancho: a frase que muda de cor quando o script passa (3,5 s). Momento memorável: "VIVEU / NA MINHA HISTÓRIA / MORREU" montado pelas bordas e o starburst magenta do refrão. O que a música ganha: o refrão vira emblema de fã-clube. Limites: outro de ~12 s quase preto desperdiça o fim; footage genérico de banco de imagens; legibilidade boa da condensada, fraca do script sobre fundo claro.

## Transferência para o motor
- Style: [STYLE-M212-condensada-dourada-faixa-larga](../../BIBLIOTECA-DE-ESTILOS/STYLE-M212-condensada-dourada-faixa-larga.md) · Técnica: [TECH-M212-palavra-ancora-split-starburst](../../BIBLIOTECA-DE-TECNICAS/TECH-M212-palavra-ancora-split-starburst.md) · Princípio: [PRINCIPIO-M212-o-refrao-vira-emblema](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M212-o-refrao-vira-emblema.md).
- Ideia original: refrão MPB como emblema geométrico desenhado pelo motor (estrela/selo) com a frase transbordando as pontas, e verso dividido em âncoras esquerda/centro/direita preenchido pelo meio.

## Veredito e limitações
ANALISADA_COMPLETA. Valor: âncoras de frase dividida, script que tinge, refrão-emblema. Limitações: sem escuta; autoria média-alta (conta temática, sem processo declarado); outro escuro longo registrado como defeito, não como intenção comprovada.

## Registro da passagem integral
Chrome sobre Xvfb, vídeo local muted, `playbackRate=1`, sem seek. Início 2026-12-14T16:48:59.324Z, fim 2026-12-14T16:50:03.386Z; duração 63.72 s; posição final 63.72 s; `ended=true`; 64 amostras de 1 s; eventos: play@0.0s, waiting@0.0s, playing@0.0s, pause@63.7s, ended@63.7s. Capturas x11grab aos 7.6, 24.2, 39.5, 54.8 s em `capturas-passagem-integral-M212.jpg` (evidências). Player: `player-passagem-integral-M212.html`; log: `log-reproducao-integral-M212.json`.
