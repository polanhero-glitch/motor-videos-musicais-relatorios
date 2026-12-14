# V034 — Supercombo — “Testa” em estúdio (rock/indie, plano fixo)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: MÉDIO**. Sem duplicar obra/editor de V001–V025, M001–M250 nem dos 19 extras (grep em títulos/análises em 2026-12-14, sem ocorrências da obra/editor).

## Identificação e acesso
- **Artista/uploader: Supercombo (@supercombooficial, conta oficial)** — legenda convida ao show e brinca com lenços; balão de comentário em tela pede a música “Testa”. **Confiança de autoria: ALTA para publicação oficial**.
- Fonte direta: https://www.instagram.com/reel/DezL274tJ7H/ — cópia local baixada sem login em 2026-12-14; publicado em 2026-10-22 (ano conferido nos metadados). **Status: LOCAL_COMPLETO**. Não redistribuído.
- Licença: nenhuma de reutilização demonstrada.
- Arquivo: 1080×1920 (**9:16**), 30 fps, VP9, 2536 frames, duração 84,54 s, SHA-256 `a3ce14ff849f60182965d6c7c0a278154b7cc64631a6ac9a8b9bdf32fc4ff933`.
- **Vertical (medição):** altura ativa 100% nas 85 amostras, ativo mediano 82,9%, cropdetect 360:640:0:0 em 83/85. **FORTE**: teto, balão de comentário, corpos sentados em profundidade e chão com cabos/pedal organizam a altura num plano só. Duração acima da preferida, abaixo do teto de 90 s.
- Popularidade observada em 2026-12-14: 2.987 curtidas, 100 comentários (metadados baixados; visualizações não expostas).

## Método — amostragem ampliada
Passagem integral muted (ended=true) + contato 1 fps (85), **4 fps 100%** (338), **8 fps em 3 janelas** (0,0–2,0 s; 40,0–42,0 s; 75,0–77,0 s — 48) e **12 fps** (60,0–61,5 s, 18). **Total: 491 thumbs** (+ capturas e 2 crops). Sem escuta; sincronismo fino não alegado.

## Inventário temporal (observado/medido)
- Diff mediano 0,29, p90 0,45; 0 cortes candidatos e 0 grupos diff ≥ 10 — plano fixo confirmado por medição. Áudio (medição): RMS mediano 0,101, silêncio 2,6%, 83 onsets.
1. **0–24 s — plano posto.** Banda de macacão laranja sentada no estúdio de madeira, violão em primeiro plano, balão de comentário fixo no topo e legenda miúda trocando.
2. **24–54 s — sustentação.** Mesmo enquadramento; só gesto, olhar e legenda mudam, com a profundidade do estúdio segurando a coluna.
3. **54–84,5 s — fecho sem corte.** Repetição do refrão na legenda (“dói a cabeça”), banda segue sentada e o plano termina sem assinatura gráfica.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Comentário como moldura | 0,00 s balão já em tela | 84,00 s balão permanece | — sem troca de plano |

## Refinamento 8/12 fps + crops
8 fps nas três janelas confirma ausência de corte e microgestos; 12 fps 60,0–61,5 s mostra só movimento de mão/violão. Crops 20,0 s e 60,0 s (profundidade do estúdio, laranja contra madeira).

## Tracking / composição
Sem tracking fotográfico demonstrado: composição em screen-space/plano de câmera, sem alegação de ancoragem a objeto móvel. Método exato de produção indeterminado a partir dos quadros.

## Leitura humanizada
Rock/indie de plano único: a promessa de choro do comentário é sustentada sem edição. Força é a cor laranja em profundidade; defeitos: 84,5 s estáticos, legenda miúda e pouca variação visual.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V034-choro-anunciado-sem-corte](../../principios/PRINCIPIO-V034-choro-anunciado-sem-corte.md). Style: [STYLE-V034-rock-studio-laranja-comentario](../../estilos/STYLE-V034-rock-studio-laranja-comentario.md). Técnica: [TECH-V034-plano-fixo-comentario-legenda](../../tecnicas/TECH-V034-plano-fixo-comentario-legenda.md). Ideia original: responder a um comentário fixado com um plano vertical único em profundidade, cor de figurino como sistema. O motor precisa de: cenário profundo, balão de comentário e legenda trocando sem corte.

## Veredito
**ANALISADA_COMPLETA** (vertical conforme medição acima, sem inflar). Limitações: sem escuta; sincronismo fino e tracking não alegados.

## Registro da passagem integral
Chrome/Xvfb, muted — `log-reproducao-integral-V034.json` (ended=true); capturas em `~/workspace/motor-validacao/etapa-vertical-v2/evidencias/V034/capturas-passagem-integral-V034.jpg`. Inspeção: 85 + 338 + 48 + 18 + 2 = 491 thumbs.
