# V022 — "Dance In The Light" (v2olin) — visualizer generativo vertical de linha vermelha (9:16)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — visualizer generativo em TouchDesigner (24,7 s, 1440×2560/60 fps): rede de linhas vermelhas espelhadas que pulsa, gira e inverte preto/branco em flash contínuo, preenchendo o quadro inteiro. Categoria da frente: visualizer vertical. Sem duplicar obra/editor do corpus M001–M250/extras (grep por "v2olin"/"Dance In The Light" sem hits).

## Identificação e acesso
- Obra: "Dance In The Light", visualizer generativo publicado por **@v2olin (Park Seongjun)**; legenda credita a música a @nicomoreno_music e @sarahdewarren e declara #touchdesigner #generativeart, com aviso de flash. **Confiança de autoria: ALTA para o visual** (conta do artista generativo + ferramenta declarada + aviso de flash coerente com o conteúdo); música de terceiros sem licença demonstrada.
- Fonte direta: https://www.instagram.com/reel/DfchsjPzapn/ — cópia local de análise interna baixada sem login/conta (yt-dlp público) em 2026-12-14; publicado em 2026-11-07 (upload_date dos metadados, ano conferido). **Status: LOCAL_COMPLETO** (24,682 s). Vídeo **não redistribuído**; evidências só em escala de análise.
- Licença: nenhuma de reutilização demonstrada. Download não é licença.
- Arquivo: 1440×2560 (**9:16**), 60 fps, VP9, 1480 frames, SHA-256 `ffbc27d296490050450be2cbfbdb8111e7d89beda484a95816aa02df181b244e`.
- **Vertical (medição): FORTE.** Área ativa a 1 fps (25 amostras): altura ativa mínima, mediana e máxima de 100%; cropdetect `1440:2560:0:0` em 22 de 23 amostras. Exemplos: 1,5 s y 0,00–1,00 (ativo 99,8%); 6,5 s y 0,00–1,00 (99,6%); 11,5 s y 0,00–1,00 (99,2%). A rede de linhas toca topo, base e laterais em praticamente todos os instantes — não há centro morto nem faixa. Não é crop nem letterbox: o desenho nasce para a coluna e usa espelhamento nos dois eixos.
- Popularidade observada em 2026-12-14: 6.735 curtidas, 27 comentários (metadados públicos; visualizações não expostas). Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true; pausas de buffer do player registradas, sem seek) + folhas com timestamp: contato 1 fps (25), **4 fps 100%** (99), **8 fps em 3 janelas** (2,0–4,5; 6,0–8,5; 17,0–19,5 s — 60) e **12 fps em microevento** (12,4–13,9 s, 18; justificativa: a inversão preto/branco e o colapso da rede num feixe acontecem em frações de segundo e precisavam de antes/durante/depois fino) + 2 crops (5,0 s e 15,0 s). **Total gerado e inspecionado: 204 thumbs** (manifesto amostragem-E.json). Inventário computacional dos 1480 frames é medição separada; sem escuta de áudio — qualquer relação com batida é hipótese, não sincronismo medido.

## Inventário temporal (observado/medido)
- Diff mediano 9,57, p90 28,82 — o mais alto da frente: mudança contínua quadro a quadro, não montagem de cortes (6 "cortes candidatos" são picos de inversão de luz: 3,12; 6,90; 10,32; 12,98; 16,40; 17,92 s; 58 grupos diff ≥ 10). Áudio (medição, sem escuta): RMS mediano 0,172, silêncio 0,0%, apenas 1 onset pelo limiar — envelope cheio e contínuo, típico de pista eletrônica, sem que isso prove sincronismo.
1. **0–3,1 s — rede nasce em flash.** Linhas vermelhas sobre preto colapsam num feixe branco (0,25 s), invertem para fundo branco com nó escuro (0,5 s) e alternam quase a cada 0,25 s; aos 2,0–2,25 s o espelhamento fica explícito: dois "olhos" simétricos de linhas com arcos no topo e na base.
2. **3,1–6,9 s — geometria em rotação.** Estrelas, quadrados e elipses de fio vermelho giram e se deformam; feixes diagonais cruzam a coluna inteira (4,0 s), e o crop de 5,0 s mostra a matéria: milhares de fios finos com grão, arcos grandes em cima e embaixo emoldurando o nó central.
3. **6,9–10,3 s — explosão radial.** A rede abre em estrela de pontas longas tocando as bordas (6,88–7,0 s), fecha em nó escuro (7,12 s) e volta a abrir em X luminoso (8,25–8,38 s).
4. **10,3–13,0 s — feixe horizontal.** O nó achata numa lâmina diagonal/horizontal com elipses orbitando (10,75–12,5 s); a 12 fps, entre 12,48 s (branco) e 12,57 s (preto) a inversão é total num passo de amostragem, e o feixe vira brasa branca sobre preto (12,57–12,90 s).
5. **13,0–17,9 s — olhos e arcos.** Formas de olho/amêndoa espelhadas (13,25–14,0 s), quadrado de fios com lua branca dentro (15,0 s, crop), estrela de quatro pontas (15,75 s) e novo ciclo de inversões rápidas (16,4–17,9 s).
6. **17,9–24,7 s — clímax e fecho simétrico.** Feixe diagonal branco sobre preto (18,0 s), estrela radial perfeita (20,0–20,25 s, preto e branco), e o fecho estabiliza num olho horizontal espelhado sobre branco (23,25–24,5 s) — a imagem mais "logo" da peça, boa para loop/replay.

## Análise de movimento por evento
- **Inversão de polaridade (flash):** antes/durante/depois a 8/12 fps mostram troca preto↔branco sem transição suave — é o evento rítmico principal, declarado no aviso de flash da legenda. Risco fotossensível real; qualquer transferência precisa de limite de frequência.
- **Espelhamento:** simetria bilateral (e por vezes quadrante) evidente nos arcos topo/base e nos "olhos" duplos (2,12 s; 17,62–17,75 s; 23,5 s). É kaleidoscópio computacional em screen-space, não cena 3D construída — método interno do TouchDesigner indeterminado além disso.
- **Colapso/expansão:** a rede alterna nó denso central e explosão radial que toca as bordas; a altura é usada pelas pontas longas e pelos arcos, não por um objeto em pé.
- **Tracking:** não há footage fotográfico; nada a rastrear. Não chamar de tracking.

## Técnica/visual
- Uma só matéria (fio vermelho com grão) e duas polaridades (preto/branco): economia radical de paleta com variação infinita de forma.
- 60 fps e 1440×2560 fazem diferença: o fio fino não treme por aliasing nas folhas; é o arquivo mais "premium" da frente.
- Sem texto, sem logo, sem personagem: visualizer puro, dependente de ritmo e simetria.

## Leitura humanizada
Sensação de olhar para dentro de um olho elétrico que pisca — bonito e agressivo ao mesmo tempo. Gancho imediato: já nasce em flash e colapso (0,25 s), impossível de ignorar no feed. Momento memorável: a estrela radial perfeita aos 20,0 s e o olho final que congela como símbolo. Defeitos: fadiga visual rápida, risco de fotossensibilidade, e ausência de qualquer âncora (letra, rosto, objeto) para quem não está na pista.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-V022-quadro-cheio-sem-centro-morto](../../principios/PRINCIPIO-V022-quadro-cheio-sem-centro-morto.md). Style: [STYLE-V022-linha-vermelha-inversao](../../estilos/STYLE-V022-linha-vermelha-inversao.md). Técnica: [TECH-V022-generativo-espelhado-flash](../../tecnicas/TECH-V022-generativo-espelhado-flash.md). Ideia original: no motor, um sistema generativo de fios com espelhamento vertical, colapso/expansão parametrizado pelo envelope de áudio e inversões de polaridade com teto de frequência seguro — sem reutilizar a rede, a paleta exata ou a música desta obra.

## Veredito
**ANALISADA_COMPLETA** (visualizer generativo vertical). **Vertical 9:16 de verdade: SIM, FORTE** (medição acima; arquivo 1440×2560). Limitações: sem escuta (sincronismo com a batida é hipótese); flash agressivo exige cuidado em qualquer reuso do princípio.

## Registro da passagem integral
Chrome sobre Xvfb, velocidade normal, muted, sem seek — `log-reproducao-integral-V022.json` (ended=true, posição final 24,682 s = duração; eventos waiting/playing de buffer registrados). Inspeção: contato 25 + 4 fps 99 + 8 fps 60 + 12 fps 18 + 2 crops = 204 thumbs em `~/workspace/motor-validacao/etapa-vertical-v1/evidencias/V022/`.
