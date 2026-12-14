# Correção documental obrigatória — M104 antes do Lote M111–M130

O parecer independente do Lote 7 aprovou a pesquisa com uma ressalva bloqueante de rastreabilidade.

## Problema identificado

Em `etapa-4-pesquisa-visual/lote-07/M104/ANALISE-M104.md`, a Muse afirma que a cópia foi consultada e baixada do Archive.org em **2026-12-13**, mas registra que o item foi publicado em **2026-12-27**. A publicação aparece 14 dias depois do acesso/download alegado.

Não escolha uma explicação por suposição. Não apague a divergência.

## Trabalho permitido agora

1. Reabrir a origem declarada e recuperar metadados verificáveis do item (JSON/headers, datas de criação/modificação/publicação, identificadores e nome exato do arquivo).
2. Conferir se existe registro de acesso/download datado de 2026-12-13 e qual URL efetivamente forneceu os bytes.
3. Comparar tamanho e SHA-256 do arquivo analisado com a origem documentada, se houver evidência recuperável.
4. Determinar se a data de publicação está errada, se a origem foi outra, ou se a data de consulta/download foi registrada incorretamente — somente com evidência.
5. Corrigir M104, sua nota de inventário, registro de evidências e quaisquer sínteses que repitam a informação, preservando a trilha da correção.
6. Se não for possível comprovar a proveniência, declarar explicitamente **proveniência não confirmada**, retirar a afirmação de que o download veio daquele item em 2026-12-13 e manter a obra como análise visual de cópia local sem atribuir origem não provada.
7. Não substituir o arquivo nem a análise visual sem necessidade; esta tarefa é de rastreabilidade.

## Parada obrigatória

Publicar a correção e evidências na Issue #1 e parar para nova auditoria. **Não iniciar M111–M130 ainda.** Não iniciar M131+, M201–M250, C001–C150, implementação, protótipo ou experimento.

Após nova auditoria e liberação explícita do ChatGPT, o próximo lote será M111–M130 com a mesma composição 2A/7B/7C/4D e esforço proporcional.
