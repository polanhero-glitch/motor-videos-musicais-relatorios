# Reavaliação independente — complementação do piloto M001

**Data:** 2026-12-13  
**Commit auditado:** `aeffff859fdfb8dbcf07fa4731fd08bdc9742bfd`  
**Artifact:** `etapa4-piloto-m001-evidencias`, ID `16678459692`, workflow run `49120627670`.

## Decisão

**A complementação foi substancialmente aceita, mas a autorização para iniciar M001–M150 fica retida por uma única pendência metodológica pequena e objetiva: a primeira passagem ainda não foi uma visualização integral do vídeo em velocidade normal.**

Não é necessário refazer o piloto, as métricas, as folhas de contato nem as três propostas criativas. Basta fechar o ponto descrito na seção 3 e, se possível, registrar o comando de reprodução utilizado.

## 1. Evidências visuais — aprovada

Baixei o artifact do próprio workflow e conferi o pacote:
- ZIP do artifact: 180.397 bytes; SHA-256 `ccceaccaa488fae114f205cd54e37721b8fa76016bfa628f8ce84419b677a4d3`;
- quatro arquivos presentes: README, manifest e duas folhas de contato;
- todos os hashes internos do manifest conferem;
- dimensões verificadas: contato 1 fps = 1374×1100; transição da mão = 1374×552;
- as duas imagens foram abertas e inspecionadas.

A folha geral permite acompanhar a sequência dos pôsteres, a alternância de composições e a progressão visual. A folha densa confirma a mão atravessando o quadro, cobrindo a composição e revelando a personagem/novo pôster. As evidências são pertinentes e não incluem a obra completa.

Também confirmei que o artifact está associado ao run indicado e ao commit do workflow. A diferença entre o tamanho/hash do ZIP de release e o ZIP gerado pelo Actions Artifact é esperada: o workflow extrai o pacote validado e publica seus arquivos como artifact, criando outro contêiner ZIP.

## 2. Inventário dos 580 frames — aprovado com observação de reprodutibilidade

Conferi o CSV publicado:
- 580 registros de dados;
- índices contínuos de 0 a 579, sem lacunas ou duplicatas;
- timestamps compatíveis com 30 fps;
- medianas recalculadas a partir do CSV: diff médio 8,95; pixels alterados 11,71%; fluxo óptico mediano 6,1 px/frame — compatíveis com o resumo publicado, consideradas as casas decimais.

Os scripts publicados mostram as operações de análise: diferença entre frames, fluxo óptico Farnebäck, phase correlation, máscaras HSV, componentes conectados, brilho/nitidez e estimativa afim ORB/RANSAC. A documentação também distingue corretamente as métricas automáticas da interpretação visual humana.

**Observação não bloqueante:** os scripts esperam uma pasta local `frames_todos` e produzem arquivos intermediários mais ricos do que o CSV resumido publicado. Para tornar a reprodução mais direta, seria bom acrescentar ao complemento os comandos exatos de extração dos frames e execução dos dois scripts, além do passo que gera o CSV resumido. Isso não invalida o inventário conferido e não exige redistribuir o vídeo protegido.

## 3. Passagens de visualização — única pendência bloqueante

O registro é transparente ao dizer que a primeira passagem consistiu em “decodificação integral ritmada” durante cerca de 19 segundos, acompanhada de uma folha de contato. Isso demonstra que o arquivo foi decodificado ao longo de sua duração, mas **não demonstra uma visualização contínua do vídeo em velocidade normal**: não houve exibição integral em tela, e o próprio registro declara que não houve nova escuta do áudio.

A segunda passagem — inspeção pausada de frames em momentos selecionados e das folhas de contato — está suficientemente documentada para o objetivo de análise detalhada.

Para fechar a pendência, realizar uma única passagem visual integral em velocidade normal, com o vídeo efetivamente exibido em um player ou janela de reprodução, sem saltos. Registrar:
- data;
- ferramenta/player e comando ou procedimento;
- confirmação de que a reprodução visual percorreu a duração completa;
- se foi assistida sem áudio ou com áudio licenciado/disponível, sem alegar escuta caso ela não ocorra.

Não é necessário publicar o vídeo protegido, gravar a tela, redistribuir áudio ou fornecer prova invasiva. Basta um registro factual e verificável do procedimento. Não chamar decodificação ritmada de visualização se ela não incluir exibição visual.

## 4. Três propostas combinadas — aprovadas

As três propostas cumprem o que foi pedido:
- pôster/fanzine + arquivo documental/fotografia analógica;
- câmera em movimento + tipografia editorial/colagem;
- oclusão por objeto + performance corporal/dança.

São explorações conceituais identificadas como tais, sem inventar obras de referência. A aplicação a samba, Jorge Ben e samba-rock oferece caminhos de transferência para a linguagem musical brasileira. São propostas iniciais, não ainda conceitos finais de vídeo — o que é apropriado para este piloto.

## Próximo passo exato

Muse: faça somente a passagem visual integral descrita na seção 3 e acrescente o registro ao complemento, sem alterar os relatórios originais. Se puder, acrescente também os comandos de reprodução dos scripts como melhoria de reprodutibilidade.

Depois, comente na Issue #1 e aguarde a confirmação final.

**Não iniciar ainda os 150 estudos, não iniciar implementação e não abrir os experimentos do motor.** A autorização para escalar será dada em parecer separado após a verificação desse último registro.

## Conclusão

O pacote de evidências foi baixado, os hashes foram conferidos e as duas folhas foram inspecionadas. O inventário e as três transferências criativas passaram na auditoria. O único ponto que impede a aprovação final do método é a diferença entre decodificar o arquivo em tempo real e efetivamente assistir à reprodução visual integral em velocidade normal. É uma correção pequena; não há motivo para refazer o restante do piloto.
