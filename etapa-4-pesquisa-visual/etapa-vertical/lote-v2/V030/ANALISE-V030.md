# V030 — visuais de "divina casca – deluxe" (Rachel Reis) — @rachelreisc (animação de linha + silhueta, teaser oficial)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — teaser de visuais com animação desenhada e live-action vertical (44,98 s). Sem duplicar obra/editor do corpus/extras/V001–V025 (grep em 2026-12-14, sem ocorrências).

## Identificação e acesso
- Obra: trechos dos visuais do álbum "divina casca – deluxe" de Rachel Reis (MPB), com versos legíveis nos quadros ("Não há ninguém que eu queira ser além de mim", "O barco balançou pra ver quem ficava"). **Editor/uploader: Rachel Reis (@rachelreisc), conta oficial**; créditos na legenda: direção criativa Veneno (@studioveneno), animação Francisco Bianchi. **Confiança de autoria: ALTA (oficial, creditada).**
- Fonte direta: https://www.instagram.com/reel/DgsQ2t5RyC_/ — cópia local baixada sem login em 2026-12-14; publicado em 2026-12-08 (`upload_date 20261208`, ano conferido). **Status: LOCAL_COMPLETO**. Não redistribuído.
- Licença: nenhuma de reutilização demonstrada; download não é licença.
- Arquivo: 1080×1920 (**9:16**), 30 fps, VP9, 1349 frames, SHA-256 `1c8f901da481176fbb1e5b53e1e64596979dd88d364f8c67c8931a4e559fb096`.
- **Vertical (medição):** área ativa altura 100% em 45/45 amostras, cropdetect `1080:1920:0:0` em 43/44 — ressalva de método: o fundo branco satura a métrica de luma (ativo mediano 100%), então a medição prova ausência de barras, não densidade; a composição é julgada visualmente. **FORTE com ressalva**: mar desenhado em faixas horizontais empilhadas pela altura, texto miúdo no topo, silhueta de corpo inteiro e retrato ocupando a coluna; ressalva — trechos de desenho têm grandes áreas brancas vazias e é teaser de vários visuais, não uma obra única.
- Popularidade observada em 2026-12-14: 9.427 curtidas, 305 comentários (metadados baixados; visualizações não expostas).

## Método — amostragem ampliada
Passagem integral muted velocidade normal (ended=true) + contato 1 fps (45), **4 fps 100%** (180), **8 fps em 3 janelas** (4,0–6,0 s; 15,0–17,0 s; 27,0–29,0 s — 48) e **12 fps** (10,0–11,5 s, 18). **Total: 293 thumbs** (+ capturas e 2 crops). Sem escuta; sincronismo fino não alegado.

## Inventário temporal (observado/medido)
- Diff mediano 1,17, p90 15,48; 5 cortes candidatos (23,13; 24,90; 33,03; 34,47; 39,70 s) e 38 grupos diff ≥ 10 — blocos bem separados. Áudio (medição): RMS mediano 0,118, silêncio 0,2%, 45 onsets (trechos de faixas distintas).
1. **0–7 s — mar de linha azul.** Ondas desenhadas em faixas pela altura, barquinho atravessando, verso miúdo no topo.
2. **7–14 s — nadadoras e golfinhos.** Figuras pequenas no branco, golfinhos pastel, texto ao centro; desenho de tambor grande em 14 s.
3. **14–23 s — silhueta projetada.** Corpo em silhueta preta dançando sobre projeções pastel e desenho de rosto ao fundo.
4. **23–33 s — retrato.** Ela canta para a câmera com aberração cromática e véu de cor rosa/verde sobre o rosto.
5. **33–40 s — árvore e cobra.** Desenho azul de árvore, tambor e cobra listrada ocupando a coluna.
6. **40–45 s — cartão final.** Silhueta de perfil com "ASSISTA AGORA NO YOUTUBE" no topo.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Desenho→silhueta | 14 s tambor desenhado | 15–16 s mancha azul varre | 17 s silhueta dançando |
| Silhueta→retrato | 22 s silhueta sobre desenho | 23,13–24,90 s cortes, véu de cor | 25–27 s rosto com aberração |
| Retrato→desenho | 32 s cantando | 33,03 s árvore azul cheia | 34–39 s tambor, cobra, raízes |

## Refinamento 8/12 fps + crops
8 fps 4,0–6,0 s mostra o barco cruzando as faixas de onda; 15,0–17,0 s a varredura azul que troca desenho por silhueta; 27,0–29,0 s o véu de cor saindo do rosto. **12 fps 10,0–11,5 s** detalha golfinhos pastel e texto miúdo. Crops 11,0 s (golfinhos) e 34,0 s (tambor desenhado).

## Tracking / composição
Sem tracking demonstrado: desenho 2D em screen-space, silhueta sobre projeção (método de projeção × composição indeterminado) e retrato com aberração cromática. A coluna é usada por empilhamento de faixas (mar) e corpo inteiro (silhueta/retrato).

## Leitura humanizada
Teaser-ensaio: linha fina azul sobre branco contra corpo em silhueta — identidade visual forte e econômica. O mar em faixas é a ideia vertical mais transferível da frente. Defeitos: é montagem de trechos com cartão de CTA, texto miúdo demais e vazios brancos longos no início.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V030-linha-fina-carrega-o-mar-inteiro](../../principios/PRINCIPIO-V030-linha-fina-carrega-o-mar-inteiro.md). Style: [STYLE-V030-desenho-linha-azul-papel-branco](../../estilos/STYLE-V030-desenho-linha-azul-papel-branco.md). Técnica: [TECH-V030-desenho-que-vira-silhueta-projecao](../../tecnicas/TECH-V030-desenho-que-vira-silhueta-projecao.md). Ideia original: paisagem desenhada em faixas empilhadas pela altura com verso miúdo no topo, alternando com silhueta de corpo inteiro, sem copiar artista, obra ou conta.

## Veredito
**ANALISADA_COMPLETA** (animação de linha + silhueta, vertical FORTE com ressalva de teaser/vazios). Limitações: sem escuta; métrica de área ativa saturada pelo fundo branco, declarada.

## Registro da passagem integral
Chrome/Xvfb, muted, velocidade normal — `log-reproducao-integral-V030.json` (ended=true); capturas em `~/workspace/motor-validacao/etapa-vertical-v2/evidencias/V030/capturas-passagem-integral-V030.jpg`. Inspeção: 45 + 180 + 48 + 18 + 2 = 293 thumbs.
