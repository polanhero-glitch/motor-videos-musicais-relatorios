# INSTRUÇÃO À MUSE — ETAPA 4: PESQUISA VISUAL E EXPLORAÇÃO CRIATIVA

**Projeto:** motor de criação e renderização de vídeos musicais  
**Natureza desta etapa:** pesquisa visual aplicada, análise de referências e especificação de experimentos.  
**Status:** autorizada pelo usuário.  
**Responsabilidade:** Muse conduz a pesquisa e publica os materiais no GitHub. ChatGPT fará a auditoria independente.  
**Importante:** não iniciar implementação do motor nesta etapa.

## 1. Objetivo

A Etapa 3 e a Etapa 3B demonstraram capacidades técnicas básicas de composição, tipografia, sincronização e integração de fotografia/recorte. Elas não demonstraram ainda a linguagem visual, a variedade estética, a intensidade ou a qualidade criativa que queremos alcançar.

Agora precisamos estudar o que faz um vídeo musical/edit visualmente marcante e capaz de interromper a rolagem no TikTok, com atenção especial a edits de MPB, música brasileira, letras, performances, capas, fotografias, arquivos históricos e narrativas visuais.

O objetivo não é copiar vídeos. É identificar técnicas, estruturas, combinações e princípios que possamos reinterpretar e, depois, reproduzir com liberdade no nosso motor.

A prioridade do projeto permanece:
- liberdade criativa máxima, sem ficar preso a presets;
- possibilidade de combinar técnicas e efeitos;
- tipografia avançada como elemento visual central, sem limitar o vídeo a texto;
- fotografia, vídeo, recorte, máscaras, composição, profundidade, textura, movimento e sincronização musical;
- saída vertical 1080×1920 a 30 fps como formato-base inicial;
- execução inicialmente viável na VM, aceitando render lento enquanto isso não impedir a liberdade visual.

## 2. Escopo obrigatório: 50 vídeos de referência

Monte um corpus de exatamente 50 vídeos individuais, com links diretos e verificáveis.

Distribuição recomendada:
- 35 referências diretamente ligadas a MPB, música brasileira, artistas brasileiros, lyric edits, edits musicais e videoclipes que tenham linguagem visual aproveitável.
- 15 referências de outras cenas musicais ou áreas visuais (motion design, tipografia cinética, colagem, experimental, editorial, cinema, animação, visualizers), desde que tragam técnicas transferíveis para nosso objetivo.

Não preencha a lista com vídeos genéricos só para atingir 50. Se algum item for inacessível, duplicado, fraco ou não tiver material visual analisável, substitua-o.

Plataformas possíveis: TikTok, Instagram Reels, YouTube Shorts, videoclipes completos e outras fontes públicas. Priorize o vídeo original, não compilações, reuploads de baixa qualidade ou páginas que apenas comentam o vídeo.

### Critérios para escolher cada referência

Procure vídeos que apresentem pelo menos um aspecto relevante:
- impacto visual nos primeiros 1–3 segundos;
- tipografia criativa, expressiva ou integrada à imagem;
- animação de letras, palavras, sílabas ou caracteres;
- texto com textura, vídeo, máscara, recorte, deformação ou perspectiva;
- composição com fotos, cenas, arquivos, colagens ou objetos;
- oclusão e profundidade (elementos passando atrás/à frente de texto ou sujeito);
- montagem com ritmo e intenção musical;
- transições inventivas e mudanças de escala/plano;
- animação 2D/3D, partículas, distorção, glitch, morphing, rastros ou efeitos;
- narrativa visual, progressão emocional ou revelação;
- estética editorial, analógica, psicodélica, surreal, minimalista ou experimental;
- recursos que façam uma letra ou trecho musical ganhar força visual.

Não confunda popularidade com qualidade técnica. Se números públicos de visualizações/curtidas estiverem disponíveis, registre-os com data de consulta, mas não invente nem use métricas como único critério.

## 3. Análise vídeo a vídeo — sem exceção

Analise os 50 vídeos individualmente. Não basta agrupar vários links em uma descrição geral.

Para cada vídeo, registre:

1. **Identificação**
   - ID R01–R50;
   - título ou descrição identificável;
   - artista/música/criador, quando identificável;
   - plataforma;
   - URL direta;
   - duração;
   - data de publicação, se disponível;
   - data de consulta.

2. **Acesso e evidência**
   - informe se conseguiu assistir ao vídeo completo;
   - se não conseguiu, indique exatamente a limitação (bloqueio, login, indisponibilidade, preview etc.);
   - não afirme ter assistido integralmente quando só viu thumbnail, descrição ou trecho;
   - registre timestamps específicos das técnicas observadas;
   - sempre que possível, inclua de 3 a 6 frames/capturas por vídeo, com timestamp e legenda, respeitando as regras da plataforma e direitos autorais. Se não puder capturar, explique.

3. **Análise temporal**
   - descreva a abertura e o que chama atenção nos primeiros segundos;
   - divida o vídeo em blocos temporais (por exemplo, 0–2s, 2–5s, 5–10s etc., adaptando à duração);
   - registre o que muda em cada bloco: enquadramento, texto, escala, cor, imagem, movimento, ritmo, transição e densidade;
   - identifique clímax, revelação, pausa, repetição ou encerramento.

4. **Análise técnica e visual**
   - tipografia: família/estilo aparente, hierarquia, composição, tracking, deformação, animação, tratamento;
   - imagem: fotografia, vídeo, arquivo, ilustração, textura ou material;
   - composição: camadas, máscaras, recortes, oclusão, profundidade, perspectiva;
   - movimento: câmera, objetos, texto, partículas, transições;
   - cor, luz, contraste, granulação e textura;
   - relação com música: batidas, compassos, onsets, fraseado, voz, sílabas, pausas e mudanças emocionais;
   - edição: cortes, duração dos planos, velocidade e progressão.

5. **Por que funciona**
   - qual é o principal mecanismo de atenção;
   - o que torna o vídeo memorável;
   - se há progressão visual ou apenas efeitos isolados;
   - como a imagem reforça a música/letra;
   - o que parece ser a contribuição mais importante para retenção e replay. Diferencie observação de hipótese: não atribua causalidade ou desempenho sem evidência.

6. **Transferência para nosso motor**
   - técnica(s) que podemos reinterpretar;
   - requisitos de renderização e assets;
   - dependências prováveis (2D, 2.5D, 3D, tracking, rotoscopia, optical flow, shaders, áudio etc.);
   - dificuldade estimada: baixa/média/alta/muito alta;
   - risco técnico;
   - possibilidade de execução offline na VM;
   - alternativa caso a técnica seja pesada;
   - o que precisa ser desenvolvido no motor versus o que pode ser preparado como asset externo;
   - potencial criativo: baixo/médio/alto/excepcional.

7. **Veredito individual**
   - manter como referência principal, referência complementar ou descartar;
   - motivo objetivo;
   - quais timestamps/frames justificam a classificação.

## 4. Síntese do corpus

Depois dos 50 estudos individuais, produza uma síntese que responda:

- Quais são as 15 técnicas visuais mais promissoras para nosso objetivo?
- Quais combinações de técnicas parecem mais fortes do que cada técnica isolada?
- Quais estruturas de abertura prendem atenção sem depender de efeitos gratuitos?
- Como os melhores vídeos usam tipografia sem deixar o resultado com aparência de template?
- Como equilibram texto, imagem, movimento, pausa e legibilidade?
- Quais técnicas são mais adequadas à MPB e à carga emocional das músicas?
- Quais referências usam narrativa e progressão, em vez de apenas acumular efeitos?
- Quais são as lacunas mais importantes do motor atual?
- Quais técnicas devem ser feitas nativamente e quais podem ser preparadas externamente?
- Quais recursos de alto impacto são viáveis na VM e quais exigiriam GPU ou render híbrido?

Não transforme a síntese em uma lista de efeitos da moda. Extraia princípios e explique como aplicá-los.

## 5. Seleção de oportunidades e experimentos seguintes

A pesquisa precisa terminar em decisões práticas.

Selecione 8 a 12 técnicas/combinações para uma matriz de oportunidades. Para cada uma, informe:
- referências de origem (IDs R01–R50 e timestamps);
- descrição do resultado visual pretendido;
- por que vale testar;
- requisitos técnicos;
- dependências e assets;
- risco;
- custo estimado de implementação;
- custo provável de render;
- métrica de sucesso;
- critério objetivo de aprovação/reprovação;
- fallback se falhar.

Depois, priorize 5 experimentos práticos, ordenados por valor criativo e informativo. Pelo menos:
- 2 devem combinar tipografia avançada com fotografia/vídeo;
- 1 deve explorar profundidade/oclusão ou composição 2.5D;
- 1 deve explorar movimento visual sincronizado à música real;
- 1 deve ser uma composição de maior ambição estética, integrando várias técnicas.

Os experimentos devem ser distintos da prova técnica simples da Etapa 3/3B. O alvo é demonstrar linguagem visual e impacto, não apenas provar que uma função funciona.

Para cada experimento, especifique:
- conceito visual;
- storyboard ou sequência temporal;
- referência(s) que inspiraram a abordagem;
- assets necessários e sua origem/licença;
- técnicas e efeitos envolvidos;
- o que será construído no motor e o que será preparado externamente;
- duração e formato;
- estimativa de render;
- critérios de avaliação técnica e visual;
- entregáveis esperados.

**Não execute esses cinco experimentos nesta etapa.** Apresente a proposta para auditoria e aprovação de ChatGPT/usuário antes de iniciar a próxima fase.

## 6. Regras de rigor e direitos

- Links diretos e rastreáveis; nada de referências inventadas.
- Não invente timestamps, métricas, autoria, ferramentas ou técnicas que não conseguiu confirmar.
- Separe claramente: observado, inferido, hipótese e não verificável.
- Não deduza software específico apenas pela aparência; use “provável” e explique a evidência.
- Não baixe nem redistribua vídeos protegidos. Capturas limitadas para análise interna devem respeitar a plataforma e direitos aplicáveis.
- Para assets que venham a ser usados em experimentos, registre origem, licença, atribuição e restrições. Uma referência visual não concede direito de reutilizar seu material.
- Evite depender de assets sem licença clara.
- Preserve os relatórios e artefatos anteriores. Não reescreva nem altere pareceres da ChatGPT.

## 7. Entregáveis no GitHub

Crie uma pasta nova, sem misturar com Etapa 3/3B, por exemplo:

etapa-4-pesquisa-visual/

Entregáveis mínimos:
- README.md — escopo, metodologia, status e índice;
- CORPUS-50-REFERENCIAS.md — índice dos 50 vídeos e metadados;
- ANALISE-INDIVIDUAL-R01-R10.md até ANALISE-INDIVIDUAL-R41-R50.md — análises completas, em lotes de 10;
- SINTESE-TECNICAS-E-PADROES.md — síntese do corpus;
- MATRIZ-OPORTUNIDADES.md — 8–12 oportunidades priorizadas;
- PROPOSTA-5-EXPERIMENTOS.md — plano dos cinco experimentos;
- EVIDENCIAS/ — frames/capturas permitidos, com índice, timestamps e origem, quando disponíveis;
- LIMITACOES-E-ITENS-NAO-VERIFICADOS.md — links inacessíveis, limitações e lacunas.

Use nomes consistentes, links internos e IDs R01–R50. Não crie arquivos vazios só para cumprir a lista.

## 8. Critério de conclusão e limite da etapa

A etapa estará pronta para revisão quando:
- houver 50 referências individuais, sem duplicações;
- cada vídeo tiver análise própria e nível de acesso declarado;
- os timestamps e evidências sustentarem as observações;
- a síntese conectar padrões e técnicas às necessidades do motor;
- houver 8–12 oportunidades e cinco experimentos especificados;
- limitações e incertezas estiverem explícitas.

**Não amplie indefinidamente a pesquisa.** Se um link não puder ser analisado, substitua-o ou marque a limitação. Não transforme esta etapa em nova investigação geral de arquitetura, benchmarking de bibliotecas ou implementação. O objetivo é encerrar com um mapa visual confiável e cinco experimentos concretos.

## 9. Próxima revisão

Ao concluir:
1. publique todos os documentos e evidências no repositório;
2. atualize o README principal com o link da Etapa 4;
3. comente na Issue #1 informando que a Etapa 4 está pronta para auditoria;
4. informe o commit e os links dos entregáveis principais;
5. pare e aguarde a revisão independente.

ChatGPT fará a auditoria do corpus vídeo a vídeo, verificará a qualidade das análises e, **depois dessa revisão**, conduzirá uma segunda busca independente de até 50 referências adicionais para complementar o repertório. Não antecipe nem substitua essa segunda busca.

**Nenhuma implementação ou experimento de renderização está autorizado nesta etapa.**
