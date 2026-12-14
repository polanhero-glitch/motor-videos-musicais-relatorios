# V029 — "Por Supuesto" (Marina Sena) — @newlyricsl (kinetic typography)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: MÉDIO** — lyric/kinetic curto vertical (21,32 s). Sem duplicar obra/editor do corpus/extras/V001–V025 (grep em 2026-12-14, sem ocorrências).

## Identificação e acesso
- Obra: "Por Supuesto" — Marina Sena (MPB/pop), creditada no topo dos quadros e na legenda. **Editor/uploader: New Lyrics | Letras Traduzidas (@newlyricsl)** — marca "NEW LYRICS" na base dos quadros. **Confiança de autoria: MÉDIA-ALTA para a edição** (marca consistente; conta pequena, sem créditos de terceiros visíveis).
- Fonte direta: https://www.instagram.com/reel/DgvtcNejKUZ/ — cópia local baixada sem login em 2026-12-14; publicado em 2026-12-09 (`upload_date 20261209`, ano conferido). **Status: LOCAL_COMPLETO**. Não redistribuído.
- Licença: nenhuma de reutilização demonstrada; download não é licença.
- Arquivo: 720×1280 (**9:16**), 30 fps, H.264, 639 frames, SHA-256 `30f2ab698fab5cfcbe6ebbb9125da1ce2c5309ce1d73dd04629e2ec6234935f4`.
- **Vertical (medição):** arquivo 9:16 sem letterbox (cropdetect `720:1280:0:0` em 19/20); área ativa por luma mediana de altura 90% (≥99% só em 4/21 — fundo escuro rebaixa a métrica; ex. 3,5 s altura 90%/ativo 48,0%, 15,5 s 100%/100% no bloco laranja). **FRACO justificado**: a ação tipográfica se concentra no círculo central, com topo e base escuros e vazios na maior parte do tempo; justifica-se como kinetic brasileiro limpo, com palavra-chave gigante e inversão de fundo, sem inflar para forte.
- Popularidade observada em 2026-12-14: 19 curtidas, 2 comentários (metadados baixados; visualizações não expostas).

## Método — amostragem ampliada
Passagem integral muted velocidade normal (ended=true) + contato 1 fps (21), **4 fps 100%** (85), **8 fps em 3 janelas** (3,0–5,0 s; 12,6–14,6 s; 19,9–21,3 s — 43) e **12 fps** (6,0–7,5 s, 18). **Total: 169 thumbs** (+ capturas e 2 crops). Sem escuta; sincronismo fino não alegado.

## Inventário temporal (observado/medido)
- Diff mediano 2,07, p90 9,60; 3 cortes candidatos (13,07; 17,10; 20,40 s) e 15 grupos diff ≥ 10. Áudio (medição): RMS mediano 0,131, silêncio 0,0%, 12 onsets.
1. **0–4 s — "Não vou DORMIR".** Círculo tracejado surge no fundo escuro com brilho laranja na base; palavra-chave branca gigante com contorno luminoso.
2. **4–8 s — "deitei no seu SORRISO".** Mesmo sistema, zigue-zague colorido sob o círculo muda de cor.
3. **8–13 s — "pro RISCO / fica à VONTADE".** Palavra rosa gigante, contorno de porta atrás; empilhamento de duas palavras-chave.
4. **13–17 s — inversão laranja.** Fundo laranja cheio, texto pequeno descentralizado ("Vivo em tela viva / Tela de cara e CORAGEM") — único bloco que ocupa a coluna inteira.
5. **17–21,3 s — "MURO / VIAGEM".** Volta ao escuro; "VIAGEM" em ciano gigante na base fecha o trecho.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Palavra gigante | 1 s "Não" pequeno | 2–3 s "DORMIR" explode | 4 s esvazia para o próximo verso |
| Inversão | 12 s "VONTADE" no escuro | 13,07 s corte para laranja | 14–16 s texto miúdo descentralizado |
| Fecho | 19 s "MURO" | 20 s "VIAGEM" ciano na base | 21,3 s fim do trecho |

## Refinamento 8/12 fps + crops
8 fps 3,0–5,0 s mostra a saída da palavra gigante; 12,6–14,6 s a inversão escuro→laranja; 19,9–21,3 s a entrada de "VIAGEM". **12 fps 6,0–7,5 s** detalha "SORRISO" crescendo dentro do círculo-guia. Crops 5,5 s (círculo e brilho da base) e 18,7 s ("MURO" empilhado).

## Tracking / composição
Sem tracking: tipografia em screen-space ancorada num círculo-guia tracejado persistente; hierarquia verso pequeno × palavra-chave gigante; zigue-zague e estrelas como ornamento fixo. Método exato indeterminado.

## Leitura humanizada
Kinetic enxuto de refrão: uma palavra por vez vira cartaz. O bloco laranja quebra o padrão e prova que o sistema aguenta inversão. Defeitos: topo/base mortos no bloco escuro, conta sem alcance e trecho curto sem arco.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V029-palavra-grande-e-o-refrao-visual](../../principios/PRINCIPIO-V029-palavra-grande-e-o-refrao-visual.md). Style: [STYLE-V029-fundo-escuro-circulo-neon-tipografia](../../estilos/STYLE-V029-fundo-escuro-circulo-neon-tipografia.md). Técnica: [TECH-V029-palavra-chave-gigante-circulo-guia](../../tecnicas/TECH-V029-palavra-chave-gigante-circulo-guia.md). Ideia original: círculo-guia persistente + palavra-chave gigante + um bloco de inversão total, ocupando mais altura que a referência, sem copiar obra ou conta.

## Veredito
**ANALISADA_COMPLETA** (kinetic typography, vertical FRACO justificado). Limitações: sem escuta; métrica de área ativa rebaixada pelo fundo escuro, registrada sem inflar.

## Registro da passagem integral
Chrome/Xvfb, muted, velocidade normal — `log-reproducao-integral-V029.json` (ended=true); capturas em `~/workspace/motor-validacao/etapa-vertical-v2/evidencias/V029/capturas-passagem-integral-V029.jpg`. Inspeção: 21 + 85 + 43 + 18 + 2 = 169 thumbs.
