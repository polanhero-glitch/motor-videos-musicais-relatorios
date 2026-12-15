# Checklist de prontidão do piloto E4

**Estado em 2026-12-14:** pacote documental corrigido ([protocolo REV1](PROTOCOLO-E4-SINCRONIZACAO-MUSICAL-REV1.md), [plano REV1](PLANO-PILOTO-E4-SILABA-CANTADA-REV1.md), [matriz REV1](MATRIZ-ANOTACAO-HUMANA-E4-REV1.md), [manifesto REV1](MANIFESTO-CORPUS-E4-REV1.md)) aguardando nova revisão independente. **Piloto não executado e não autorizado.** Nenhum áudio ouvido/processado, nenhum modelo/dependência baixado ou instalado, nenhum benchmark.

## Os três bloqueios (todos precisam cair para o piloto abrir)

- [ ] **(a) Pessoas:** dois anotadores humanos independentes (A e B) e um adjudicador — preferencialmente terceira pessoa — **confirmados por Angelo**, com nomes registrados na matriz/manifesto REV1. Se o adjudicador for A ou B, limitação declarada. A Muse não é anotadora auditiva.
- [ ] **(b) Corpus autorizado:** gravações/trechos com utilização no experimento autorizada e documentada por item no manifesto REV1 (titular, documento/licença, escopo, hash, edição, recorte/offset), cobrindo os pisos de amostragem do plano REV1 §3 ou com lacunas declaradas. Download disponível não conta como autorização; nenhuma música escolhida por disponibilidade.
- [ ] **(c) Autorização de execução:** autorização **explícita e separada de Angelo** para executar o piloto, mesmo depois da aprovação documental. Aprovação do pacote documental, por si, não abre o piloto.

## Prontidão documental (feita nesta revisão, pendente de revisão independente)

- [x] Convenção de fronteiras com ataque/núcleo/cauda, reverb e sobreposição (R1).
- [x] Incerteza: intervalo `t_min`/`t_max` obrigatório, `t_ponto` derivado por regra, confiança opcional separada (R2).
- [x] Adjudicação pré-registrada, papéis e proibição de alteração retroativa (R3).
- [x] Amostragem mínima por caso com racional, diversidade e regra de insuficiência (R4) — proposta a aprovar antes de selecionar corpus.
- [x] Campos de papéis humanos sem nomes inferidos (R5).
- [x] Fases A–D separadas, com parada após Fase A instável (R6).
- [x] IDs persistentes e tabela de correspondência para recortes/reanálises (R7).
- [x] Decisão D-01 de Angelo registrada: sem teto de tempo de prévia/render, sem reprovação de gate por demora, medições de recursos mantidas, qualidade/determinismo/conclusão confiável obrigatórios. Matriz de gates e plano-mestre sem “orçamento de render aprovado” como dependência de G3.
- [ ] Nova revisão independente deste pacote corretivo.

## O que falta de Angelo, exatamente

1. Confirmar quem são anotador A, anotador B e adjudicador (três pessoas, ou declarar acúmulo).
2. Indicar/autorizar quais gravações podem ser usadas no experimento, para verificação documental de direitos e preenchimento do manifesto.
3. Depois da revisão independente e com (1) e (2) prontos, autorizar explicitamente a execução do piloto.

Sem os três itens, nada roda: sem escuta/anotação de áudio real, sem downloads, sem instalações, sem benchmark, sem E3/E5, sem arquitetura/implementação, sem declarar G1/G2/G3.
