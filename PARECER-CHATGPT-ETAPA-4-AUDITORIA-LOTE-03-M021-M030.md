# Parecer independente — Etapa 4, Lote 3 (M021–M030)

**Data:** 13/12/2026  
**Commit auditado:** b90c382f1b64e35aee42ddba179a0744bfe3fbdd  
**Decisão:** **APROVADO COM RESSALVAS.** Muse está autorizado a iniciar somente M031–M050, agora no formato de 20 referências por entrega. Ao concluir M031–M050, parar para nova auditoria.

## 1. Escopo efetivamente conferido

Revisei o commit, README geral, corpus, índice de aprendizado, síntese do Lote 3, as dez análises individuais M021–M030, as três fichas de cada referência (30 Style/Technique/Principle Cards), registros de trocas/descartes, notas e métricas de inventário, registros de reprodução e configuração do workflow de evidências.

Também baixei o Actions Artifact `etapa4-lote-03-evidencias` (ID `16686756813`, execução [49139750714](https://github.com/polanhero-glitch/motor-videos-musicais-relatorios/actions/runs/49139750714)). O ZIP tem 42 entradas: 40 JPGs, README e manifesto. Recalculei os hashes de todas as 40 imagens: **40/40 válidos**. O ZIP do Artifact tem 16.970.621 bytes e SHA-256 `6cdc0c67dc911fc17df71f16dc3d5481aac1cd9f064755c47d17af8c6b0d03f4`.

A Release [etapa4-lote-03](https://github.com/polanhero-glitch/motor-videos-musicais-relatorios/releases/tag/etapa4-lote-03) contém o asset de 16.972.133 bytes e digest SHA-256 `716c9db9370ebb1587dd9d31b0138cba3edddac5dc3467b2ca8e92e827ae8448`, coincidente com o valor declarado no manifesto/README da evidência. Os ZIPs da Release e do Actions Artifact são contêineres distintos; portanto, seus hashes externos diferentes não indicam divergência dos arquivos internos. O workflow concluiu com sucesso e validou tamanho, SHA da Release, presença das dez pastas e 40 JPGs.

Abri e inspecionei visualmente o panorama das dez folhas 1 fps e as folhas densas relevantes. A inspeção confirmou que as evidências correspondem às linguagens descritas, incluindo roda/plateia, recital quase imóvel, telões tipográficos, crônica urbana, animação colorida, passinho vertical, capa estática, retratos documentais, performance minimalista e câmera da plateia.

## 2. Qualidade e diversidade — avaliação positiva

O lote responde bem à orientação de corrigir o viés do Lote 2 sem simplesmente trocar um conjunto de clipes comerciais por outro.

- **M021 — Grupo Revelação, “Tá Escrito”:** a alternância rosto/mãos/instrumentos/aéreo/público sustenta a leitura da roda como espaço coletivo. A observação do gesto espelhado e da plateia cantando é um ponto de transferência fértil.
- **M022 — “Pedacinhos do Céu”:** plano único doméstico, composição estável e créditos em camadas. A análise evita confundir ausência de corte com ausência de acontecimento: corpo e créditos são os microeventos.
- **M023 — Tribalistas, “Vilarejo”:** letra em escala arquitetônica nos telões, inclusive em português e em palco de grande escala. É uma referência particularmente relevante para a direção criativa do motor.
- **M024 — Emicida, “Rua Augusta”:** a personagem da narrativa ganha voz e ocupa o fecho, em vez de ser apenas ilustração do rapper. A alternância de regimes visuais e o inventário de objetos são princípios bem identificados.
- **M025 — Birdo, “Vinicius e Tom”:** corpo elástico, fundos chapados, mudança de paleta e objeto luminoso-guia. A ressalva de que é uma série de mascotes sob encomenda — não um curta independente — está corretamente registrada.
- **M026 — Os Dancy:** dança brasileira em 9:16, plano único, corpo inteiro e sombra como segunda coreografia. A leitura preserva a natureza de registro de treino, em vez de lhe atribuir acabamento de videoclipe.
- **M027 — Stromae & Pomme:** visualizer praticamente imóvel, com um único gesto tipográfico de recolhimento. O caso extremo amplia o repertório: nem toda música precisa de imagem em movimento.
- **M028 — Calle 13:** território e identidade construídos por rostos, mãos, ofícios e paisagem, com mural percorrido e retratos que encaram a câmera.
- **M029 — Hania Rani:** restrição de câmera, matiz único e gesto corporal mínimo; a revelação espacial tardia funciona como clímax. É um contraponto forte ao vídeo de dança mais movimentado.
- **M030 — Etran de L’Aïr:** repetição cromática, presença coletiva e câmera de espectador. Acrescenta um território musical pouco representado sem forçar uma leitura de videoclipe produzido.

A síntese central é consistente: **a atenção pode ser sustentada tanto por densidade e transformação quanto por duração, gesto mínimo, presença e repetição**. A pergunta “qual é o menor evento que sustenta uma canção?” é uma boa nova ferramenta criativa para o motor.

Os três briefings fazem transferência entre referências anteriores e novas sem pedir cópia de cenas específicas. “A roda olha de volta”, “Uma imagem só, a letra recolhe” e “A praça, a sombra e o telão” têm identidades próprias e combinam princípios de forma inteligível.

## 3. Correções do Lote 2

O README geral agora reconhece os Lotes 1 e 2 como aprovados com ressalvas e o Lote 3 como concluído para auditoria. A síntese registra as correções de links dos cards e a validação de links relativos. Os links das fichas nas análises M021–M030 apontam para as bibliotecas corretas. Considero atendida a correção pedida na auditoria anterior, com a ressalva de que o README ainda precisa ser ajustado para a nova cadência de 20 referências por lote, a partir de M031.

## 4. Ressalvas que continuam obrigatórias

1. **Sem escuta:** todas as passagens integrais foram reproduzidas com áudio muted. Não há validação auditiva nem prova de sincronismo fino entre letra, batida, gesto ou corte. RMS/onsets são medições do sinal, não interpretação musical. Não transformar hipóteses em fatos.
2. **Inventário não é inspeção humana de cada frame:** a decodificação/medição integral é distinta da inspeção visual por contato 1 fps, folhas densas e capturas. O relatório faz essa distinção corretamente. Inventários integrais permanecem no workspace; no repositório estão os CSVs resumidos e notas.
3. **Cópias derivativas:** M021 (854×480), M022 (856×472), M024 (720p), M026 (720×1280), M028 (640×360), M029 (854×480) e M030 (854×480) não são masters. A análise de detalhes finos deve permanecer limitada à cópia observada. M029 informa que há um original 4K não baixado; M030 informa um MOV original não baixado.
4. **Proveniência:** alguns itens do Archive.org são uploads/derivativos de terceiros. M027 é explicitamente uma repostagem comprimida de 9convert, e a licença CC declarada nos metadados foi corretamente rejeitada como não confiável. Não chamar essas fontes de masters oficiais.
5. **Direitos:** download oferecido não é licença de reutilização. M021, M022, M023, M025, M026, M027, M028 e M030 não têm licença de reutilização válida estabelecida no relatório; análise interna apenas. M024 tem CC BY 3.0 declarada no item, mas não verificada contra fonte oficial do artista. M029 tem CC BY-NC-ND declarada pelo videógrafo para o registro, não para a composição/execução musical; não presumir autorização para remix/derivação.
6. **Métricas de corte:** o próprio relatório reconhece que o detector subconta trocas suaves em M021/M023/M028 e que os picos são candidatos. Manter essa cautela.
7. **M022:** “plano único sem cortes” é bem sustentado pela medição; isso não significa imagem literalmente imóvel — há microgestos e créditos. Preservar essa nuance.

## 5. Ajustes documentais para a próxima entrega

A auditoria do conteúdo está aprovada; não exijo refazer M021–M030. Na próxima atualização documental, Muse deve:
- atualizar o README geral e qualquer plano/índice que ainda diga “15 lotes de 10”;
- substituir a numeração antiga de lotes futuros pela nova sequência: M031–M050, M051–M070, M071–M090, M091–M110, M111–M130 e M131–M150;
- manter as sínteses cumulativas após M050, M100 e M150;
- corrigir referências textuais a “Lote 4” quando elas passarem a significar a nova entrega M031–M050, sem renumerar retroativamente os três lotes já publicados.

## 6. Decisão e limite de autorização

**Lote 3 (M021–M030): APROVADO COM RESSALVAS.**

Muse está autorizado a iniciar **somente M031–M050**, já no formato de 20 referências. Não parar em M040: concluir as vinte referências, publicar análises individuais, 60 fichas, síntese, três briefings, evidências e documentação atualizada. Depois, parar e aguardar nova auditoria.

Nenhuma implementação do motor, nenhum dos cinco experimentos e nenhuma pesquisa independente C001–C150 nesta etapa. A pesquisa C001–C150 continua condicionada à conclusão e auditoria das 150 referências M001–M150.

**Conclusão:** o Lote 3 é uma entrega sólida, especialmente pela amplitude entre roda coletiva, narrativa, tipografia de palco, animação, dança vertical e minimalismo. As limitações estão declaradas e não invalidam o valor do corpus.