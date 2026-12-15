# Fase 3D documental — integridade da letra, score, pareamento, trava pré-render e piloto inter-gravação (REQ-SIN-06)

Data: 2026-12-15. Fase exclusivamente documental, conforme parecer `eb6a7c7` e instrução `89d1ff2`. Angelo delegou as decisões (“Vocês decidem o melhor, confio em vocês”); sincronia perfeita é prioridade, sem pressa. **Nenhum novo teste, vídeo, download, instalação, gasto ou processamento de áudio foi feito nesta fase.** O inventário da seção 7 é passivo, só de metadados já existentes, sem abrir/ouvir/copiar/hashear arquivo algum.

## 1. O que esta fase fecha (R1–R5)

- **R1 score:** definição matemática exata a partir do código realmente executado (seção 3), com normalização e armazenamento bruto+normalizado. O limiar −5 é rebaixado a alerta histórico exploratório, não critério validado.
- **R2 pareamento:** chave de ocorrência estável entre mixagem e stem (seção 4); sem pareamento confiável ⇒ INCONCLUSIVO.
- **R3 integridade da letra:** etapa pré-alinhamento obrigatória, por ocorrência, sem depender só do greedy (seção 2).
- **R4 trava fail-closed:** estados, motivos e trilha de resolução (seção 5).
- **R5 métricas:** concordância mix×stem é diferença entre vistas, nunca erro de sincronização; acurácia exige referência humana independente (Fase 3C, trilha separada).

## 2. Integridade da letra antes do alinhamento

### 2.1 Artefatos preservados (com hash SHA-256 de cada um)
1. `letra_referencia` versionada + proveniência (fonte, data, quem conferiu);
2. `letra_expandida`: sequência cantada esperada, **cada repetição como ocorrência distinta** (refrão repetido entra N vezes, na ordem cantada);
3. transcrições greedy disponíveis por fonte (mixagem e stem), rotuladas como evidência fraca, nunca ground truth;
4. diff ordenado por ocorrência entre expandida × cada greedy;
5. decisão humana registrada (autor, motivo, antes/depois, timestamp) ou estado INCONCLUSIVO.

### 2.2 Comparação ordenada por ocorrência
- Unidade: ocorrência de palavra na sequência expandida, índice `seq` (0..N−1), texto normalizado (minúsculas, sem acento para o vocabulário CTC, forma original preservada ao lado) e `rep_index` (n-ésima ocorrência daquele texto/frase repetida).
- Alinhamento textual (diff por sequência, não por total): classifica cada divergência como omissão, duplicação indevida, substituição, elisão/contração, interjeição, vocalização não lexical, palavra incerta ou diferença mix×stem.
- Total de palavras (ex.: 34 × 45) é só alerta auxiliar; **não substitui** o diff ordenado. Sequência com total certo e ordem/repetição errada continua bloqueada.
- Greedy pode compartilhar o erro da letra ou omitir trecho cantado: concordância greedy×letra **não confirma** a letra; divergência greedy×letra **não refuta** sozinha. Quem resolve é curadoria humana registrada; sem resolução ⇒ INCONCLUSIVO e proibido alinhar/renderizar silenciosamente.
- Vocalização/elipse só entra na expandida se for evento cantado que deva aparecer na tela; caso contrário é registrada como evento fora da sequência exibida, com motivo. Nunca apagar silenciosamente.

### 2.3 Regra de parada textual
Se qualquer ocorrência estiver incerta, omitida/duplicada sem resolução, ou se mix e stem divergirem textualmente sem decisão registrada: estado `BLOQUEADO_LETRA`, sem alinhamento forçado e sem render. A lição do segundo teste é normativa: letra incompleta não gera erro local, gera deriva silenciosa a partir da omissão.

## 3. Score: definição matemática e normalização

Definição extraída do código executado nas Fases 2/segundo teste (`viterbi_ctc` + agregação por palavra), não de descrição posterior.

### 3.1 Origem e unidade
- Modelo: wav2vec2 CTC português já autorizado; emissões `logp[t, v]` = log-probabilidade (log-softmax) do token/caractere `v` no quadro `t`, grade de 50 quadros/s (20 ms/quadro).
- Sequência alvo: caracteres da letra expandida unidos por separador `|`; estados CTC intercalam blank (id 0): `blank, c0, blank, c1, …, blank`.
- Caminho: Viterbi maximiza `Σ_t logp[t, estado(t)]` sobre todos os quadros do recorte.

### 3.2 Scores definidos
1. **Score de caminho (bruto):** `S_path = max_{caminho válido} Σ_t logp[t, estado(t)]`. Unidade: soma de log-probabilidades por quadro; escala cresce (fica mais negativa) com a duração. Exemplos históricos: −633,8 (letra errada) → −455,6 (letra expandida) na mixagem. **Não comparável** entre recortes de durações diferentes sem normalização.
2. **Score de caractere:** para o caractere `i` com quadros atribuídos `F_i` no caminho ótimo, `s_i = (1/|F_i|) Σ_{t∈F_i} logp[t, c_i]` (média por quadro). Se `|F_i|=0` (token sem quadro), `s_i = AUSENTE`, nunca 0.
3. **Score de palavra (o histórico “score médio”):** para palavra `w` com caracteres `c_1..c_k`, `S_w = (1/k) Σ_j s_{c_j}`. Denominador = número de caracteres da palavra (separador `|` excluído). É média de médias: caractere com muitos quadros pesa igual a caractere com um quadro. Palavra de 1 caractere: `S_w = s_1`, variância alta — por isso a regra histórica excluía palavras de 1 letra do alerta; a exclusão fica registrada, não escondida.
4. **Normalizações obrigatórias ao armazenar:**
   - `S_path_por_quadro = S_path / T` (T = nº de quadros do recorte);
   - `S_path_por_caractere = S_path / N_chars` (N_chars inclui separadores? registrar os dois: com e sem separador, denominador explícito no log);
   - por palavra: guardar `S_w`, `k`, quadros por caractere e `min_j s_{c_j}` (pior caractere), porque a média esconde caractere colapsado.

### 3.3 Sinal, comparabilidade e limites
- Sinal: ≤ 0; mais perto de 0 = modelo mais confiante naquele caminho forçado. Confiança do modelo **não é** acerto temporal (Fase 1: confiança alta com erro >1 s).
- Mix×stem: comparável apenas com mesmo modelo, mesma letra expandida, mesma grade e mesmo recorte; ainda assim é comparação de confiança entre vistas, não de verdade. Stem pode degradar (observado após “flor” na primeira versão) e mix pode seguir instrumento.
- Tokens repetidos adjacentes exigem blank intermediário no CTC; caractere repetido dentro da palavra e palavra repetida na sequência são ocorrências distintas e recebem scores próprios por `seq`.
- Token fora do vocabulário, palavra vazia, sequência vazia, `T` insuficiente para a sequência ou qualquer `s_i = AUSENTE`: score **inválido** ⇒ trava (seção 5), nunca imputar valor.

### 3.4 Limiar
- O histórico “`S_w < −5` nas duas fontes (palavra com >1 letra)” fica como **alerta exploratório** que dispara revisão, não como critério validado nem portátil entre modelos/gravações. Nesta fase ele não é recalibrado (sem novo teste); qualquer limiar futuro exige calibração pré-registrada em conjunto de desenvolvimento separado do conjunto de avaliação, com distribuição de `S_w` por estrato (comprimento da palavra, posição, repetição) publicada antes do uso.
- Regra operacional até lá: `S_w < −5` em **qualquer** fonte ⇒ ocorrência marcada `REVISAR_SCORE`; nas **duas** fontes ⇒ `BLOQUEADO_SCORE` até curadoria registrada. Score inválido/ausente em qualquer fonte ⇒ `BLOQUEADO_SCORE`. Nenhum score, sozinho, aprova ocorrência.

## 4. Pareamento mixagem × stem por ocorrência

- Chave estável: `(seq, texto_normalizado, rep_index)`. O pareamento é pela chave, nunca por proximidade temporal nem por texto isolado — “chuva” da 1ª repetição nunca pareia com “chuva” da 2ª.
- Cada fonte entrega, por chave: início, fim, `S_w`, pior caractere, estado (ok/censurado/ausente/inválido) e flags de refino (ataque fricativo, continuidade vozeada) com antes/depois.
- Divergências por chave: `Δinício = |início_mix − início_stem|`, `Δfim = |fim_mix − fim_stem|`, sempre em segundos, por ocorrência; agregados só como distribuição (mediana, p90, máximo, contagem acima do limiar), rotulados **concordância entre vistas**.
- Inserção/omissão numa fonte (chave ausente), chave duplicada, ordem temporal invertida entre chaves vizinhas ou intervalo impossível (fim ≤ início sem censura declarada) ⇒ falha de pareamento ⇒ INCONCLUSIVO da ocorrência e, se afetar vizinhas, do trecho.
- Bordas: ocorrência tocando o início/fim do recorte é `CENSURADO_INÍCIO/FIM`; divergência de fim censurado não entra em métrica de término e não aprova nem reprova sozinha — exige decisão registrada (ex.: conflito histórico do “de” em 0,02 × 1,36 s permanece curadoria visível, não verdade).

## 5. Trava pré-render fail-closed

Estados por ocorrência e do recorte: `APROVADO_PARA_RENDER` só existe com todas as ocorrências resolvidas; qualquer outro estado bloqueia render automático.

| Condição | Estado | Efeito |
|---|---|---|
| Letra não resolvida (seção 2.3) | `BLOQUEADO_LETRA` | sem alinhamento/render |
| Falha de pareamento ou fonte ausente/inválida | `INCONCLUSIVO_PAREAMENTO` | sem render; preservar as duas propostas |
| `Δinício > 0,30 s` ou `Δfim > 0,30 s` (limiar histórico exploratório) | `BLOQUEADO_DIVERGENCIA` | revisão obrigatória |
| `S_w < −5` nas duas fontes, ou score inválido | `BLOQUEADO_SCORE` | revisão obrigatória |
| `S_w < −5` numa fonte, ou divergência ≤0,30 s com letra incoerente | `REVISAR` | curadoria registrada antes do render |
| Censura de borda sem decisão | `REVISAR_CENSURA` | decisão registrada ou recorte refeito |
| Conflito local que se propaga (deriva em cadeia de ocorrências) | `BLOQUEADO_TRECHO` | revisar desde a primeira ocorrência divergente; proibido “consertar” só o fim |

- Fail-closed: dúvida, dado ausente ou conflito não resolvido nunca vira aprovação automática. Não existe deslocamento global silencioso para “resolver” divergência.
- Resolução: decisão explícita com autor, motivo, antes/depois por ocorrência e timestamp; alternativa rejeitada preservada no log. Curadoria não apaga o automático.
- Log mínimo por execução: hashes de letra/expandida/greedy, modelo e revisão, parâmetros congelados, tabela por chave (tempos e scores das duas fontes, Δ, estado), decisões e hash do vídeo/tempos finais. Sem log completo, o render não é evidência.

## 6. Matriz de casos de teste documentais (sem executar áudio)

Entrada sintética/documental = tabelas de letra/greedy/tempos/scores inventadas no papel; critério de aprovação = estado e log esperados, conferidos em revisão documental. Nenhum caso foi executado nesta fase.

| # | Caso | Entrada documental | Comportamento esperado | Estado/log | Aprovação |
|---|---|---|---|---|---|
| 1 | Refrão repetido correto | expandida com 2 ocorrências, greedy compatível, Δ≤0,30 | pareia por `seq/rep_index`, sem alerta | `APROVADO_PARA_RENDER` | chaves distintas no log |
| 2 | Repetição omitida | expandida 34 vs referência 45, greedy com repetição | diff ordenado aponta omissão antes de alinhar | `BLOQUEADO_LETRA` | nenhum alinhamento gerado |
| 3 | Repetição duplicada indevida | expandida com ocorrência extra | diff aponta duplicação | `BLOQUEADO_LETRA` | idem |
| 4 | Elisão/contração | forma cantada ≠ forma escrita | registrada como elisão, decisão humana | `REVISAR` até decidir | antes/depois no log |
| 5 | Vocalização não lexical | “ôôô” fora da letra | evento fora da sequência ou ocorrência própria, com motivo | `REVISAR` | nunca apagada em silêncio |
| 6 | Backing/voz sobreposta | greedy mistura duas vozes | ocorrência marcada incerta | `INCONCLUSIVO` | sem escolha silenciosa de voz |
| 7 | Fonte sem evento | chave ausente no stem | falha de pareamento | `INCONCLUSIVO_PAREAMENTO` | proposta da mix preservada |
| 8 | Mesma palavra próxima | duas “chuva” a 1 s | pareamento por chave, não por proximidade | ok se Δ por chave ≤0,30 | sem troca de ocorrência |
| 9 | Score inválido/não comparável | `s_i=AUSENTE` ou modelos diferentes | score invalidado | `BLOQUEADO_SCORE` | nenhum valor imputado |
| 10 | Divergência >0,30 s | Δinício=0,9 | bloqueio da ocorrência | `BLOQUEADO_DIVERGENCIA` | revisão registrada |
| 11 | Δ≤0,30 mas letra incoerente | tempos concordam, diff textual diverge | letra manda | `BLOQUEADO_LETRA` | concordância não aprova |
| 12 | Borda censurada | fim além do recorte | censurado, fora de métrica de término | `REVISAR_CENSURA` | decisão ou novo recorte |

## 7. Inventário passivo de candidatos locais (outra gravação/voz)

Método: apenas nomes/metadados já existentes no projeto MPB, sem abrir, ouvir, copiar, mover, hashear ou processar arquivo algum. “Arquivo local” não é autorização.

| Candidato (metadado existente) | Voz diferente de Jorge Ben? | Stem documentado? | Autorização documentada p/ gravação exata e uso privado de diagnóstico? | Elegível agora? |
|---|---|---|---|---|
| Chico Buarque — “Construção” (edit do projeto) | Sim | Sim (pasta de separação existente) | Não localizada nos registros consultados | **Não** |
| Gal Costa — “Eternamente” (edit do projeto) | Sim | Sim | Não localizada | **Não** |
| Novos Baianos — “Samba da Minha Terra” (edit do projeto) | Sim | Sim | Não localizada | **Não** |
| Jorge Ben — outras faixas locais (Cigana II, Domingas, Salve Simpatia, Paixão) | Não (mesma voz; outra gravação) | Sim em parte | Só “Chove Chuva” tem autorização registrada de Angelo para teste pessoal; não se estende a outras faixas | **Não** para inter-voz; não elegível sem nova decisão |

**Conclusão honesta: nenhum candidato elegível hoje.** Há gravações locais de outras vozes, mas nenhuma com autorização documentada para a gravação exata neste uso. O próximo passo depende de Angelo autorizar explicitamente uma gravação/edição específica (ou indicar material próprio/licenciado). Sem isso, não processar.

## 8. Protocolo do piloto inter-gravação (preparado, NÃO autorizado)

Critérios antecipados e congelados antes de qualquer processamento futuro:
1. **Seleção determinística:** uma única gravação/voz diferente, autorizada explicitamente por Angelo com edição identificada; trecho de 25 s escolhido por regra prévia (primeiro refrão completo após a introdução), sem ouvir para “escolher o fácil”; se a regra cair em trecho sem voz, avança para o próximo refrão pela mesma regra, registrando o desvio.
2. **Elegibilidade:** letra de referência versionada disponível; repetições mapeáveis; stem existente ou geração autorizada no escopo; sem backing dominante no trecho (declarado antes, não depois do resultado).
3. **Parâmetros congelados:** mesmo modelo/revisão, mesma receita (âncora CTC + ataque limitado + continuidade limitada), limiares exploratórios 0,30 s e alerta −5, trava das seções 2–5, hash do protocolo publicado antes de executar.
4. **Baseline e saídas:** automático preservado, curadoria separada, tabela por chave, estados da trava, um único vídeo diagnóstico privado.
5. **Avaliação:** ouvido de Angelo como feedback qualitativo localizado (onde quebra, se quebrar), nunca ground truth nem métrica de acurácia. Métricas exploratórias: contagem de bloqueios da trava, distribuição de Δ mix×stem, `S_w` por estrato — rotuladas concordância/confiança, não erro.
6. **Regra de parada:** um vídeo, uma avaliação; se quebrar, diagnosticar causa antes de qualquer nova versão; sem ajustar parâmetro no próprio teste para “passar”. Resultado, bom ou ruim, volta para revisão independente.
7. **Validação maior separada:** acurácia continua exigindo a validação humana independente/cega da Fase 3C; este piloto não a substitui.

## 9. Estado e próximo passo

Fase 3D documental concluída no papel: integridade da letra, score formalizado, pareamento por ocorrência, trava fail-closed, matriz de 12 casos e protocolo inter-gravação preparados. **Nenhum candidato local elegível sem nova autorização específica de Angelo.** REQ-SIN-06 e G1/G2/G3 pendentes; E4 humano REV2 inalterado. Parado para revisão independente e decisão de Angelo sobre qual gravação autorizar.
