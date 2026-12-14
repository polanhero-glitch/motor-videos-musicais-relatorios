# V047 — "Beat breakdown" de Naya Yeira (@nayayeira) — stems como blocos 3D de DAW (9:16)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — frente E, lote vertical 2 do motor de vídeos musicais; linguagem: animação 3D/interface de produção, distinta da interface de streaming de V025. Sem duplicar corpus/extras (grep em 2026-12-14, sem ocorrências para nayayeira/DXCui60DLQl).

## Identificação e acesso
- Obra: breakdown da própria música da artista (texto no quadro: "How to make a Naya Yeira song"); legenda "Beat breakdown!!! wdyt #Blender3d #digitalart #musicproduction". **Editora/uploader: Naya Yeira (@nayayeira)**. **Confiança de autoria: ALTA** para animação e música (primeira pessoa, ferramenta declarada).
- Fonte direta: https://www.instagram.com/reel/DXCui60DLQl/ — cópia local baixada sem login em 2026-12-14; publicado em 2026-04-12. **Status: LOCAL_COMPLETO**. Não redistribuído.
- Licença: nenhuma de reutilização demonstrada.
- Arquivo: 360×640 (**9:16**), 24 fps, H.264, 435 frames, 18,13 s, SHA-256 `8adc82c64720f5fda7017a7ef21523b67b78e354434ad6031b04c90cf41e7c2c`.
- **Vertical (medição): FORTE com ressalva** — altura ativa 100% nas 18 amostras, cropdetect (escala 360) `360:640:0:0` em 16; ressalva honesta: o céu claro quase vazio infla a área ativa, e no meio da peça um único bloco ocupa a faixa central sobre o campo rosa da base. O fecho, com os blocos empilhados em alturas distintas, usa a coluna de verdade. Não é letterbox nem crop.
- Popularidade observada em 2026-12-14: 0 curtidas, 0 comentários nos metadados baixados (visualizações não expostas) — popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted (ended=true) + contato 1 fps (18), **4 fps 100%** (73), **8 fps em 3 janelas** (3,5–5,5 s; 6,0–8,0 s; 13,0–15,0 s — 48) e **12 fps** (13,3–14,8 s, 18). **Total: 159 thumbs** (+ capturas e 2 crops). Sem escuta; sincronismo fino não alegado (a correspondência bloco↔stem é leitura da legenda/quadros, não escuta).

## Inventário temporal (observado/medido)
- Diff mediano 0,24, p90 4,82; 1 corte candidato (6,63 s) e 4 grupos diff ≥ 10 — câmera lenta e objetos quase parados. Áudio (medição): RMS mediano 0,085, silêncio 6,1%, 13 onsets.
1. **0–2,0 s — título manuscrito.** "How to make a Naya Yeira song" se escreve em linha fina no topo sobre céu claro.
2. **2,0–6,5 s — primeiros blocos.** Bloco rosa de waveform entra, depois verde e azul sobre o campo rosa que sobe da base.
3. **6,5–13,5 s — um stem por vez.** Azul, verde, roxo com faixa amarela e rosa largo ocupam sozinhos a faixa central, como trilhas isoladas.
4. **13,5–18,1 s — pilha completa.** Todos os blocos flutuam juntos em alturas distintas sobre o campo, com órbita lenta de câmera revelando a espessura 3D.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Campo rosa surge | 3,00 s bloco rosa no céu | 4,00 s campo sobe da base | 5,00 s campo ocupa a base |
| Corte de stem | 6,00 s bloco azul | 6,63 s corte candidato | 7,00 s bloco verde sozinho |
| Pilha completa | 13,38 s bloco rosa sozinho | 13,55 s todos os blocos no ar | 17,00 s órbita sobre a pilha |

## Refinamento 8/12 fps + crops
8 fps 3,5–5,5 s mostra a entrada do campo; 6,0–8,0 s isola a troca azul→verde; 13,0–15,0 s mostra a montagem da pilha. **12 fps 13,3–14,8 s**: em um quadro o bloco rosa está sozinho e no seguinte a pilha inteira já flutua — corte seco, sem transição animada entre stems isolados e conjunto. Crops 7,0 s (bloco verde/waveform) e 16,0 s (pilha 3D).

## Tracking / composição
Sem tracking: cena 3D com câmera em órbita lenta, blocos extrudados com waveform na face frontal e campo texturizado como chão. Blender declarado na legenda; rig/material exatos indeterminados.

## Leitura humanizada
A produção vira paisagem: cada camada da música é um objeto que se pode empilhar. Gancho conceitual forte para quem produz; defeitos: céu vazio demais no meio, baixa resolução (360×640) e ritmo visual lento para 18 s.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V047-producao-visivel-empilhada](../../principios/PRINCIPIO-V047-producao-visivel-empilhada.md). Style: [STYLE-V047-blocos-daw-campo-rosa](../../estilos/STYLE-V047-blocos-daw-campo-rosa.md). Técnica: [TECH-V047-stems-como-objetos-3d](../../tecnicas/TECH-V047-stems-como-objetos-3d.md). Ideia original: stems como objetos físicos empilháveis num cenário vertical próprio, sem copiar obra ou conta. O motor precisa de: extrusão de waveform, entrada isolada por camada e fecho em pilha com órbita.

## Veredito
**ANALISADA_COMPLETA** (animação 3D/interface de produção, vertical FORTE com ressalva do céu vazio).

## Registro da passagem integral
Chrome/Xvfb (:96, 8996), muted — `log-reproducao-integral-V047.json` (ended=true); capturas em `~/workspace/motor-validacao/etapa-vertical-v2/evidencias/V047/capturas-passagem-integral-V047.jpg`. Inspeção: 18 + 73 + 48 + 18 + 2 = 159 thumbs.
