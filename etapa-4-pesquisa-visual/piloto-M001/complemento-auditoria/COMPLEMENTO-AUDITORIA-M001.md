# Complemento de auditoria — piloto M001 (Etapa 4)

Resposta às 4 pendências do `../../../PARECER-CHATGPT-ETAPA-4-AUDITORIA-PILOTO-M001.md`
(commit a8a458a). Arquivos novos; relatórios originais não alterados.
Os 150 estudos não foram iniciados.

## 1. Evidências visuais acessíveis

Pacote `etapa4_piloto_m001_evidencias.zip` (180.517 bytes, SHA-256
`6df054d6f3f45017548516b5b684830d92c09a050244fb131f83fa9ce7fa2935`, ZIP stored)
com `pacote-evidencias-m001/`: `contato_1fps.jpg` (1374×1100, SHA-256
`fe88d006502dca3954e238d2ca8681690132f3eeff319baa462b9de7a8712b0d`),
`contato_transicao_mao.jpg` (1374×552, SHA-256
`5829e1bcd6635b423ef86deab517d903a0297e846166709e08e8e1e254a97f5f`),
`README.md` (nomes/dimensões/hashes) e `SHA256SUMS.txt`. Sem vídeo protegido
completo e sem áudio de terceiros; só imagens reduzidas em escala de análise.
Publicação: Release tag `etapa4-piloto-m001` + workflow
`workflow/etapa4-piloto-m001-artifact.yml` (nesta pasta) gerando o artifact
`etapa4-piloto-m001-evidencias`, com validação de tamanho/hash/arquivos.
Run ID e artifact ID são registrados na Issue #1 após a execução web.

## 2. Inventário verificável dos 580 frames

- `inventario-580-frames.csv`: 580 linhas, frame 0–579 sem lacunas, timestamp
  (frame/30) e métricas por frame (diff médio, % pixels alterados, fluxo
  óptico mediano/p90, shift, máscaras de cor creme/escuro/pastel/foto).
- `metricas-resumo.json`: resumo reproduzível — diff mediano 8,945/255,
  changed mediano 11,7%, fluxo mediano 6,1 px/frame; único frame praticamente
  parado (diff < 0,5) é o frame 0, o primeiro; segmentos dos 7 pôsteres.
- Scripts: `script-analise-movimento.py` e `script-analise-movimento2.py`
  (os usados no estudo de movimento do projeto, copiados sem alteração).
- Método/ferramentas: decodificação integral dos 580 frames VP9 1080×1080
  30 fps; métricas automáticas por comparação entre frames consecutivos,
  fluxo óptico e máscaras de cor (OpenCV/NumPy no ambiente do projeto);
  conferência atual com FFmpeg 8.1.2 e Python 3.12.3 (ffprobe: 580 frames,
  19,333 s; arquivo 3.600.600 bytes, SHA-256
  `15fda30d39b14c410a63ab7814275ec1a8d7e034deda8a4bd34ff91f83bc26df`).
- Distinção: diff/fluxo/máscaras/brilho são **métricas automáticas**;
  identificação dos pôsteres, leitura da transição da mão, stagger de letra
  e interpretação humanizada são **observação humana** sobre contato sheets
  e frames extraídos. Processar 580 frames não é inspecionar cada um em detalhe.

## 3. Duas passagens completas de visualização (registro de 2026-12-13)

Realizadas agora, sem registro retroativo inventado, no ambiente da VM:

- **Passagem 1 — integral em velocidade normal (2026-12-13):** reprodução
  completa dos 19,333 s em tempo real (decodificação integral ritmada,
  19 s de relógio, saída sem erro), acompanhada da folha de contato 1 fps
  para leitura contínua da sequência dos 7 pôsteres. Limitação honesta:
  neste ambiente a passagem é por decodificação ritmada + contato sheet,
  não exibição em tela com áudio; a relação música×imagem segue apoiada
  nos onsets medidos e no estudo anterior, não numa escuta nova.
- **Passagem 2 — pausas e inspeção (2026-12-13):** frames extraídos e
  inspecionados em 0,50 s (cartão ID/assinatura), 2,10 s (entrada RUN THE
  TRACK), 3,30 s (WHAT nasce), 4,53 s (flash de ataque), 6,80 s (I'M NOT
  IN LOVE), 10,20 s (HOW), 13,60 s (mão cobrindo a tela — confirmado
  visualmente), 16,93 s (WHY AM I HERE) e 19,20 s (flash final), além das
  duas folhas de contato. Motivos: entradas de pôster (stagger/corte no
  ataque), flash (nitidez), transição por objeto (oclusão total) e fecho.
- Limitações: frames de inspeção em escala reduzida; áudio não reouvido
  nesta complementação; software do autor segue não verificável.

## 4. Três propostas de transferência combinada

### A. Pôster que nunca assenta × arquivo documental/fotografia analógica
- Princípio M001: câmera viva em dolly-out contínuo sobre pôster de papel,
  corte seco no ataque, texto que nasce letra a letra e vira parte do pôster.
- Segunda linguagem (exploração conceitual): arquivo documental — foto
  analógica com borda de filme, carimbo de data, legenda datilografada.
- Transformação: o pôster vira página de álbum de família; a câmera afasta
  revelando fotos coladas com fita, e cada verso é carimbado na página em
  vez de nascer como tipografia de cartaz. O arquivo ganha movimento; o
  pôster ganha memória e prova de época.
- Ideia MPB: samba de saudade (ex.: clima de "Trem das Onze") como álbum
  de fotos de uma casa paulistana; o trem da letra passa como objeto que
  varre a página e troca a foto.

### B. Câmera em movimento × tipografia editorial/colagem de recortes
- Princípio M001: fluidez percebida vem de câmera contínua + corte no
  ataque, sem bounce; objeto encena a frase.
- Segunda linguagem (exploração conceitual): tipografia editorial de
  revista — manchete, olho, legenda, número de página, grade visível.
- Transformação: cada pôster vira capa de revista de banca; a câmera
  desliza pela grade enquanto manchetes são recortadas e coladas em tempo
  real, com a letra como chamada de capa e o artista como foto de matéria.
- Ideia MPB: Jorge Ben em capas de revista dos anos 70, cada verso uma
  chamada ("CHOVE CHUVA" como manchete molhada, letras escorrendo tinta).

### C. Transição por objeto/oclusão × performance corporal/dança
- Princípio M001: transição com corpo — a mão gigante cobre 100% da tela
  e revela o próximo pôster; o objeto da cena faz o corte.
- Segunda linguagem (exploração conceitual): performance/dança — corpo
  que atravessa o quadro, gesto que apaga e revela.
- Transformação: em vez de mão desenhada, um dançarino recortado atravessa
  a tela no ataque do refrão; o corpo oclui o texto atrás e entrega a
  cena seguinte, com a sombra do corpo virando máscara do novo pôster.
- Ideia MPB: samba-rock com passista recortado varrendo o quadro a cada
  virada de verso; o giro da saia é a cortina entre um pôster e outro.

Nenhuma proposta usa referência secundária fictícia; as segundas linguagens
são explorações conceituais nomeadas, sem obra citada.
