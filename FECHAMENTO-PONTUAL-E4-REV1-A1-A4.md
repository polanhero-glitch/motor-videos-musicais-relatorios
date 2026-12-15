# Fechamento pontual E4 REV1 — A1–A4

**Estado:** correção documental curta concluída para nova revisão independente, conforme a [instrução de fechamento pontual](INSTRUCAO-MUSE-FECHAMENTO-PONTUAL-E4-REV1.md) e o [parecer independente da REV1](PARECER-INDEPENDENTE-CORRECAO-E4-REV1-E320478.md) (aprovado com ressalvas para prontidão documental, não para execução). **Nenhum piloto, áudio, anotação real, benchmark, download de mídia/modelo ou instalação foi executado.** Originais, REV1, pareceres e histórico preservados; as correções vivem em documentos REV2 que substituem os REV1 para uso futuro.

Autorização registrada: Angelo autorizou Muse e ChatGPT a decidirem o melhor caminho, sem pressa e com qualidade primeiro (“pode demorar, mas quero perfeito”). Isso não autoriza executar o piloto: seguem abertos os três bloqueios do [checklist de prontidão](CHECKLIST-PRONTIDAO-PILOTO-E4.md) — (a) dois anotadores + adjudicador confirmados por Angelo, (b) corpus autorizado e documentado por item, (c) autorização explícita e separada de Angelo para executar.

## O que mudou, ponto a ponto

### A1 — marcações originais de A e B separadas do registro adjudicado

- [Matriz de anotação REV2](MATRIZ-ANOTACAO-HUMANA-E4-REV2.md) §§1, 3, 4 e 6: cada anotador entrega, por fronteira, seu próprio `t_min/t_max/t_ponto` individual (ponto próprio ou `derivado` = ponto médio do seu intervalo, sinalizado), confiança, submarcas e campos qualitativos, com autoria, sessão e versão; marcações originais imutáveis após a entrega. O registro adjudicado é um terceiro registro distinto (`adj_t_min/adj_t_max/adj_t_ponto`, decisão, motivo, papel, data/sessão) que referencia os originais sem sobrescrevê-los. Modelo vazio separado em tabela de originais (linha por anotador) e tabela do adjudicado.
- [Protocolo REV2](PROTOCOLO-E4-SINCRONIZACAO-MUSICAL-REV2.md) §§4–5: mesma separação na regra de incerteza e no procedimento de adjudicação; métricas sobre o `adj_t_ponto` com sensibilidade ao intervalo adjudicado e à dispersão A×B.

### A2 — saída da Fase A auditável

- [Protocolo REV2](PROTOCOLO-E4-SINCRONIZACAO-MUSICAL-REV2.md) §7 e [plano do piloto REV2](PLANO-PILOTO-E4-SILABA-CANTADA-REV2.md) §2: lista curta de sinais observáveis de instabilidade — instrução que os dois anotadores não aplicam sem interpretação incompatível; divergência sistemática causada pela convenção; categoria recorrente sem decisão reproduzível; adjudicação sem referência defensável. Sinal isolado explicado pelo áudio não é instabilidade; sinal repetido entre casos/anotadores ou que bloqueia categoria é. O relatório da Fase A registra evidência por ID/caso e a justificativa de parar (corrigir em nova versão e repetir a Fase A no material afetado) ou continuar; sem esse registro a Fase A não está encerrada. Nenhum limiar de desempenho automático é inventado ou usado nessa decisão.

### A3 — amostragem: piloto × avaliação reservada e gatilho de ambiguidade

- [Plano do piloto REV2](PLANO-PILOTO-E4-SILABA-CANTADA-REV2.md) §3 e [manifesto REV2](MANIFESTO-CORPUS-E4-REV2.md) §3: pisos do piloto como proposta sujeita a aprovação de Angelo/revisor antes da seleção; pisos da avaliação reservada futuros e independentes, que **não bloqueiam o início do piloto**, não se somam aos do piloto e serão selecionados separadamente após a calibração, sem reutilizar trechos do piloto. Nenhuma ocorrência duplicada ou trecho repetido para atingir piso; falta de material autorizado é lacuna declarada.
- A regra de mais de 1/3 de ocorrências ambíguas está identificada como **gatilho operacional provisório, não limiar estatístico validado**, a revisar (manter, ajustar ou substituir, com justificativa) antes da seleção do corpus.

### A4 — G2 exige tracking demonstrado

- Verificado na [matriz de validação e gates](MATRIZ-VALIDACAO-E-GATES.md) vigente: a redação já havia sido corrigida no commit `98e47e8` (“Correct G2 tracking evidence requirement”) e confere com o exigido — G2 exige E3 executado com tracking demonstrado por rota válida; refutar uma rota isolada não satisfaz REQ-COM-04 nem G2, apenas orienta testar outra rota; alternativa somente se Angelo alterar formalmente REQ-COM-04. Conferidos também especificação e matriz de rastreabilidade: nenhum documento vigente aceita “refutação de tracking” como cumprimento do requisito. Por isso a matriz de gates não foi republicada sem mudança nesta rodada. G2 segue **pendente**, como G1 e G3.

## Limites preservados

- Manifesto continua vazio: nenhum nome de anotador preenchido, nenhuma música escolhida, nenhum item inserido.
- Sem escuta/processamento de áudio real, sem downloads, instalações, benchmarks, renders, E3/E4/E5, arquitetura ou implementação; nenhum gate declarado aprovado.
- Decisão D-01 de Angelo mantida: sem teto de tempo de prévia/render e sem reprovação por lentidão isolada; conclusão confiável, estabilidade, integridade e determinismo continuam obrigatórios, com recursos medidos.
- README e estado atualizados com este fechamento e o status real.

**Parada:** aguardando revisão independente deste fechamento. Depois dela, a etapa depende das decisões reais de Angelo (pessoas, corpus autorizado, autorização de execução); não criar novas rodadas editoriais sem achado concreto.
