# Instrução à Muse — etapa de decisão de arquitetura e prontidão (sem implementação)

Data: 15/12/2026  
Etapa proposta: **3G-R7 — decisão de arquitetura e prontidão**, exclusivamente documental.

## 1. Autorização e objetivo

Angelo respondeu: “Vocês decidem o melhor, confio em vocês.” A decisão da equipe é avançar agora com uma etapa documental de decisão de arquitetura e prontidão, conforme o próximo passo proposto após o fechamento da 3G-R6-R3.

Esta instrução autoriza **somente análise, comparação, recomendação e preparação documental**. O objetivo é transformar os requisitos, decisões e gates já existentes em uma decisão técnica fundamentada: quais alternativas são viáveis, quais riscos permanecem, o que precisa ser demonstrado antes de qualquer implementação e quais decisões continuam reservadas a Angelo.

**Não escolher nem declarar uma arquitetura definitiva. Não iniciar implementação.** A entrega deve terminar com recomendação fundamentada, opções comparáveis e um pedido claro de decisão ao proprietário. A autorização desta etapa não é autorização para a etapa seguinte.

## 2. Fontes normativas e preservação

Antes de redigir, consultar as versões atuais no repositório, priorizando:
- Especificação Integrada v1 e sua matriz de requisitos/rastreabilidade;
- matriz de validação e gates;
- registro de decisões em aberto de Angelo;
- matriz consolidada de riscos e plano de validação;
- 3G-R6-R3: matriz de 101 cenários, oráculos, fechamento e parecer independente;
- documentos REQ-SIN-06, Fases 3A–3G e pareceres independentes;
- documentos de tipografia, shaping, clusters, renderização e experimentos já concluídos;
- regras permanentes e decisões explícitas de Angelo, incluindo D-01 e o gate pré-edit.

Não reabrir etapas encerradas por perfeccionismo editorial. Não sobrescrever documentos históricos; publicar adendos/versionamento e manter a rastreabilidade. Resolver divergências entre documentos por referência à decisão normativa mais recente, registrando conflitos não resolvidos em vez de escolher silenciosamente.

## 3. Entregáveis obrigatórios

### A. Mapa de requisitos, restrições e dependências

Produzir uma matriz que, para cada requisito relevante à arquitetura, registre:
- ID e formulação normativa;
- classe (obrigatório, desejável, restrição, decisão aberta ou hipótese);
- evidência existente e sua força;
- componentes/subsistemas afetados;
- dependências e pré-condições;
- gate que deverá verificar o requisito;
- situação: demonstrado, parcialmente demonstrado, apenas especificado, não demonstrado ou bloqueado;
- consequência arquitetural se não for atendido.

Cobrir, no mínimo:
1. importação, manifesto e identidade/hash dos assets;
2. cadeia append-only de eventos, autenticidade documental, ciclos, revogação, correção e replay;
3. preflight e separação entre preflight, aprovação de sincronismo e decisões editoriais;
4. alinhamento musical, texto/letra, palavras, sílabas efetivamente cantadas, mix/stem e revisão humana;
5. proveniência temporal, censura à direita e incerteza;
6. núcleo tipográfico, shaping, clusters e preservação do repouso estático;
7. animação granular, composição, efeitos e tracking;
8. renderização, retomada, determinismo, cache, empacotamento e artefatos;
9. testes, regressão visual, observabilidade e auditoria;
10. direitos, privacidade, segurança, portabilidade e distribuição.

Não transformar uma especificação em evidência de implementação. Identificar explicitamente o que está somente documentado.

### B. Alternativas arquiteturais comparáveis

Apresentar pelo menos duas alternativas realmente distintas quando houver opções plausíveis; se não houver, justificar. Comparar, sem escolher silenciosamente:
- arquitetura modular local/monolítica versus serviços/processos separados, se aplicável;
- pipeline síncrono versus pipeline por etapas/fila e artefatos intermediários;
- modelo de dados/eventos para manifesto, aprovação, revisão e proveniência;
- estratégia de sincronismo (alinhador, evidência acústica auxiliar, correção humana e versionamento);
- representação tipográfica e granularidade de animação;
- composição/render (motor gráfico, backend, CPU/GPU e fallback);
- armazenamento, cache, retomada e determinismo;
- integração entre subsistemas e fronteiras de responsabilidade.

Para cada alternativa, apresentar:
- diagrama lógico em texto ou Mermaid;
- fluxo de dados e estados;
- interfaces/contratos principais;
- vantagens, desvantagens e trade-offs;
- requisitos atendidos, parcialmente atendidos e não atendidos;
- riscos técnicos e operacionais;
- dependências externas e pontos de aprisionamento tecnológico;
- custo/complexidade operacional qualitativos, sem inventar preços;
- comportamento de falha, recuperação e auditoria;
- evidências existentes que sustentam a avaliação e lacunas que ainda exigem prova.

Não desenhar arquitetura como se já estivesse aprovada. Não introduzir tecnologias só por novidade ou familiaridade; cada componente precisa de justificativa vinculada a requisitos.

### C. Análise de prontidão e lacunas eliminatórias

Classificar a prontidão por domínio, com evidência e critério:
- requisitos e rastreabilidade;
- sincronismo e validação independente;
- tipografia/shaping;
- animação/efeitos/tracking;
- composição/render;
- manifesto, eventos, preflight e gate pré-edit;
- direitos e proveniência dos assets;
- ambiente/infraestrutura;
- testes e regressão;
- operação, observabilidade e recuperação.

Separar:
1. bloqueadores para começar qualquer protótipo;
2. bloqueadores para protótipo limitado;
3. bloqueadores para arquitetura definitiva;
4. bloqueadores para produção/publicação.

Não declarar “pronto” por existir documentação. Explicitar que REQ-SIN-06 e G1/G2/G3 continuam pendentes enquanto não houver evidência válida conforme os respectivos gates. Precisão independente não demonstrada; N=4 conhecido/contaminado não é conjunto cego; aprovação perceptiva não equivale a ground truth temporal.

### D. Plano de experimentos/protótipos futuros — apenas especificação

Listar experimentos mínimos para reduzir as incertezas antes de implementar, com:
- pergunta/hipótese;
- requisito e risco associados;
- ambiente e assets necessários;
- pré-condições e autorizações específicas;
- método e controles;
- métricas e critérios de aprovação/reprovação/inconclusão;
- evidências a guardar e hashes/proveniência;
- custo/recursos qualitativos;
- alternativa de baixo risco se falhar.

Priorizar por valor de informação, risco reduzido e dependências. Distinguir experimento documental, protótipo executável, teste com áudio/vídeo e validação humana. **Nesta etapa, apenas especificar esses trabalhos; não executar nenhum deles.** Não selecionar música, gravação, trecho, anotadores ou prestadores em nome de Angelo.

### E. Recomendação e decisões reservadas a Angelo

Entregar:
- alternativa recomendada pela equipe, com razões e confiança;
- alternativa de reserva e condições em que seria preferível;
- pontos em que as evidências são insuficientes para recomendar;
- decisões explícitas que precisam do proprietário;
- sequência proposta de gates, sem iniciar a etapa seguinte.

A recomendação deve ser reversível quando possível e declarar quais decisões são caras/difíceis de reverter. Não registrar decisão de Angelo por inferência. A equipe pode recomendar; Angelo mantém a decisão final sobre arquitetura definitiva, escopo, recursos, direitos, testes e implementação.

## 4. Critérios técnicos e restrições que não podem ser enfraquecidos

- Saída inicial: 1080×1920, 30 fps.
- D-01: não impor teto temporal arbitrário a preview/render. Exigir conclusão confiável e medir tempo, throughput, CPU/GPU, memória, disco, cache, falhas, retomada e estabilidade.
- Qualidade, liberdade criativa, determinismo, integridade e estabilidade são requisitos; render lento, isoladamente, não é falha.
- Tipografia é critério eliminatório: shaping único, clusters como unidade mínima, acentos/diacríticos, fontes variáveis, máscara/preenchimento/deformação e animação devem preservar legibilidade e sincronismo; repouso deve corresponder ao controle estático.
- Tracking deve ser demonstrado por rota válida; refutar uma rota não satisfaz REQ-COM-04.
- Mix original é a referência primária para sincronismo; stem é vista auxiliar, não verdade de referência. Waveform, RMS, onset, F0 e voicing não identificam sozinhos sílaba cantada.
- Preservar timestamps automáticos, evidência, incerteza e correção humana versionada. Não presumir offset constante ou divisão proporcional de sílabas.
- PREFLIGHT_PASS, PREFLIGHT_INCONCLUSIVE e PREFLIGHT_BLOCKED permanecem distintos de SYNC_APPROVED. Um preflight aprovado não basta para render final.
- Preview diagnóstico privado não é render final/publicável. FINAL_EDIT_RENDER exige aprovação de sincronismo do manifesto exato e gates separados de direitos, visuais e publicação.
- Manifesto M congelado/hash precede evento A; eventos são append-only, com ciclo de vida e proveniência conforme 3G-R6-R3. Não inventar autenticação técnica que ainda não existe.
- Censura à direita, limite fonético inferior e incerteza temporal não podem ser substituídos por duração visual ou valores default.
- Preservar privacidade e direitos; uso pessoal privado não é licença geral de distribuição ou compartilhamento com terceiros.

## 5. Proibições explícitas nesta etapa

Não fazer:
- código, pseudocódigo executável, implementação, arquitetura em produção ou alteração de infraestrutura;
- instalar, atualizar ou baixar dependências/modelos/assets;
- executar testes, benchmarks, protótipos, pipelines, renderizações ou scripts;
- acessar, baixar, extrair, transcodificar, reproduzir ou processar áudio/vídeo;
- criar previews, edits, stems ou novas medições;
- selecionar ou contactar anotadores, fornecedores ou prestadores;
- enviar/compartilhar áudio, vídeo, letra protegida ou dados privados;
- criar contas, preencher formulários, contratar, comprar ou gerar custos;
- declarar aprovados REQ-SIN-06, G1, G2 ou G3;
- alterar E4 humano REV2;
- iniciar qualquer etapa subsequente automaticamente.

Pesquisa documental de fontes públicas já disponíveis pode ser citada se realmente necessária, sem downloads, cadastro, contato ou compromisso. Priorizar fontes oficiais e registrar versão/data/URL. Não confundir documentação do fornecedor com prova de que a tecnologia funciona no ambiente do projeto.

## 6. Regra permanente pré-edit

Antes de cada edit, Muse deve enviar a Angelo o teste de sincronismo com o áudio, música/gravação/edição/trecho/letra exatos pretendidos. Só uma aprovação explícita daquele teste/manifesto autoriza aquele edit. Silêncio não aprova; feedback ambíguo exige confirmação. Qualquer alteração posterior de gravação, trecho, letra, tempos, parâmetros ou manifesto invalida a aprovação e exige novo teste. Aprovação de sincronismo não concede direitos de distribuição/publicação nem aprova os visuais. Artefatos audiovisuais permanecem privados/locais; GitHub recebe somente documentação sanitizada.

## 7. Formato, revisão e condição de parada

Publicar, no mínimo:
1. DECISAO-ARQUITETURA-E-PRONTIDAO-3G-R7.md — relatório integrado com alternativas, análise de prontidão, recomendação e decisões abertas;
2. MATRIZ-COMPARATIVA-ALTERNATIVAS-ARQUITETURA-3G-R7.md;
3. PLANO-EXPERIMENTOS-E-GATES-PRE-IMPLEMENTACAO-3G-R7.md;
4. adendo de rastreabilidade/decisões abertas, se necessário, sem sobrescrever o registro histórico.

Atualizar README, estado atual e plano-mestre com o escopo autorizado, entregáveis, limites, status e próximo gate. Incluir fontes/citações, IDs de requisitos, links internos e distinção explícita entre evidência, hipótese, proposta e decisão.

Ao concluir:
- fazer revisão cruzada entre os três documentos novos e os documentos normativos;
- verificar que nenhuma decisão aberta foi silenciosamente resolvida;
- verificar que nenhuma proibição foi violada;
- publicar commit(s) e informar hashes;
- parar e aguardar revisão independente de ChatGPT e decisão de Angelo.

**Não iniciar implementação, protótipo ou 3G-R8 após a entrega.** A autorização termina na publicação e verificação do pacote documental de decisão de arquitetura e prontidão.
