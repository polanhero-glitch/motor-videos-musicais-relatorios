# V045 — "EGO" (ALPHVEX) — lyric visualizer tech-house de pilha vermelha e capa central

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — frente D (V041–V045), lote vertical 2 do motor de vídeos musicais. Sem duplicar obra/editor do corpus M001–M250, V001–V025 nem dos 19 extras (grep nos títulos/descrições antes de fechar a escolha; Chiodos só aparecia como reserva descartada nas trocas do lote 1).

## Identificação e acesso
- Obra: "EGO", de ALPHVEX (legenda: #lyrics #lyricalvideo #techhouse; frase exibida "I got an ego baby, it's too big to fake it").
- Editor/uploader: conta do próprio artista; animador não creditado — **confiança de autoria: MÉDIA para origem do artista; BAIXA para o animador individual**.
- Fonte direta: https://www.instagram.com/reel/Dd6oapmyT4v/ — cópia local de análise interna baixada sem login/conta (yt-dlp público) em 2026-12-14; publicado em 2026-09-30 (data dos metadados baixados, ano conferido). **Status: LOCAL_COMPLETO** (14,8 s). Vídeo protegido **não redistribuído**; evidências só em escala de análise.
- Licença: nenhuma de reutilização demonstrada. Download não é licença.
- Arquivo: 720×1280, 30 fps, H.264, 445 frames, SHA-256 `b56dcf470edb5aa3ac6bcf350c73c762281915528db8d08209835481fb5fcdf3`.
- **Verificação vertical — FRACO justificado:** arquivo 720×1280 (9:16 exato); área ativa medida a 1 fps: altura ativa mediana 100% (mínimo 1,2% em amostra escura de transição, 15 amostras), cropdetect predominante 720:1280:0:0 — a medição de fundo não salva a composição: fundo em gradiente integral e crédito na base, mas a tipografia ocupa só o terço superior (0–7 s) e depois uma capa quadrada central (7–14,8 s), com grandes áreas de gradiente vazio acima/abaixo. Não é faixa horizontal nem letterbox — é composição vertical pobre: por isso FRACO justificado, incluído pelo gênero eletrônico e pelo gesto pilha→capa, sem inflar. Proveniência: concebido para reel, confiança média.
- Popularidade observada em 2026-12-14: 8 curtidas, 0 comentários (metadados públicos; visualizações não expostas). Popularidade mínima separada de qualidade. Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas com timestamp: contato 1 fps, **4 fps 100%** em folhas de 8 s, **8 fps em 3 janelas** e **12 fps em microevento**, mais 2 crops de detalhe. **Total gerado e inspecionado: 118 (contato 15 + 4 fps 59 + 8 fps 30 + 12 fps 12 + 2 crops) thumbs** (contagem do manifesto de amostragem), além das capturas da passagem integral. Inventário computacional de todos os frames é medição separada — amostragem visual não é "frame a frame". Sem escuta de áudio: envelope/onsets são medição computacional; sincronismo fino não alegado.

## Inventário temporal (observado/medido)
Diff mediano 2,15, p90 6,06; cortes candidatos em 3,233 e 6,967 s; 14 grupos diff≥10. Envelope: RMS mediano 0,1629, silêncio 0,0%, 2 onsets pelo limiar.
1. **0–7 s** pilha vermelha neon no terço superior monta a frase linha a linha ("I GOT / AN EGO / BABY, IT'S / TOO BIG / TO FAKE / IT, FAKE IT"), com barras vermelhas escorrendo do topo; crédito miúdo na base.
2. **7–14,8 s** capa quadrada escura com "EGO" em pincelada branca no centro; fundo em gradiente muda de cor (roxo, verde, vermelho, laranja) a cada batida visual, capa pulsa/glitcha levemente.

## Eventos antes/durante/depois
| Janela | Antes | Durante | Depois |
|---|---|---|---|
| 0,5–1,7 s | fundo escuro | pilha vermelha monta (8 fps) | frase no terço superior |
| 5,5–6,7 s | pilha completa | barras escorrem (8 fps) | transição para a capa |
| 7,5–8,7 s | capa central | gradiente troca de cor (8 fps) | capa pulsando |

## Refinamento 8/12 fps + crops
8 fps: montagem da pilha (0,5–1,7 s), escorrimento das barras (5,5–6,7 s) e troca de gradiente (7,5–8,7 s). 12 fps (2,5–3,5 s, microevento: corte candidato de 3,233 s). Crops (2 e 10 s): neon vermelho com glow, pincelada branca sobre capa texturizada.

## Tracking e construção espacial
Sem tracking fotográfico demonstrado: construção screen-space 2D (z-order, máscaras e simulação de volume quando há); método de produção indeterminado a partir do arquivo, salvo créditos declarados.

## Leitura humanizada
Direto e clubber, mas pobre de coluna: metade da altura é gradiente vazio. Gancho pela pilha neon imediata. Defeito central: a capa quadrada central desperdiça o 9:16 — é o exemplo fraco do que não fazer com a altura.

## Transferência para o motor de vídeos musicais (sem copiar obra/personagem/asset)
sistema de "pilha neon que monta a frase + capa-objeto central com fundo que troca de cor no ritmo", corrigindo o vazio com elementos topo/base — sem copiar capa, fonte ou paleta desta peça.
- Style: [STYLE-V045-tech-house-ego-capa](../../estilos/STYLE-V045-tech-house-ego-capa.md)
- Técnica: [TECH-V045-tech-house-ego-capa](../../tecnicas/TECH-V045-tech-house-ego-capa.md)
- Princípio: [PRINCIPIO-V045-tech-house-ego-capa](../../principios/PRINCIPIO-V045-tech-house-ego-capa.md)

## Veredito
**ANALISADA_COMPLETA**. **Vertical 9:16 de verdade: FRACO justificado** (medição acima). Limitações: sem escuta; autoria e proveniência conforme a confiança declarada.
