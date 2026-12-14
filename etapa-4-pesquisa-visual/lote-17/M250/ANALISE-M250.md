# M250 — *Vagabond* (mangá) × "Young" (Vacations) — Semimetal (animação de mangá 2.5D, parallax e partículas)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: MÉDIO-PROFUNDO** — manga animation/edit (23,3 s): painéis do mangá recortados em camadas com parallax, glow de fogo/neve e partículas, tipografia mínima. Sem duplicar obra/editor do corpus M001–M240/extras (grep no staging).

## Identificação e acesso
- Obra: fan edit de *Vagabond* (mangá, Musashi Miyamoto) com "Young", de Vacations (música e software declarados na descrição). **Editor/uploader: Semimetal (@Semimetal666)** — descrição declara "my animation of this manga", After Effects e venda do arquivo do projeto — **confiança de autoria: ALTA para a edição/animação; mangá e faixa de terceiro sem licença**.
- Fonte direta: https://www.youtube.com/watch?v=pYl9_qH1I78 — cópia local baixada sem login/conta (yt-dlp público) em 2026-12-14; publicado em 2023-10-02 (data da plataforma, ano conferido). **Status: LOCAL_COMPLETO** (23,334 s). Vídeo protegido **não redistribuído**.
- Licença: nenhuma de reutilização. Download não é licença.
- Arquivo: 1920×1080 (16:9 cheio no miolo), 30 fps, AV1, 700 frames, SHA-256 `3bf827278c44235ec3326fcaa4fc1a23b9ec9c2fff1fcc9ae2e32f9fc96222cf`. Área ativa cheia a 4,7/15,2 s; abertura preta (1,2 s), respiro quase preto (11,7 s, ativo 4%) e cauda preta com logo (18,7–22,2 s) são estrutura declarada, não letterbox.
- Popularidade observada em 2026-12-14: 341.212 visualizações, 15.889 curtidas, 275 comentários. Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON) + contato 1 fps (23), **4 fps 100%** (93), **8 fps em 3 janelas** (2,0–4,5; 9,0–11,5; 12,0–14,5 s — 60) e **12 fps em microevento** (12,5–14,0 s, 18; justificativa: o push-in sobre o painel de fogo e a neve em partículas). **Total gerado e inspecionado: 194 thumbs** (+ capturas e crop). Inventário dos 700 frames é medição separada.

## Inventário temporal (observado/medido)
- Diff mediano 3,89, p90 8,8; 14 grupos diff ≥ 10, 4 cortes candidatos — movimento lento de câmera sobre painéis, com flashes. Áudio: RMS mediano 0,269, silêncio 6,0%, 26 onsets, sem escuta — sincronismo fino é hipótese.
1. **0–6 s — rosto ao pôr-do-sol.** Preto inicial, rosto de Musashi recortado sobre céu laranja com glow e legenda miúda; zoom lento aproxima (2–5 s).
2. **6–12 s — olhos e perfil.** Close dos olhos com flash branco (6–8 s), perfil com olho vermelho e neve caindo (9–10,5 s), respiro preto com texto miúdo (11–11,7 s).
3. **12–16,7 s — painel de fogo (8/12 fps).** Musashi agachado com espada entre fogo amarelo e neve azul; push-in lento, partículas de neve e brilho atravessando as camadas (12–14,5 s).
4. **16,7–23,3 s — cauda.** Corte para preto e logo animado do editor até o fim — cauda longa declarada (~6 s).

## Análise de movimento por evento
- **Parallax 2.5D:** personagem, fundo e partículas em camadas com velocidades distintas no push-in; refinamento 12 fps mostra deslocamento relativo contínuo sem deformação do desenho (12,5–14,0 s) — câmera virtual sobre recortes, não animação de personagem quadro a quadro.
- **Matéria/partículas:** neve, glow e flare como atmosfera que costura painéis estáticos; flash branco como transição (8,4 s).
- **Tracking:** não há footage; aderência é composição em camadas. Não chamar de tracking. Tipografia é mínima (legenda miúda) — o valor aqui é parallax/matéria, declarado.

## Técnica/visual
- Paleta fogo×neve (laranja/azul) sobre tinta do mangá; vinheta e glow unificam painéis de origens distintas.
- Ritmo contemplativo: poucos painéis, câmera lenta, respiros pretos.

## Leitura humanizada
Sensação de um painel de mangá respirando. Momento memorável: o agachado entre fogo e neve (13 s). Defeitos: abertura e cauda pretas longas; tipografia quase ausente.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M250-painel-que-respira](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M250-painel-que-respira.md). Style: [STYLE-M250-manga-fogo-neve](../../BIBLIOTECA-DE-ESTILOS/STYLE-M250-manga-fogo-neve.md). Técnica: [TECH-M250-parallax-manga-25d-particulas](../../BIBLIOTECA-DE-TECNICAS/TECH-M250-parallax-manga-25d-particulas.md). Ideia original: num edit MPB, ilustrações próprias do motor em camadas com parallax lento e partículas de matéria, sem painéis desta obra.

## Veredito
**ANALISADA_COMPLETA** (fan edit internacional, manga animation). Vertical: não (16:9). Limitações: sem escuta; tipografia mínima declarada.

## Registro da passagem integral
Chrome sobre Xvfb, velocidade normal, muted, sem seek — `log-reproducao-integral-M250.json` (ended=true); player `player-passagem-integral-M250.html`; capturas `evidencias/M250/capturas-passagem-integral-M250.jpg`. Inspeção: contato 23 + 4 fps 93 + 8 fps 60 + 12 fps 18 = 194 thumbs em `~/workspace/motor-validacao/etapa-4-lote17/evidencias/M250/`.
