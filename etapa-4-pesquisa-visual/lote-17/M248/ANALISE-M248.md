# M248 — "Killin' 'Em" (Sushin Shyam/Yung Raja, filme *Scene*) — Lucif3r (mograph cartaz, tipografia-objeto e interface)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — mograph de cena (20,4 s) em vermelho/alvo amarelo: mão com pirulito apresenta a frase, fita de cena de crime vira tipografia, celular 3D gira e o personagem sai da tela. Sem duplicar obra/editor do corpus M001–M240/extras (grep no staging).

## Identificação e acesso
- Obra: fan edit de "Killin' 'Em" (música de Sushin Shyam, vocais Yung Raja, do filme *Scene*, 2026 — declarado na descrição; versos exibidos "gotta put 'em in the dirt"). **Editor/uploader: Lucif3r (@Lucif3r.-aep)** — descrição declara "Edit & Visuals: After Effects" e "transformative fan edit"; assinatura LUCIF3R no fecho (17–20 s) — **confiança de autoria: ALTA para a edição; música/footage de terceiro sem licença**.
- Fonte direta: https://www.youtube.com/watch?v=TpXFKqvHaV4 — cópia local baixada sem login/conta (yt-dlp público) em 2026-12-14; publicado em 2026-12-07 (data da plataforma, ano conferido). **Status: LOCAL_COMPLETO** (20,374 s). Vídeo protegido **não redistribuído**.
- Licença: nenhuma de reutilização. Download não é licença.
- Arquivo: 1440×1080 (4:3 cheio), 30 fps, AV1, 611 frames, SHA-256 `1706d2e58d6625ec8d5c28ead7b3e55f4d73a944dadc1b87b91ba796b5024330`. Área ativa cheia no miolo (y 0,00–0,99 a 1–4 s); fecho preto com assinatura (19,4 s preto) é cauda declarada, não letterbox.
- Popularidade observada em 2026-12-14: 178.274 visualizações, 3.189 curtidas, 40 comentários. Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON) + contato 1 fps (20), **4 fps 100%** (81), **8 fps em 3 janelas** (0,0–2,5; 5,0–7,5; 9,0–11,5 s — 60) e **12 fps em microevento** (0,5–2,0 s, 18; justificativa: a frase se monta ao redor da mão em 1,5 s). **Total gerado e inspecionado: 179 thumbs** (+ capturas e crop). Inventário dos 611 frames é medição separada.

## Inventário temporal (observado/medido)
- Diff mediano 3,47, p90 17,38; 18 grupos diff ≥ 10, 4 cortes candidatos — cartazes que se montam e repousam, não fluxo contínuo. Saturação alta no início (~61% a 0–5 s). Áudio: RMS mediano 0,303, silêncio 2,5%, 49 onsets, sem escuta — sincronismo fino é hipótese.
1. **0–3,4 s — alvo e mão (12 fps).** Círculos amarelos sobre vermelho pontilhado; a mão com pirulito sobe ao centro e "GOTTA PUT 'EM / IN THE DIRT" se monta nos quadrantes com objetos flutuando (fone, óculos) (0,25–0,88 s); flash e fita "CRIME SCENE DO NOT CROSS" sobre o rosto com estrela amarela (1,75–2,38 s).
2. **3,4–6,8 s — cartaz e banco.** "6" gigante, "THE GROUND" com gato recortado, personagem sentado em banco amarelo entre pirulitos gigantes e drone, "DIRT" 3D no chão (5–6,5 s).
3. **6,8–12,5 s — vinil e celular.** Cartaz "SCENE" com disco de vinil girando e personagem recortado na frente (7–8,25 s); celular 3D gira no vazio vermelho e abre interface de vídeo "Say the word.. Say the word!" com play/pause (8,75–11,75 s).
4. **12,5–20,4 s — saída da tela.** O personagem sai do quadro do celular para o cartaz vermelho, dança ao lado de "KARA PURA / MERA TURR" (13,5–14,75 s); miniaturas colapsam e assinatura LUCIF3R sobre preto (16–20,4 s).

## Análise de movimento por evento
- **Tipografia em objeto:** a frase mora no alvo, na fita, no chão e no cartaz — cada suporte muda a leitura. Refinamento 12 fps: as palavras entram por quadrante ao redor da mão imóvel (0,5–0,88 s), ou seja, a mão é âncora composicional, não tracking.
- **Interface 3D:** o celular gira como objeto e a interface dentro dele continua legível; a saída do personagem é troca de z-order/máscara entre tela e cartaz (12,75–13,5 s).
- **Tracking:** footage recortado composto; nenhum elemento adere a footage móvel fotográfico. Não chamar de tracking.

## Técnica/visual
- Vermelho chapado pontilhado + amarelo de sinalização; condensada pesada de cartaz; recortes com contorno.
- Ritmo de cartaz: montar rápido, repousar legível, trocar de suporte.

## Leitura humanizada
Sensação de cartaz de rua que se monta sozinho. Momento memorável: a mão-pirulito no centro do alvo (0,88 s). Defeitos: cauda de assinatura longa (~3 s); trecho do celular quase estático (10–12 s).

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M248-mao-que-apresenta](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M248-mao-que-apresenta.md). Style: [STYLE-M248-vermelho-alvo-amarelo](../../BIBLIOTECA-DE-ESTILOS/STYLE-M248-vermelho-alvo-amarelo.md). Técnica: [TECH-M248-tipografia-objeto-cartaz](../../BIBLIOTECA-DE-TECNICAS/TECH-M248-tipografia-objeto-cartaz.md). Ideia original: num edit MPB, uma mão recortada apresenta a frase montada em quadrantes sobre cartaz de cor única do motor, sem alvo/pirulito desta obra.

## Veredito
**ANALISADA_COMPLETA** (fan edit internacional, mograph de cena). Vertical: não (4:3 cheio). Limitações: sem escuta.

## Registro da passagem integral
Chrome sobre Xvfb, velocidade normal, muted, sem seek — `log-reproducao-integral-M248.json` (ended=true); player `player-passagem-integral-M248.html`; capturas `evidencias/M248/capturas-passagem-integral-M248.jpg`. Inspeção: contato 20 + 4 fps 81 + 8 fps 60 + 12 fps 18 = 179 thumbs em `~/workspace/motor-validacao/etapa-4-lote17/evidencias/M248/`.
