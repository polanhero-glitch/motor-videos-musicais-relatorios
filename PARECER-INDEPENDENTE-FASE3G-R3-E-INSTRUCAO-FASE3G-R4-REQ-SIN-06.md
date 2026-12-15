# Parecer independente — Fase 3G-R3 e instrução da Fase 3G-R4 (REQ-SIN-06)

Data: 2026-12-15  
Commit avaliado: `c237de5e17b07a27e3dcfbf4ab7f6a81f02aa3ff`

## Veredito

**Fase 3G-R3 aprovada com ressalvas técnicas R10–R12.** A entrega resolveu documentalmente os pontos R8–R9 da revisão anterior: os estados `observed`, `right_censored` e `unknown` foram distinguidos; o limite inferior passou a ser obrigatório apenas em `right_censored`; a legenda deixou de ser tratada como evidência acústica; e a linha normativa R12 da matriz foi efetivamente corrigida. O histórico foi preservado e os limites de evidência/implementação continuam declarados com honestidade.

A aprovação é **documental**, não aprovação de algoritmo, arquitetura, REQ-SIN-06, G1, G2 ou G3.

## O que está correto

1. `phonetic_end`, `phonetic_end_lower_bound`, `terminal_boundary` e `display_end` não são tratados como sinônimos.
2. `right_censored` não inventa o fim exato nem duração total; `unknown` não recebe limite inferior fabricado.
3. Curadoria visual não pode ser usada para provar atividade vocal.
4. Transições de estado exigem evidência nova e manifesto novo, preservando a versão anterior.
5. A matriz R12 declara contrato especificado, nenhum teste automatizado executado e nenhuma garantia implementada.
6. A regra permanente de aprovação pré-edit continua vinculada ao manifesto exato.

## Ressalvas obrigatórias

### R10 — Critério observável para classificar `right_censored`

A definição diz que a voz foi observada ativa até a borda do recorte, mas também permite que `phonetic_end_lower_bound` seja anterior à borda por margem/janela de análise. O texto ainda não define com precisão quando a evidência realmente sustenta a classificação na borda, em vez de apenas demonstrar atividade num instante anterior.

A Fase 3G-R4 deve definir um critério verificável que registre:
- limite temporal efetivo da observação e suporte temporal da janela usada;
- último intervalo/instante com evidência positiva de atividade da ocorrência;
- como a evidência cobre a borda do recorte, inclusive quando o timestamp representativo da janela é anterior à borda;
- método, origem, timebase, unidade e incerteza;
- condições em que a lacuna entre a última evidência e a borda obriga `unknown`, não `right_censored`.

Não basta dizer que houve atividade “perto” da borda. A classificação deve ser reproduzível a partir da evidência registrada. Não inventar limiar temporal sem justificativa; se não houver critério defensável, manter `unknown`.

### R11 — Exceção em que `display_end` antecede o limite inferior

A R8.2.5 permite, como exceção de apresentação, um `display_end` anterior a `phonetic_end_lower_bound`, embora isso faça a palavra desaparecer enquanto há evidência de voz ativa. A exceção não pode apagar a contradição nem ser confundida com sincronização correta.

A Fase 3G-R4 deve:
- separar explicitamente decisão editorial intencional de resultado de sincronização;
- exigir justificativa, autoria, versão, escopo e sinalização visível da exceção;
- definir estado de preflight não aprovável para sincronização final quando a exceção contradisser a evidência;
- impedir que essa exceção, mesmo aprovada como escolha editorial específica, seja contabilizada como `PREFLIGHT_PASS`, validação do método ou aprovação geral do sincronismo;
- preservar o estado fonético e o limite inferior originais.

Se a equipe entender que tal exceção deve ser proibida, pode propor a proibição absoluta; não deve mantê-la como exceção ambígua.

### R12 — Vocabulário canônico do preflight

O adendo alterna `PASS`/`INCONCLUSIVE` com `PREFLIGHT_PASS`/`PREFLIGHT_INCONCLUSIVE`. A Fase 3G-R4 deve fixar um único conjunto normativo de identificadores — incluindo `PREFLIGHT_BLOCKED` —, mapear todos os casos da tabela R8.3 e dos documentos anteriores, e declarar que abreviações em prosa não são estados de máquina.

Também deve deixar explícito que:
- preflight não equivale a `SYNC_APPROVED`;
- `PREFLIGHT_PASS` não substitui aprovação explícita de Angelo;
- `PREFLIGHT_INCONCLUSIVE` não libera `FINAL_EDIT_RENDER`;
- `PREFLIGHT_BLOCKED` nunca é enviado como pacote aprovável;
- qualquer mudança de manifesto reinicia a avaliação pertinente.

## Próxima atividade autorizada — Fase 3G-R4

Única atividade autorizada: **correção documental** dos pontos R10–R12, preservando integralmente a Fase 3G e os adendos R1–R3 como histórico.

Entregáveis:
1. novo adendo 3G-R4, prevalecendo sobre 3G-R3 apenas nos pontos corrigidos;
2. matriz R12 e demais linhas diretamente afetadas atualizadas na tabela normativa principal;
3. fechamento da Fase 3G com registro do adendo;
4. README, `ESTADO-ATUAL-DO-PROJETO.md` e Plano-mestre atualizados;
5. histórico preservado, sem duas regras normativas conflitantes;
6. distinção explícita entre observação qualitativa, contrato especificado, teste executado e garantia implementada.

Depois de publicar, Muse deve parar para nova revisão independente.

## Proibições e limites

Não fazer arquitetura/framework, código, protótipo, execução, teste automatizado, teste acústico, abertura/escuta/cópia/hash/processamento de áudio, stem, música, prévia, vídeo, edit, download/instalação, corpus, anotadores, contratação ou gastos. Não modificar E4 humano REV2. Não aprovar REQ-SIN-06 nem G1/G2/G3. Não alterar tolerâncias. Não iniciar Fase 3G-R5 automaticamente.

A regra permanente pré-edit permanece: antes de cada edit, teste de sincronismo com áudio da música/gravação/trecho exatos deve ser enviado a Angelo; somente aprovação explícita, vinculada ao manifesto exato, libera aquela edit. Silêncio não aprova.

**Estado após este parecer:** 3G-R3 aprovada documentalmente com R10–R12 pendentes; próxima fase autorizada apenas no escopo documental acima.
