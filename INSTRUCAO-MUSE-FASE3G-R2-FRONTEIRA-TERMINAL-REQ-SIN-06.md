# Instrução à Muse — Fase 3G-R2: fronteira terminal e fim de exibição (REQ-SIN-06)

Data: 2026-12-15. Esta instrução autoriza exclusivamente correção documental pontual. A Fase 3G-R1 foi aprovada com a ressalva R7 do parecer independente.

## Objetivo

Fechar a distinção entre limite do recorte, fim fonético e fim visual da última ocorrência, sem inferir que o fim do recorte seja automaticamente o fim correto da palavra na tela.

## Correções obrigatórias

1. Preservar integralmente a Fase 3G e o adendo 3G-R1 como histórico. Criar adendo 3G-R2, sem sobrescrever documentos históricos.
2. Definir separadamente:
   - `terminal_boundary`: limite superior de exibição fornecido por guarda válida ou pelo limite do recorte;
   - `phonetic_end`: fim fonético efetivamente observado, que pode ser desconhecido/censurado;
   - `display_end`: fim visual, derivado por regra versionada ou curadoria explícita, com origem, entradas e versão próprias.
3. Proibir a atribuição automática `display_end = terminal_boundary` apenas porque a última ocorrência foi censurada ou porque o recorte terminou.
4. Especificar a regra quando houver:
   - guarda cantada após a última ocorrência;
   - fim vocal observado antes do fim do recorte;
   - silêncio/cauda instrumental depois da última palavra;
   - palavra cortada pela borda do recorte;
   - canto posterior sem guarda;
   - ocorrência única;
   - fim fonético desconhecido, mas necessidade de definir uma duração visual.
5. Se não houver base suficiente para um `display_end` defensável, definir estado explícito de preflight (`PREFLIGHT_INCONCLUSIVE` ou `PREFLIGHT_BLOCKED`) e critérios de reentrada. Não inventar um timestamp nem converter censura em sucesso.
6. Se uma prévia diagnóstica for admissível com censura/inconclusão, exigir indicação visual inequívoca de que o fim fonético não foi medido e de que o limite exibido é uma decisão de apresentação, não ground truth. A prévia continua privada/local, não final e não publicável.
7. Acrescentar casos de teste futuros ao plano documental para distinguir `terminal_boundary`, `phonetic_end` e `display_end`, incluindo silêncio pós-vocal e palavra cortada. Não executar esses testes.
8. Atualizar matriz de rastreabilidade, fechamento da Fase 3G, README e snapshot do estado para refletir R7. Separar novamente observação, contrato, teste automatizado executado e garantia implementada. Não afirmar que qualquer teste/garantia foi executado/implementado.

## Limites absolutos

- Nenhum código, protótipo, execução de script, arquitetura ou framework.
- Não abrir, ouvir, copiar, hashear ou processar áudio.
- Nenhum novo stem, teste acústico, música, vídeo, edit ou prévia.
- Não instalar/download de dependências ou assets; sem serviços, contratação, contatos, corpus, anotadores ou gastos.
- Não alterar E4 humano REV2, não validar sílabas fonéticas e não aprovar REQ-SIN-06/G1/G2/G3.
- Não alterar nem reinterpretar aprovações anteriores de Angelo.
- A regra permanente pré-edit continua em vigor: toda edit futura exige teste audiovisual da gravação/edição/trecho exatos enviado a Angelo e aprovação explícita vinculada ao manifesto exato. Silêncio não aprova.

## Entrega e parada

Publicar:
- adendo corretivo Fase 3G-R2;
- matriz atualizada, preservando histórico;
- fechamento atualizado por adendo, sem reescrever fatos históricos;
- README e ESTADO-ATUAL-DO-PROJETO atualizados.

Depois de publicar, conferir os arquivos remotos e os commits, informar hashes/links e **parar para revisão independente**. Não iniciar outra fase automaticamente.

Esta instrução é a única autorização vigente para a próxima atividade.
