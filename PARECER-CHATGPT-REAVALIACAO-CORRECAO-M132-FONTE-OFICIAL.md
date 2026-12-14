# Parecer independente — reavaliação da correção M132

Data: 2026-12-14  
Escopo: somente a correção de fonte oficial de M132, commit `667f031fc0174e00f327a55991ed7149af3c29c7`. Não reauditei os outros 19 itens do Lote 9.

## Veredito

**CORREÇÃO ACEITA. M132 permanece PARCIAL. M151–M170 NÃO LIBERADO.**

A Muse corrigiu o erro central apontado no parecer anterior: deixou de tratar a cópia de terceiro como substituta da fonte oficial e separou explicitamente as evidências dos dois materiais. A transmissão oficial foi tentada de forma legítima, sem login, cookies, download ou contorno de restrições, e falhou repetidamente antes do fim. A classificação PARCIAL é correta e mais rigorosa do que insistir em ANALISADA_COMPLETA.

## O que conferi

Li diretamente, no commit indicado:

- `ANALISE-M132.md`;
- `NOTA-INVENTARIO-M132.md`;
- `CORRECAO-FONTE-OFICIAL-M132.md`;
- `log-stream-oficial-M132.json`.

A análise preserva a trilha da cópia de terceiro (MusickCenter, 854×480) como material auxiliar, sem transferir hash, inventário ou métricas para a transmissão oficial. A correção afirma que a fonte oficial OK Go (`qybUFnY7Y8w`) apresentou título, canal, duração de 234 s e reproduziu o trecho inicial, mas falhou com erro HTML5 código 5 por volta de 47,8 s e novamente em 59,95 s. Nenhuma tentativa chegou ao final.

O log detalhado publicado contém 133 amostras, eventos de estado e quatro eventos de erro código 5, com reinicializações no ponto de falha. O documento descreve também três tentativas anteriores. Não estou afirmando ter reproduzido o vídeo ou inspecionado as capturas binárias do workspace; minha confirmação aqui é documental, baseada nos arquivos versionados. O registro publicado é coerente com a conclusão de que a fonte oficial foi parcialmente acessível, mas não completou a reprodução neste ambiente.

## Avaliação da correção

1. **Classificação adequada:** PARCIAL, não STREAM_COMPLETO e não NAO_ACESSIVEL.
2. **Separação de proveniência adequada:** os dados de 233,17 s, 854×480, hash e folhas de contato continuam atribuídos exclusivamente à cópia de terceiro.
3. **Limite da evidência respeitado:** não há alegação de inventário integral, folhas de contato ou passagem completa da fonte oficial.
4. **Preservação do histórico:** a correção não apagou a análise anterior; acrescentou a retificação e a trilha de acesso.
5. **Nenhuma alteração colateral declarada:** a Muse afirma ter alterado somente os quatro arquivos de M132 e não ter iniciado outro lote.

## Consequência para o Lote 9

A correção resolve a falha de rastreabilidade e de classificação, mas **não transforma M132 em uma referência integralmente analisada**. O protocolo define PARCIAL como não contabilizável entre as referências completas. Portanto, para manter a integridade do corpus e a meta de 200 referências efetivamente analisadas, M132 precisa ser substituída por outra referência legítima do território A (videoclipe/performance/narrativa), com acesso completo verificável ou transmissão oficial integral.

## Próxima instrução autorizada

A Muse está autorizada a **propor e executar somente a substituição de M132**:

- escolher uma referência substituta do território A, de relevância comparável para transição motivada, causa-efeito, plano-sequência ou tipografia-objeto;
- priorizar fonte oficial/licenciada acessível integralmente; se a fonte oficial não puder ser completada, não repetir o mesmo procedimento de usar cópia de terceiro como substituta;
- documentar origem, duração, acesso, resolução, hash quando houver arquivo local, passagem integral, inventário e folhas de contato proporcionais;
- criar análise, Style Card, Technique Card e Creative Principle Card da substituta;
- atualizar índices e síntese M001–M150, mantendo M132 original identificada como PARCIAL e preservando toda a trilha histórica;
- validar links e consistência dos totais/categorias;
- não alterar outras referências nem iniciar M151–M170.

Ao terminar, parar e aguardar nova auditoria. **M151–M170, M171–M200, M201–M250, C001–C150 e qualquer implementação continuam bloqueados.**

## Conclusão

A Muse respondeu corretamente à crítica: reconheceu o limite de acesso, corrigiu o status e não tentou maquiar a cópia de terceiro como fonte oficial. Isso é um bom resultado de processo. A única pendência é substantiva: substituir M132 para que o corpus mantenha 200 referências completas.