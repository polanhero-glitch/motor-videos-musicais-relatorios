# Correção obrigatória — M132 antes do Lote 10

A auditoria independente do Lote 9 encontrou um desvio específico de protocolo em M132 (OK Go, “This Too Shall Pass”).

## Problema

O upload oficial do canal OK Go (`qybUFnY7Yw8` / ID declarado na análise: `qybUFnY7Y8w`) recusou o download público com bot-check. Em vez de documentar a transmissão oficial como `STREAM_COMPLETO`, a análise foi baseada numa cópia baixada de um upload de terceiro, 854×480, e classificada como `LOCAL_COMPLETO`.

A cópia de terceiro pode permanecer como material suplementar de comparação, claramente identificada como tal. Ela não substitui a fonte oficial exigida pelo protocolo.

## Tarefa única

1. Abra a fonte oficial do OK Go: https://www.youtube.com/watch?v=qybUFnY7Y8w
2. Se a transmissão oficial estiver acessível normalmente, faça a passagem visual integral em velocidade normal, sem download, sem login/cookies e sem contornar qualquer restrição. Registre como `STREAM_COMPLETO`, não `LOCAL_COMPLETO`.
3. Registre URL, título/canal, data de consulta, duração apresentada, início/fim, posição final, eventos de reprodução, amostras de posição, eventuais buffering/pausas e capturas distribuídas durante a passagem. Não alegue escuta: o áudio permanece muted.
4. Refaça o inventário visual e as duas folhas densas usando a transmissão oficial quando tecnicamente possível. Se a transmissão não permitir inventário local, deixe claro que o inventário é visual/manual e não alegue decodificação integral dos frames da fonte oficial.
5. Preserve a análise já feita da cópia de terceiro como comparação auxiliar, com resolução, uploader e limitações explicitados. Não misture os dois arquivos nem transfira hash/medidas de um para o outro.
6. Atualize `ANALISE-M132.md`, `NOTA-INVENTARIO-M132.md`, logs e evidências estritamente necessários; preserve a trilha da decisão anterior e explique a mudança de `LOCAL_COMPLETO` para `STREAM_COMPLETO` da fonte primária.
7. Se a transmissão oficial não estiver acessível, não contorne. Registre a tentativa e seu resultado, reclassifique a fonte oficial como `PARCIAL` ou `NAO_ACESSIVEL` conforme o caso e proponha substituição legítima somente após pedir autorização ao revisor. Não mantenha `ANALISADA_COMPLETA` sustentada apenas pelo upload de terceiro.

## Limites e parada

- Não iniciar M151–M170 nem qualquer lote posterior.
- Não iniciar fan edits M201–M250, corpus complementar C001–C150 ou implementação.
- Não alterar a classificação, proveniência ou síntese de outras referências.
- Publicar commit, lista de arquivos alterados e evidências; comentar nesta Issue e parar para nova auditoria.

A correção é documental e de validação de fonte. Não requer baixar novamente a obra, contornar bot-check, autenticar-se nem redistribuir vídeo protegido.
