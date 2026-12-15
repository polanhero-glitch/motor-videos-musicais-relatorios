# Especificação Integrada v1 — motor de vídeos musicais

**Estado:** v1 documental, publicada para revisão independente do ChatGPT e decisão de Angelo. **Não** escolhe arquitetura/framework, **não** autoriza protótipo, implementação ou E3/E4/E5, **não** declara G1/G2/G3 aprovados.
**Autorização:** Angelo, em 2026-12-14, respondeu “Vocês decidem o melhor, confio em vocês” à pergunta direta “posso começar essa planta agora?”, após explicação de que a especificação é a lista oficial do que o motor precisa saber fazer, antes de testes técnicos e construção. O ChatGPT concordou que havia base suficiente e publicou a instrução condicional (`INSTRUCAO-MUSE-ESPECIFICACAO-INTEGRADA-CONDICIONADA-A-AUTORIZACAO.md`, commit `2192f7a`).
**Fontes:** plano-mestre; corpus M001–M250 fechado com ressalvas; corpus V001–V050 aprovado com ressalvas no escopo visual amostrado (parecer `08a3be8`, resposta `b82564b`); Experimento 1; Experimento 2 + adendo glyph-ID; Etapa 3/3B; matriz de 85 riscos; plano da Etapa 2 (E3/E4/E5 originais); inventário preparatório de capacidades.
**Documentos irmãos:** [matriz de rastreabilidade](MATRIZ-REQUISITOS-RASTREABILIDADE.md) · [matriz de validação e gates](MATRIZ-VALIDACAO-E-GATES.md) · [decisões em aberto](REGISTRO-DECISOES-EM-ABERTO-ANGELO.md)

## 0. Como ler — e o que esta v1 resolve em vez de compilar

Esta especificação não é uma soma dos documentos anteriores. Onde eles divergiam, redundavam ou dependiam um do outro sem declarar, a v1 decide a leitura vigente e registra o conflito:

1. **Ambição × VM.** Documentos antigos ora tratam a VM sem GPU como limite, ora como ambiente inicial. **Leitura vigente (decisão de Angelo):** a VM é o ambiente inicial de validação; limitação de hardware não elimina funcionalidade nem reduz requisito. Todo requisito abaixo vale integralmente; o que muda por ambiente é a estratégia de execução (direto, pré-render, cache, ROI, preparação externa, GPU futura), nunca o vocabulário.
2. **Presets.** “Sem presets” (Angelo) × catálogos de efeitos nomeados (Etapa 1). **Leitura vigente:** efeito nomeado é capacidade parametrizável; preset/receita só pode existir como ponto de partida editável parâmetro a parâmetro, nunca como teto nem como unidade fechada de composição.
3. **Vertical slice × E3/E4/E5.** A Etapa 3 provou integração em 10 s com mídia em parte sintética e onset instrumental. **Leitura vigente:** evidência parcial registrada por requisito; não substitui nenhum dos três experimentos nem fecha gate.
4. **Área ativa × composição.** Medições de área ativa dos corpora não são nota de qualidade. **Leitura vigente:** sinal auxiliar de triagem; composição se julga por leitura perceptual em tamanho real.
5. **Autoria/proveniência × utilidade.** E=0/47/3 na V3 de proveniência é conclusão documental sobre prova de autoria, não julgamento de qualidade. **Leitura vigente:** referências valem como estudo de princípios; nenhum asset de corpus está liberado para reutilização.
6. **Tracking.** Resultado visual aderente (ex. M238) não prova mecanismo. **Leitura vigente:** tracking fotográfico é capacidade **não demonstrada**, a provar em E3 dedicado; máscara animada, parallax, parenting e keyframe manual são requisitos separados com nomes próprios.

**Classificação de cada requisito** (coluna “classe” na matriz): **obrigatório** (sem ele o produto não cumpre a missão), **desejável** (amplia liberdade, pode entrar depois sem redesenhar o núcleo), **demonstrado** (evidência no escopo citado), **hipótese** (a provar no experimento indicado), **decisão de Angelo** (não se resolve tecnicamente). Um requisito pode ser obrigatório e hipótese ao mesmo tempo — é exatamente o caso da sincronia de sílaba cantada.

**Rótulos de evidência:** observado · medido · inferido · hipótese · decisão · não testado · não demonstrado. Hipótese repetida em vários documentos continua hipótese.

## 1. Objetivo e limites do produto

Motor próprio de criação e renderização de vídeos musicais: manipular e animar materiais existentes (foto, vídeo, textura, tipografia, áudio) com liberdade criativa máxima, tipografia avançada e efeitos combináveis como prioridade. **Não é gerador de imagens** e não é editor preso a templates. Foco inicial: edits elaborados de MPB para TikTok, saída **1080×1920, 30 fps** (decisão de Angelo), sem limitar o motor a esse gênero, formato ou plataforma — formato é parâmetro de projeto, não premissa do núcleo. [REQ-PROD-01, REQ-PROD-02, REQ-PROD-03]

Fora de escopo da v1 e do produto inicial: postagem automática, gestão de contas, biblioteca de assets de terceiros, geração de imagem como fonte primária, tempo real garantido em resolução cheia.

## 2. Modelo de projeto, cena e tempo

- Projeto versionável e inspecionável: cenas, timeline, camadas, eventos musicais, assets com hash/licença e parâmetros formam um documento reproduzível; render é função determinística do tempo explícito, sem relógio de parede. [REQ-CORE-01]
- Modelo híbrido de composição: árvore de cena (hierarquia, transformações, z-order) + grafo de efeitos (processamento combinável) + grafo de sinais/valores (automação) + timeline de eventos (música/animação). É requisito de **modelo conceitual**, não escolha de implementação. [REQ-CORE-02]
- Propriedades tipadas com unidade, limites e interpolação declarados; animação por keyframe, curva e sinal musical, com repouso determinístico entre eventos. [REQ-CORE-03]
- Prévia e render final compartilham modelo e semântica; diferem só em resolução/estratégia declaradas, e toda divergência visual prévia×final é defeito ou diferença documentada. [REQ-CORE-04]
- Erro explícito sempre: fonte, asset, frame ou licença inválidos param com contexto; proibida substituição silenciosa. [REQ-CORE-05]
- Usabilidade criativa: decisão artística nova não exige alterar código do núcleo; efeito novo entra como peça combinável sem reescrever cena nem efeitos existentes. [REQ-CORE-06]

## 3. Tipografia — prioridade máxima, critério eliminatório

Unidades distintas e nunca confundidas: codepoint, grafema, cluster, glyph ID, sílaba (linguística e cantada), palavra, linha, bloco, run. [REQ-TIP-01]

- **Shaping único por run** com glyph ID, cluster, advances e offsets registrados; animação granular é desvio temporário das posições shaped, com **repouso idêntico ao controle estático**. Demonstrado no Experimento 2 (E1–E5; adendo glyph-ID 36/36 diff 0 px sem re-shaping). [REQ-TIP-02]
- Rasterização dos glyph IDs do shaping original; **proibido re-shapear substrings** para simular animação por glifo/palavra. Controle negativo do Exp.2 divergiu em 56/76 itens — a régua distingue certo de errado. [REQ-TIP-03]
- Kerning, ligaduras (fi/fl/ffi indivisíveis), marcas combinantes, NFC/NFD equivalentes, features OpenType e contextuais (inclusive manuscrita tipo Caveat em regime de palavra inteira) preservados sob animação. [REQ-TIP-04]
- Seletor de animação sobre palavra/sílaba/cluster/glifo/linha com stagger, easing e repouso legível; nascimento de texto sem bounce como regime disponível (observado M001: frase completa em 0,4–0,6 s). [REQ-TIP-05]
- Fonte variável animável por palavra e glifo, com coordenadas sincronizadas entre shaping e rasterização (achado Exp.2: variar num lado não sincroniza o outro) e política de layout declarada por cena: fixo (pode colidir em peso alto — medido) ou reflow (origens móveis). [REQ-TIP-06]
- **Gate de fonte obrigatório:** inexistente, corrompida, sem cobertura ou substituição silenciosa bloqueiam; pin SHA-256 da fonte no projeto; wrapper único com erro não-zero (22/22 testes no Exp.2). [REQ-TIP-07]
- Texto como objeto/matéria: material, textura, preenchimento por foto/vídeo, deformação, máscara, sombra, iluminação, perspectiva e profundidade como propriedades **independentes, simultâneas e animáveis**, sem perder repouso nem legibilidade. Parcialmente demonstrado (Etapa 3: “coração” com mar animado; Exp.2 E9 condicional). [REQ-TIP-08]
- **Legibilidade formal L3:** limiar ainda **indefinido** — decisão pendente (ver registro). Até lá, nenhum requisito de legibilidade pode ser declarado aprovado por métrica inventada; avaliação em tamanho real no celular é obrigatória. [REQ-TIP-09]
- Direção/script/idioma e fallback explícitos por run; texto vertical (tategaki, observado M039) e RTL (M137) como capacidades desejáveis do modelo, não exceções. [REQ-TIP-10]

## 4. Sincronização musical — maior lacuna, critério eliminatório

Estado honesto: onset instrumental sintetizado demonstrado na Etapa 3 (erro médio 12,2 ms, override verificado). **Palavra e sílaba cantadas: nenhuma escuta nos corpora M/V** (passagens muted); alinhamento de letra não pode ser alegado por imagem, RMS ou onset isolado.

- Eventos musicais editáveis e corrigíveis: BPM, beat/downbeat, onset, envelope, silêncio, seção, frase, palavra e sílaba cantada, cada um com fonte/algoritmo, confiança, erro medido, limitações e override humano preservado. Automação sugere; editor confirma/corrige com waveform, loop, marcação e ajuste fino. Sucesso = correção humana eficiente, não automação perfeita. [REQ-SIN-01]
- Sílaba cantada ≠ sílaba linguística: melisma, elisão, síncope, prolongamento, rubato e pronúncia real representáveis; letra segue o canto, não a letra publicada; dúvida de letra se confirma, nunca se chuta (regra do projeto desde “Construção”). [REQ-SIN-02]
- Mapeamento sílaba→clusters shaped sem quebrar ligadura/marca; stagger por sílaba com repouso diff 0. Hipótese a provar em E4. [REQ-SIN-03]
- Movimento sincronizado com repouso legível; proibido pulso automático de câmera na batida como comportamento padrão (padrão Cigana II / decisão de Angelo). [REQ-SIN-04]
- Validação auditiva real obrigatória: erro temporal contra anotação humana de referência, com dupla conferência em casos ambíguos; taxa e tempo de correção manual medidos. [REQ-SIN-05]

## 5. Composição, imagem e profundidade

- Camadas, z-order, transformações herdadas, alpha/premultiplicação, blend modes e cor consistentes, sem franja, vazamento ou ordem ambígua; vídeo/foto preenchendo texto e forma. [REQ-COM-01]
- Oclusão tipográfica: texto atrás e na frente de recorte real, estável em movimento. Demonstrado só no caso fácil (Etapa 3B: objeto rígido, fundo branco, aprovada com ressalvas); pessoa/cabelo/fundo complexo/vídeo é hipótese E3. [REQ-COM-02]
- Máscaras (estática, animada, matte temporal), chroma/luma key, rotoscopia assistida e bordas/cabelo como capacidades nomeadas pelo mecanismo real. [REQ-COM-03]
- **Tracking fotográfico** (pontos/planar) sobre footage móvel: **não demonstrado** em 300 referências; requisito obrigatório a provar em E3 dedicado, com erro de aderência medido em múltiplos quadros e método explicitado. Parallax, parenting e keyframe manual não contam como tracking. [REQ-COM-04]
- Profundidade 2.5D: parallax entre planos, depth estimado quando houver, câmera virtual viva (dolly, pan, whip) determinística e reproduzível frame a frame, incluindo seek fora de ordem idêntico. Câmera que nunca assenta observada e medida em M001. [REQ-COM-05]
- Colagem de materiais reais recortados com qualidade conferida ampliada, paleta coerente por cena e elementos que agem; nada desenhado fora da referência quando a direção de arte assim definir. [REQ-COM-06]
- Composição vertical concebida para a coluna (altura como recurso: painéis, empilhamento, corpo como eixo), recomposição em vez de crop, proporção e área ativa declaradas sem inflar; arquivo 9:16 não prova concepção nativa — V020/V024/V028/V043/V044 seguem com proveniência vertical indeterminada. [REQ-COM-07]
- Gancho nos primeiros 3 s e título completo legível quando houver abertura; loop/cauda tratados como decisão de montagem. Retenção real é hipótese sem métrica de plataforma. [REQ-COM-08]
- Assinatura/@ como elemento do mundo da cena, fora do caminho da letra, com fonte/efeito coerentes (decisão de Angelo: @tchelo.mp4 nos edits MPB). [REQ-COM-09]

## 6. Efeitos combináveis, transições e segurança

- Vocabulário aberto de efeitos — blur/motion blur, glow/bloom, displacement/distorção, partículas, sombra/iluminação, grain/noise, gradientes, contornos, máscaras, matte, keying, cor, trails/echo, parallax, profundidade, transições, câmera, elementos 2D/2.5D/3D quando justificados — cada um com entradas/saídas, espaço de cor, parâmetros animáveis, ordem, máscara/ROI, qualidade prévia/final, cache, determinismo, alpha e testes. A lista não limita a evolução. [REQ-EFE-01]
- Combinação simultânea dirigível: mudar um parâmetro muda só o que ele governa; matriz progressiva simples→combinado→estressado com controle sem efeito e caso negativo por família (desenho do E3 original). [REQ-EFE-02]
- Transições motivadas pela cena (objeto que varre, banho de cor, cartão que gira, estouro de luz, whip-pan) parametrizáveis sem virar template. [REQ-EFE-03]
- **Segurança de flash/fotossensibilidade (V022):** requisito explícito e eliminatório para qualquer efeito de flash/strobe. Referência normativa: WCAG 2.1/2.2 critério de sucesso 2.3.1 “Three Flashes or Below Threshold” (W3C/WAI) — nada pode piscar mais de três vezes em qualquer período de um segundo, salvo abaixo dos limiares de flash geral e flash vermelho definidos no critério; a definição de flash geral para conteúdo fora de sRGB remete à ITU-R BT.1702. Distinção: WCAG é recomendação de acessibilidade web adotada aqui como régua de produto por decisão desta especificação; não se afirma obrigação legal específica para TikTok, nem se inventa limiar próprio. Teste verificável: análise automática da sequência final exportada contando flashes por janela de 1 s e avaliando limiares/área conforme o critério, com relatório por vídeo e bloqueio de exportação “aprovada” em caso de violação sem decisão registrada de Angelo. [REQ-EFE-04]

## 7. Mídia, direitos e proveniência

- Ingestão com metadados, hash SHA-256, origem, licença e crédito por asset **antes** do render; download, publicação pública ou crédito não são licença de reutilização. Nos corpora M/V, licença localizada é exceção declarada (ex. CC BY-SA da Etapa 3B), não regra. [REQ-MID-01]
- Separação permanente entre publicação, autoria da edição e licença (eixos P/E/L); nenhum asset de corpus entra em produção sem licença própria verificada. [REQ-MID-02]
- Conformação de mídia: trim, transformações, proxies, conformação de cor/fps declaradas; falha de asset é explícita, nunca frame substituído em silêncio. [REQ-MID-03]

## 8. Renderização, desempenho e operação

- Render offline determinístico 1080×1920/30 fps como saída inicial; reprodutibilidade total (mesmo projeto+assets ⇒ frames idênticos, inclusive fora de ordem quando a cena permitir). Demonstrado em escala curta (Etapa 3: 300/300 frames idênticos; 3B: MP4 bit a bit igual com cache). [REQ-REN-01]
- Estratégia por efeito, não global: direto, pré-render, cache, ROI, resolução intermediária, preparação externa e GPU futura são rotas comparáveis com diff visual zero ou declarado; gargalo medido é captura/encode em alguns caminhos (Exp.1), não desenho. [REQ-REN-02]
- Desempenho medido por passe/frame com tempo, memória, cache hit/miss e disco; **orçamento de tempo é decisão de Angelo** — sem ele não há veredito de velocidade, e velocidade nunca elimina capacidade. Referência atual: ~2,59 fps na cena da Etapa 3/3B na VM sem GPU; extrapolação linear para 40–60 s é hipótese E5, não fato. [REQ-REN-03]
- Exportação confiável com verificação (ffprobe, contagem de frames, áudio/vídeo, reprodução integral), retomada após falha e logs que permitem reproduzir o defeito. [REQ-REN-04]
- Regressão visual nas 7 cenas-padrão da matriz de riscos + cenas dos experimentos, rubrica 1–5 em três níveis (integridade técnica, qualidade visual, direção de arte), **sem média escondendo falha eliminatória**; revisão humana assistindo ao vídeo inteiro e no celular complementa métricas. [REQ-REN-05]

## 9. Qualidade — definição vigente

Dez dimensões do plano-mestre (direção de arte, tipografia, motion, sincronização, imagem, efeitos, montagem, acabamento técnico, consistência, usabilidade criativa), três níveis de aprovação, tipografia e sincronismo como eliminatórios onde aplicável. Métrica não substitui revisão humana; frame bonito não prova qualidade temporal; cena de 10 s não prova vídeo longo.

## 10. O que esta v1 não decide

Arquitetura/framework, biblioteca, backend de render, formato interno de projeto, limiar L3, orçamento de tempo, limiares numéricos de E3/E4/E5 além dos de correção (zero ocorrência), e qualquer aprovação de gate. Decisões reais de Angelo estão no registro próprio, com impacto e recomendação — nenhuma escondida como escolha técnica.


---

## Adendo de decisão — sincronismo acústico reforçado (14/12/2026)

Por decisão explícita de Angelo, sincronização precisa de letra e música, no nível de palavra e sílaba cantada, é prioridade central do motor. Reforça REQ-SIN-01..05 e acrescenta o requisito rastreável REQ-SIN-06 na matriz.

O sistema deverá combinar: (a) forma de onda e descritores acústicos para localizar ataques/transições candidatos; (b) modelo vocal/fonético para identificar fonemas, palavras e sílabas efetivamente cantadas; (c) correção humana versionada como referência para eventos conferidos. A forma de onda não prova isoladamente início de sílaba: RMS/picos podem refletir instrumentos, respiração ou outros eventos da mixagem. O modelo deve expor incerteza, e a correção humana deve preservar saída automática, override, autor e motivo.

Motivação empírica: no E4-NH, duas entradas iniciais do Método A atrasaram +1,740 s e +1,340 s contra tempos humanos parciais de Angelo; uma correção posterior do trecho repetido foi inferida por padrão + onda, não deve ser chamada ground truth. Apenas 4/23 palavras têm tempos humanos; Método B não foi produzido. Portanto, o resultado mostra falha concreta do alinhador, mas não valida ainda a solução combinada.

A validação futura deve congelar referência humana antes da comparação e medir separadamente erro de início/fim de palavra e sílaba, mediana, P90/P95, eventos fora de tolerância pré-aprovada e tempo de correção. Testar entradas após instrumental, repetições, melisma, elisão e sobreposição vocal. Preservar waveform, zoom, loop e ajuste fino no fluxo de edição.

Detalhamento normativo: [PRIORIDADE-REFORCADA-SINCRONISMO-ACUSTICO.md](PRIORIDADE-REFORCADA-SINCRONISMO-ACUSTICO.md). Este adendo não altera E4 REV2, não aprova G1/G2/G3 e não autoriza arquitetura ou implementação.
