# V042 — "Hell's Door" (Big Boy / Sergiofeld) — kinetic typography pop/R&B de círculos concêntricos e texto-esfera

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — frente D (V041–V045), lote vertical 2 do motor de vídeos musicais. Sem duplicar obra/editor do corpus M001–M250, V001–V025 nem dos 19 extras (grep nos títulos/descrições antes de fechar a escolha; Chiodos só aparecia como reserva descartada nas trocas do lote 1).

## Identificação e acesso
- Obra: "Hell's Door", de Big Boy (Sergiofeld Sylvestre, coautor creditado nas bases de letra; versos exibidos conferem).
- Editor/uploader: conta do próprio artista (@callmebigboy); animador não creditado — **confiança de autoria: MÉDIA-ALTA para origem do artista; BAIXA para o animador individual**.
- Fonte direta: https://www.instagram.com/reel/DacHv2JS0Og/ — cópia local de análise interna baixada sem login/conta (yt-dlp público) em 2026-12-14; publicado em 2026-07-06 (data dos metadados baixados, ano conferido). **Status: LOCAL_COMPLETO** (53,6 s). Vídeo protegido **não redistribuído**; evidências só em escala de análise.
- Licença: nenhuma de reutilização demonstrada. Download não é licença.
- Arquivo: 1080×1920, 30 fps, VP9, 1609 frames, SHA-256 `35f67889c53dbea1eca9cb89299c747c7c10f54f426c434f8709e5378d710c47`.
- **Verificação vertical — FORTE:** altura ativa mediana 100% (mínimo 10% só em amostra de transição escura, 54 amostras), cropdetect predominante 1080:1920:0:0. Círculos concêntricos, texto girado na vertical, esfera de texto, anel de palavras e paredes de repetição ocupam a coluna inteira em todas as cenas. Proveniência vertical: leitura girada a 90° e pilhas que só fazem sentido na coluna — concebido para 9:16, confiança alta.
- Popularidade observada em 2026-12-14: 74 curtidas, 3 comentários (metadados públicos; visualizações não expostas). Popularidade baixa separada de qualidade. Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas com timestamp: contato 1 fps, **4 fps 100%** em folhas de 8 s, **8 fps em 3 janelas** e **12 fps em microevento**, mais 2 crops de detalhe. **Total gerado e inspecionado: 313 (contato 54 + 4 fps 215 + 8 fps 30 + 12 fps 12 + 2 crops) thumbs** (contagem do manifesto de amostragem), além das capturas da passagem integral. Inventário computacional de todos os frames é medição separada — amostragem visual não é "frame a frame". Sem escuta de áudio: envelope/onsets são medição computacional; sincronismo fino não alegado.

## Inventário temporal (observado/medido)
Diff mediano 1,54, p90 51,69; cortes candidatos em 4,367, 5,333, 6,333, 8,2, 9,167, 12,167, 12,933, 33,067 e 38,267 s; 64 grupos diff≥10. Envelope: RMS mediano 0,1329, silêncio 0,0%, 72 onsets pelo limiar.
1. **0–12 s** círculos concêntricos preto/branco hipnóticos; texto girado na vertical ("I AIN'T AFRAID", "YOU BETRAYED MY LOVE", "WE CAN ESCAPE TO THE…") lê-se descendo a coluna, com palavra vermelha de destaque.
2. **12–18 s** fundo escuro fumacento: repetição miúda em bloco, pilha vertical "I WANT THAT…" e esfera coberta de texto girando no centro.
3. **18–24 s** texto vermelho em perspectiva/túnel ("LIKE YOU", "DOWN TO HELL") e parede deformada de repetições.
4. **24–33 s** anel circular de palavras girando ("HELL'S DOOR" em roda) sobre fumaça; depois "WHY CAN'T / YOUR BODY" girado na vertical.
5. **33–45 s** parede clara de repetição ("IT'S MAKING ME CRAZY" em tiling com rabiscos), respiro fumacento e pilhas vermelhas repetidas em colunas.
6. **45–53,6 s** colunas de repetição inclinadas, fita/espiral de texto e fecho fumacento com frase girada.

## Eventos antes/durante/depois
| Janela | Antes | Durante | Depois |
|---|---|---|---|
| 7,5–8,7 s | círculos concêntricos | texto girado entra (8 fps) | frase vertical assentada |
| 16,5–17,7 s | pilha vertical | esfera de texto surge (8 fps) | esfera girando no centro |
| 23,5–24,7 s | parede deformada | anel de palavras forma-se (8 fps) | roda de texto girando |

## Refinamento 8/12 fps + crops
8 fps: entrada do texto girado sobre os círculos (7,5–8,7 s), nascimento da esfera (16,5–17,7 s) e formação do anel (23,5–24,7 s). 12 fps (39,5–40,5 s, microevento: troca para as colunas vermelhas repetidas). Crops (10 e 33 s): condensada pesada girada, vermelho só na palavra de obsessão, repetição como textura.

## Tracking e construção espacial
Sem tracking fotográfico demonstrado: construção screen-space 2D (z-order, máscaras e simulação de volume quando há); método de produção indeterminado a partir do arquivo, salvo créditos declarados.

## Leitura humanizada
Obsessão em loop visual: círculos, esfera, anel e paredes repetem a mesma ideia — não sair do lugar. Gancho imediato pelo fundo hipnótico. Defeitos: leitura girada cansa, alguns trechos escuros demais, duração longa para o repertório de gestos.

## Transferência para o motor de vídeos musicais (sem copiar obra/personagem/asset)
sistema de "texto girado na coluna + formas circulares de repetição (anel, esfera, parede)", com uma cor de obsessão reservada à palavra-chave — sem copiar círculos, fonte ou paleta desta peça.
- Style: [STYLE-V042-círculos-concêntricos-texto-giratório](../../estilos/STYLE-V042-círculos-concêntricos-texto-giratório.md)
- Técnica: [TECH-V042-círculos-concêntricos-texto-giratório](../../tecnicas/TECH-V042-círculos-concêntricos-texto-giratório.md)
- Princípio: [PRINCIPIO-V042-círculos-concêntricos-texto-giratório](../../principios/PRINCIPIO-V042-círculos-concêntricos-texto-giratório.md)

## Veredito
**ANALISADA_COMPLETA**. **Vertical 9:16 de verdade: FORTE** (medição acima). Limitações: sem escuta; autoria e proveniência conforme a confiança declarada.
