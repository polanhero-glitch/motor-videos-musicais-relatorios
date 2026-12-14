# V031 — “Entregas” — BK’ (rap, manifesto camarim/palco)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO**. Sem duplicar obra/editor de V001–V025, M001–M250 nem dos 19 extras (grep em títulos/análises em 2026-12-14, sem ocorrências da obra/editor).

## Identificação e acesso
- **Artista/uploader: BK’ (@BKttlapa, canal oficial)** — título “Entregas #Shorts”, logo “BK’ AGBE BIKILA” no fecho. **Confiança de autoria: ALTA para publicação oficial; editor/montador não creditado nos metadados**.
- Fonte direta: https://www.youtube.com/shorts/qxcFwDuPasg — cópia local baixada sem login em 2026-12-14; publicado em 2022-09-08 (ano conferido nos metadados). **Status: LOCAL_COMPLETO**. Não redistribuído.
- Licença: nenhuma de reutilização demonstrada.
- Arquivo: 1080×1920 (**9:16**), 23,976 fps, VP9, 1437 frames, duração 59,96 s, SHA-256 `999b9f4e31c8aaf2d42b6763eddca5942a7831444c9c992141e9c4821f057827`.
- **Vertical (medição):** altura ativa mediana 92% (mín. 49% em quadros escuros, máx. 100%), ativo mediano 55,0%, cropdetect em escala 360:640:0:0 em 52/60 amostras. **FORTE com ressalva**: moldura preta de cantos arredondados; no camarim a fileira de lâmpadas empilha a altura, no palco cones de luz e plateia em silhueta ocupam topo e base. Não é letterbox nem crop demonstrado.
- Popularidade observada em 2026-12-14: 15.023 visualizações, 2.144 curtidas, 29 comentários (metadados baixados).

## Método — amostragem ampliada
Passagem integral muted (ended=true) + contato 1 fps (60), **4 fps 100%** (240), **8 fps em 3 janelas** (6,5–8,5 s; 33,5–35,5 s; 52,8–54,8 s — 48) e **12 fps** (53,0–54,5 s, 18). **Total: 368 thumbs** (+ capturas e 2 crops). Sem escuta; sincronismo fino não alegado.

## Inventário temporal (observado/medido)
- Diff mediano 3,40, p90 13,50; 5 cortes candidatos (7,01; 15,10; 34,12; 43,75; 53,35 s), 58 grupos diff ≥ 10. Áudio (medição): RMS mediano 0,202, silêncio 0,5%, 93 onsets.
1. **0–7 s — palco em contraluz.** Silhueta com microfone sob luz âmbar, plateia e mãos na base, marca “UNIVERSO” no topo em parte dos quadros e legenda amarela surgindo na zona baixa.
2. **7–28 s — camarim × palco.** Close com boné/óculos e lâmpadas de espelho empilhadas à esquerda alterna com palco vermelho/âmbar e plateia; legenda amarela miúda carrega a fala (“a gente pensa em tudo…”, “estejam de mãos dadas…”).
3. **28–43 s — plateia e retorno.** Mãos erguidas em contraluz, palco verde/âmbar, plateia densa e volta ao camarim; a alternância vira prova do discurso.
4. **43–53 s — entrega.** Palco em luz verde, camarim em close e palco azul/verde em silhueta; legenda segue na base.
5. **53–60 s — logo.** “BK’ AGBE BIKILA” branco sobre silhueta e escada, encerrando como assinatura.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Camarim entra | 6,00 s palco/plateia | 7,01 s corte candidato | 8,00 s close com lâmpadas |
| Logo final | 52,00 s palco azul/verde | 53,35 s corte candidato | 54,00 s logo sobre silhueta |

## Refinamento 8/12 fps + crops
8 fps mostra as transições palco→camarim e a entrada do logo; 12 fps 53,0–54,5 s detalha o corte para a tela de assinatura. Crops 11,0 s (close, lâmpadas e legenda) e 41,0 s (close com gesto de mão no peito).

## Tracking / composição
Sem tracking fotográfico demonstrado: composição em screen-space/plano de câmera, sem alegação de ancoragem a objeto móvel. Método exato de produção indeterminado a partir dos quadros.

## Leitura humanizada
Manifesto curto de rap: o camarim diz o critério de entrega e o palco/plateia prova. Gancho visual é a contraluz com plateia; defeitos: legenda miúda, trechos escuros e moldura de cantos arredondados.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V031-entrega-como-manifesto](../../principios/PRINCIPIO-V031-entrega-como-manifesto.md). Style: [STYLE-V031-rap-camarim-palco-legenda-amarela](../../estilos/STYLE-V031-rap-camarim-palco-legenda-amarela.md). Técnica: [TECH-V031-alternancia-camarim-palco](../../tecnicas/TECH-V031-alternancia-camarim-palco.md). Ideia original: alternar bastidor falado e palco provado na mesma coluna, com legenda em zona baixa e assinatura final em silhueta. O motor precisa de: dois espaços verticais coerentes, legenda miúda legível e tela de logo.

## Veredito
**ANALISADA_COMPLETA** (vertical conforme medição acima, sem inflar). Limitações: sem escuta; sincronismo fino e tracking não alegados.

## Registro da passagem integral
Chrome/Xvfb, muted — `log-reproducao-integral-V031.json` (ended=true); capturas em `~/workspace/motor-validacao/etapa-vertical-v2/evidencias/V031/capturas-passagem-integral-V031.jpg`. Inspeção: 60 + 240 + 48 + 18 + 2 = 368 thumbs.
