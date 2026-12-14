# V033 — Pedro Sampaio e novos dançarinos (funk, grupo)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO**. Sem duplicar obra/editor de V001–V025, M001–M250 nem dos 19 extras (grep em títulos/análises em 2026-12-14, sem ocorrências da obra/editor).

## Identificação e acesso
- **Artista/uploader: DJ Pedro Sampaio (@pedrosampaio, conta oficial)** — legenda “os novos dançarinos do pedro sampaio, aprovados?”. **Confiança de autoria: ALTA para publicação oficial**.
- Fonte direta: https://www.instagram.com/reel/DgfXjfCOyh0/ — cópia local baixada sem login em 2026-12-14; publicado em 2026-12-03 (ano conferido nos metadados). **Status: LOCAL_COMPLETO**. Não redistribuído.
- Licença: nenhuma de reutilização demonstrada.
- Arquivo: 1080×1920 (**9:16**), 30 fps, VP9, 946 frames, duração 31,53 s, SHA-256 `da8ac9b5600bf68288da0d90eabaf7454dddc0f87c0647193ff2cf489a4006b0`.
- **Vertical (medição):** altura ativa 100% nas 32 amostras, ativo mediano 59,8%, cropdetect 360:640:0:0 em 30/32. **FORTE**: linha de luz vertical no teto, corpos inteiros no meio e chão claro na base; pergunta fixa no topo.
- Popularidade observada em 2026-12-14: 448.854 curtidas, 7.066 comentários (metadados baixados; visualizações não expostas).

## Método — amostragem ampliada
Passagem integral muted (ended=true) + contato 1 fps (32), **4 fps 100%** (126), **8 fps em 3 janelas** (0,0–2,0 s; 13,0–15,0 s; 29,0–31,0 s — 48) e **12 fps** (29,5–31,0 s, 18). **Total: 226 thumbs** (+ capturas e 2 crops). Sem escuta; sincronismo fino não alegado.

## Inventário temporal (observado/medido)
- Diff mediano 4,61, p90 7,30; 1 corte candidato (31,43 s, fecho), 5 grupos diff ≥ 10 — movimento contínuo de câmera/corpos. Áudio (medição): RMS mediano 0,116, silêncio 1,6%, 18 onsets.
1. **0–4 s — close do líder.** Jaqueta branca sobre preto, pergunta “aonde você ta?” fixa no topo e gesto para a câmera.
2. **4–13 s — grupo revelado.** Recuo mostra dançarinos de preto atrás do líder; coreografia de corpo inteiro com braços erguidos e saltos.
3. **13–24 s — agachamento e giros.** Grupo agacha, cobre o rosto, gira e troca de frente mantendo o eixo central sob a linha de luz.
4. **24–31,5 s — gag final.** Líder avança para a câmera, sai de quadro e os dançarinos assumem o centro no último segundo.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Grupo revelado | 3,00 s close | 4,00 s recuo com dançarinos | 6,00 s grupo em pose |
| Gag final | 28,00 s grupo centrado | 29,50–31,0 s líder sai | 31,00 s dançarinos no centro |

## Refinamento 8/12 fps + crops
8 fps 0–2 s (close), 13–15 s (agachamento) e 29–31 s (saída do líder); 12 fps 29,5–31,0 s detalha o gag. Crops 9,0 s (grupo sob a linha de luz) e 25,0 s (formação simétrica).

## Tracking / composição
Sem tracking fotográfico demonstrado: composição em screen-space/plano de câmera, sem alegação de ancoragem a objeto móvel. Método exato de produção indeterminado a partir dos quadros.

## Leitura humanizada
Funk de grupo com pergunta-âncora: o texto não muda, quem muda é a formação. Gancho é o recuo que revela os dançarinos; defeito: sala preta genérica e pergunta miúda.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V033-pergunta-no-topo-corpo-responde](../../principios/PRINCIPIO-V033-pergunta-no-topo-corpo-responde.md). Style: [STYLE-V033-funk-grupo-linha-de-luz](../../estilos/STYLE-V033-funk-grupo-linha-de-luz.md). Técnica: [TECH-V033-grupo-simetrico-gag-final](../../tecnicas/TECH-V033-grupo-simetrico-gag-final.md). Ideia original: texto-pergunta fixo no topo e coreografia de grupo simétrico respondendo embaixo, com gag de saída no fecho. O motor precisa de: formação simétrica, eixo de luz e entrada/saída de corpos.

## Veredito
**ANALISADA_COMPLETA** (vertical conforme medição acima, sem inflar). Limitações: sem escuta; sincronismo fino e tracking não alegados.

## Registro da passagem integral
Chrome/Xvfb, muted — `log-reproducao-integral-V033.json` (ended=true); capturas em `~/workspace/motor-validacao/etapa-vertical-v2/evidencias/V033/capturas-passagem-integral-V033.jpg`. Inspeção: 32 + 126 + 48 + 18 + 2 = 226 thumbs.
