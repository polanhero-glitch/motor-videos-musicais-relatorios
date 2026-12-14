# V048 — Davizinho do Acordeon ao vivo (@davizinhodoacordeon) — sanfona em corpo inteiro (9:16)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — frente E, lote vertical 2 do motor de vídeos musicais; linguagem: performance/live brasileira de plano contínuo, distinta do live edit multicâmera de V024. Sem duplicar corpus/extras (grep em 2026-12-14, sem ocorrências para davizinhodoacordeon/DgCxnwdhkXu).

## Identificação e acesso
- Obra: trecho instrumental de forró não nomeado na legenda ("A saideira 🪗 sábado finalizado #sanfona #forró"). **Editor/uploader: Davizinho Do Acordeon (@davizinhodoacordeon)**, o próprio músico. **Confiança de autoria: ALTA para a performance**; **BAIXA para título/compositor da obra**, não creditados.
- Fonte direta: https://www.instagram.com/reel/DgCxnwdhkXu/ — cópia local baixada sem login em 2026-12-14; publicado em 2026-11-22. **Status: LOCAL_COMPLETO**. Não redistribuído.
- Licença: nenhuma de reutilização demonstrada.
- Arquivo: 1080×1920 (**9:16**), 30 fps, VP9, 948 frames, 31,60 s, SHA-256 `a621adfef26de461794b9428f7ee03123bb93bc6b377947c1f916280c3b47d34`.
- **Vertical (medição): FORTE** — altura ativa 100% nas 32 amostras, cropdetect (escala 360) `360:640:0:0` em 30. Corpo inteiro na coluna: LED de círculos concêntricos azul/rosa no topo, sanfona como massa central, chão vermelho na base. Proveniência: filmado vertical no palco (sem sinal de crop de horizontal) — confiança média-alta.
- Popularidade observada em 2026-12-14: 3 curtidas, 18 comentários nos metadados baixados (visualizações não expostas).

## Método — amostragem ampliada
Passagem integral muted (ended=true; log registra eventos `waiting` por decode local do VP9 1080×1920 nesta VM, sem perda do fim) + contato 1 fps (32), **4 fps 100%** (126), **8 fps em 3 janelas** (0,5–2,5 s; 14,5–16,5 s; 28,5–30,5 s — 48) e **12 fps** (21,5–23,0 s, 18). **Total: 226 thumbs** (+ capturas e 2 crops). Sem escuta; sincronismo fino não alegado.

## Inventário temporal (observado/medido)
- Diff mediano 7,86, p90 11,39; **0 cortes candidatos** e 41 grupos diff ≥ 10 — plano contínuo com movimento constante do corpo e do fole. Áudio (medição): RMS mediano 0,137, silêncio 0,0%, 63 onsets.
1. **0–8 s — entrada em balanço.** Sanfoneiro de preto/boné balança com o fole abrindo e fechando, olhares para a câmera, LED girando atrás.
2. **8–18 s — concentração.** Cabeça baixa sobre as teclas, fole em aberturas curtas, corpo marcando o ritmo sem sair do eixo da coluna.
3. **18–26 s — giro e retorno.** Vira de perfil, mostra a lateral da sanfona e volta de frente; outro músico aparece ao fundo à direita.
4. **26–31,6 s — fecho aberto.** Aberturas largas do fole, sorriso para a câmera e pose final com o instrumento aberto.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Concentração nas teclas | 8,00 s olhando a câmera | 10,00 s cabeça baixa | 14,00 s fole curto e rápido |
| Giro de perfil | 20,00 s de frente | 22,00 s perfil com sanfona lateral | 24,00 s retorno de frente |
| Pose final | 29,00 s fole fechando | 30,00 s abertura larga | 31,60 s fim em pose aberta |

## Refinamento 8/12 fps + crops
8 fps 0,5–2,5 s mostra o balanço inicial e o LED; 14,5–16,5 s isola o trabalho de fole/teclas em concentração; 28,5–30,5 s mostra a abertura final. **12 fps 21,5–23,0 s** detalha o giro de perfil sem corte — continuidade de câmera confirmada. Crops 5,0 s (teclas/fole) e 25,0 s (retorno de frente).

## Tracking / composição
Sem tracking nem multicâmera: plano único de palco, câmera acompanhando o balanço dentro da coluna; LED como fundo animado no topo e chão vermelho como base — composição de palco já vertical, sem pós-produção demonstrável além do enquadramento.

## Leitura humanizada
O fole respirando no centro da coluna é o gancho: instrumento, corpo e LED ocupam a altura inteira sem respiro morto. Defeitos: obra não nomeada, fundo de palco genérico e nenhum recurso de edição além da performance — o valor é o enquadramento, não a montagem.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V048-instrumento-que-respira-na-coluna](../../principios/PRINCIPIO-V048-instrumento-que-respira-na-coluna.md). Style: [STYLE-V048-sanfona-led-circulos-vermelho](../../estilos/STYLE-V048-sanfona-led-circulos-vermelho.md). Técnica: [TECH-V048-performance-continua-corpo-inteiro](../../tecnicas/TECH-V048-performance-continua-corpo-inteiro.md). Ideia original: performance contínua em corpo inteiro com fundo animado no topo e base colorida, sem copiar obra ou conta. O motor precisa de: enquadramento que preserve cabeça/pés e fundo com movimento próprio.

## Veredito
**ANALISADA_COMPLETA** (performance/live brasileira, vertical FORTE).

## Registro da passagem integral
Chrome/Xvfb (:96, 8996), muted — `log-reproducao-integral-V048.json` (ended=true, com `waiting` de decode local registrados); capturas em `~/workspace/motor-validacao/etapa-vertical-v2/evidencias/V048/capturas-passagem-integral-V048.jpg`. Inspeção: 32 + 126 + 48 + 18 + 2 = 226 thumbs.
