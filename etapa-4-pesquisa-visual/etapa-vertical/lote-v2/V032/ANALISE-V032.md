# V032 — Luan Pereira em duo sertanejo (dança sincronizada)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: MÉDIO**. Sem duplicar obra/editor de V001–V025, M001–M250 nem dos 19 extras (grep em títulos/análises em 2026-12-14, sem ocorrências da obra/editor).

## Identificação e acesso
- **Uploader: Luan Pereira (@luanpereiracantor, conta oficial)** — legenda comemora “10M DE VIZU”; parceira de duo não creditada nos metadados baixados, sem atribuição além disso. **Confiança de autoria: ALTA para publicação oficial**.
- Fonte direta: https://www.instagram.com/reel/DIOxwuIRFvh/ — cópia local baixada sem login em 2026-12-14; publicado em 2025-04-09 (ano conferido nos metadados). **Status: LOCAL_COMPLETO**. Não redistribuído.
- Licença: nenhuma de reutilização demonstrada.
- Arquivo: 720×1280 (**9:16**), 30 fps, H.264, 1048 frames, duração 34,93 s, SHA-256 `930e4d5ca90a884cf74b543828bfc0e374f803e2078a686b806a5aa8dc8d51e8`.
- **Vertical (medição):** altura ativa 100% nas 35 amostras, ativo mediano 83,7%, cropdetect 360:640:0:0 em 33/35. **FORTE**: dois corpos de chapéu lado a lado, luminária no topo e cama na base; plano concebido para a coluna, sem texto.
- Popularidade observada em 2026-12-14: 207.890 curtidas, 1.538 comentários (metadados baixados; visualizações não expostas).

## Método — amostragem ampliada
Passagem integral muted (ended=true) + contato 1 fps (35), **4 fps 100%** (140), **8 fps em 3 janelas** (5,0–7,0 s; 14,5–16,5 s; 25,0–27,0 s — 48) e **12 fps** (5,2–6,7 s, 18). **Total: 243 thumbs** (+ capturas e 2 crops). Sem escuta; sincronismo fino não alegado.

## Inventário temporal (observado/medido)
- Diff mediano 5,38, p90 9,12; 0 cortes candidatos no limiar, 20 grupos diff ≥ 10 — plano contínuo. Áudio (medição): RMS mediano 0,146, silêncio 0,0%, 34 onsets.
1. **0–12 s — abertura do duo.** Gestos de mão sincronizados, palmas e expressões exageradas; os dois eixos verticais (dourado/preto) já estão postos.
2. **12–24 s — gestos de peito e apontar.** Coreografia de meio corpo com cruzadas de braço, apontadas para a câmera e sorrisos; fundo de quarto estável.
3. **24–35 s — fecho.** Palmas, coração com as mãos (≈32 s) e pose final com polegar; sem corte nem overlay.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Coração com as mãos | 31,00 s gestos apontando | 32,00 s coração formado | 34,00 s pose final |

## Refinamento 8/12 fps + crops
8 fps nas três janelas mostra a sincronia dos gestos sem corte; 12 fps 5,2–6,7 s detalha palmas e troca de expressão. Crops 10,0 s e 28,0 s (duo em meio corpo, chapéus no topo).

## Tracking / composição
Sem tracking fotográfico demonstrado: composição em screen-space/plano de câmera, sem alegação de ancoragem a objeto móvel. Método exato de produção indeterminado a partir dos quadros.

## Leitura humanizada
Dança sertaneja de duo como espelho: figurino contrastante e sincronismo seguram 35 s sem texto. Defeito: enquadramento de meio corpo corta as pernas e o fundo é doméstico simples.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V032-duo-espelho-sem-texto](../../principios/PRINCIPIO-V032-duo-espelho-sem-texto.md). Style: [STYLE-V032-sertanejo-duo-chapeu-quarto](../../estilos/STYLE-V032-sertanejo-duo-chapeu-quarto.md). Técnica: [TECH-V032-coreografia-sincronizada-duo](../../tecnicas/TECH-V032-coreografia-sincronizada-duo.md). Ideia original: dois eixos corporais espelhados em plano fixo, figurino em contraste e gesto como única tipografia. O motor precisa de: coreografia sincronizada de dois rigs/corpos e expressões como pontuação.

## Veredito
**ANALISADA_COMPLETA** (vertical conforme medição acima, sem inflar). Limitações: sem escuta; sincronismo fino e tracking não alegados.

## Registro da passagem integral
Chrome/Xvfb, muted — `log-reproducao-integral-V032.json` (ended=true); capturas em `~/workspace/motor-validacao/etapa-vertical-v2/evidencias/V032/capturas-passagem-integral-V032.jpg`. Inspeção: 35 + 140 + 48 + 18 + 2 = 243 thumbs.
