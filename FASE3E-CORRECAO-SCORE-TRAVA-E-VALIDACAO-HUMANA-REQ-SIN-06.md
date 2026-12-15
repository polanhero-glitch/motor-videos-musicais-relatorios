# Fase 3E documental — correção do score CTC, trava fail-closed e validação humana (REQ-SIN-06)

> **RASCUNHO — NÃO PUBLICADO.** Preparado em 2026-12-15 apenas como documento de trabalho. Sem commit, sem atualização de README/estado, sem processamento de áudio, sem geração de vídeo, sem download, sem instalação e sem contato com anotadores. Só foram lidos os documentos das Fases 3C/3D, o fechamento do segundo teste de transferência e o código-fonte já existente (leitura estática, sem execução).

## 0. O que esta fase corrige em relação à Fase 3D

A Fase 3D avançou em integridade da letra, pareamento por ocorrência e desenho da trava, mas três afirmações dela estavam mais fortes do que a evidência permite. Esta fase as corrige sem apagar o histórico:

| Afirmação na 3D | Correção na 3E |
|---|---|
| “Definição matemática exata a partir do código realmente executado” e “modelo mais confiante naquele caminho forçado” (§3) | A fórmula é rastreável estaticamente a scripts/linhas específicos (seção 2), mas **não foi reproduzida nesta fase** (nenhum código foi executado) e o score é **compatibilidade do alinhamento condicionado**, nunca confiança calibrada, acurácia ou erro temporal (seção 1). |
| “Normalizações obrigatórias ao armazenar: `S_path/T`, `S_path/N_chars`…” (§3.2) | Essas razões **não existem no código nem nas saídas históricas inspecionadas**. São proposta de registro futuro, com denominadores inequívocos (seção 3), e **não** tornam o score calibrado nem comparável entre recortes, gravações, modelos ou fontes. |
| Estado `APROVADO_PARA_RENDER` (§5) | Renomeado e rebaixado para **`LIBERADO_PARA_RENDER_DIAGNOSTICO`**: significa só “nenhuma condição bloqueante da trava, neste protocolo, para gerar um vídeo diagnóstico privado de inspeção”. Não significa sincronia correta, qualidade validada, aprovação do REQ-SIN-06/G1/G2/G3 nem autorização de publicação (seção 4). |
| Trava descrita como se já operasse fail-closed (§5) | A trava histórica executada **só imprimia flags e renderizava mesmo assim** (seção 2.4). A trava fail-closed é desenho normativo futuro, ainda não implementado nem testado. |
| “Nenhum candidato elegível hoje” (§7) | Preservado como retrato do inventário passivo da 3D. Depois dele, Angelo deu uma autorização privada específica e limitada para um único piloto em outra gravação local (seção 6). Isso não reescreve o inventário nem vira licença geral. |

Regra de leitura de todo o documento: **score alto (perto de zero) não aprova nada; score baixo não reprova sozinho a sincronia; concordância mix×stem não é verdade; e nenhum estado da trava é validação de qualidade.** Qualidade temporal só pode ser afirmada contra referência humana independente e cega (seção 5), que continua sendo desenho no papel.

## 1. O que o score CTC é — e o que ele nunca é

### 1.1 Definição semântica

O score é uma medida de **compatibilidade entre o áudio e a sequência de texto imposta**, sob um modelo, um pré-processamento e um caminho de alinhamento específicos. Formalmente: dado o recorte, o modelo produz `logp[t, v]` (log-softmax por quadro) e o alinhamento forçado escolhe, entre todos os caminhos CTC válidos para aquela letra expandida, o caminho de maior soma. O score resume esse caminho vencedor.

Ele é **condicionado** a tudo isto ao mesmo tempo:

- à letra expandida imposta (inclusive se ela estiver errada — o alinhamento forçado sempre encaixa a sequência, esticando-a se preciso, como ocorreu na primeira versão do segundo teste);
- ao modelo e à revisão usados, ao vocabulário e ao token blank;
- ao pré-processamento (reamostragem para 16 kHz, mono, normalização zero-mean/unit-var da utterance inteira);
- à fonte (mixagem ou stem são áudios diferentes, com distribuições diferentes);
- ao recorte exato (início, fim, silêncios e caudas incluídos).

Mudar qualquer um desses fatores muda o score sem que a sincronia tenha mudado. Por isso:

- **Não é confiança calibrada.** Não existe mapeamento demonstrado de “score = X” para “probabilidade de a fronteira estar certa”. Nenhum conjunto de calibração foi coletado; o limiar −5 é alerta histórico exploratório, não ponto calibrado.
- **Não é acurácia.** Acurácia temporal é distância entre fronteira estimada e fronteira de referência humana independente. O score não contém nenhuma referência humana.
- **Não é erro temporal.** Ele não tem unidade de tempo, não indica direção do erro (adiantado/atrasado) nem magnitude em milissegundos. Score bom já coexistiu com erro grande no projeto (confiança alta com erro > 1 s registrada nas fases anteriores; e a letra errada do segundo teste ainda produziu caminho completo e scores por palavra).
- **Não é probabilidade da letra.** O valor de caminho é a soma de log-probabilidades do **único melhor caminho** (Viterbi), não a probabilidade marginal da sequência somada sobre todos os caminhos CTC (forward). São grandezas diferentes; chamar `S_path` de “log-probabilidade da transcrição” é incorreto.
- **Não compara fontes como verdade.** Mixagem e stem têm scores em escalas práticas diferentes (o stem remove instrumentos, mas pode apagar/inventar ataque). Score maior no stem não prova que o tempo do stem é o certo; score menor na mixagem não prova que ela está errada.

Uso legítimo, e só este: **sinal de triagem interna** — marcar ocorrências para revisão humana e detectar incompatibilidade grosseira entre letra imposta e áudio (ex.: repetição omitida derrubou o score de caminho da mixagem de −455,6 para −633,8 no segundo teste; a comparação válida aí é mesmo recorte, mesma fonte, mesmo modelo, só a letra mudou). Mesmo nesse uso, quem decide é a revisão registrada, não o número.

### 1.2 Fórmulas exatas (como o código as computa)

Notação: `T` = nº de quadros de emissão do recorte; grade nominal de 50 quadros/s; sequência alvo = caracteres da letra expandida unidos por separador `|`; estados CTC = `blank, c0, blank, c1, …, blank`.

1. **Score de caminho (bruto)**
   `S_path = max_{caminho válido} Σ_{t=0..T-1} logp[t, estado(t)]`
   Inclui **todos** os quadros: blanks, separadores e caracteres. Unidade: soma de log-probabilidades por quadro (adimensional, ≤ 0). Cresce em magnitude com a duração e com a quantidade de silêncio/instrumental incluída. Não comparável entre recortes de durações diferentes.

2. **Score de caractere**
   Para o caractere `i`, sejam `F_i` os quadros em que o caminho vencedor está no estado desse caractere:
   `s_i = (1/|F_i|) · Σ_{t∈F_i} logp[t, c_i]` (média por quadro atribuído).
   Se `|F_i| = 0`, o código histórico produz span `None` (ver seção 2.3: o tratamento `AUSENTE` da 3D é proposta, não comportamento executado). Quadros de blank e de separador **não** entram em `s_i`.

3. **Score de palavra (o histórico “score médio”)**
   Para a palavra `w` com `k` caracteres (separador excluído):
   `S_w = (1/k) · Σ_j s_{c_j}` — **média das médias de caractere**.
   Consequências que precisam ficar explícitas em qualquer log:
   - caractere com muitos quadros pesa o mesmo que caractere com um quadro; duração não pondera;
   - um caractere colapsado pode ser escondido pela média dos demais — por isso o pior caractere (`min_j s_{c_j}`) deve acompanhar `S_w` em registros futuros (proposta; não existe nas saídas históricas);
   - palavra de 1 caractere tem `S_w = s_1`, variância alta; a regra histórica excluía palavras de 1 letra do alerta de score — exclusão registrada, nunca silenciosa;
   - `k` conta caracteres ortográficos da forma normalizada (minúsculas, sem acento), não fonemas nem sílabas. “ch” são 2 caracteres para o denominador, embora seja um ataque só.

4. **Tempos derivados do mesmo caminho** (para não confundir com o score): início da palavra = quadro inicial do primeiro caractere ÷ 50; fim = (quadro final exclusivo do último caractere) ÷ 50. São tempos do caminho vencedor na grade nominal, antes de qualquer refino de ataque/continuidade e antes de curadoria.

### 1.3 Limiar −5: estatuto correto

- Origem: regra de sanidade criada após a quebra em “a flor”, junto com a divergência de início > 0,30 s. Nasceu de um caso, não de calibração.
- Estatuto: **alerta exploratório de revisão**. Não é critério validado, não é portátil entre modelos, gravações, fontes ou comprimentos de palavra, e não deve ser descrito como “confiança mínima”.
- Operação proposta (seção 4): `S_w < −5` numa fonte ⇒ `REVISAR`; nas duas fontes (palavra com mais de 1 caractere) ⇒ `BLOQUEADO_SCORE` até resolução registrada. Nenhum `S_w ≥ −5`, isolado ou nas duas fontes, libera ocorrência.
- Qualquer limiar futuro exige calibração pré-registrada em conjunto de desenvolvimento separado do conjunto de avaliação, contra referência humana (seção 5.6), com distribuição por estrato (comprimento da palavra, posição, repetição, fonte) publicada antes do uso. Recalibrar no próprio caso que se quer julgar é proibido.

## 2. Rastreabilidade da fórmula ao código — e onde ela para

Leitura estática dos scripts existentes. Hashes SHA-256 dos arquivos lidos, para amarrar esta análise a versões exatas:

| Arquivo | SHA-256 |
|---|---|
| `~/workspace/motor-validacao/sin06-fase2/alinhamento_ctc.py` | `a3570f3cede5fa04669150af3c3240cf71aad56ed333b231451bbcca9298f8a9` |
| `~/workspace/motor-validacao/sin06-transferencia2-correcao/alinhar_corrigido.py` | `28b4deb53e81a11b7225f0755be56e0d41ac34292088f058970fd8bd1e75d82d` |
| `~/workspace/motor-validacao/sin06-transferencia2-correcao/investigar.py` | `f45726491b72036362164300a875ac1716892c61eea86117ff6005e69bc79b04` |
| `~/workspace/motor-validacao/sin06-transferencia2-correcao/refinar_render.py` | `282548ad3cf450bc7fb83ae5b3619a31228b80249338f59fdbee2c1971e210ed` |

### 2.1 Mapa fórmula → script/linhas

| Grandeza | Onde está no código | Observação |
|---|---|---|
| Emissões `logp[t, v]` | `alinhamento_ctc.py:33–39` (`emissions`): normalização da utterance inteira (linha 36) + `log_softmax` (linha 39) | Sem máscara de atenção; a normalização depende do recorte inteiro, então o mesmo trecho dentro de recortes diferentes pode gerar emissões diferentes. |
| Carregamento/reamostragem | `alinhamento_ctc.py:28–31` (`load16k`, librosa, 16 kHz, mono) | Filtro de reamostragem e bordas não são registrados nas saídas. |
| Estados CTC e Viterbi | `alinhamento_ctc.py:50–92` (`viterbi_ctc`); estados com blank intercalado nas linhas 55–59; transições ficar/avançar 1/avançar 2 (com proibição de pular blank entre tokens iguais) nas linhas 64–75 | Desempate por `>` estrito: em empate, prefere “ficar”, depois “veio de s−1”. Empates não são registrados; caminhos alternativos de mesmo score são invisíveis na saída. |
| `S_path` | `alinhamento_ctc.py:92`: `max(dp[S-1], dp[S-2])`; arredondado a 1 casa em `align` (linha 119) e em `alinhar_corrigido.py:18` | É o máximo de Viterbi, não a marginal CTC (seção 1.1). |
| `s_i` (score de caractere) | `alinhamento_ctc.py:90–91`: média de `logp[frames, token]` sobre os quadros do estado; span `None` se nenhum quadro (linhas 87–88) | Só quadros do próprio caractere; blank/separador fora. |
| Sequência alvo e separador | `alinhamento_ctc.py:95–96` e `alinhar_corrigido.py:13`: `"|".join(WORDS)`, ids via `vocab[c]` | Caractere fora do vocabulário ⇒ `KeyError` (falha dura, sem estado registrado). A normalização da letra (sem acento etc.) é manual, na constante `WORDS`; não há função de normalização rastreável. |
| Tempos por caractere/palavra | `alinhamento_ctc.py:98–118` (`fps = 50.0` fixo, linha 98; início/fim nas linhas 104–105 e 117); `alinhar_corrigido.py:17` | Ver mapeamento de quadros na seção 2.2. |
| `S_w` (score de palavra) | **Só** em `alinhar_corrigido.py:17`: `sum(c[2] for c in cs)/len(cs)`, com `cs` = spans dos caracteres da palavra (separador pulado por `pos += len(w)+1`, linha 16) | Na Fase 2 (`alinhamento_ctc.py:117–118`) a palavra **não tem campo de score**; só caracteres têm. Portanto “score médio de palavra” não é grandeza da Fase 2 — nasceu no script de correção do segundo teste. |
| Greedy (evidência fraca de letra) | `alinhamento_ctc.py:41–48`; tempos por corrida de token em `investigar.py:11–14` | Greedy colapsa repetições e remove blank; não é transcrição confiável nem referência temporal. |
| Guardrail histórico | `refinar_render.py:12–17` | Ver seção 2.4: só sinaliza, não bloqueia. |

Saídas históricas conferidas (só estrutura/campos, sem reprocessar): `resultados_fase2.json` traz `path_score`, `frames`, `chars[].score`, `words[]` **sem** score de palavra; `ctc_corrigido.json` traz `words[].score` e `path_score`, mas **não** traz `T` (nº de quadros), scores por caractere, quadros por caractere nem pior caractere. Ou seja: a partir das saídas salvas do segundo teste, `S_w` não pode ser decomposto nem auditado por caractere; só o script permite saber a fórmula.

### 2.2 Mapeamento quadro → tempo: assumido, não comprovado

O código converte quadro em segundo dividindo por 50,0 fixo (`alinhamento_ctc.py:98,104–105`; `alinhar_corrigido.py:17`; `investigar.py:13`). Isso embute três suposições **não demonstradas** em nenhum documento ou teste do projeto:

1. que a taxa de quadros do modelo é exatamente 50/s para qualquer duração de entrada (o comentário “50 fps” na linha 39 é declaração, não medição);
2. que o quadro `t` corresponde ao intervalo `[t/50, (t+1)/50)` do áudio de entrada, sem deslocamento (offset) de campo receptivo, padding convolucional ou borda de reamostragem;
3. que início = primeiro quadro do caractere e fim = fim exclusivo do último quadro são as fronteiras certas a reportar (em vez de centro do quadro, por exemplo).

Consequências honestas:

- A resolução nominal é 20 ms/quadro; tempos com 3 casas decimais nas saídas são aritmética de grade (`quadro/50`), não precisão de 1 ms.
- Um offset sistemático de até ~1 quadro (ou mais, se o campo receptivo deslocar) não seria detectado pelo score nem pela concordância mix×stem, porque as duas fontes usam o mesmo mapeamento. Só referência humana independente detectaria esse viés comum.
- Qualquer afirmação futura de erro temporal precisa declarar o mapeamento como hipótese e, idealmente, medi-lo (ex.: sinais sintéticos com ataque conhecido em material de desenvolvimento — desenho futuro, não executado aqui).

### 2.3 Reconstrução não reproduzida — declaração explícita

Para não repetir o excesso da 3D:

- **Rastreável estaticamente:** as fórmulas de `S_path`, `s_i` e `S_w` acima, nos scripts e linhas citados, nas versões com os hashes da tabela.
- **Não reproduzido nesta fase:** nenhum valor numérico foi recalculado (proibido processar áudio nesta fase). Os números citados (−633,8 → −455,6; “flor” com score −7,2 na versão errada; concordância ≤ 0,08 s após a correção) vêm do fechamento do segundo teste, não de reexecução.
- **Não rastreável aos scripts inspecionados:** o script da **primeira** versão do segundo teste (letra de 34 palavras) não está nas pastas lidas (`sin06-fase2/`, `sin06-transferencia2-correcao/`). Logo, o score −7,2 de “flor” e o `S_path` −633,8 da versão errada são valores reportados, cuja fórmula presumivelmente é a mesma, mas **sem script/linhas próprios para conferir**. Declarado como reconstrução não reproduzida, não como fato auditado.
- **Propostas da 3D sem correspondente no código:** `s_i = AUSENTE` como estado tratado (no código, span `None` faria `alinhar_corrigido.py:17` falhar ao indexar `cs[0][0]`/`c[2]`; não há caminho de “score inválido ⇒ trava”), normalizações por quadro/caractere, pior caractere, pareamento por chave `(seq, texto, rep_index)` (o guardrail histórico pareia por posição via `zip`, seção 2.4) e divergência de fim `Δfim` na trava (o histórico só olha início). Tudo isso é desenho futuro e deve ser rotulado assim onde for usado.

### 2.4 A trava histórica não era fail-closed

`refinar_render.py:14–17` percorre `zip(mix, stem)` (pareamento posicional, sem chave de ocorrência), sinaliza `abs(start_mix − start_stem) > 0,30` e `score < −5` nas duas fontes para palavras com mais de 1 letra, imprime `flags` — e o script segue para refino e render incondicionalmente (linhas 18 em diante). Não há parada, estado por ocorrência, registro de resolução nem impedimento de render. Além disso, as comparações usam valores já arredondados vindos do JSON (inícios a 3 casas, scores a 3 casas).

Exemplo real do limite: no resultado corrigido, o “de” inicial divergia 1,34 s entre fontes (stem 0,02 s × mixagem 1,36 s) e o score do stem era −13,257 contra −0,013 da mixagem. Pela regra histórica, isso gera flag de divergência (não de score, pois só uma fonte está abaixo de −5) — e mesmo assim o vídeo diagnóstico foi gerado, com o conflito preservado e decidido por curadoria. Isso foi razoável como diagnóstico, mas prova que **“trava” até aqui significava aviso, não bloqueio**. A seção 4 define a trava de verdade, como norma futura.

## 3. Denominadores e campos inequívocos (registro futuro)

Objetivo: ninguém precisar adivinhar o que um número divide. Cada campo abaixo tem nome que carrega numerador e denominador. Guardar sempre o bruto e as contagens; razões são derivadas e descartáveis.

### 3.1 Dicionário de campos por execução/fonte

| Campo | Definição inequívoca |
|---|---|
| `fonte` | `mixagem` ou `stem`, com hash do áudio e do recorte (início/fim na faixa, duração). |
| `modelo_id` + `modelo_revisao` + hash do vocabulário | Identidade completa; score sem isso é órfão. |
| `letra_expandida_hash` + `n_palavras` | Sequência imposta exata, com repetições. |
| `n_tokens_alvo_com_separador` | Caracteres + separadores `|` (comprimento da sequência CTC sem blanks). |
| `n_caracteres_sem_separador` | Só caracteres das palavras. |
| `n_quadros_T` | Quadros de emissão do recorte (denominador de qualquer razão por quadro). |
| `score_caminho_viterbi_soma_logp` | `S_path` bruto, sem arredondar no armazenamento (arredondamento é só exibição). |
| `razao_descritiva_score_caminho_por_quadro` | `S_path / n_quadros_T`. Nome diz “razão descritiva” de propósito: não é normalização calibrada. |
| `razao_descritiva_score_caminho_por_token_com_separador` | `S_path / n_tokens_alvo_com_separador`. Se também for guardada a variante sem separador, nome próprio: `..._por_caractere_sem_separador`. Nunca um campo genérico “score normalizado”. |

### 3.2 Dicionário de campos por ocorrência (chave `seq, texto_normalizado, rep_index`)

| Campo | Definição inequívoca |
|---|---|
| `n_caracteres_palavra_k` | Denominador de `S_w`; separador fora; forma normalizada. |
| `score_palavra_media_das_medias_caractere` | `S_w = (1/k) Σ s_{c_j}`, sem arredondar no armazenamento. |
| `scores_caractere[]` com `n_quadros_atribuidos_caractere` por caractere | Permite decompor `S_w` e ver caractere com 1 quadro pesando igual a caractere longo. |
| `score_pior_caractere` | `min_j s_{c_j}` e qual caractere é. |
| `quadro_inicio_primeiro_caractere`, `quadro_fim_exclusivo_ultimo_caractere` | Tempos brutos em quadros, ao lado dos segundos derivados e da regra de conversão declarada (÷50, hipótese da seção 2.2). |
| `estado_score` | `ok`, `ausente` (caractere sem quadro), `invalido` (token fora do vocabulário, sequência vazia, `T` insuficiente) — estados futuros; hoje o código falharia ou produziria `None` sem estado. |

### 3.3 Por que nenhuma razão torna o score comparável

- **Por quadro:** adicionar silêncio/instrumental ao recorte muda `T` e dilui a razão, sem mudar a sincronia das palavras. Recorte “mais folgado” parece melhor ou pior conforme o blank seja fácil ou difícil para o modelo.
- **Por caractere/token:** penaliza letra longa e premia letra curta; incluir ou não separadores muda o denominador sem mudar o áudio. Duas letras diferentes sobre o mesmo áudio não viram comparáveis por dividir.
- **Entre fontes:** mixagem e stem têm distribuições de `logp` diferentes por construção; a mesma razão numérica não significa a mesma coisa.
- **Entre modelos/revisões/pré-processamentos:** vocabulário, blank e normalização mudam a escala prática; limiar não viaja.
- **Entre palavras:** `S_w` mistura comprimento, fonética (fricativa × vogal), posição e repetição. Comparar `S_w` de “flor” com o de “assim” como se fosse a mesma régua é erro de leitura; no máximo, estratifica-se para revisão.

Portanto: razões podem ser guardadas para descrição e triagem **dentro** da mesma execução/fonte/modelo/letra, sempre com o denominador no nome. Qualquer frase do tipo “score normalizado de X indica boa sincronia” está proibida nos relatórios do motor até existir calibração contra referência humana (seção 5.6).

### 3.4 Arredondamento e comparação com limiar

Histórico: comparações usaram valores arredondados (seção 2.4). Regra futura: armazenar e comparar **sem arredondar**; arredondar só na exibição, declarando casas. Mudança de comportamento em relação ao histórico deve ser registrada como versão nova da regra, não aplicada retroativamente aos números publicados.

## 4. Trava pré-render fail-closed: precedência e transições

Desenho normativo futuro (não implementado). Vale por ocorrência e agrega para o trecho. Princípio: **dúvida, ausência ou conflito nunca viram liberação automática**; e liberação para diagnóstico nunca vira validação.

### 4.1 Estados

| Estado | Significado | Render diagnóstico automático? |
|---|---|---|
| `NAO_AVALIADO` | Entrada ainda não passou por todas as checagens (estado inicial). | Não |
| `BLOQUEADO_LETRA` | Letra expandida não resolvida: omissão/duplicação/substituição/incerteza sem decisão registrada (Fase 3D, seção 2). | Não — nem alinhar |
| `INCONCLUSIVO_PAREAMENTO` | Chave de ocorrência ausente/duplicada numa fonte, ordem invertida, intervalo impossível ou fonte ausente/inválida. | Não |
| `BLOQUEADO_TRECHO` | Conflito local com propagação (deriva em cadeia a partir de uma ocorrência). | Não |
| `BLOQUEADO_DIVERGENCIA` | `Δinício > 0,30 s` ou `Δfim > 0,30 s` entre fontes, por chave (limiar exploratório; `Δfim` é regra nova em relação ao histórico, que só olhava início). | Não |
| `BLOQUEADO_SCORE` | Score inválido/ausente em qualquer fonte, ou `S_w < −5` nas duas fontes (palavra com > 1 caractere). | Não |
| `REVISAR_CENSURA` | Ocorrência tocando borda do recorte sem decisão registrada. | Não, até decidir |
| `REVISAR` | `S_w < −5` numa fonte só; divergência ≤ 0,30 s com letra incoerente; elisão/vocalização/backing aguardando decisão. | Não, até curadoria registrada |
| `LIBERADO_PARA_RENDER_DIAGNOSTICO` | Todas as ocorrências resolvidas sob este protocolo; permitido gerar **um** vídeo diagnóstico privado para inspeção humana. | Sim, só diagnóstico privado |

`LIBERADO_PARA_RENDER_DIAGNOSTICO` **não** significa: sincronia correta, sincronia “perfeita”, qualidade aprovada, REQ-SIN-06/G1/G2/G3 cumpridos, vídeo publicável ou método validado. Significa apenas que a trava não encontrou condição bloqueante com os sinais disponíveis — sinais que, como a seção 1 estabelece, não medem erro temporal. Um trecho pode estar liberado e ainda assim estar errado ao ouvido; é exatamente para descobrir isso que o diagnóstico existe.

### 4.2 Precedência (quando várias condições coexistem)

O estado da ocorrência é o de **maior precedência** entre as condições presentes; o estado do trecho é o de maior precedência entre as ocorrências. Todas as condições presentes continuam registradas no log, mesmo as mascaradas pela precedência.

1. `BLOQUEADO_LETRA` — sem letra resolvida, nada abaixo é interpretável.
2. `INCONCLUSIVO_PAREAMENTO` — sem pareamento confiável, divergência e score comparados não têm referente.
3. `BLOQUEADO_TRECHO` — propagação contamina vizinhas; resolver desde a primeira ocorrência divergente.
4. `BLOQUEADO_DIVERGENCIA`
5. `BLOQUEADO_SCORE`
6. `REVISAR_CENSURA`
7. `REVISAR`
8. `LIBERADO_PARA_RENDER_DIAGNOSTICO` — só se nenhuma condição acima existir em nenhuma ocorrência.
9. `NAO_AVALIADO` — precede qualquer liberação: trecho não avaliado por completo nunca está liberado, mesmo sem flags.

Exemplos de aplicação: letra omitida + divergência grande + score baixo ⇒ `BLOQUEADO_LETRA` (foi o caso real da primeira versão do segundo teste; corrigir a letra e reavaliar, não “ajustar tempos”). Divergência de borda censurada sem decisão + score baixo numa fonte ⇒ `REVISAR_CENSURA` como estado, com o `REVISAR` de score também no log. Uma única ocorrência em `REVISAR` bloqueia a liberação do trecho inteiro até resolução registrada.

### 4.3 Transições permitidas e proibidas

| De | Para | Gatilho obrigatório |
|---|---|---|
| `NAO_AVALIADO` | qualquer estado avaliado | Execução completa das checagens (letra → pareamento → divergência/score/censura), com log. |
| `BLOQUEADO_LETRA` | `NAO_AVALIADO` | Letra corrigida e versionada (antes/depois, autor, motivo) **e** reavaliação completa. Nunca direto para liberado. |
| `INCONCLUSIVO_PAREAMENTO` | `NAO_AVALIADO` | Fonte/chave corrigida ou decisão registrada que restaure pareamento confiável, e reavaliação. Propostas das duas fontes preservadas. |
| `BLOQUEADO_TRECHO` / `BLOQUEADO_DIVERGENCIA` / `BLOQUEADO_SCORE` | `NAO_AVALIADO` | Causa diagnosticada e registrada (não só sintoma), correção na entrada/regra versionada, reavaliação desde a primeira ocorrência afetada. |
| `REVISAR` / `REVISAR_CENSURA` | `NAO_AVALIADO` | Curadoria registrada por ocorrência (autor, motivo, antes/depois, alternativa rejeitada preservada) e reavaliação das checagens afetadas. |
| qualquer estado avaliado sem condições | `LIBERADO_PARA_RENDER_DIAGNOSTICO` | Reavaliação completa limpa, com log integral (seção 4.4). |
| `LIBERADO_PARA_RENDER_DIAGNOSTICO` | `NAO_AVALIADO` | Qualquer mudança de entrada, regra, modelo ou letra invalida a liberação anterior. Liberação não é reutilizável entre versões. |

Proibido em qualquer transição:

- editar flag/estado manualmente para liberar, sem corrigir causa e reavaliar;
- deslocamento global silencioso para “resolver” divergência local;
- curadoria apagar a saída automática (automático e curado coexistem, versionados);
- tratar score ≥ −5, divergência ≤ 0,30 s ou concordância mix×stem como prova de acerto para pular checagem;
- gerar vídeo de trecho bloqueado e apresentá-lo como candidato/diagnóstico liberado. Se um dia for necessário inspecionar visualmente um trecho bloqueado, isso exige autorização explícita de exceção, rotulagem visível do estado no próprio vídeo/log e **não** muda o estado para liberado — é inspeção forense, não liberação.

### 4.4 Log mínimo para qualquer liberação

Sem log completo, o render não é evidência: hashes de letra de referência, letra expandida, greedy por fonte, áudios/recorte; modelo e revisão; parâmetros e versão da regra da trava congelados; tabela por chave com tempos e campos da seção 3 nas duas fontes, `Δinício`, `Δfim`, condições presentes, estado por precedência; decisões de curadoria; hash dos tempos finais e do vídeo diagnóstico. O log deve declarar os limiares como exploratórios e o mapeamento quadro→tempo como hipótese (seção 2.2).

## 5. Protocolo de validação humana independente e cega (só no papel)

Desenho para quando Angelo decidir executar. **Nenhum contato, cotação, contratação, pagamento ou coleta foi feito ou é autorizado por este documento.** A Fase 3C (seções 3–4) já desenhava a base; esta seção a consolida e amarra score/trava à validação, sem executá-la.

### 5.1 Pergunta e separação desenvolvimento × reservado

- Pergunta: qual é o erro temporal das fronteiras produzidas pelo método, por tipo de fronteira e estrato, contra referência humana independente — e qual é o comportamento da trava (libera o que está errado? bloqueia o que está certo?)?
- **Desenvolvimento:** recortes já usados (incl. “Chove Chuva”) servem só para depurar e calibrar; nenhum número deles entra em veredito.
- **Reservado:** recortes novos e autorizados, nunca vistos por ajuste de parâmetro. Especificação, código, parâmetros, limiares da trava, tolerâncias e plano de análise congelados com hash **antes** de abrir o reservado. Mudança pós-resultado = versão nova e reservado novo.
- Composição estratificada pré-registrada: vozes/gêneros variados e casos difíceis (fricativa inicial, consoante fraca, melisma/vogal prolongada, vibrato, ligação/elisão, entrada após introdução, sobreposição/coro, mascaramento instrumental, cauda de reverberação, censura de borda). Tamanho da amostra definido antes, por precisão desejada dos intervalos (não por número inventado neste rascunho), e registrado no pré-registro.

### 5.2 Referência humana: independência e cegamento

- Anotadores marcam fronteiras **sem ver** saída do sistema, scores, estados da trava, versões anteriores, tempos de Angelo nem marcações uns dos outros. Ordem dos recortes randomizada, identificadores neutros, ferramenta que registre tipo de fronteira (ataque consonantal, vozeamento, núcleo, fim fonético, fim lexical — Fase 3C, seção 1.3).
- Cada marcação traz **intervalo de incerteza** (início/fim plausíveis), não só ponto. Evento sem consenso perceptivo é registrado como ambíguo, não forçado a um número.
- Dupla anotação integral do reservado. Divergência entre anotadores acima de limiar pré-registrado vai a adjudicador cego às identidades; marcações originais e adjudicada preservadas separadamente.
- Concordância entre anotadores reportada **antes** de comparar com o sistema, por tipo de fronteira e estrato. Estrato onde a referência humana é instável ⇒ resultado inconclusivo naquele estrato, sem culpar nem absolver o sistema.
- Angelo é avaliador perceptivo final dos diagnósticos, **não** anotador da referência; tempos ditados por ele são referência parcial histórica, com margem, fora do reservado.
- Quem desenvolve/ajusta o sistema não anota o reservado; conflitos de interesse declarados no papel antes de qualquer execução.

### 5.3 Braços comparativos (mesmos recortes, mesma referência)

1. **B-CTC:** âncora CTC sozinha.
2. **B-AUTO:** CTC + refino acústico automático, sem curadoria — único braço que pode demonstrar automação. A trava roda sobre ele e seus estados são registrados antes de ver a referência.
3. **B-ASSIST:** CTC + refino + curadoria humana versionada — mede qualidade assistida e custo de correção (taxa de eventos corrigidos, tempo por evento/minuto de áudio).

### 5.4 Métricas pré-registradas

- Erro assinado e absoluto por tipo de fronteira (ms), contra ponto adjudicado e contra intervalo de incerteza (dentro/fora); mediana, P90, P95 sempre com N e distribuição por estrato. Média sozinha não decide.
- Cobertura, taxas de inconclusivo/conflito/censurado por braço; palavra e sílaba separados (sílaba só com anotação fonética competente; agrupamento ortográfico não gera métrica de sílaba).
- Tolerâncias numéricas (proposta histórica ±100 ms palavra / ±80 ms sílaba) só viram critério com aprovação explícita de Angelo **antes** do reservado. Proibido escolher limite depois de ver resultado.
- Regra de parada: se nenhum braço atingir os critérios pré-registrados, o resultado é inconclusivo/reprovado naquele escopo, sem aprovação forçada e sem reajuste sobre o reservado. REQ-SIN-06/G1/G2/G3 só mudam com essa evidência + revisão independente.

### 5.5 Direitos, privacidade e obtenção de anotadores (planejamento)

- Só material com autorização/licença registrada por recorte; áudio/vídeo protegido não é publicado; acesso de anotadores mínimo, em ambiente controlado, sem cópia/redistribuição, com descarte ao fim — tudo a desenhar e aprovar antes de qualquer acesso real. Autorização de piloto privado (seção 6) **não** autoriza acesso de terceiros.
- Opções de obtenção já levantadas na Fase 3C (profissionais de fonética/transcrição, músicos/editores experientes, plataforma com qualificação, painel pequeno recorrente) permanecem opções no papel, com vantagens/riscos lá registrados. Competência mínima: português brasileiro fluente, audição normal declarada, experiência demonstrável e teste de qualificação em material de desenvolvimento com critério pré-registrado.
- Custo apenas como estrutura de planejamento (por minuto de áudio × anotadores × rodadas + adjudicação + qualificação), sem valores, cotações ou compromisso. Pagamento nunca condicionado a “aprovar” o sistema.

### 5.6 Como score e trava entram na validação (sem circularidade)

- Score e estados da trava são **objetos de avaliação**, não juízes: no reservado, mede-se, contra a referência humana, se ocorrências liberadas têm erro dentro da tolerância (taxa de liberação indevida), se bloqueadas/revisadas concentram os erros grandes e qual o custo em bloqueios desnecessários.
- Calibração de qualquer limiar de score/divergência só em desenvolvimento, congelada antes do reservado. Se o score não discriminar erro humano no desenvolvimento, ele permanece sinal de triagem fraca e o relatório deve dizer isso, sem maquiagem de “normalização”.
- Concordância mix×stem continua sendo diferença entre vistas em todas as tabelas, nunca coluna de “erro”.

## 6. Autorização: retrato anterior e autorização privada específica

Duas coisas distintas, ambas preservadas sem se anularem:

1. **Retrato anterior (Fase 3D, seção 7):** no inventário passivo de metadados locais, **nenhum candidato previamente autorizado** foi encontrado para piloto em outra gravação/voz — havia arquivos locais de outras vozes, mas nenhuma autorização documentada para a gravação exata naquele uso. Arquivo local não é autorização. Esse retrato continua verdadeiro para o momento e o método daquele inventário.
2. **Autorização privada específica posterior:** em **2026-12-15 às 06:34**, Angelo autorizou **um único piloto em outra gravação local**, em uso privado de diagnóstico. Escopo estrito:
   - um piloto só, numa gravação local específica — a identificação exata da gravação/edição e do trecho deve ser registrada antes de qualquer processamento futuro; este rascunho não a inventa nem a executa;
   - uso privado de diagnóstico, nos moldes do protocolo inter-gravação da Fase 3D (seção 8) já corrigido por esta fase (score como compatibilidade, trava da seção 4, `LIBERADO_PARA_RENDER_DIAGNOSTICO` sem valor de validação);
   - **não** é licença geral: não se estende a outras faixas, vozes, recortes, repetições do piloto, publicação, uso comercial ou acesso de anotadores/terceiros;
   - não altera o estatuto do REQ-SIN-06/G1/G2/G3, não substitui a validação humana da seção 5 e não transforma resultado de um piloto em generalização.

Nada nesta fase executa esse piloto. Ele depende de etapa própria, com protocolo congelado e registro prévio da gravação autorizada, quando Angelo mandar.

## 7. Estado, limites e próximo passo

- Fase 3E é correção documental: score rebaixado a compatibilidade condicionada, rastreabilidade delimitada (com reconstrução não reproduzida declarada), denominadores inequívocos sem promessa de comparabilidade, trava fail-closed com precedência/transições e liberação só para diagnóstico, validação humana cega desenhada no papel e autorização privada específica registrada sem virar licença geral.
- Nada foi executado acusticamente, nenhum vídeo foi gerado, nenhum anotador foi contatado, nenhum arquivo além deste rascunho foi criado ou alterado, e nada foi publicado.
- REQ-SIN-06 e G1/G2/G3 seguem pendentes; tolerâncias seguem sem aprovação; E4 humano REV2 inalterado.
- Próximo passo depende de revisão independente deste rascunho e de decisão de Angelo: executar o piloto único autorizado sob protocolo congelado, ou priorizar o desenho executável da validação humana. Sem nova decisão, parado.
