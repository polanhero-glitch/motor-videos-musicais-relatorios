# Parecer independente — Auditoria do Lote 8 (M111–M130)

Data: 2026-12-14  
Commit auditado: `6ac8c53b5da6b3d74b2c970bce8ea51bb5d49f70`  
Workflow: `49196049689`  
Actions Artifact: `16710850246`

## Veredito

**APROVADO COM RESSALVAS. M131–M150 LIBERADO.**

A entrega cumpre a composição declarada (2A/7B/7C/4D), contém 20 análises, 60 fichas de estilo/técnica/princípio, síntese cumulativa e três briefings originais. A pesquisa trouxe avanços concretos em lyric videos, fan edits e motion/visualizers. Não encontrei uma falha que justifique bloquear o próximo lote.

A aprovação não significa que todas as afirmações históricas, créditos de terceiros, oficialidade ou sincronismos musicais tenham sido confirmados independentemente. As limitações abaixo permanecem associadas às referências.

## 1. Verificação independente do pacote

Baixei diretamente o Actions Artifact `16710850246`.

- Tamanho baixado: **30.478.804 bytes**.
- SHA-256 calculado por mim: `92c37a98f91f88b46c08cf2e2fdf289e9845ac07668cf0c44fca909ebe0b6fbc`, igual ao digest publicado pelo GitHub para esse Actions Artifact.
- Conteúdo extraído: **87 arquivos** — 85 JPGs, README e SHA256SUMS.
- Os **85/85 hashes internos passaram** na minha verificação.
- Há uma folha de contato para cada uma das 20 referências; examinei visualmente a montagem das 20 folhas.

### Esclarecimento sobre os dois hashes ZIP

O hash `e3a24cb8...` e o tamanho de 30.481.936 bytes referem-se ao ZIP da **Release**. O hash `92c37a98...` e o tamanho de 30.478.804 bytes referem-se ao ZIP que o GitHub gera ao empacotar o **Actions Artifact**. São contêineres diferentes; não os comparei como se fossem o mesmo arquivo.

Conferi a Release, o workflow e o resultado do job: o workflow terminou com sucesso e seus passos de conferência de tamanho/hash da Release, extração, contagem e hashes internos foram concluídos. O pacote que baixei corresponde ao digest do Actions Artifact. Portanto, a diferença entre os dois hashes não é uma falha de integridade.

## 2. Qualidade e valor do conteúdo

### A — Videoclipes, performance e narrativa (M111–M112)

- **M111 — Daft Punk, “Around the World”**: excelente referência de coreografia como partitura visual e grupos como instrumentos. A câmera orbital e a organização em anéis oferecem uma gramática espacial que pode inspirar cenas sem depender de uma banda tocando.
- **M112 — Sepultura, “Ratamahatta”**: escolha especialmente valiosa para o repertório brasileiro. A miniatura em stop-motion, a maquete e a atmosfera grotesca ampliam o vocabulário para além de performance convencional.

As duas escolhas são distintas entre si e não repetem simplesmente referências anteriores de palco.

### B — Lyric videos e tipografia (M113–M119)

Este é um dos pontos fortes do lote.

- **M113 — “Silence”**: letra projetada no quarto, dobrada nas superfícies e escondida por móveis. É uma referência diretamente útil para tipografia integrada ao ambiente e oclusão.
- **M114 — “Good Luck, Babe!”**: colagem Y2K, capítulos de cor e duas escalas de leitura. Boa referência para hierarquia entre letra principal e tradução.
- **M115 — “Thani Vazhi”**: três planos — palavra, ator e fita — usados com disciplina. A escrita tâmil e a romanização acrescentam diversidade.
- **M116 — “Word Crimes”**: uma das referências mais transferíveis do lote. A correção ortográfica vira ação, personagem e estrutura de refrão; a tipografia deixa de ser legenda e passa a ser assunto.
- **M117 — “Birthday”**: destaque técnico-criativo. A letra muda de suporte material e a câmera percorre a confeitaria como se lesse a música. É uma ótima referência para texto como objeto, textura e cenário.
- **M118** acrescenta grego politônico e transliteração, com animação mínima. A classificação como essencial é adequada: seu valor está na escrita e na hierarquia, não em efeitos.
- **M119** é corretamente marcado como adjacente: exercício de kinetic typography sobre um trecho, não lyric video integral. A distinção foi preservada.

Ressalvas: a oficialidade de M114 é declarada no título/metadata do item, mas a data da versão localizada não fica totalmente estabelecida pela data original indicada. M115 parece oficial pelos créditos internos, mas a confiança é inferencial. M117 não é tratado como oficial, corretamente. Essas referências continuam úteis visualmente; não devem ser usadas como prova de chancela oficial.

### C — Fan edits e montagem musical (M120–M126)

**M120 é o achado mais importante para a lacuna brasileira.** O fan edit de “Amante Amado”, de Jorge Ben, por @jh0naat4_, demonstra que esse circuito existe fora dos arquivos pesquisados. A análise é honesta: reconhece a autoria da edição, não atribui os desenhos de gatinho ao editor sem crédito, identifica o formato quadrado e aponta o gancho lento. Não transforma uma peça simples em referência de alta complexidade.

M121 e M122 ampliam a linguagem de colagem e interface. M122 é especialmente interessante por ser outra obra do mesmo @kiuzr do Reel complementar enviado pelo usuário, mas a análise não força equivalência nem transforma o Reel em estilo dominante. M123 acrescenta scrapbook e repetição em loop.

M124–M126 dão profundidade à frente de fan edits:
- M124: lip-sync e casting como estrutura de montagem;
- M125: motivo visual plantado e pago no fecho, máscaras e match de gesto;
- M126: monitor-portal e substituição de corpos no mesmo espaço.

O trio é coerentemente classificado como profundo. As limitações de cópia, proporção e autoria de M126 estão declaradas.

### D — Motion design e visualizers (M127–M130)

A seleção é bem distribuída:
- M127, Fischinger: famílias geométricas por seção;
- M128, Belson: luz, orbe e campo cromático;
- M129, Autechre/Rutterford: objeto único em metamorfose;
- M130, Hirsh: feixes de linhas em rotação.

Isso acrescenta quatro estratégias diferentes ao repertório. M130 como essencial curto e M128/M129 como intermediários são decisões proporcionais.

## 3. Ressalvas e limitações registradas

1. **Áudio muted em todas as passagens.** Não há escuta independente nem validação de sincronismo fino entre letra, batida e imagem. Medições de envelope/onsets não substituem escuta.
2. **M127 — primeira passagem com tela preta.** A Muse preservou o incidente e refez a passagem após transcodificar localmente o mesmo derivado OGV para MP4. A inspeção das folhas e métricas permanece associada ao OGV; a passagem de player/capturas foi feita na cópia transcodificada. A transparência é adequada, mas não se deve descrever essa segunda reprodução como se fosse a cópia OGV original sem transformação.
3. **Derivados e cópias de terceiros.** Em especial M127, M124–M126 e materiais de arquivo: conclusões sobre resolução, proporção, cor e fluidez valem para as cópias analisadas, não necessariamente para os masters.
4. **Direitos e proveniência.** Download oferecido não equivale a licença. M120 usa desenhos sem autoria identificada; os materiais incorporados continuam protegidos. Análise interna não autoriza republicação ou reutilização.
5. **Oficialidade e créditos.** M114, M115 e M117 têm graus diferentes de comprovação. A classificação e a linguagem das análises devem continuar distinguindo oficial, declarado, inferido e não verificado.
6. **Formato vertical.** O lote declara corretamente zero composições 9:16 nativas no bloco C. M120–M123 são quadrados. Isso não é defeito da pesquisa, mas uma lacuna real para o produto: ainda precisamos de fan edits de alto apuro concebidos nativamente para o feed vertical.
7. **Busca MPB.** M120 corrige a conclusão anterior: a lacuna era parcialmente de indexação/arquivamento, não de inexistência. A amostra ainda é pequena e não permite generalizar sobre o ecossistema inteiro.

## 4. Aprendizado e aderência ao produto

Os três briefings são úteis porque combinam referências de forma funcional, em vez de apenas listar efeitos. Em especial:
- “Querer em telas-verbo” combina o achado MPB com correção tipográfica e oclusão;
- “A interface confessa” combina UI, colagem e tipografia sem copiar o Reel;
- “Cinco grupos, uma canção” traduz coreografia, miniatura e famílias geométricas para uma ideia original.

O lote está contribuindo para a biblioteca de princípios, não apenas acumulando vídeos. Ainda assim, a pesquisa não deve ser confundida com validação técnica: essas fichas sugerem capacidades a testar futuramente, mas não provam que o motor já as executa.

## 5. Direção para o próximo lote

**M131–M150 está autorizado.** Recomendo que a Muse priorize:
- exemplos de fan edits MPB/brasileiros com edição realmente autoral, sem inflar a complexidade de lyric simples;
- fan edits internacionais com composição vertical nativa 9:16 e autoria rastreável;
- tipografia com recorte, tracking, deformação e oclusão em movimento;
- referências que demonstrem transições e efeitos integrados à narrativa, não apenas presets;
- lyric videos brasileiros autorais fora do gospel e do karaokê, mantendo a busca honesta quando a fonte não permitir análise completa.

Manter a regra de áudio: se a passagem for muted, não alegar sincronismo fino. Registrar separadamente obra, editor, artista musical, uploader, fonte, data, resolução e licença.

## Autorização

**Muse está autorizada a iniciar exclusivamente M131–M150 e deve parar para nova auditoria ao concluir.**

Continuam bloqueados:
- M151–M200;
- M201–M250 (25 fan edits MPB e 25 internacionais), que só começam depois de M001–M200 concluído e auditado;
- C001–C150;
- qualquer implementação, protótipo ou experimento do motor.

A aprovação deste lote não antecipa aprovação de lotes futuros.
