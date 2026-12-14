# V010 — "Se Saudade Sentir" (MC Livinho) — tutorial de passinho com coluna de passos (funk, performance/dança vertical)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — funk / performance-dança tutorial vertical (36.268 s). Sem duplicar obra/editor do corpus M001–M250 nem dos 19 extras (grep nos títulos/identificações do staging em 2026-12-14, sem ocorrências de obra/editor desta referência).

## Identificação e acesso
- Obra: tutorial de coreografia de "Se Saudade Sentir (Se Prepara 3)", de MC Livinho, dançado pelo próprio artista em terraço/pátio, com coluna de instruções à direita ("Gira 2x", "Cruza 4x", "Livre 4x", "Gira chutando", "Pisa 4x", "Pisa 2x" + setas). **Editor/uploader: Mc Livinho (@mclivinho)**, conta do artista; legenda declara "Tutorial pra quem ainda não aprendeu a dançar" — **confiança de autoria: ALTA para performance e publicação; a autoria da interface gráfica não é creditada separadamente**.
- Fonte direta: https://www.instagram.com/reel/DYiNTjYxUyn/ — cópia local baixada sem login em 2026-12-14; publicado em 2026-05-19 (ano conferido). **Status: LOCAL_COMPLETO** (36,27 s). Não redistribuído.
- Licença: nenhuma de reutilização demonstrada além da exibição na plataforma.
- Arquivo: 1080×1920 (**9:16**), 30 fps, VP9, 1.087 frames, SHA-256 `eab935dd5a0e90f03bea836c2ff704bdcbfb57733e33a27bea007c33e79f13e0`.
- **Vertical (medição):** área ativa y 0,00–1,00 em todas as 36 amostras (mediana 100%, cropdetect 1080:1920:0:0 em 34); ativo 96,7–99,1%. **FORTE, o mais forte da frente**: céu e prédios no topo, muro e árvore no meio, calçamento ocupando o terço inferior, corpo inteiro dançando à esquerda e a coluna de passos descendo pela direita — a altura é dividida entre corpo e interface. Não é crop nem letterbox: enquadramento concebido para corpo inteiro + lista vertical.
- Popularidade observada em 2026-12-14: 411.056 curtidas, 1.878 comentários (metadados baixados em 2026-12-14; visualizações não expostas). Popularidade separada de qualidade — aqui coincidem alcance e clareza do formato.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas com timestamp: contato 1 fps (36), **4 fps 100%** em folhas de 8 s (145), **8 fps em 3 janelas** (7–9.5 s; 11–13.5 s; 27–29.5 s — 60) e **12 fps em microevento** (0.5–2 s, 18). **Total gerado e inspecionado: 261 thumbs** (+ capturas da passagem e 2 crops). Inventário computacional de todos os frames é medição separada; amostragem não é frame a frame. Sem escuta de áudio (passagem muted); envelope/onsets são medição computacional e sincronismo fino não é alegado.

## Inventário temporal (observado/medido)
- Diff mediano 1,38, p90 2,28; nenhum corte — plano fixo contínuo; o único grupo diff ≥ 10 é o último frame (36,20 s). Luma médio alto (~152–165, dia nublado) e saturação baixa (~17%) — o vermelho da caixa de som no chão é o ponto de cor. Áudio (sem escuta): RMS mediano 0,134, 23 onsets — sincronismo fino passo/beat é hipótese, não alegação.
1. **0–6 s — entrada e pose.** Ele entra da esquerda carregando a caixa de som vermelha, coloca no chão (1,17–1,92 s, 12 fps), volta ao centro e assume a pose inicial; a coluna de passos está toda azul (nada feito).
2. **6–16 s — gira e cruza.** Giro completo de costas para a câmera (8,00–8,88 s), cruza pernas/braços (11–13 s) e passo livre com joelho alto (14–15 s); os itens do topo da coluna escurecem (preto) conforme são cumpridos.
3. **16–24 s — gira chutando.** Pausa de braços cruzados olhando a coluna (16–17 s, crop), depois giro com chute e volta de costas (19–22 s); "Gira chutando" também escurece.
4. **24–36,3 s — pisa e fecha.** Passos laterais repetidos (24–31 s), os últimos itens escurecem, e ele fecha de frente com gesto de mãos (32–35 s), coluna toda preta com check final.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Caixa no chão | 0,92 s entra carregando a caixa vermelha | 1,17–1,75 s agacha e pousa a caixa | 2,00 s volta ao centro sem ela |
| Giro completo | 7,88 s de frente, joelho alto | 8,12–8,62 s costas para a câmera | 8,88 s volta de frente |
| Item apaga | 7,00 s "Gira 2x" azul | ~8,12 s item escurece após o giro | coluna vira registro do progresso |
| Fecho | 31,00 s últimos passos laterais | 32,00 s para de frente | 34–35 s gesto final, coluna toda preta |

## Refinamento 8/12 fps + crops
8 fps em 7,0–9,5 / 11,0–13,5 / 27,0–29,5 s: corpo inteiro sempre visível, pés nunca cortados pelo calçamento; a coluna muda de estado (azul→preto) por item, sem animação de deslize observável. **12 fps 0,5–2,0 s** (microevento de entrada: caixa vermelha pousada no chão em ~0,6 s, criando o marco visual do canto inferior esquerdo). Crops 5,0 s e 17,0 s (coluna legível: setas, contagens e estados azul/preto).

## Tracking / composição
Sem tracking de corpo: interface screen-space fixa à direita; o dançarino se move à esquerda sem invadir a coluna (coreografia desenhada para o espaço restante). Z-order: UI sobre footage. Nenhuma máscara/parallax demonstrável — a separação corpo/interface é de enquadramento, não de pós.

## Leitura humanizada
Sensação de aula de dança no terraço com um placar ao lado: dá para aprender só olhando, porque a lista apaga conforme ele faz. Gancho: a caixa vermelha e a coluna azul já explicam o jogo aos 2 s. Momento memorável: o giro de costas aos 8,5 s com o primeiro item escurecendo. Defeitos: céu/prédios ocupam topo sem função; interface com ícones pequenos; nenhum verso/letra — é instrução, não lyric.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V010-instrucao-como-partitura-visual](../../principios/PRINCIPIO-V010-instrucao-como-partitura-visual.md). Style: [STYLE-V010-tutorial-passinho-coluna-ui](../../estilos/STYLE-V010-tutorial-passinho-coluna-ui.md). Técnica: [TECH-V010-checklist-coreografico-que-apaga](../../tecnicas/TECH-V010-checklist-coreografico-que-apaga.md). Ideia original: num edit de dança/performance vertical original, dividir a coluna entre corpo inteiro e uma lista de instruções/versos que muda de estado conforme a ação acontece (feito = apaga/marca), com marco de cor no chão para ancorar o espaço — sem copiar coreografia, interface ou artista. O motor precisa de: layout corpo+coluna, estados de item sincronizáveis a eventos e enquadramento que nunca corta os pés.

## Veredito
**ANALISADA_COMPLETA** (funk / performance-dança tutorial vertical). Limitações: sem escuta; autoria/licença conforme graduação acima; popularidade só dos metadados baixados.

## Registro da passagem integral
Chrome sobre Xvfb (display :92, porta 8912), velocidade normal, muted, sem seek — `log-reproducao-integral-V010.json` (ended=true, posição final = duração); player `player-passagem-integral-V010.html`; capturas em `~/workspace/motor-validacao/etapa-vertical-v1/evidencias/V010/capturas-passagem-integral-V010.jpg`. Inspeção: contato 36 + 4 fps 145 + 8 fps 60 + 12 fps 18 + crops 2 = 261 thumbs em `~/workspace/motor-validacao/etapa-vertical-v1/evidencias/V010/`.
