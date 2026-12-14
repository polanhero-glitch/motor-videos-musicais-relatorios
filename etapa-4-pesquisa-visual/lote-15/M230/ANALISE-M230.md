# M230 — "In the End" (Linkin Park) × *Jujutsu Kaisen* — NoNoDen (tipografia 3D ancorada na cidade)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — fan edit internacional de tipografia 3D (40,9 s): primeira metade é voo por cidade 3D com letras ancoradas no cenário; segunda metade é edit de anime declarado pelo próprio editor. Sem duplicar obra/editor do corpus M001–M220/extras (conferido por grep no staging).

## Identificação e acesso
- Obra: 3D typography edit de "In the End", de Linkin Park, com segunda metade *Jujutsu Kaisen* (descrição declara timecodes "0:00–0:25 TYPOGRAPHY / 0:26–0:41 EDIT" e versos exibidos: "IT TRIED SO HARD AND GOT SO FAR / BUT IN THE END IT DOESN'T EVEN MATTER / I HAD TO FALL TO LOSE IT ALL"). **Editor/uploader: NoNoDen** (@1nonoden1) — descrição declara Blender + Element 3D + After Effects CC 2021 e "All 3D models are mine" — **confiança de autoria: ALTA para a edição e para a cena 3D (conta + software + modelos declarados próprios); faixa e anime de terceiros**.
- Fonte direta: https://www.youtube.com/watch?v=sF3x8yN9KnY — cópia local de análise interna baixada sem login/conta (yt-dlp público) em 2026-12-14; publicado em 2022-06-24 (timestamp da plataforma). **Status: LOCAL_COMPLETO** (40,874 s). Vídeo protegido **não redistribuído**; evidências só em escala de análise.
- Licença: nenhuma de reutilização; faixa e anime protegidos. Download não é licença.
- Arquivo: 1920×1080 (**16:9 cheio, conteúdo preenchendo o quadro** — cropdetect 1920×1080 em 55/60 quadros amostrados; **não é 9:16**), 60 fps, AV1+Opus, 2.451 frames, SHA-256 `a0d81e0938195595368b3f9d3c70b698bfc39e21b85a076c9b3ab2f40b3ce415`.
- Popularidade observada em 2026-12-14: 24.305 visualizações, 1.979 curtidas, 52 comentários (metadados públicos). Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON abaixo) + folhas com timestamp visível: contato 1 fps (41 quadros), **4 fps cobrindo 100%** em 7 folhas de até 6 s (163 quadros), **8 fps em 3 janelas** (1,5–4,0 s; 6,5–9,0 s; 13,0–15,5 s — 60 quadros) e **12 fps em microevento** (7,0–8,5 s, 18 quadros; justificativa: "end" vermelho é atravessado pela câmera e fica para trás em <1,5 s). FPS original 60; intervalos 1 s / 0,25 s / 0,125 s / ≈0,083 s. **Total gerado e inspecionado: 282 thumbs** (+ capturas). Inventário computacional dos 2.451 frames é medição separada.

## Inventário temporal (observado/medido)
- Diff mediano 3,76 com p90 9,14 (o mais suave do lote — voo contínuo); 25 grupos diff ≥ 10 em 41 s e 7 cortes candidatos no limiar baixo (21,84). Áudio: RMS mediano 0,235, silêncio 6,9%, 22 onsets pelo limiar adotado, sem escuta — sincronismo fino é hipótese.
1. **0–2,0 s — rua escura (8 fps).** Estrada de paralelepípedos em preto e branco, letras escuras "it tried" emergem entre árvores e postes conforme a câmera avança (0,50–1,50 s); cor acende.
2. **2,0–4,5 s — hard/and/got (8 fps).** "hard" brilhante ancorado sobre a rua, câmera passa por ele e "and" entra em primeiro plano desfocado (2,00–3,00 s); prédios surgem, "got so far" se distribui pela rua com profundidade (3,25–4,00 s), globo de vidro e caixa flutuante com fragmentos (4,00–5,50 s).
3. **5,75–9,0 s — but in the end (8 fps + 12 fps).** Voo entre prédios, "but in the" branco ancorado no ar da rua (6,00–7,00 s) e "end" vermelho gigante que a câmera atravessa — a palavra cresce, desfoca nas bordas e fica para trás encolhendo entre os prédios (7,12–8,88 s a 8 fps). **Evidência multi-quadro de ancoragem 3D real:** a palavra mantém posição no mundo enquanto a câmera se move, com parallax contra prédios e postes e oclusão parcial por árvores.
4. **9,0–12,5 s — matter e queda de câmera.** Vista aérea da cidade, "matter" vermelho sobre os telhados (9,50–10,00 s), câmera mergulha entre prédios com blur (10,25–12,25 s).
5. **12,5–19,5 s — fall/lose/end (8 fps).** "fall" vermelho inclinado sobre a rua (12,50–13,50 s), "to lose it all" branco distribuído em profundidade (13,75–15,00 s), blur de transição (15,25–16,50 s) e lago com "the end" vermelho entre postes, câmera deslizando lateralmente com parallax (17,25–19,25 s).
6. **19,5–25,5 s — logo.** Escurece, logo neon rosa/verde girando sobre estrelas (20,75–25,50 s). Pausa longa entre as metades.
7. **25,5–40,87 s — edit de anime (declarado).** Segunda metade é edit de *Jujutsu Kaisen* sem tipografia protagonista: campo, figura sombria, flores, cidade noturna e logos finais. Registrada como parte da obra, mas o valor para o motor está na primeira metade — declarado sem inflar.

## Análise de movimento por evento
- **Ancoragem 3D (2,00–19,25 s):** letras são objetos no cenário 3D; a câmera voa e elas mantêm posição, escala relativa e oclusão por prédios/postes/árvores em dezenas de quadros consecutivos (folhas 4/8 fps). **Não é tracking de footage** — é cena 3D construída (Blender/Element 3D declarados), o equivalente funcional do tracking: a letra pertence ao mundo, não à tela. Distinção registrada conforme exigência do lote.
- **Travessia da palavra (7,12–8,00 s):** **refinamento 8/12 fps** — "end" não some por corte: cresce até sair do quadro pelas bordas com blur de proximidade e reaparece pequeno atrás, provando continuidade espacial.
- **Profundidade por blur:** palavras em primeiro plano desfocadas ("and" em 2,50 s, "lose" em 14,00 s) contra fundo nítido — profundidade de campo como hierarquia.
- **Cor como acento:** branco para a frase, vermelho só para "end/fall/matter" — a palavra-chave é a única colorida.

## Técnica/visual
- **Cidade 3D própria** como palco; rua como linha de leitura — a frase é lida avançando.
- **60 fps** com voo suave; diff mediano baixo confirma continuidade.
- **Estrutura em duas metades** declarada pelo editor (tipografia / edit) — a segunda metade não sustenta o mesmo nível tipográfico.

## Leitura humanizada
Sensação de atravessar a frase voando: cada palavra é um lugar por onde se passa. Momento memorável: atravessar o "end" vermelho (7,25 s). Defeitos: logo de ~5 s entre metades; segunda metade comum perto da primeira; letras escuras iniciais quase ilegíveis.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M230-atravessar-a-frase](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M230-atravessar-a-frase.md). Style: [STYLE-M230-cidade-azul-letra-vermelha](../../BIBLIOTECA-DE-ESTILOS/STYLE-M230-cidade-azul-letra-vermelha.md). Técnica: [TECH-M230-letra-ancorada-no-mundo](../../BIBLIOTECA-DE-TECNICAS/TECH-M230-letra-ancorada-no-mundo.md). Ideia original: num edit MPB vertical, câmera do motor avança por rua desenhada e atravessa palavras ancoradas no cenário, com a palavra-chave em cor única, sem modelos/fontes desta obra.

## Veredito
**ANALISADA_COMPLETA** (fan edit internacional, tipografia 3D ancorada). Limitações: 16:9 declarado (não 9:16); sem escuta; segunda metade sem tipografia protagonista, declarada.

## Registro da passagem integral
Reprodução visual real em janela do Chrome sobre display virtual Xvfb, velocidade normal (`playbackRate=1`), áudio `muted` (sem escuta alegada), sem seek — detalhes no log bruto `log-reproducao-integral-M230.json`; player: `player-passagem-integral-M230.html`; capturas: `evidencias/M230/capturas-passagem-integral-M230.jpg`. Inspeção visual ampliada: contato 1 fps (41), folhas 4 fps integrais (163), janelas 8 fps 1,5–4,0/6,5–9,0/13,0–15,5 s (60), micro 12 fps 7,0–8,5 s (18) — 282 thumbs inspecionados em `~/workspace/motor-validacao/etapa-4-lote15/evidencias/M230/`.
