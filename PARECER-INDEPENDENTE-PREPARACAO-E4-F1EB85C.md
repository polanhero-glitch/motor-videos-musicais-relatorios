# Parecer independente — preparação documental E4 (commit f1eb85c)

**Veredito: APROVADA COM RESSALVAS**, para preparação documental e prontidão operacional. O piloto não está aprovado para execução e nenhum gate é aprovado por este parecer.

## 1. Escopo revisado

Revisei os documentos publicados no commit `f1eb85c8151ed2a1a874b8bce0496c7ec8f5d266`:
- `PROTOCOLO-E4-SINCRONIZACAO-MUSICAL.md`
- `PLANO-PILOTO-E4-SILABA-CANTADA.md`
- `MATRIZ-ANOTACAO-HUMANA-E4.md`
- `MANIFESTO-CORPUS-E4.md`
- atualizações de README e estado.

## 2. Acertos importantes

1. Distingue onset, beat, transcrição, alinhamento de palavra e alinhamento de sílaba.
2. Distingue sílaba linguística de sílaba efetivamente cantada, incluindo melisma e elisão.
3. Exige dois anotadores independentes, sem acesso às saídas automáticas, adjudicação registrada e referência congelada antes da automação.
4. Separa piloto/calibração de avaliação reservada.
5. Preserva incerteza e ambiguidade em vez de forçar timestamps.
6. Exige origem de áudio, hash, edição, recorte, offset e metadados técnicos.
7. Mantém o manifesto vazio: nenhum áudio é tratado como autorizado por estar disponível.
8. Preserva shaping único, clusters e repouso diff 0; não transforma nota musical em sílaba.
9. Separa qualidade da referência humana, desempenho automático e custo de correção.
10. Não declara G1 nem desempenho de qualquer ferramenta.

## 3. Ressalvas que precisam ser corrigidas antes do piloto

### R1 — Critério de fronteira fonética ainda é subjetivo
“Instante em que começa a ser cantada na percepção” não resolve de forma suficientemente repetível se o início é a primeira evidência audível do fonema (incluindo consoante/aspiração) ou o início do núcleo vocálico. O fim também precisa distinguir cauda audível, reverberação e sobreposição com a próxima ocorrência.

**Correção:** definir convenção única para início/fim de palavra e sílaba; registrar separadamente ataque consonantal, núcleo vocálico e cauda quando relevante. Incluir exemplos anotados no manual, sem fingir precisão em material ambíguo. Não usar waveform como substituto da escuta.

### R2 — Incerteza precisa de esquema de dados inequívoco
O protocolo permite “intervalo plausível ou classe de confiança”. Isso mistura duas representações diferentes e pode gerar anotações incomparáveis.

**Correção:** intervalo temporal inferior/superior obrigatório para cada fronteira; classe qualitativa de confiança opcional e separada. Documentar como timestamps pontuais são derivados para métricas, sem apagar o intervalo original.

### R3 — Adjudicação e concordância precisam de protocolo pré-registrado
“Acima da tolerância de leitura definida no piloto” deixa a própria regra de adjudicação em aberto durante o piloto. Também não está claro se adjudicador pode ser um dos dois anotadores.

**Correção:** antes da anotação, fixar procedimento de adjudicação qualitativa e temporal, papel do adjudicador (preferencialmente terceiro; se não houver terceiro, declarar e registrar o conflito de papel), e como divergências serão relatadas. O piloto pode informar uma tolerância futura de aceitação, mas não deve mudar retroativamente a regra de resolução dos próprios dados.

### R4 — Amostra do piloto sem quantidade/critério mínimo
A cobertura lista casos, mas não define quantas ocorrências válidas por caso nem como impedir que um caso complexo apareça uma única vez e produza uma conclusão indevida.

**Correção:** propor plano de amostragem por ocorrência/caso, com mínimos justificados, diversidade de gravações e regra de suficiência. Não inventar um número mágico: explicitar o racional e submeter a Angelo/revisor antes de selecionar o corpus. Caso não haja material autorizado suficiente, registrar lacuna e limitar a conclusão.

### R5 — Papéis humanos e capacidade de escuta ainda não existem
O manifesto prevê A/B e adjudicador, mas ninguém foi nomeado/confirmado. Muse não pode se apresentar como anotadora auditiva humana nem criar “verdade de referência” sem escuta real.

**Correção:** deixar campos para Angelo confirmar duas pessoas que ouvirão independentemente e um adjudicador. Se o adjudicador for A ou B, registrar essa limitação. Sem pessoas confirmadas, o piloto não começa.

### R6 — O piloto deve separar avaliação de protocolo e avaliação de automação
O piloto pretende simultaneamente testar o protocolo humano, medir dispersão, avaliar rotas automáticas, correção, overrides e integração tipográfica. Isso é possível em fases, mas conclusões não podem ser misturadas.

**Correção:** apresentar resultados em fases: (A) operabilidade/concordância humana; (B) comparação automática contra referência congelada; (C) fluxo de correção/override; (D) mapeamento tipográfico. Se a fase A revelar que o esquema de anotação não é estável, interromper antes de avaliar automação.

### R7 — Estabilidade de IDs e recortes
O ID estável de ocorrência deve sobreviver a reanálise e mudança de recorte. O protocolo afirma isso, mas não define a chave.

**Correção:** especificar identidade baseada em item/versão de áudio + camada vocal + ocorrência/ordem + âncora temporal original, com tabela de correspondência para recortes derivados. Não depender só do timestamp, pois o timestamp pode ser corrigido.

## 4. Decisão de Angelo sobre tempo de render

Angelo informou que tempo de espera de render não é problema. Registrar como decisão de produto:
- não existe teto de tempo de prévia/render como critério eliminatório ou gate;
- tempo, throughput, memória, disco, cache, falhas, retomada e estabilidade continuam medidos e reportados para planejamento e confiabilidade;
- não sacrificar qualidade, recursos criativos ou estabilidade para perseguir velocidade;
- G3 avalia completude da cena, qualidade, determinismo, integridade, exportação e estabilidade; não reprova apenas por render demorado.

Isso não significa ignorar travamento, falha, corrupção, consumo não recuperável ou incapacidade de concluir o render.

## 5. Veredito e próximo passo

A preparação E4 é uma base sólida, mas ainda não está pronta para execução. O próximo passo é uma **revisão corretiva documental e pacote de prontidão**, incluindo as sete correções acima e a decisão D-01 sobre tempo de render.

Depois disso, Angelo precisa fornecer/confirmar:
1. dois anotadores humanos independentes e o adjudicador;
2. gravações/trechos cuja utilização no experimento esteja autorizada, com escopo de autorização documentado;
3. autorização explícita para executar o piloto.

**Este parecer não autoriza o piloto, downloads, instalações, contratação, compra de serviços, E3/E5, arquitetura ou implementação.** O piloto só começa quando protocolo corrigido, corpus autorizado, pessoas confirmadas e autorização explícita coexistirem.
