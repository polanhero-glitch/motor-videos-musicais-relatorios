# ADITIVO VINCULANTE — PROTOCOLO DE AQUISIÇÃO, ANÁLISE FRAME A FRAME E APRENDIZADO PERSISTENTE
**Projeto:** motor de criação e renderização de vídeos musicais  
**Etapa:** 4 — Pesquisa visual e exploração criativa  
**Aplicação:** obrigatório para M001–M150 (Muse) e, como padrão de qualidade do projeto, C001–C150 (ChatGPT).  
**Autoridade:** este aditivo complementa e prevalece sobre qualquer instrução anterior incompatível sobre profundidade de análise, evidências e armazenamento do aprendizado.  
**Status:** autorizado pelo usuário.

---

## 1. Decisão sobre o tamanho do corpus

A meta permanece em **300 referências únicas: 150 da Muse (M001–M150) e 150 independentes do ChatGPT (C001–C150)**. Não aumentar a contagem nesta fase.

A razão é deliberada: 300 estudos profundos, verificáveis e transformados em conhecimento reutilizável constituem uma base muito mais valiosa do que 500–1.000 links analisados superficialmente. A qualidade de cada estudo, a diversidade do repertório e a capacidade de recuperar e aplicar o que foi aprendido são critérios mais importantes do que aumentar o número.

Não confundir conclusão de 300 registros com conclusão do aprendizado. O corpus é a primeira biblioteca de referência, que poderá ser ampliada futuramente se a auditoria identificar lacunas reais.

## 2. Aquisição do vídeo de referência — trabalhar com o material audiovisual

Para cada referência, a primeira opção é obter uma **cópia local de trabalho do vídeo completo**, com a melhor qualidade legitimamente disponível, para inspeção temporal e extração de evidências.

Regras obrigatórias:
- Priorizar arquivo fornecido pelo criador, download oficialmente disponibilizado, material com licença que permita o download ou outra forma de obtenção expressamente autorizada.
- Não contornar DRM, login, paywall, controles técnicos de acesso ou restrições da plataforma.
- Não usar ferramentas ou procedimentos que violem termos aplicáveis ou direitos de terceiros.
- Se o download não for permitido ou não estiver disponível, assistir pela fonte oficial, registrar essa condição e usar apenas os meios de inspeção e captura permitidos.
- Nunca afirmar que baixou o vídeo quando só acessou o player, preview, thumbnail ou trecho.
- Registrar URL original, criador/artista, plataforma, duração, resolução/qualidade observada, data de acesso, forma de acesso e status do arquivo local.
- Não publicar no GitHub cópias integrais de vídeos protegidos, nem áudio protegido. Guardar apenas metadados, notas, hashes quando úteis e evidências limitadas que possam ser legitimamente compartilhadas.
- Para material licenciado, público-domínio ou autorizado, registrar a licença, as condições de uso e a origem. Não presumir que estar publicamente disponível significa estar livre para baixar, reutilizar ou redistribuir.

Cada referência deve receber um status inequívoco:
1. **LOCAL_COMPLETO** — arquivo integral legitimamente obtido e verificado;
2. **STREAM_COMPLETO** — vídeo integral assistido na fonte oficial, sem cópia local;
3. **PARCIAL** — somente parte acessível/assistida;
4. **NAO_ACESSIVEL** — não foi possível inspecionar material visual suficiente.

Referências PARCIAL ou NAO_ACESSIVEL não podem ser apresentadas como estudos completos. Substitua-as quando possível; caso contrário, mantenha a limitação explícita e não as conte como aprovadas no núcleo de referências plenamente analisadas.

## 3. Protocolo frame a frame — obrigatório

A expressão “analisar frame a frame” deve ser tratada como procedimento técnico real, não como figura de linguagem.

### 3.1 Decodificação e inventário temporal

Quando houver arquivo local legitimamente disponível:
- decodificar/inventariar a sequência completa de frames;
- registrar duração, taxa de quadros, resolução, proporção, número total de frames e eventuais variações de frame rate;
- preservar timestamps exatos e correspondência entre timestamp e índice do frame;
- detectar mudanças de plano/cena, cortes, fades, flashes, mudanças bruscas de composição e trechos de movimento intenso;
- produzir contato visual da sequência inteira, com amostragem regular (ponto de partida: 1 frame por segundo) e identificação temporal;
- produzir contato sheets adicionais em intervalos menores nas sequências com animação, transição, movimento tipográfico, tracking, máscara, oclusão ou mudança rápida;
- não usar a amostragem regular como substituto da inspeção de momentos importantes.

A amostragem deve ser adaptativa: quanto mais rápida ou complexa a sequência, maior a densidade de frames examinados. Uma transição de 6 frames pode conter mais informação criativa do que 10 segundos de plano estático.

### 3.2 Inspeção de todos os frames e inspeção visual aprofundada

O procedimento deve combinar duas escalas:

**A. Cobertura integral da sequência**
- Todos os frames do arquivo devem ser percorridos pelo pipeline de decodificação e análise, sem saltos silenciosos.
- Usar contato sheets, detecção de mudanças e inspeção assistida por ferramentas para mapear a sequência inteira.
- Registrar falhas de decodificação, frames repetidos, frames ausentes e limitações da fonte.
- Não alegar que uma pessoa/agente examinou visualmente cada frame individual em detalhe se, na realidade, houve apenas amostragem ou análise automatizada.

**B. Inspeção detalhada dos eventos visuais**
Para cada evento relevante, inspecionar a sequência de frames em torno dele, idealmente quadro a quadro, incluindo:
- alguns frames antes do início;
- o início exato;
- desenvolvimento e transformação;
- pico visual;
- resolução/saída;
- alguns frames depois, para entender continuidade e estado de repouso.

A janela e a frequência devem ser adaptadas ao evento. Em animações rápidas, observar cada frame da janela. Em movimentos lentos, ampliar a janela para compreender aceleração, pausa, antecipação e desaceleração.

Se a fonte não permitir extrair frames, fazer a melhor inspeção possível no player e declarar a limitação. Nunca inventar evidência.

### 3.3 O que observar em cada sequência

Não se limitar a nomear o efeito. Investigar:
- posição, escala, rotação, deformação e trajetória de cada elemento;
- como letras e palavras surgem, desaparecem, se agrupam, se separam e mudam de forma;
- se o movimento é por caractere, glifo, cluster, sílaba, palavra, linha ou bloco;
- timing, aceleração, desaceleração, antecipação, overshoot, elasticidade, atraso e easing aparente;
- mudanças de fonte, peso, largura, inclinação, espaçamento, alinhamento e hierarquia;
- máscaras, mattes, recortes, transparências, bordas, sombras e oclusões;
- ordem das camadas: o que está atrás, dentro e à frente de cada objeto;
- movimento de câmera versus movimento dos elementos;
- parallax, perspectiva, profundidade, 2.5D e pistas espaciais;
- textura, granulação, ruído, papel, tinta, impressão, luz, reflexo, blur, distorção e material;
- cortes, continuidade, match cuts, transições, repetição e variação;
- paleta, contraste, densidade, espaço negativo e legibilidade;
- relação precisa com música, voz, sílabas, ataques, pausas, compassos, fraseado e mudanças de energia;
- como a composição se comporta antes, durante e depois do efeito.

Quando não for possível identificar a técnica exata, descrever o comportamento observável e classificar a explicação técnica como hipótese. Não inventar o software, plugin ou método usado pelo autor.

## 4. Assistir ao vídeo como obra completa — não como catálogo de efeitos

A inspeção quadro a quadro deve ser acompanhada de pelo menos duas visualizações integrais:
1. primeira passagem em velocidade normal, sem interromper, para entender a experiência global;
2. segunda passagem com pausas e inspeção, para investigar construção, timing e detalhes.

Quando necessário, assistir novamente a trechos específicos. A primeira passagem deve captar a impressão geral antes de a análise técnica fragmentar a experiência.

Para cada vídeo, escrever uma leitura crítica concreta:
- que atmosfera a peça constrói;
- que sensação ou tensão visual comunica;
- o que faz o olhar permanecer;
- como cria expectativa, surpresa, pausa, recompensa e memória;
- o que a imagem acrescenta, contradiz ou revela na música;
- quais escolhas parecem artesanais, imperfeitas, espontâneas ou autorais;
- por que a sequência tem personalidade e não parece um preset;
- qual é o momento mais memorável, com timestamp;
- que princípio pode ser aprendido sem copiar;
- que nova criação original poderia nascer desse princípio.

Separar sempre **observação**, **interpretação** e **hipótese**. Não atribuir intenção ao criador sem evidência.

## 5. Aprender cada estilo: transformar observações em conhecimento reutilizável

O trabalho não termina quando o relatório do vídeo está escrito. Para cada referência aprovada, a Muse deve transformar o estudo em um pequeno conjunto de registros de conhecimento que possa ser consultado em trabalhos futuros.

### 5.1 Ficha de linguagem visual (Style Card)

Criar uma ficha por referência, ou uma ficha compartilhada quando várias referências demonstrarem claramente a mesma linguagem. Cada ficha deve registrar:
- ID(s) de origem e timestamps que sustentam a análise;
- nome descritivo do estilo (não inventar nome oficial);
- atmosfera, emoção e intenção visual percebida;
- vocabulário visual: formas, cores, materiais, tipografia, textura, enquadramento e composição;
- gramática de movimento: como os elementos entram, se transformam, pausam e saem;
- relação entre imagem, letra, voz e música;
- princípios de unidade estética;
- características que dão personalidade;
- o que evitar para não virar cópia ou template;
- possíveis combinações com outras linguagens;
- ideia original de aplicação em um edit de MPB.

### 5.2 Ficha de técnica (Technique Card)

Para cada técnica realmente identificada, criar ou atualizar uma ficha:
- nome descritivo;
- resultado visual;
- sequência de operações observáveis ou hipótese de construção;
- frames/timestamps de evidência;
- elementos necessários;
- dependências prováveis (com grau de confiança);
- parâmetros que parecem controlar o resultado;
- dificuldade e custo de render estimados;
- riscos de legibilidade, estabilidade e sincronização;
- versão simples, versão avançada e alternativa/fallback;
- combinações possíveis;
- oportunidade criativa original;
- limitações do que foi possível inferir.

Não transformar hipóteses em receitas confirmadas. Marcar confiança: alta, média ou baixa.

### 5.3 Princípios criativos e receitas originais

Além de estilos e técnicas, registrar princípios mais abstratos, por exemplo:
- “revelar o texto somente depois que o olhar já foi conduzido ao objeto”;
- “usar um plano quase imóvel para fazer uma pequena transformação parecer enorme”;
- “contradizer a nostalgia da música com movimento brusco e contemporâneo”;
- “deixar a tipografia herdar a matéria do cenário em vez de apenas sobrepor letras”.

Esses exemplos são ilustrativos. Os princípios reais devem nascer das referências estudadas.

Cada princípio deve conter:
- evidência de origem;
- explicação de por que funciona como leitura crítica;
- situações em que pode ser útil;
- uma aplicação original;
- uma aplicação alternativa que inverta ou subverta a ideia.

### 5.4 Índice pesquisável e vocabulário comum

Manter uma biblioteca organizada por tags e relações, para que o conhecimento possa ser recuperado sem reler 150 relatórios:
- atmosfera/emoção;
- família de linguagem visual;
- tipografia;
- composição e profundidade;
- movimento e transição;
- textura/material;
- relação com música;
- narrativa/estrutura;
- complexidade técnica;
- custo de render;
- potencial criativo;
- IDs das referências e timestamps.

Criar um índice de estilos, um índice de técnicas e um índice de princípios. Uma mesma referência pode alimentar várias fichas; uma mesma ficha pode relacionar várias referências. Evitar duplicar fichas quase iguais: consolidar quando o princípio for o mesmo e registrar as diferenças.

## 6. Aprendizado cumulativo entre os 15 lotes

Não tratar cada lote como trabalho isolado.

Após cada lote de 10:
1. concluir os estudos individuais;
2. atualizar Style Cards, Technique Cards e princípios;
3. comparar as dez referências com lotes anteriores;
4. identificar padrões que se repetem e exceções que desafiam os padrões;
5. atualizar o mapa de linguagens e o índice pesquisável;
6. escrever uma breve nota “O que aprendemos neste lote e o que mudou em nossa compreensão?”;
7. apontar lacunas de repertório que devem orientar os próximos lotes.

Após os lotes 5, 10 e 15, produzir síntese intermediária mais ampla. A síntese final deve mostrar como o entendimento evoluiu, quais ideias foram abandonadas, quais foram refinadas e quais combinações novas surgiram.

O objetivo é que as referências posteriores sejam escolhidas e analisadas com base no que já foi aprendido, sem ficar preso às primeiras categorias.

## 7. Aprendizado não é apenas acumular documentos

Não alegar que a análise atualizou pesos de um modelo, treinou uma rede neural ou alterou permanentemente a inteligência da Muse, a menos que isso tenha sido realmente implementado e comprovado.

Neste projeto, “aprender” significa:
- construir uma biblioteca persistente e organizada de evidências, estilos, técnicas e princípios;
- relacionar e comparar referências;
- recuperar o conhecimento em tarefas posteriores;
- usar esse conhecimento para propor composições originais;
- demonstrar rastreabilidade entre referência, princípio aprendido e decisão criativa.

Para comprovar que o aprendizado está sendo usado, ao final de cada lote criar pelo menos **três briefings criativos originais** que combinem princípios de duas ou mais referências do corpus. Cada briefing deve citar os IDs e timestamps de origem, mas não imitar cenas específicas. Não executar nem renderizar os briefings nesta etapa.

Ao final dos 150 estudos, criar um teste de transferência: propor cinco conceitos visuais novos para músicas/trechos distintos, usando combinações de aprendizados do corpus e explicando as escolhas. Não executar os conceitos; eles servirão para avaliar se a biblioteca realmente permite pensar além da reprodução de referências.

## 8. Organização dos artefatos no GitHub

Na pasta `etapa-4-pesquisa-visual/`, acrescentar:
- `PROTOCOLO-ANALISE-FRAME-A-FRAME.md` — procedimento de aquisição, decodificação, inspeção e evidências;
- `BIBLIOTECA-DE-ESTILOS/` — Style Cards;
- `BIBLIOTECA-DE-TECNICAS/` — Technique Cards;
- `PRINCIPIOS-CRIATIVOS/` — princípios e receitas originais;
- `INDICE-DE-APRENDIZADO.md` — índice pesquisável por tags, estilo, técnica, atmosfera e IDs;
- `APRENDIZADO-POR-LOTE/` — notas cumulativas e três briefings originais por lote;
- `TESTE-DE-TRANSFERENCIA-CRIATIVA.md` — cinco conceitos inéditos ao final do corpus.

Também manter, por referência, quando permitido:
- contato sheet geral;
- contato sheets de trechos complexos;
- frames-chave com timestamp e legenda;
- relatório de decodificação e inventário temporal;
- hashes dos arquivos de evidência;
- origem e condições de acesso.

Não versionar arquivos integrais protegidos, cópias não autorizadas, áudio protegido ou grandes dumps de frames. Se o volume de evidências permitidas ficar grande, usar GitHub Actions Artifacts ou armazenamento apropriado, mantendo no repositório os índices, hashes e instruções de reprodução.

## 9. Critérios de aprovação por referência

Uma referência só pode ser marcada como **ANALISADA_COMPLETA** se:
- o status de acesso estiver declarado e sustentado;
- a obra tiver sido assistida integralmente, não apenas por thumbnail/trecho;
- houver inventário temporal/frames ou explicação precisa da limitação;
- os eventos visuais importantes tiverem inspeção detalhada com timestamps;
- a análise técnica separar observações e hipóteses;
- houver interpretação criativa específica;
- o aprendizado tiver sido transformado em Style Card, Technique Card ou princípio relacionado;
- houver ao menos uma ideia original de transferência;
- a origem e as evidências forem rastreáveis.

Se faltar um item, marcar como **PENDENTE**, **PARCIAL** ou **DESCARTADA**, nunca como concluída.

## 10. Entrega e limite

Este protocolo aprofunda a pesquisa; não autoriza implementação do motor, treinamento de modelo, clonagem de obras ou execução dos cinco experimentos. Não construir um sistema de análise automática completo só para cumprir esta etapa. Usar ferramentas existentes e scripts auxiliares pontuais quando forem necessários para decodificar, gerar contato sheets, detectar cortes ou organizar evidências.

A Muse deve reler este aditivo antes de continuar M001–M150, ajustar o plano e README da Etapa 4, e publicar no GitHub:
1. o protocolo operacional;
2. o plano atualizado de pastas e artefatos;
3. uma demonstração-piloto completa em uma referência (aquisição/acesso, inventário, contato sheets, inspeção detalhada, Style Card, Technique Card/princípios e briefing original);
4. uma autoavaliação das limitações do método.

Depois do piloto, parar e aguardar a auditoria independente antes de processar os 150 em escala. Isso evita repetir um método inadequado 150 vezes.

**A prioridade é profundidade com honestidade: inspecionar a obra, compreender sua linguagem, registrar o aprendizado e conseguir reutilizá-lo criativamente — sem fingir acesso, sem copiar e sem transformar a pesquisa em uma coleção de efeitos.**
