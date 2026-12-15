# Protocolo E4 — sincronização musical (revisão 1)

**Estado:** revisão documental corretiva para nova revisão independente. **Nenhum piloto, áudio, anotação real, benchmark, download de modelo/mídia ou instalação foi executado.** Piloto só com os três bloqueios do [checklist de prontidão](CHECKLIST-PRONTIDAO-PILOTO-E4.md) resolvidos e autorização explícita separada de Angelo.

**Origem:** substitui, para uso futuro, o [protocolo original](PROTOCOLO-E4-SINCRONIZACAO-MUSICAL.md) (commit `f1eb85c`), preservado sem alteração como evidência histórica. Correções conforme [parecer independente da preparação E4](PARECER-INDEPENDENTE-PREPARACAO-E4-F1EB85C.md) (R1–R7) e [instrução de correção e prontidão](INSTRUCAO-MUSE-CORRECAO-E4-E-PRONTIDAO-PILOTO.md). Documentos companheiros revisados: [plano do piloto REV1](PLANO-PILOTO-E4-SILABA-CANTADA-REV1.md), [matriz de anotação REV1](MATRIZ-ANOTACAO-HUMANA-E4-REV1.md), [manifesto REV1](MANIFESTO-CORPUS-E4-REV1.md).

**Pergunta central (inalterada):** conseguimos representar e sincronizar palavra e sílaba conforme o canto efetivamente ouvido, preservar o shaping tipográfico e oferecer correção humana eficiente e reproduzível? Nenhuma ferramenta é presumida vencedora.

**Provado / não provado (inalterado):** onset instrumental sintetizado (Etapa 3, erro médio 12,2 ms) e shaping único glyph-ID com repouso diff 0 (Experimento 2) estão provados nos seus escopos. Palavra e sílaba cantadas **não** estão provadas; corpora M/V muted não são evidência de sincronismo; transcrição não é alinhamento.

## 1. Corpus, direitos e conjuntos

Regras do protocolo original §2 permanecem: só música real com origem e autorização documentadas por item no manifesto; download disponível não é licença; letra de referência é a cantada, conferida por escuta, divergências registradas; piloto/calibração e avaliação reservada separados desde a seleção, sem migração sem registro e perda de status. Amostragem mínima e suficiência: ver plano REV1 §3. Nenhum item existe ainda no manifesto.

## 2. Unidades

Seção, frase, palavra-ocorrência, sílaba linguística, sílaba cantada e camada vocal (principal/backing/coro) como no original §3. Sílaba cantada pode fundir em elisão, alongar em melisma e divergir da linguística; nota musical não é sílaba.

## 3. Convenção de fronteiras (correção R1)

Regra única para palavra e sílaba, aplicada no mix ouvido (não em stem isolado, não na forma de onda):

- **Início primário** = primeira evidência audível atribuível à articulação daquela sílaba/palavra, **incluindo ataque consonantal e aspiração** quando audíveis e atribuíveis. Não é o núcleo vocálico por padrão.
- **Submarcas obrigatórias quando discerníveis**, registradas separadamente e nunca fundidas no início primário: `ataque` (consoante/aspiração), `núcleo` (início do núcleo vocálico sustentado), `cauda` (fim da fonação/articulação audível da sílaba).
- Se o ataque não for audível/atribuível (consoante mascarada pela mixagem, início vocálico, legato), o início primário é o primeiro ponto audível atribuível e o campo `ataque` fica `não discernível`, com o motivo. Nunca inventar ataque a partir da ortografia.
- **Fim primário** = fim da cauda audível da fonação daquela sílaba/palavra. **Reverberação/eco após o fim da fonação não estende o fim**; registra-se `reverb_após` (sim/não + extensão percebida) como campo separado.
- **Sobreposição:** camadas e ocorrências vizinhas são independentes; o fim de uma pode passar do início da próxima (legato, backing, elisão). Não forçar fronteiras compartilhadas nem partição contínua da linha do tempo.
- Palavra: início = início primário da primeira sílaba cantada; fim = fim primário da última. Sílaba interna: mesma regra, sem exigir silêncio entre sílabas.
- Melisma: uma sílaba cantada, do início primário ao fim da cauda, atravessando as notas; mudança de nota não cria fronteira de sílaba.
- Elisão: sílaba cantada fundida é uma unidade com as sílabas linguísticas de origem registradas; não repartir o tempo fundido por proporção ortográfica.

Exemplos esquemáticos (ilustração da convenção, **não são dados**): sílaba com ataque audível → início no ataque, núcleo marcado depois; sílaba vocálica em legato → início no primeiro ponto atribuível, ataque `não discernível`; vogal longa com reverb → fim no fim da fonação, reverb em campo próprio; backing entrando sobre a cauda da principal → intervalos sobrepostos, camadas separadas. Forma de onda é apoio visual; a referência é a escuta.

Verdade temporal em segundos (float) a partir da origem única do recorte; frame a 30 fps é derivado (frame mais próximo), igual em prévia e final; erro em ms e frames. Offset do recorte é metadado obrigatório e compartilhado por corte, análise, render e mux.

## 4. Incerteza (correção R2)

Esquema inequívoco, igual para toda fronteira (início/fim de palavra e sílaba, e submarcas quando marcadas):

- `t_min` e `t_max` **obrigatórios**: intervalo temporal plausível (mais cedo / mais tarde defensável pela escuta).
- `t_ponto` derivado por regra declarada: estimativa adjudicada dentro do intervalo quando existir; sem adjudicação pontual, ponto médio do intervalo. O intervalo original nunca é apagado pela derivação.
- `confiança` qualitativa **opcional e separada** (`alta`/`média`/`baixa`), definida por audibilidade/atribuição, nunca substitui o intervalo.
- Métricas usam `t_ponto` e reportam sensibilidade aos extremos do intervalo; erro automático dentro do intervalo da referência é reportado como tal, não como acerto pontual.
- Áudio ambíguo mantém intervalo largo e flag de ambiguidade; não recebe timestamp exato forçado.

## 5. Referência humana, papéis e adjudicação pré-registrada (correções R3 e R5)

Papéis explícitos, **sem nomes preenchidos** até confirmação de Angelo (campos no manifesto REV1 e no checklist):

| Papel | Quem | Regra |
|---|---|---|
| Anotador A | _a confirmar por Angelo_ | escuta e marca independente |
| Anotador B | _a confirmar por Angelo_ | escuta e marca independente, sem ver A |
| Adjudicador | _a confirmar por Angelo_ | **preferencialmente terceira pessoa**; se A ou B acumular, a limitação e o conflito de papel são declarados em todo relatório que usar a referência |

A Muse não é anotadora auditiva humana e não cria verdade de referência sem escuta real de pessoas. Nenhuma saída automática é rebatizada de anotação humana. A e B não têm acesso um ao outro nem a saída automática antes do congelamento.

**Procedimento de adjudicação pré-registrado** (fixado antes de qualquer anotação; o piloto pode calibrar tolerâncias futuras, mas **não altera retroativamente** como os próprios dados são resolvidos):

1. Comparação A×B por fronteira e por campo qualitativo (letra, camada, fenômeno, fusão/divisão de sílaba).
2. Divergência qualitativa: adjudicador ouve o trecho sem saber qual marcação é de quem, decide com motivo registrado, ou mantém dúvida/ambiguidade declarada. Nunca decide pela letra publicada contra o canto, nem pela saída automática (que ainda não foi revelada).
3. Divergência temporal: adjudicador ouve e fixa `t_ponto` e intervalo final com motivo; os intervalos originais de A e B são preservados. Sem resolução defensável, o intervalo final é a união dos intervalos e o caso é ambíguo. **Nunca média silenciosa.**
4. Concordância A×B (dispersão da referência) é medida e reportada por fronteira e tipo de caso antes da adjudicação; erro automático menor que essa dispersão não é distinguível de acerto.
5. Toda adjudicação registra: ocorrência, campo, valores A/B, decisão, motivo, papel de quem adjudicou e data/sessão.
6. Mudança de procedimento só vale para rodadas futuras, versionada; dados já adjudicados não são re-resolvidos pela regra nova sem nova versão declarada da referência.

**Congelamento:** referência adjudicada, versionada e com hash (anotação, áudio/edição, sample rate, mix/canal, recortes, timebase, offsets) **antes** de revelar qualquer saída automática. Correção posterior = nova versão + reavaliação declarada.

## 6. Identidade persistente das ocorrências (correção R7)

- ID de ocorrência: `E4-<conjunto>-<item>-<camada>-<sequência>`, onde `<item>` é o ID do manifesto (arquivo/edição exatos), `<camada>` ∈ {principal, backing, coro} e `<sequência>` é a ordem da ocorrência na transcrição cantada completa daquela camada naquele item. Sílaba: ID da ocorrência + `-S<ordem na ocorrência>`.
- O timestamp é **atributo corrigível**, nunca a chave. Âncora temporal original (primeira marcação adjudicada) fica registrada como atributo histórico.
- **Tabela de correspondência** obrigatória para recortes derivados e reanálises: ID persistente ↔ item/recorte/offset em que aparece, com posição derivada por offset declarado. Recorte novo não cria ID novo para a mesma ocorrência.
- Divisão/fusão descoberta depois (ex.: duas ocorrências eram uma): IDs antigos nunca são reutilizados; cria-se ID novo e a tabela registra `substitui`/`substituído_por` com motivo e versão da referência.
- Override humano ancora no ID persistente e sobrevive a reanálise e troca de recorte; perda silenciosa de override é falha.

## 7. Fases separadas (correção R6)

Resultados sempre reportados por fase, sem misturar conclusões:

- **Fase A — operabilidade e concordância humana:** protocolo é executável pelos anotadores? dispersão, ambiguidade, tempo de anotação. **Se A revelar esquema instável, interromper antes de B** e corrigir o protocolo em nova versão.
- **Fase B — automação contra referência congelada:** erro por unidade/caso, falsos/perdidos, letra × tempo, custo de máquina. Só após A aprovada como operável e referência congelada.
- **Fase C — correção/override:** taxa e tempo de correção, sobrevivência de override em reanálise/recorte.
- **Fase D — mapeamento tipográfico:** sílaba→clusters do shaping único sem re-shaping, repouso diff 0, melisma/elisão declarados (regras do original §7, inalteradas).

Ferramentas seguem hipótese com inventário prévio por rota (versão, licença, custo, dependências, parâmetros); distinções onset ≠ beat ≠ palavra ≠ sílaba ≠ transcrição; medições pesadas sequenciais na VM.

## 8. Métricas, limiares e decisão de render

Métricas do original §6 permanecem, agora sobre `t_ponto` com sensibilidade ao intervalo (§4) e separadas por fase (§7). Nenhum limiar eliminatório é fixado aqui: piloto primeiro, Angelo/revisor ouve, propõe e congela limiares antes da rodada completa; sem limiar aprovado, relata-se medida sem veredito de G1.

**Decisão D-01 de Angelo (registrada):** tempo de espera de prévia/render não é problema — nas palavras dele, pode demorar o tempo que for, nada correndo, quer perfeito. Sem teto de tempo e sem reprovação de gate apenas por demora; velocidade não justifica amputar capacidade nem reduzir qualidade. Tempo, throughput, memória, disco, cache, falhas, retomada e estabilidade continuam medidos e reportados para dimensionamento. Travamento, corrupção, perda de determinismo ou incapacidade de concluir continuam falhas. Ver [registro de decisões](REGISTRO-DECISOES-EM-ABERTO-ANGELO.md) e [matriz de validação e gates](MATRIZ-VALIDACAO-E-GATES.md) (G3 sem dependência de orçamento de render).

**Parada:** revisão documental encerrada aqui, para nova revisão independente. Piloto não executado nem autorizado por este documento; G1/G2/G3 não declarados.
