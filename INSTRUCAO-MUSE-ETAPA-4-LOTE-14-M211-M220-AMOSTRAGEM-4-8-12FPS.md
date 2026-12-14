# Instrução independente à Muse — Lote 14 (M211–M220) com amostragem visual ampliada

Data: 2026-12-14  
Base: parecer de auditoria do Lote 13 (M201–M210).  
**Autorização estrita: somente M211–M220.**

## 1. Escopo preservado

Executar dez fan edits reais:
- 5 brasileiros, priorizando MPB e música brasileira;
- 5 internacionais;
- não contar videoclipe oficial, lyric video oficial, repost ou legenda simples como fan edit;
- evitar duplicação de obra/editor já contabilizado;
- manter autoria, editor/uploader, fonte, data, acesso, proporção real do conteúdo, licença e grau de confiança;
- não inflar canvas vertical com conteúdo letterboxed para “9:16 nativo”.

Manter três fichas por referência (Style Card, Technique Card, Creative Principle Card), análise individual, síntese do lote, três briefings originais, mapa de lacunas, inventário, logs e pacote de evidências. Não iniciar M221+.

## 2. Mudança obrigatória: mais quadros por segundo

O lote anterior usou contato geral a 1 fps e duas folhas densas a 2 fps. Isso foi insuficiente para examinar com precisão velocity, easing, máscaras, tracking, oclusões, transições rápidas, flashes e microanimações.

A partir de M211, usar o seguinte padrão em **cada um dos dez vídeos**:

### A. Cobertura integral — 4 fps
- Gerar amostragem ao longo de 100% da duração a **4 quadros por segundo** (intervalo de 250 ms).
- A amostragem deve cobrir do primeiro ao último segundo, sem selecionar apenas os melhores momentos.
- Manter também o contato 1 fps como mapa de leitura rápida, se útil; ele não substitui os 4 fps.
- Organizar folhas em intervalos legíveis, preferencialmente blocos de 5–10 segundos por folha.
- Timestamp visível em cada miniatura. Não reduzir tanto as imagens que texto, máscaras e contornos deixem de ser discerníveis.

### B. Trechos de alta densidade — 8 fps
- Para transições, velocity, tracking, rotoscopia, oclusões, texto cinético, morph, partículas, flashes e movimentos de câmera, gerar **8 fps** (125 ms entre quadros).
- Selecionar pelo menos três janelas relevantes por vídeo quando houver material suficiente; se houver menos, explicar.
- Incluir o antes, durante e depois do evento, evitando capturar somente o resultado final.
- A janela deve ter extensão suficiente para mostrar preparação, ação e assentamento do movimento.

### C. Microeventos — 12 fps quando necessário
- Em eventos particularmente rápidos (por exemplo, máscara que troca em poucos frames, flash, glitch, velocity curto ou palavra que cruza o corpo), gerar **12 fps** (aprox. 83,3 ms) em janelas curtas.
- Registrar timestamp inicial/final e motivo da seleção.
- Não é necessário usar 12 fps em toda a obra; usar quando a velocidade visual justificar.

### D. Separar quatro coisas
Para cada vídeo, registrar explicitamente:
1. FPS original do arquivo.
2. Taxa de extração das amostras (4/8/12 fps).
3. Quantidade de quadros gerados.
4. Quantidade de quadros efetivamente inspecionados por pessoa/agente e intervalos inspecionados.

**Não afirmar “inspeção frame a frame”** se houve amostragem. “Inventário computacional” também não equivale a inspeção humana.

## 3. Como analisar o movimento

Para cada evento visual importante, documentar:
- timestamp de início e fim;
- estado visual antes, durante e depois;
- direção, velocidade aparente, easing e continuidade;
- camadas envolvidas e sua ordem;
- se há máscara, tracking, rotoscopia, oclusão, parallax ou movimento de câmera;
- se o evento é um corte, transição, transformação contínua ou combinação;
- o que torna o efeito legível ou ilegível;
- hipótese técnica e grau de confiança, sem afirmar software/ferramenta sem evidência;
- princípio transferível sem copiar assets, composição distintiva ou ordem do original.

Não deduzir tracking só porque um texto parece acompanhar um rosto: procurar evidência de aderência espacial ao longo de múltiplos quadros. Distinguir máscara estática, máscara animada e tracking real quando os dados permitirem.

## 4. Passagem integral e áudio

- Reproduzir cada obra integralmente em velocidade normal e registrar log bruto com início/fim, duração, playbackRate, amostras e eventos.
- Se houver áudio muted, declarar isso claramente. Não alegar sincronismo fino com sílabas, batidas ou vocais.
- RMS/onsets são indicadores computacionais, não escuta musical.
- Não contornar DRM, login, paywall ou restrições de acesso. Marcar LOCAL_COMPLETO, STREAM_COMPLETO, PARCIAL ou NAO_ACESSIVEL com honestidade.

## 5. Evidências e reprodutibilidade

Por referência, incluir:
- contato 1 fps (opcional, visão geral);
- folhas 4 fps cobrindo a duração integral;
- folhas 8 fps dos trechos relevantes;
- folhas 12 fps quando microeventos justificarem;
- capturas da passagem integral;
- log JSON;
- inventário temporal CSV/JSON;
- nota de inspeção humana que identifique os intervalos vistos;
- hash SHA-256 dos arquivos locais e manifesto das evidências.

Empacotar evidências com README e SHA256SUMS. Conferir todas as entradas antes da publicação. O workflow deve validar tamanho/hash do ZIP, quantidade esperada de imagens e manifesto interno. Não publicar os vídeos originais protegidos.

## 6. Critérios de qualidade

- A taxa maior deve revelar detalhes novos e úteis, não apenas aumentar o volume de imagens.
- Se folhas 4 fps ficarem ilegíveis, dividir em mais folhas; não diminuir a taxa para caber.
- Não confundir número de quadros extraídos com profundidade da análise.
- Incluir pelo menos um exemplo concreto em que a inspeção 8/12 fps alterou ou refinou a interpretação inicial de um efeito.
- Se nenhum efeito rápido existir, registrar essa conclusão e mostrar evidência suficiente.
- Marcar limitações de resolução, compressão, letterbox, autoria, licença e acesso.

## 7. Parada

Ao concluir M211–M220, atualizar índice/corpus e parar para auditoria independente. Não iniciar M221–M230 até receber autorização expressa.

C001–C150, arquitetura definitiva, protótipo, experimentos e implementação permanecem bloqueados.
