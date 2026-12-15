# Instrução à Muse — subpiloto exploratório E4-NH (referência não humana)

**Decisão de escopo:** executar, quando as pré-condições abaixo forem comprovadas, um subpiloto exploratório com duas análises independentes não humanas: Muse e ChatGPT. O proprietário dispensou sua participação como anotador e autorizou que a equipe escolha o momento de execução. Esta decisão **não transforma modelos em ouvintes humanos**, não altera retroativamente o protocolo E4 REV2 e não aprova G1.

## 1. Natureza e limites

Este trabalho recebe o nome **E4-NH** (E4 não humano), para não confundi-lo com o piloto E4 REV2.

- A saída de cada agente é uma **anotação computacional/modelar**, nunca anotação humana.
- Concordância entre Muse e ChatGPT não é ground truth nem prova de correção perceptiva.
- A adjudicação será uma resolução documental assistida por IA, não uma terceira escuta humana independente.
- O resultado pode avaliar viabilidade técnica, consistência interna, rastreabilidade, formato dos dados, divergências e custo operacional. Não pode medir acurácia contra referência humana, declarar erro perceptivo validado, cumprir a Fase A humana do REV2, congelar uma referência humana, satisfazer REQ-SIN-01..05 por si só, aprovar G1 ou liberar arquitetura.
- Manter o protocolo, plano, matriz e manifesto REV2 intactos. Este subpiloto é um desvio exploratório explicitamente delimitado, não uma revisão substitutiva do E4.

## 2. Pré-condições obrigatórias

1. **Gravação específica:** selecionar uma gravação de Jorge Ben (ou outra somente se Angelo alterar a preferência) e identificar obra, intérprete, edição, fonte e trecho exatos.
2. **Direito de uso no experimento:** antes de baixar, copiar, extrair, transcodificar ou processar, documentar uma base verificável que autorize esse uso específico. Registrar titular/licenciante, documento ou licença, URL/origem, escopo, edição, restrições e responsável pela verificação. Disponibilidade em streaming, URL pública, compra de acesso ou possibilidade técnica de download não bastam, isoladamente, para presumir autorização de processamento. Se não houver comprovação suficiente, parar e pedir ao proprietário um arquivo/documento autorizado; não contornar DRM nem buscar cópias não autorizadas.
3. **Arquivo e identidade:** somente após o item 2, obter o arquivo pela via autorizada e registrar SHA-256, codec, sample rate, canais, duração, versão/edição, recorte e offset. Preservar o original; análises usam cópia de trabalho identificada por hash.
4. **Escopo do trecho:** escolher um trecho curto com voz inteligível e pelo menos uma sequência de palavras/sílabas. Registrar por que foi escolhido. Não afirmar cobertura de melisma, elisão, backing, rubato ou outros fenômenos que não estejam efetivamente presentes.
5. **Pisos:** este subpiloto não pretende satisfazer os pisos de amostragem do plano REV2. Não duplicar ocorrências nem extrapolar resultado de uma única gravação.
6. **Capacidade de análise independente:** antes de produzir marcações, cada agente deve confirmar que consegue acessar diretamente o mesmo arquivo de áudio e aplicar seu método sem ver o resultado do outro. Se ChatGPT não tiver acesso direto ao áudio ou não puder executar uma análise independente verificável, registrar a limitação e **não simular uma segunda anotação**. Nesse caso, parar; não substituir a segunda análise por mera revisão do relatório da Muse.

## 3. Duas análises independentes

- **Muse — Método A:** escolher e documentar um método computacional reproduzível (por exemplo, ASR/transcrição seguida de alinhamento forçado, se tecnicamente adequado). Registrar ferramenta/modelo, versão, licença, parâmetros, dependências, transcrição de entrada, logs e limitações. Não tratar texto publicado como prova do que foi cantado.
- **ChatGPT — Método B:** analisar diretamente o mesmo áudio, sem acesso à saída A, usando um método distinto e explicitado. Registrar modelo/capacidade efetivamente usados, entrada, procedimento, limitações e saída. Não alegar escuta humana. Se a interface não permitir análise direta suficiente, declarar indisponibilidade, sem inventar timestamps.
- Antes de comparar, cada agente entrega uma saída versionada e imutável, com hash, timebase em segundos, IDs persistentes, camada vocal, texto/hipótese lexical, fronteiras e intervalos de incerteza. Valores não observáveis devem ser marcados como indeterminados, não estimados por conveniência.
- A convenção temporal do REV2 pode ser usada como esquema de dados, mas a marcação automática não deve alegar que identificou ataque, núcleo, cauda ou fim de fonação com percepção humana quando o método não sustenta essa distinção.

## 4. Comparação e adjudicação

1. Congelar A e B antes da comparação; preservar arquivos e hashes.
2. Comparar por ocorrência e campo: texto, segmentação, camada, início, fim, intervalo de incerteza e fenômenos especiais.
3. Produzir tabela de divergências e concordâncias, com tolerância temporal declarada antes de calcular qualquer taxa. Não escolher tolerância depois de ver os resultados.
4. **Adjudicação:** Muse pode consolidar um registro adjudicado assistido por IA, desde que cada decisão cite A e B, método, justificativa e incerteza. O registro deve ser chamado adjudicação modelar, nunca referência humana. Não fazer média silenciosa; divergência sem solução defensável permanece ambígua.
5. ChatGPT revisa o protocolo, a rastreabilidade, a comparação e as alegações do relatório, mas não valida perceptivamente o áudio como pessoa. Se não tiver produzido B de forma independente, seu parecer deve dizer isso claramente.

## 5. Relatório e critérios de encerramento

Entregar:
- ficha do item e prova documental de autorização;
- hashes do original e dos recortes;
- inventário reproduzível dos métodos A/B;
- duas saídas originais preservadas e hashes;
- tabela de concordâncias/divergências e incertezas;
- registro de adjudicação modelar;
- falhas, indisponibilidades e limitações;
- conclusão separando **viabilidade técnica** de **validade perceptiva**.

O subpiloto só pode ser considerado concluído se os dados forem reproduzíveis, rastreáveis e honestamente limitados. Não há aprovação automática por concordância alta. Divergência ou impossibilidade de um agente acessar/analisar o áudio é resultado válido e deve ser reportado.

## 6. Parada e proibições

- Não alterar E4 REV2, a matriz de requisitos, os critérios de G1 ou a definição de referência humana sem decisão formal separada de Angelo.
- Não preencher o manifesto REV2 como se o item fosse corpus humano de E4; manter ficha E4-NH separada.
- Não declarar que a música foi autorizada apenas porque Angelo indicou Jorge Ben como preferência.
- Não baixar/processar áudio antes de verificar a autorização específica.
- Não instalar dependências, contratar serviços, gerar custos, contornar DRM ou publicar áudio/letra protegidos.
- Não avançar para E3, E4 humano, E5, arquitetura ou implementação por causa deste subpiloto.
- Ao terminar, parar e submeter o relatório para revisão independente. G1/G2/G3 permanecem pendentes.

**Decisão técnica desta instrução:** concordância entre dois sistemas não substitui anotação humana. E4-NH é uma experiência exploratória útil e honesta, mas não é validação de sincronização musical contra percepção humana.
