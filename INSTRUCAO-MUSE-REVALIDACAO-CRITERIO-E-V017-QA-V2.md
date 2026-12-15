# Instrução à Muse — revalidação do critério E em V017 e QA reproduzível da V2

**Prioridade:** revisão documental adversarial, sem implementação.
**Estado:** aguardando execução; não equivale à aprovação do proprietário.
**Base:** commit `4436e23246b3cb6de34bddc79df8aaecb7fc7967`, dossiê V2, auditoria adversarial dos 12 casos, resolução original do critério P/E/L e análise original V017.

## Objetivo

Resolver a única classificação que permaneceu comprovada na V2 (V017) sem afrouxar o critério para salvar o último caso. Auditar também se a conferência mecânica declarada na V2 é realmente reproduzível e se a documentação não contém contradições residuais. Não iniciar pesquisa externa, nova coleta de referências ou qualquer etapa de implementação.

## Parte A — teste adversarial de V017 e coerência normativa

1. Leia integralmente:
   - `RESOLUCAO-CRITERIO-PROVENIENCIA-V001-V050.md`, especialmente §§1.3, 1.5 e a tabela de testes;
   - `AUDITORIA-ADVERSARIAL-12-CASOS-E-CONSISTENCIA-DOSSIE-V001-V050.md`, especialmente §§1 e 2;
   - `DOSSIE-PROVENIENCIA-V001-V050-REVISAO-PROPOSTA-V2.md`, especialmente §§1, 3, 4, 6 e 7;
   - `lote-v1/V017/ANALISE-V017.md).
2. Separe rigorosamente quatro proposições:
   - a legenda contém literalmente “Video by Trouman”;
   - o publicador atribui o vídeo a uma pessoa chamada Trouman;
   - Trouman realmente executou alguma camada da peça publicada;
   - Trouman é identificável como pessoa/conta específica e confirmou a atribuição.
   A primeira pode ser comprovada pelo registro da legenda; não trate automaticamente as demais como fatos equivalentes.
3. Enfrente a tensão documental sem ocultá-la:
   - a resolução original chama o crédito explícito “Video by Trouman” de evidência suficiente para E comprovado;
   - a auditoria adversarial afirma que crédito redigido pelo próprio publicador não é corroborador independente;
   - a V2 mantém E comprovado, mas admite fonte única, ausência de confirmação do creditado e falta de identidade além do nome.
   Explique se isso é uma aplicação coerente da regra de “crédito explícito de terceiro” ou uma exceção ad hoc. “Creditante diferente do creditado” não significa, por si só, fonte independente, desinteressada ou necessariamente bem informada.
4. Teste hipóteses alternativas plausíveis: crédito correto; crédito impreciso/genérico; crédito referente a apenas uma camada; erro editorial; atribuição sem relação verificável com a pessoa. Não invente evidência a favor de nenhuma hipótese.
5. Emita um dos vereditos, justificando-o pela regra geral e aplicando o mesmo padrão aos 50 casos:
   - **E comprovado, escopo restrito a “vídeo atribuído/creditado a Trouman pelo publicador”**, se o critério vigente realmente define crédito direto do publicador como suficiente para comprovar a atribuição — deixando explícito que não comprova identidade civil, confirmação do creditado ou subcamadas; ou
   - **E indício qualificado**, se o objeto de E é autoria efetiva e a declaração unilateral não basta para demonstrar que o creditado executou a peça.
   Se concluir que a regra vigente é ambígua, não escolha silenciosamente: proponha uma regra geral operacional e demonstre seus efeitos nos casos-controle já existentes, sem reclassificar os outros 49 por conveniência.
6. Não faça pesquisa externa nem tente localizar Trouman. Trabalhe apenas com os documentos e evidências já preservados. Diga expressamente o que não pode ser concluído.

## Parte B — auditoria reproduzível da conferência da V2

1. Reproduza o teste declarado na seção 7 da V2 a partir do conteúdo efetivo do arquivo, não apenas copiando a saída publicada.
2. Preserve o script executável em `etapa-4-pesquisa-visual/etapa-vertical/tools/conferir_dossie_v2.py` e registre o comando exato, diretório de execução, versão do Python, saída integral e SHA-256 do script.
3. Confirme: 50 IDs únicos em ordem; listas P/E/L coerentes; E 1/46/3 conforme o veredito vigente (ou nova contagem justificada se V017 mudar); listas sem sobreposição nem omissão; links relativos; cinco avisos locais do apêndice; títulos e colunas históricas sinalizados; nenhuma alteração aos documentos originais/V1/análises.
4. Faça também uma revisão semântica de consistência: procure referências a contagens antigas ou a V017 como “autoria comprovada” fora do apêndice histórico, e procure afirmações de P “revalidado” nesta tarefa. Registre cada ocorrência relevante e seu tratamento. Não confunda contagem histórica no apêndice com estado atual.
5. Se não conseguir executar o script ou verificar um item, marque como não verificado; nunca fabrique saída, hash, versão, execução ou resultado.

## Parte C — entrega e limites

Entregue:
- relatório adversarial de V017 com as quatro proposições separadas, hipóteses alternativas, regra aplicada e veredito;
- script e log reproduzível de QA;
- se houver mudança de classificação ou redação normativa, crie uma **nova proposta V3**, sem sobrescrever a V2; inclua matriz de 50 IDs, contagem recalculada, changelog e reconciliação;
- atualize README e estado do projeto somente depois de verificar os artefatos;
- lista explícita de limitações e itens não verificados.

Não sobrescreva dossiê original, V1, V2, análises originais, auditorias anteriores ou resolução original. Não declare o corpus aprovado nem a auditoria visual encerrada. Não inicie V051+, C001–C150, pesquisa externa, arquitetura, protótipo ou implementação. Pare ao final para revisão do proprietário.

**Critério de conclusão:** não é “manter um caso comprovado”; é demonstrar que a classificação de V017 decorre de uma regra geral, está alinhada ao objeto real de E e é aplicada sem exceções oportunistas. Se a evidência não sustentar autoria efetiva, rebaixe sem hesitação.
