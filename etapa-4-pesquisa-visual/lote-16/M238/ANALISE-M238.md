# M238 — Valorant × "NO" (Meghan Trainor) — ClownY ("UNTOUCHABLE" ancorado no mapa: aderência a footage móvel)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — edit de gameplay FPS (17,9 s) em que a palavra "UNTOUCHABLE" é plantada no espaço do mapa e a câmera do jogador se move ao redor dela. É o candidato a tracking desta frente. Sem duplicar obra/editor do corpus M001–M230/extras.

## Identificação e acesso
- Obra: fan edit de Valorant sobre "NO", de Meghan Trainor (descrição declara a faixa; a palavra exibida é "UNTOUCHABLE"). **Editor/uploader: ClownY** — descrição traz rank/sensibilidade/hardware do jogador, sem declarar software de edição — **confiança de autoria: MÉDIA-ALTA para a edição (gameplay próprio declarado + conta do editor; software não declarado); jogo e faixa de terceiros**.
- Fonte direta: https://www.youtube.com/watch?v=H2N0eHGOi_w — cópia local sem login (yt-dlp público) em 2026-12-14; publicado em 2023-08-07 (ano conferido). **Status: LOCAL_COMPLETO** (17,874 s). Não redistribuído.
- Licença: nenhuma. Download não é licença.
- Arquivo: 1920×1080 (**16:9 cheio, não vertical**), 60 fps, VP9, 1.071 frames, SHA-256 `d92b7fa31f15a634125da6268afcc58c6f4b4a45a85965792a431cc774ae4d88`.
- Popularidade em 2026-12-14: 1.672.001 visualizações, 36.166 curtidas, 646 comentários. Separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted velocidade normal (log JSON) + contato 1 fps (18), **4 fps 100%** (71), **8 fps 3 janelas** (6,0–8,5; 8,5–11,0; 12,0–14,5 s — 60), **12 fps microevento** (6,5–8,0 s, 18; justificativa: a palavra se monta letra a letra enquanto a câmera gira). **Total gerado e inspecionado: 167 thumbs** (+ capturas e crop). Inventário dos 1.071 frames separado.

## Inventário temporal (observado/medido)
- Diff mediano 6,23, p90 18,24; 33 grupos diff ≥ 10, 3 cortes candidatos (11,55; 16,02; 16,58 s). Áudio RMS mediano 0,086, silêncio 6,7%, sem escuta.
1. **0–6 s — gameplay limpo.** Corredor azul, arma em primeiro plano, HUD visível; câmera avança e gira sem tipografia (preparação).
2. **6–8,5 s — a palavra no corredor (8/12 fps).** Flash vermelho; "UN" surge no ar do corredor (6,6 s), letras se montam até "UNTOUCHABLE" (7,0–7,6 s) em perspectiva, à esquerda do cartaz "PARA LÁ" da parede. A câmera continua girando para a direita e a palavra **fica para trás em relação ao cartaz**, encolhendo e saindo pela esquerda (7,8–8,2 s); um personagem inimigo atravessa **na frente** das letras (7,9–8,1 s).
3. **8,5–11 s — segunda plantação.** Novo ângulo do mapa; "UN" no chão/parede de tijolos (9,2 s) monta "UNTOUCHABLE" inclinado em perspectiva de piso enquanto a câmera recua/gira (9,5–10,0 s), depois some e o gameplay segue (10–11 s).
4. **11–14,5 s — palavra curvada.** Tela escura com placar; "UNTOUCHABLE" em arco côncavo como letreiro curvo (12–13,5 s) sobre gameplay escuro — aqui é objeto gráfico composto, sem referência de mapa.
5. **14,5–17,9 s — fecho de gameplay.** Bolha de habilidade, mira em círculo vermelho, blur de giro e corte final.

## Tracking — exame com coordenadas (antes/durante/depois)
Referências fixas do mapa na janela 6,0–8,5 s (coordenadas normalizadas estimadas nas folhas 8/12 fps, x/y 0–1): cartaz "PARA LÁ" na parede direita; boca do corredor à esquerda; arma em primeiro plano embaixo.
- **Antes (6,0–6,4 s):** sem palavra; cartaz em x≈0,55–0,68, y≈0,15–0,55.
- **Durante (6,6–7,6 s):** "UNTOUCHABLE" nasce em x≈0,35–0,75, y≈0,45–0,60, com perspectiva convergente para a esquerda (plano inclinado em relação à câmera); enquanto a câmera gira, o cartaz desloca-se para x≈0,62–0,78 e a palavra acompanha o mesmo deslocamento angular, mantendo distância relativa ao cartaz e encolhendo — comportamento de objeto plantado no espaço da cena, não de texto screen-space (que ficaria parado no quadro).
- **Depois (7,8–8,2 s):** a palavra sai pela esquerda com blur, o inimigo a oclui ao passar, e o cartaz permanece — a saída é por movimento de câmera, não por fade.
- Segunda janela (9,2–10,0 s) repete o padrão em plano de piso: a palavra deita na perspectiva do chão e acompanha o recuo da câmera.
**Veredito de tracking: aderência a região móvel da filmagem DEMONSTRADA** (a palavra mantém posição/perspectiva relativas a referências do mapa enquanto a câmera se move, com oclusão por personagem). **Método não demonstrado:** não é possível distinguir, só pelo resultado, tracker 3D automático de keyframes manuais bem feitos sobre o gameplay; declara-se a aderência, não a ferramenta. Não é máscara manual solta, z-order simples nem objeto coreografado parado — a câmera se move e a palavra responde em perspectiva.

## Técnica/visual
- Palavra única como letreiro luminoso plantado no mapa, repetida em três regimes: parede/corredor, piso e arco gráfico.
- Vermelho de flash sobre o azul do mapa marca a entrada da palavra.

## Leitura humanizada
O prazer é ver a palavra "existir" no corredor e ficar para trás quando o jogador vira. Momento memorável: o inimigo passando na frente das letras (8 s). Defeitos: HUD e arma disputam atenção; terceiro regime (arco) quebra a regra espacial sem ganho.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M238-a-palavra-plantada-no-lugar](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M238-a-palavra-plantada-no-lugar.md). Style: [STYLE-M238-letreiro-no-corredor](../../BIBLIOTECA-DE-ESTILOS/STYLE-M238-letreiro-no-corredor.md). Técnica: [TECH-M238-aderencia-perspectiva-footage](../../BIBLIOTECA-DE-TECNICAS/TECH-M238-aderencia-perspectiva-footage.md). Ideia original: num edit MPB, plantar a palavra-chave num cenário desenhado pelo motor e mover a câmera virtual ao redor dela, com oclusão por elemento da cena.

## Veredito
**ANALISADA_COMPLETA** (fan edit internacional, gameplay com tipografia ancorada). Vertical: não (16:9). **Tracking/aderência: demonstrada com ressalva de método.** Limitações: sem escuta; software não declarado.

## Registro da passagem integral
Chrome/Xvfb, velocidade normal, muted, sem seek — log `ended=true`. Inspeção: 18 + 71 + 60 + 18 = 167 thumbs em `~/workspace/motor-validacao/etapa-4-lote16/evidencias/M238/`.
