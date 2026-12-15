# Auditoria cruzada do dossiê de proveniência V001–V050 — motor de vídeos musicais

**Data:** 2026-12-14. **Instrução:** `INSTRUCAO-MUSE-AUDITORIA-CRUZADA-DOSSIE-V001-V050.md`. Controle de qualidade documental: compara linha a linha o dossiê (`etapa-4-pesquisa-visual/etapa-vertical/DOSSIE-PROVENIENCIA-V001-V050.md`, commit `bbc17d1`) com as 50 análises originais e as correções de auditoria relacionadas. Não altera análises, dossiê ou classificações; não promove nem rebaixa nenhum estado; não declara aprovação do corpus; sem novas referências, sem código/arquitetura. NIMBO é outro projeto e não é nome deste motor.

## Método

Cinco frentes de 10 IDs (V001–V010, V011–V020, V021–V030, V031–V040, V041–V050). Em cada ID, comparação lado a lado das verificações 1–7 e 9 da instrução: URL/plataforma/identificador/perfil/obra; data de publicação e forma de representação; resolução/proporção/duração/FPS/codec/frames/SHA-256 separando arquivo local original de consulta atual de metadados; verticalidade/área ativa sem transformar 9:16 em prova de concepção nativa; autoria separada por camada (edição, filmagem, performer, canal, música, assets) e coerência comprovado/indício com o critério publicado; licenças sem presumir autorização; ressalvas existentes (V006/V009, V020/V024/V028/V043/V044, V004/V005/V026/V027 e demais). Verificação 8 (contagens agregadas) recalculada programaticamente sobre as tabelas do dossiê. Nenhuma consulta de proveniência foi reexecutada; divergências foram resolvidas só nos documentos. Cada achado traz ID, campo, valor no dossiê, valor na análise/fonte, evidência, tipo, gravidade, impacto e correção recomendada, nos relatórios de frente reproduzidos integralmente abaixo.

## Resumo executivo

- **Transcrição fiel: 50/50.** Nenhum erro factual de transcrição foi encontrado. URL/identificador, plataforma, perfil, data, resolução/proporção, duração, FPS, codec, frames e SHA-256 conferem entre dossiê (incl. tabelas-resumo) e análises originais nas 50 referências.
- **Contagens agregadas conferem aritmeticamente:** 50 linhas de tabela e 50 seções, cada ID exatamente uma vez, sem omissão ou duplicação; **32 comprovado + 18 indício + 0 não verificável + 0 contraditório**; licença de reutilização localizada **0/50**; verticalidade indeterminada em V020, V024, V028, V043 e V044, preservada em todos os níveis do dossiê.
- **77 achados:** 0 crítica, **5 alta, 30 média, 42 baixa**. Por tipo: erro factual confirmado **0**; inconsistência entre documentos **19**; afirmação não sustentada **16**; lacuna sem evidência suficiente **34**; diferença temporal explicável **5**; limitação de ferramenta/plataforma **3**.
- O problema central não é transcrição, é **critério**: os cinco fragmentos do dossiê definem comprovado/indício com redações diferentes, e em pelo menos cinco casos o estado atribuído não segue o critério escrito do próprio fragmento (V004×V005, V010, V024, V026, V044; ver matriz). Aplicados os critérios como escritos, a contagem global poderia ir de 32/18 para algo entre 27/23 e 30/20, conforme a frente — **esta auditoria não rebaixa nenhum estado**; a decisão de uniformizar critério ou estados é do revisor/usuário.
- Segundo problema recorrente: **escopo do "comprovado"** — em vários IDs a tabela traz o estado sem qualificador, mas a evidência sustenta só publicação oficial ou edição, com filmagem/editor/música sem crédito (V013, V031–V035, V038, V040, V046, V048, V050).
- Terceiro: a metade "verificação de hoje" do dossiê **não é reproduzível a partir do staging** — nenhum JSON/log bruto da consulta de metadados foi arquivado; e codec/frames/SHA/bytes/área ativa são medição do arquivo local, não reconfirmação pela URL, distinção que o dossiê declara só para duração/FPS.

## Tabela dos 50 IDs

Estado como consta no dossiê (não alterado por esta auditoria); "achados" remete aos códigos dos relatórios de frente abaixo.

| ID | Estado no dossiê | Frente |
|---|---|---|
| V001 | comprovado | V001–V010 |
| V002 | comprovado | V001–V010 |
| V003 | comprovado | V001–V010 |
| V004 | comprovado (ressalva IA) | V001–V010 |
| V005 | indício | V001–V010 |
| V006 | indício | V001–V010 |
| V007 | indício | V001–V010 |
| V008 | indício | V001–V010 |
| V009 | indício | V001–V010 |
| V010 | comprovado (ressalva interface) | V001–V010 |
| V011 | comprovado | V011–V020 |
| V012 | comprovado | V011–V020 |
| V013 | comprovado | V011–V020 |
| V014 | comprovado | V011–V020 |
| V015 | comprovado | V011–V020 |
| V016 | indício | V011–V020 |
| V017 | comprovado | V011–V020 |
| V018 | indício | V011–V020 |
| V019 | indício | V011–V020 |
| V020 | indício | V011–V020 |
| V021 | indício | V021–V030 |
| V022 | comprovado | V021–V030 |
| V023 | comprovado | V021–V030 |
| V024 | comprovado (ressalvas abaixo) | V021–V030 |
| V025 | comprovado | V021–V030 |
| V026 | comprovado (ressalva de popularidade) | V021–V030 |
| V027 | comprovado | V021–V030 |
| V028 | comprovado (ressalva abaixo) | V021–V030 |
| V029 | indício | V021–V030 |
| V030 | comprovado | V021–V030 |
| V031 | Comprovado | V031–V040 |
| V032 | Comprovado | V031–V040 |
| V033 | Comprovado | V031–V040 |
| V034 | Comprovado | V031–V040 |
| V035 | Comprovado | V031–V040 |
| V036 | Indício | V031–V040 |
| V037 | Indício | V031–V040 |
| V038 | Comprovado | V031–V040 |
| V039 | Indício | V031–V040 |
| V040 | Comprovado | V031–V040 |
| V041 | indício | V041–V050 |
| V042 | indício | V041–V050 |
| V043 | indício | V041–V050 |
| V044 | comprovado | V041–V050 |
| V045 | indício | V041–V050 |
| V046 | comprovado | V041–V050 |
| V047 | comprovado | V041–V050 |
| V048 | comprovado | V041–V050 |
| V049 | comprovado | V041–V050 |
| V050 | comprovado | V041–V050 |

## Matriz de divergências priorizada

| Prioridade | Achado(s) | IDs | Tipo | Gravidade | Impacto | Destino recomendado |
|---|---|---|---|---|---|---|
| 1 | Critério comprovado/indício divergente entre fragmentos e não aplicado como escrito | V004×V005, V010, V024, V026, V044 | inconsistência | alta (5) | contagem 32/18 pode mudar | revisor decide: uniformizar critério único ou ajustar estados; não corrigir silenciosamente |
| 2 | "Comprovado" sem escopo na tabela onde só publicação/edição é ALTA | V013, V031–V035, V038, V040, V046, V048, V050 | afirmação não sustentada / lacuna | média–alta | leitura de proveniência completa maior que a evidência | qualificar escopo na tabela como já feito em parte dos IDs |
| 3 | Verificação de metadados sem evidência bruta arquivada | 50/50 | lacuna | média | metade "hoje" não reproduzível | arquivar JSON/logs da consulta ou declarar ausência |
| 4 | Codec/frames/SHA/bytes/área ativa só do arquivo local, distinção declarada só p/ duração/FPS | 50/50 | lacuna | média | "correspondência exata" extrapola a consulta | declarar origem de cada campo |
| 5 | Janelas de amostragem da área ativa omitidas (medição parcial lida como integral) | V014, V017, V018, V020, V036, V038 e denominadores V021/V036–V040 | lacuna / não sustentada | média | força vertical pode parecer maior | citar janela/denominador junto do valor |
| 6 | Autoria não separada por camada; "conta oficial" sem reconfirmação além do handle | V001–V010, V016–V020, V031–V035, V041–V050 | lacuna | média | proveniência completa superestimada | separar edição/filmagem/performer/canal/música/assets |
| 7 | Vertical nativo implícito fora da lista de indeterminadas | V021, V031–V040 e demais fortes | afirmação não sustentada | média | ausência da lista lida como natividade provada | declarar concepção nativa como inferência compositiva |
| 8 | Duração sem convenção contêiner×stream fora do V025; frames÷fps diverge | V002, V004, V009, V010, V011, V015, V021–V030 | inconsistência | média/baixa | precisão aparente maior que a medição | aplicar convenção do V025 a todos |
| 9 | Ressalvas truncadas/omitidas nas tabelas-resumo | V015, V024, V026, V028, V030, V034, V038, V041, V047, V050 | lacuna | baixa/média | tabela mais limpa que o detalhamento | resumir ressalva na tabela |
| 10 | Diferenças temporais de popularidade | V001–V050 (vários) | temporal | baixa | nenhum, tratadas corretamente | nenhuma correção; registrar deltas por ID se desejado |

## Correções propostas (sem alterar originais nesta etapa)

1. Publicar critério único de comprovado/indício e reaplicar aos 50, registrando qualquer mudança de estado e de contagem como correção explícita, nunca silenciosa.
2. Qualificar o escopo de todo "comprovado" na tabela-resumo (fonte, publicação, edição, performance) e separar autoria por camada.
3. Arquivar a evidência bruta da consulta de metadados (JSON/logs com data/hora/versão) ou declarar que não foi arquivada.
4. Declarar, por campo, origem local × consulta atual, incluindo codec, frames, SHA-256, bytes e área ativa.
5. Citar janela e denominador de cada medição de área ativa; declarar concepção vertical nativa como inferência, não medição.
6. Aplicar a convenção de duração do V025 (contêiner × stream) aos demais IDs.
7. Completar ressalvas truncadas nas tabelas-resumo e sinalizar handles/dados vindos só da consulta atual.

Nenhuma correção acima foi aplicada nesta auditoria. Análises, dossiê e classificações permanecem como publicados.

## Achados detalhados por frente

Os cinco relatórios abaixo são reproduzidos integralmente, com tabela por ID e cada achado completo (ID, campo, valor no dossiê, valor na análise/fonte, evidência, tipo, gravidade, impacto, correção recomendada).


---

# Auditoria cruzada documental — frente V001–V010

**Escopo e método.** Comparação linha a linha entre (a) o resumo/método globais e o fragmento V001–V010 de `etapa-4-pesquisa-visual/etapa-vertical/DOSSIE-PROVENIENCIA-V001-V050.md` (fragmento nas linhas 28–220, tabela-resumo nas linhas 65–80), (b) as análises completas `etapa-4-pesquisa-visual/etapa-vertical/lote-v1/V001..V010/ANALISE-V001..V010.md` e (c) `lote-v1/CORRECOES-AUDITORIA-V001-V025.md`. Verificações: URL/plataforma/ID/perfil/obra; data e sua representação; resolução/proporção/duração/FPS/codec/frames/SHA (arquivo local × consulta atual); verticalidade/área ativa; autoria separada e coerência comprovado/indício; licenças; ressalvas. Auditoria **documental**: não reexecutei yt-dlp nem fiz inspeção visual; a "verificação hoje (2026-12-14)" é tomada como registrada no dossiê. Nenhum arquivo do staging foi editado.

**Resultado geral.** A transcrição dos dados das análises é muito fiel: URL/ID, perfil, data, resolução, FPS, codec, frames, SHA-256, números de área ativa, classe vertical (FRACO/FORTE), graus de autoria e ressalvas conferem nos 10 IDs, sem nenhum erro factual de transcrição. Os problemas estão na **aplicação do critério comprovado/indício** (V004/V005 e V010), no alcance da expressão "correspondência exata" (arquivo local × representação atual), na separação de camadas de autoria/licença e em lacunas de representação (duração, data, descrição). Contagem de achados: **16** — por tipo: inconsistência 4, afirmação não sustentada 3, lacuna 8, diferença temporal 1, erro factual 0, limitação de ferramenta 0 (as limitações de ferramenta estão declaradas corretamente); por gravidade: crítica 0, alta 2, média 6, baixa 8.

## Tabela por ID — conferido OK × achados

| ID | Conferido OK (dossiê = análise) | Achados |
|---|---|---|
| V001 | URL/ID `De-RycTzCad`, @raposokunamv, 2026-10-26, 1076×1914 (≈9:16, razão 0,5622), 24 fps, VP9, 361 frames, 15,04 s, SHA `9e29f657…d7d48`; área ativa min 62%/mediana 98%/max 99%, cropdetect `1068:1902:4:6` em 13, FRACO sem inflar; autoria ALTA edição, gravação de terceiros; licença nenhuma; variação de curtidas registrada como temporal | A03, A04, A06, A07, A09, A11*, A12, A14 |
| V002 | URL/ID `De2c4jYgIoc`, @riusto, 2026-10-23, 720×1280, 30 fps, VP9, 764 frames, 25,52 s, SHA `a12b5a41…dd48`; altura ativa 100%, cropdetect pleno em 23, FRACO (medição inflada pelo fundo claro); ALTA edição/manuscrito; licença nenhuma; `like_count=3` e republicação no Facebook não usada registrados | A03, A04, A05, A06, A07, A08, A09, A11, A12, A14 |
| V003 | URL/ID `DgZ7ibWR7W0`, @ilustrandomusicas_, 2026-12-01, 1080×1920, 30 fps, VP9, 2190 frames, 73,00 s, SHA `182909fd…0778`; altura 100% em 73 amostras, FORTE; ALTA animação/edição; licença nenhuma; crescimento de curtidas/comentários registrado | A03, A04, A06, A07, A09, A10 (redação), A11, A12, A14 |
| V004 | URL/ID `DgSZm9gP-ps`, @endrigoalmada, 2026-11-28, 1440×2560, 30 fps, VP9, 1835 frames, 61,18 s, SHA `0f15d7ba…b462`; min 88%/mediana 100%, FORTE; ALTA direção/edição declaradas, IA declarada com método indeterminado; licença nenhuma; compositores/voz de Alcione citados | **A01**, A04, A05, A06, A07, A09, A10, A11, A12, A14, A16 |
| V005 | URL/ID TikTok `7631699933380316423`, @miller.iapro, 2026-04-22, 1080×1920, 30 fps, HEVC, 2162 frames, 72,07 s, SHA `7205d5be…ce3b`; min 56%/mediana 100%, FORTE; MÉDIA-ALTA direção/edição, IA declarada/método indeterminado, estado indício; licença nenhuma | **A01**, A04, A06, A07, A09, A10, A11, A12, A14, A15, A16 |
| V006 | URL/ID `DUPA_hREeOs`, @thzin.ps, 2026-02-02, 1080×1920, 30 fps, VP9, 512 frames, 17,067 s, SHA `c6e9a625…e5cc6`; y 0,00–1,00 em 16/17, FORTE com ressalva (quem usa a altura é a paisagem); MÉDIA-ALTA montagem, BAIXA faixa, faixa não identificada mantida conforme correção item 4; licença nenhuma | A04, A06, A07, A09, A10, A11*, A12, A14 |
| V007 | URL/ID `DEVrpdIRmoL`, @rapboxoficial, 2025-01-02, 1080×1920, 30 fps, VP9, 1.167 frames, 38,90 s, SHA `236931ba…10169`; altura ativa constante 71,2%, FRACO justificado; MÉDIA legenda/edição, BAIXA filmagem de terceiro não creditado; licença nenhuma | A04, A06, A07, A09, A10, A11*, A12, A14 |
| V008 | URL/ID `DZSbaydxmRd`, @tvdomcqueen, 2026-06-07, 1080×1920, 60 fps, VP9, 3.698 frames, 61,633 s, SHA `f9d13048…7f40`; y 0,00–1,00 em 62 amostras, FORTE com ressalva (tipografia ~1/4 da altura); MÉDIA-ALTA filmagem/encenação, MÉDIA tipografia de crédito parcial; faixa/personagem de terceiros sem licença | A04, A06, A07, A09, A10, A11*, A12, A14 |
| V009 | URL/ID `DbWxxp_Jyxn`, @musical.typography, 2026-07-29, 1080×1920, 30 fps, VP9, 678 frames, 22,64 s, SHA `7c8099ce…846a`; y 0,00–1,00 em 23 amostras, FORTE com ressalva; ALTA tipografia, BAIXA filmagem; atribuição só por tags mantida incerta (título "Última Saudade" corretamente despromovido); `like_count=3` idêntico registrado como anomalia da fonte | A04, A05, A06, A07, A09, A11, A12, A14 |
| V010 | URL/ID `DYiNTjYxUyn`, @mclivinho, 2026-05-19, 1080×1920, 30 fps, VP9, 1.087 frames, 36,268 s, SHA `eab935dd…f13e0`; y 0,00–1,00 em 36 amostras, ativo 96,7–99,1%, FORTE; ALTA performance/publicação, interface sem crédito; convite de uso do áudio corretamente **não** tratado como licença do vídeo | **A02**, A04, A05, A06, A07, A09, A10, A11, A12, A13, A14 |

\* A11 vale para todos quanto à reprodutibilidade da verificação; descrição truncada/parafraseada só nos IDs sem asterisco.

**Conferido OK em conjunto:** datas 10/10 idênticas entre análise e `upload_date` de hoje; SHA-256 10/10 transcritos exatamente; classe vertical e números de área ativa 10/10; fracos justificados V001/V002/V007 conforme correção item 2; atribuição incerta de V006/V009 mantida conforme item 4; nenhum tracking/áudio/sincronismo alegado no dossiê (item 5 respeitado); `duration`/`fps` ausentes no Instagram declarados como limitação de metadado, não indisponibilidade; licença de reutilização não presumida em nenhum ID (`license=None` não tratado como licença).

## Achados

### A01 — V004 comprovado × V005 indício para a mesma ressalva de IA
- **ID/campo:** V004 e V005, estado de proveniência × critério.
- **Valor no dossiê:** V004 **comprovado (ressalva IA)**; V005 **indício**. Critério (linhas 45–53): indício inclui "método de IA indeterminado" entre as causas de autoria parcial/incerta.
- **Valor na análise/fonte:** ambas declaram IA com método fino indeterminado (V004: "geração de imagens por IA declarada pelo autor, método fino indeterminado", ALTA; V005: "cenas geradas por IA conforme declaração do autor, método fino indeterminado", MÉDIA-ALTA). A única diferença é o grau herdado da análise, sem justificativa documental para ALTA × MÉDIA-ALTA diante de evidência materialmente equivalente (assinatura/marca no quadro + declaração na legenda/perfil nos dois casos).
- **Evidência:** dossiê linhas 49–52 (critério), 72–73 (V004/V005 na tabela-resumo), 130 e 142 (estados); `ANALISE-V004.md:6`, `ANALISE-V005.md:6`.
- **Tipo/gravidade:** inconsistência / **alta**.
- **Impacto na classificação:** direto. Aplicado o critério como escrito, V004 cairia para indício (frente passaria de 5/5 para 4/6 só neste item; com A02, 3/7, e o total global de 32/18 para 30/20, mantido o resto).
- **Correção recomendada:** ou rebaixar V004 a indício, ou reescrever o critério distinguindo "IA declarada com direção/edição ALTA" de "método indeterminado" e justificar por que V005 é MÉDIA-ALTA e V004 é ALTA. Não manter os dois estados com o critério atual.

### A02 — V010 comprovado apesar de camada gráfica sem crédito, que o critério define como indício
- **ID/campo:** V010, estado × critério.
- **Valor no dossiê:** **comprovado (ressalva interface)**; tabela: "ALTA (performance/publicação; interface sem crédito separado)".
- **Valor na análise/fonte:** "confiança de autoria: ALTA para performance e publicação; a autoria da interface gráfica não é creditada separadamente" (`ANALISE-V010.md:6`). A interface (coluna de passos) é camada central da peça, não acessório. O critério do dossiê lista "camada gráfica sem crédito separado" como causa típica de indício — descrição literal deste caso, e é o mesmo tipo de ressalva que mantém V008 (tipografia MÉDIA) e V009 (filmagem BAIXA) em indício.
- **Evidência:** dossiê linhas 45–53 (critério), 78 (tabela), 200–202 (autoria/estado de V010).
- **Tipo/gravidade:** inconsistência / **alta**.
- **Impacto na classificação:** direto — pelo critério escrito, V010 é indício.
- **Correção recomendada:** rebaixar V010 a indício ou alterar o critério para declarar explicitamente que, em conta do próprio artista, performance/publicação ALTA prevalece sobre camada gráfica não creditada (e aplicar a mesma regra de forma declarada aos demais casos).

### A03 — Critério exige assinatura/declaração "corroborada pelos metadados de hoje", mas os metadados registrados não contêm a assinatura (V001–V003)
- **ID/campo:** V001, V002, V003, critério de comprovado.
- **Valor no dossiê:** comprovado nos três; critério exige autoria ALTA "com assinatura/declaração corroborada pelos metadados de hoje".
- **Valor na análise/fonte:** a assinatura/marca está **nos quadros** do arquivo local (V001 crop 3,0 s; V002 marca inferior; V003 marca no topo/créditos finais). Os metadados de hoje registrados (id, uploader, channel, upload_date, dimensões, descrição, contadores, license) corroboram conta/data/dimensões, mas não exibem assinatura nem declaração de autoria da edição (V001: hashtags `#edit #tipografia #pagode`; V002/V003: descrições truncadas, ver A11).
- **Evidência:** dossiê linhas 45–48, 93–94, 105–106, 117–118; `ANALISE-V001.md:6`, `ANALISE-V002.md:6`, `ANALISE-V003.md:6`.
- **Tipo/gravidade:** inconsistência (critério × aplicação) / média.
- **Impacto na classificação:** provavelmente nenhum se a intenção era "uploader/canal de hoje corresponde à assinatura/marca da análise"; mas, lido literalmente, nenhum dos três cumpre o critério como redigido, o que fragiliza os três "comprovado".
- **Correção recomendada:** reescrever o critério para o que foi de fato verificado (correspondência uploader/canal × assinatura/marca registrada na análise) ou registrar nos metadados o elemento que corrobora a declaração.

### A04 — "Correspondência exata" extrapola o que a consulta atual comprova (arquivo local × representação atual)
- **ID/campo:** V001–V010, verificação hoje × arquivo medido.
- **Valor no dossiê:** "correspondência exata" (V002, V003, V005, V010), "fonte/publicação re-comprovada hoje em 10/10", resumo global "ID, perfil/canal, data de publicação e dimensões idênticos aos das análises".
- **Valor na análise/fonte:** resolução/FPS/codec/frames/duração/SHA são do **arquivo local baixado para análise**; a consulta atual retornou apenas id/uploader/channel/upload_date/dimensões/descrição/contadores/license (Instagram sem duration/fps; TikTok sem fps; codec, frames e SHA não reconfirmados em nenhum ID, pois nenhum vídeo foi baixado). A tabela rotula corretamente "Arquivo medido (análise)" e a nota de limitação existe, mas as seções individuais dizem só "Arquivo medido" e o estado fala em correspondência exata sem delimitar os campos.
- **Evidência:** dossiê linhas 7, 11, 56–63, 67 (cabeçalho da tabela), 94, 106, 118, 142, 202; análises linha 9 de cada ID ("Arquivo: … SHA-256 …") e linha 7 ("cópia local … baixada … em 2026-12-14").
- **Tipo/gravidade:** afirmação não sustentada (alcance) / média.
- **Impacto na classificação:** não muda FORTE/FRACO nem, por si, comprovado/indício de fonte; mas "comprovado" não pode ser lido como identidade entre arquivo local analisado e representação atual da plataforma.
- **Correção recomendada:** trocar "correspondência exata" por enumeração dos campos conferidos e rotular cada seção "Arquivo medido (local, análise de 2026-12-14; não reconfirmado hoje: fps/codec/frames/SHA)".

### A05 — Duração sem convenção contêiner × stream; frames÷fps não fecha em V002/V004/V009/V010
- **ID/campo:** V002, V004, V009, V010 (convenção ausente nos 10), duração.
- **Valor no dossiê:** 25,52 s; 61,18 s; 22,64 s; 36,268 s, sem declarar se é contêiner, stream de vídeo ou áudio.
- **Valor na análise/fonte:** mesmos valores (transcrição fiel), mas 764 frames÷30 fps = 25,467 s (Δ +0,053 s), 1835÷30 = 61,167 s (Δ +0,013 s), 678÷30 = 22,600 s (Δ +0,040 s), 1087÷30 = 36,233 s (Δ +0,035 s). A correção item 1 fixou para V025 a convenção "duração citada = contêiner, stream de vídeo declarado ao lado"; essa convenção não foi aplicada nem declarada nesta frente.
- **Evidência:** dossiê linhas 70, 72, 77, 78 e seções de arquivo; análises linha 9 e cabeçalho de cada ID; `CORRECOES-AUDITORIA-V001-V025.md:5`.
- **Tipo/gravidade:** lacuna / média.
- **Impacto na classificação:** nenhum sobre vertical/estado; afeta reprodutibilidade técnica e comparação entre referências.
- **Correção recomendada:** declarar a convenção no fragmento e, onde Δ > 1 frame, registrar duração de contêiner e de stream lado a lado, como em V025.

### A06 — Autoria não separada por camada (música/performer/filmagem/assets/interface/câmera)
- **ID/campo:** V001–V010, autoria graduada.
- **Valor no dossiê:** grau único ou duplo centrado na edição/performance (ex.: V002 "ALTA (edição/manuscrito)"; V007 "MÉDIA (legenda/edição); BAIXA (filmagem)"; V010 "ALTA (performance/publicação…)").
- **Valor na análise/fonte:** as camadas restantes aparecem dispersas ou não aparecem: música/gravação de terceiros explicitada só em V001 e V008; performer não separado em V007 (Matuê) e V009 (desconhecido); filmagem não graduada em V006 (footage "aparentemente de celular", sem assinatura — quem filmou não é distinguido de quem montou) e V010 (operador de câmera não mencionado); assets/IA e semelhança de pessoa em V004/V005 sem camada própria; compositor ausente em V002/V003/V005 nas duas fontes; animador individual não nomeado em V003 (créditos finais da série citados sem transcrição). O dossiê herda a graduação sem completar a separação edição/filmagem/performer/canal/música/assets.
- **Evidência:** dossiê linhas 69–78 (coluna autoria) e linhas de autoria de cada seção; análises linha 6 de cada ID.
- **Tipo/gravidade:** lacuna / média.
- **Impacto na classificação:** "comprovado" vale só para fonte + edição/performance, não para a proveniência completa de todas as camadas — o próprio dossiê chama a classificação de "proveniência completa (fonte + autoria)", o que superestima o alcance. Não altera FORTE/FRACO.
- **Correção recomendada:** acrescentar por ID uma linha de camadas (edição / filmagem / performer / música / assets-interface) com grau ou "não identificado", e renomear o alcance do estado para "fonte + edição/performance".

### A07 — Proveniência vertical nativa fica implícita; "não é crop" é inferência, não medição
- **ID/campo:** V001–V010, verticalidade.
- **Valor no dossiê:** FORTE/FRACO por área ativa (correto e bem ressalvado em V001/V002/V006/V008/V009) e, em V001–V005 e V010, "não é crop nem letterbox"; V007 "não é letterbox de horizontal". O resumo global lista proveniência vertical indeterminada só em V020, V024, V028, V043 e V044, implicando que V001–V010 estão determinados — mas o fragmento nunca declara, por ID, "nativa comprovada" ou "indeterminada".
- **Valor na análise/fonte:** área ativa/cropdetect provam ausência de barras e uso da altura, não origem: um crop de horizontal para 9:16 também preenche a coluna. As análises às vezes reconhecem isso (V009: "não é letterbox nem crop **evidente**", hedge que o dossiê omite ao não repetir a frase; V002: "composição concebida para a coluna", afirmação que o dossiê corretamente não repete) e às vezes inferem da composição (V010: "enquadramento concebido para corpo inteiro + lista vertical"; V006: "não é crop de horizontal nem letterbox (sem barras…)", raciocínio que não prova ausência de crop). A correção item 3 fixa o princípio: "Formato final 9:16 não prova criação/captação vertical nativa."
- **Evidência:** dossiê linhas 10, 90, 102, 114, 126, 138, 162, 198; análises linha 10 de cada ID; `CORRECOES-AUDITORIA-V001-V025.md:7`.
- **Tipo/gravidade:** afirmação não sustentada (inferência apresentada sem marcação) / média.
- **Impacto na classificação:** FORTE/FRACO (uso da altura) permanece; o que não está demonstrado é concepção/captação nativa, sobretudo no footage de V006–V010. A lista global de indeterminadas pode estar subcontada nesta frente.
- **Correção recomendada:** declarar por ID o estado de proveniência vertical (nativa sustentada pela composição / indeterminada) separado de FORTE/FRACO, e marcar "não é crop" como inferência compositiva onde não houver prova de origem.

### A08 — V002: divergência com busca externa descartada sem identificar a cópia
- **ID/campo:** V002, popularidade/autoria.
- **Valor no dossiê:** "a divergência com busca externa anotada na análise persiste como ressalva de popularidade, não de proveniência"; estado comprovado.
- **Valor na análise/fonte:** "um resultado de busca externo indicava números maiores — divergência registrada, valendo só os metadados baixados", com `like_count=3` anômalo e republicação posterior no Facebook não usada como fonte. Nenhuma das fontes identifica a qual cópia/perfil o resultado de busca se referia; se fosse outra publicação da mesma peça, a originalidade/autoria da edição (ALTA) mereceria confronto, ainda que a fonte analisada esteja conferida.
- **Evidência:** dossiê linha 106; `ANALISE-V002.md:7` e `:11`.
- **Tipo/gravidade:** lacuna / média.
- **Impacto na classificação:** fonte comprovada não muda; autoria ALTA/comprovado fica apoiada em marca + catálogo, com uma divergência externa não resolvida.
- **Correção recomendada:** registrar o que a busca externa mostrava (perfil/data/números) ou declarar explicitamente que não foi possível identificá-la e que isso limita a conclusão de autoria original.

### A09 — Licença genérica sem enumeração por camada; citação do convite de V010 sem evidência completa no registro
- **ID/campo:** V001–V010 (camadas), V010 (citação), licença.
- **Valor no dossiê:** "nenhuma demonstrada" nos 10 (conclusão correta, sem presumir licença); V010 acrescenta o convite "Bora usar o áudio do single no seu reels e postar me marcando", corretamente classificado como não-licença do vídeo.
- **Valor na análise/fonte:** análises também genéricas, exceto V008 (faixa/personagem sem licença). Nem dossiê nem análises enumeram licença por camada (áudio, vídeo, personagem, fonte, imagem) nesta frente, embora o resumo global o faça para os 50. Em V010, a descrição registrada na verificação termina em "Bora usar o áudio do single no seu reels…" — o trecho "e postar me marcando" citado na linha de licença não aparece no registro de verificação exibido. A frase da tabela "nenhuma de reutilização além da exibição na plataforma" pode ser lida como se a exibição fosse uma licença concedida.
- **Evidência:** dossiê linhas 9, 78, 200–201; análises linha 8 de cada ID.
- **Tipo/gravidade:** lacuna / baixa.
- **Impacto na classificação:** nenhum; conclusão "0 licenças localizadas" permanece.
- **Correção recomendada:** enumerar camadas sem licença localizada por ID, reproduzir a descrição completa de V010 ou encurtar a citação ao trecho registrado, e trocar "além da exibição" por "nenhuma localizada; exibição na plataforma não é licença de reutilização".

### A10 — Diferenças temporais de popularidade não registradas por ID (exceto V001/V003)
- **ID/campo:** V004, V005, V006, V007, V008, V010 (omissão); V003 (redação), popularidade.
- **Valor no dossiê:** contradições/anomalias citam só "ex.: V003 9.097→9.130; V001 28.338→28.336"; seções de V004–V008 e V010 não comparam contadores com a análise, e V003/V005 dizem "correspondência exata" apesar de contadores diferentes.
- **Valor na análise/fonte:** V004 105.045→105.203 curtidas; V005 6.391→6.392; V006 74.886→74.878; V007 41.109→41.110; V008 80.673→80.675; V010 411.056→411.049 (comentários iguais nos seis; visualizações de V005 iguais, 77.800). Análises e verificação são do mesmo dia (2026-12-14), sem hora registrada em nenhuma das fontes.
- **Evidência:** dossiê linhas 129, 141, 153, 165, 177, 201, 213–214; análises linha 11 de cada ID.
- **Tipo/gravidade:** diferença temporal / baixa.
- **Impacto na classificação:** nenhum sobre proveniência; afeta a precisão de "correspondência exata" (ver A04).
- **Correção recomendada:** registrar o delta por ID (ou declarar que contadores vivos foram excluídos da correspondência) e registrar a hora das duas coletas quando forem do mesmo dia.

### A11 — Descrições truncadas/parafraseadas e verificação sem dados de reprodutibilidade
- **ID/campo:** V002, V003, V004, V005, V009, V010 (descrição); V001–V010 (reprodutibilidade).
- **Valor no dossiê:** descrições com "…" (V002, V003, V005, V009, V010) ou paráfrase (V004: "descrição cita a obra de 1975…"), ao mesmo tempo em que o critério inclui "descrição" entre os campos que "correspondem à análise".
- **Valor na análise/fonte:** análises também só trazem fragmentos de legenda; não há, em nenhuma das fontes, descrição integral, hora da verificação, versão do yt-dlp nem `format_id`/representação retornada. Logo, a correspondência de descrição não é auditável a partir dos documentos.
- **Evidência:** dossiê linhas 30–41 (método do fragmento), 45–48 (critério), 105, 117, 129, 141, 189, 201.
- **Tipo/gravidade:** lacuna / baixa.
- **Impacto na classificação:** nenhum demonstrado; limita a auditabilidade de "comprovado".
- **Correção recomendada:** arquivar/registrar metadados integrais (ou hash deles), hora, versão da ferramenta e formato retornado por ID.

### A12 — Data só como `upload_date`, sem timestamp, fuso ou fonte uniforme
- **ID/campo:** V001–V010, data de publicação.
- **Valor no dossiê:** data ISO + "(ano conferido)" nos 10; `upload_date` explícito na verificação de hoje nos 10.
- **Valor na análise/fonte:** V001–V005 trazem `upload_date` na análise; V006 fala em "timestamp da plataforma" sem transcrevê-lo; V007–V010 só "(ano conferido)". Nenhuma fonte registra hora nem fuso, portanto a data é a data retornada pela plataforma/extrator, não necessariamente a data local de publicação.
- **Evidência:** dossiê linhas de data de cada seção (ex.: 88, 148, 160, 196); análises linha 7 de cada ID.
- **Tipo/gravidade:** lacuna / baixa.
- **Impacto na classificação:** nenhum; as datas conferem entre as fontes nos 10 IDs.
- **Correção recomendada:** declarar "data = `upload_date` retornado, sem hora/fuso" uma vez no fragmento, em vez de repetir "(ano conferido)" sem a fonte.

### A13 — V010: título truncado na tabela e no cabeçalho da seção
- **ID/campo:** V010, obra.
- **Valor no dossiê:** "Se Saudade Sentir" (tabela e cabeçalho); o título completo só aparece dentro da descrição registrada na verificação.
- **Valor na análise/fonte:** "Se Saudade Sentir (Se Prepara 3)" no título e na identificação (`ANALISE-V010.md:1` e `:6`).
- **Evidência:** dossiê linhas 78, 192, 201.
- **Tipo/gravidade:** lacuna / baixa.
- **Impacto na classificação:** nenhum; risco apenas de identificação ambígua da obra.
- **Correção recomendada:** usar o título completo na tabela e no cabeçalho.

### A14 — "Sem escuta" das análises não é declarado no dossiê; cabeçalhos apresentam a obra como fato
- **ID/campo:** V001–V010, ressalvas/obra.
- **Valor no dossiê:** tabela rotula "Obra (como declarada)" (correto), mas cabeçalhos de seção e texto tratam a obra como estabelecida e não mencionam que as passagens foram muted, sem escuta, com sincronismo fino não alegado — limitação presente em todas as análises e na correção item 5. A identificação da obra repousa em legenda, título em tela e versos exibidos, não em escuta do áudio.
- **Valor na análise/fonte:** "Sem escuta de áudio; envelope/onsets são medição computacional e sincronismo fino não é alegado" (e equivalentes) nas 10 análises; `CORRECOES-AUDITORIA-V001-V025.md:9`.
- **Evidência:** dossiê linhas 67 (cabeçalho da tabela), 84–202 (cabeçalhos); análises, seção Método e Veredito de cada ID.
- **Tipo/gravidade:** lacuna / baixa.
- **Impacto na classificação:** nenhum sobre estado/vertical; relevante para o peso da identificação de obra, sobretudo V006/V009 (já ressalvados) e V007/V008 (versos visuais).
- **Correção recomendada:** uma nota no fragmento: "obra conforme legenda/tela; análises sem escuta de áudio".

### A15 — V005: `duration=72` chamado de "arredondamento" sem base registrada
- **ID/campo:** V005, duração na verificação.
- **Valor no dossiê:** "`duration=72` (arredondamento dos 72,07 s medidos)".
- **Valor na análise/fonte:** duração local 72,07 s; o metadado atual é inteiro. Compatível com arredondamento, truncamento ou representação distinta — o documento não registra qual.
- **Evidência:** dossiê linhas 73, 141; `ANALISE-V005.md:3` e `:9`.
- **Tipo/gravidade:** afirmação não sustentada / baixa.
- **Impacto na classificação:** nenhum.
- **Correção recomendada:** "compatível com os 72,07 s locais (metadado inteiro; relação exata não registrada)".

### A16 — Resumo global diz perfil/canal "idênticos", mas V004 e V005 divergem na forma registrada
- **ID/campo:** V004, V005, resumo global × seções.
- **Valor no dossiê:** resumo: "ID, perfil/canal, data de publicação e dimensões idênticos aos das análises". Seções: V004 uploader hoje "Endrigo Almada · AI Cinema Director" (análise: "Endrigo Almada"); V005 uploader `miller.iapro` / channel `Miller | IA Pro`, forma invertida em relação ao "Editor/uploader: Miller | IA Pro (@miller.iapro)" da análise (convenção do extrator no TikTok, não explicada).
- **Valor na análise/fonte:** `ANALISE-V004.md:6`, `ANALISE-V005.md:6`. A seção de V004 trata o nome ampliado corretamente como corroboração da declaração de IA — ou seja, é uma **diferença** útil, não identidade.
- **Evidência:** dossiê linhas 7, 129–130, 141.
- **Tipo/gravidade:** inconsistência (redação do resumo) / baixa.
- **Impacto na classificação:** nenhum; o resumo superestima a identidade literal dos campos.
- **Correção recomendada:** "correspondentes" em vez de "idênticos" para perfil/canal, com nota da convenção uploader/channel do TikTok.

## Conclusão da frente

Transcrição e ressalvas estão fiéis: nenhum erro factual, V006/V009 incertos mantidos, IA de V004/V005 declarada, fracos não inflados, licença não presumida, limitação de metadado do Instagram declarada. O que precisa de decisão antes de o dossiê sustentar a contagem 5 comprovado / 5 indício nesta frente são **A01 e A02** (critério × estado em V004/V005 e V010); em seguida, delimitar "correspondência exata" (A04), completar autoria por camada (A06) e declarar a proveniência vertical por ID (A07). As demais correções são de representação e reprodutibilidade, sem impacto em FORTE/FRACO.

---

# Auditoria cruzada documental — frente V011–V020

**Data da auditoria:** 2026-12-14. **Escopo:** seção V011–V020 (tabela-resumo, seções individuais e observações de conjunto, linhas 227–385) de `~/workspace/github-relatorios/etapa-4-pesquisa-visual/etapa-vertical/DOSSIE-PROVENIENCIA-V001-V050.md`, comparada linha a linha com `ANALISE-V011.md` … `ANALISE-V020.md` em `etapa-vertical/lote-v1/V011..V020/` e com `lote-v1/CORRECOES-AUDITORIA-V001-V025.md`. Nenhum arquivo do staging foi editado. Verificações 1–7 e 9: URL/plataforma/ID/perfil/obra; data; resolução/proporção/duração/FPS/codec/frames/SHA (arquivo local × consulta atual); verticalidade/área ativa; autoria separada e coerência comprovado/indício; licenças; ressalvas individuais.

## Resumo

- **Nenhum erro factual** nos campos centrais: nos 10 IDs conferem exatamente entre dossiê e análise URL/ID do reel, plataforma, perfil nomeado na análise, obra, data de publicação, resolução, FPS, duração citada, codec, nº de frames e SHA-256 (conferência caractere a caractere dos SHA e dos IDs). Bytes conferem nos 5 casos em que a análise os registra (V011–V015); em V016–V020 a análise não registra bytes e o dossiê declara isso expressamente em cada seção — não inventou valor.
- **Proporção:** 9:16 exato em 9 IDs; V018 1076×1914 com razão 0,5622 × 0,5625 e desvio ~0,06% declarado na seção do dossiê e na análise — sem arredondar para 9:16 exato.
- **Arquivo local × consulta atual:** o cabeçalho do fragmento separa corretamente — `duration`/`fps` retornaram `null` nos 10 casos (limitação do extrator, declarada) e duração/FPS são do arquivo local medido; dimensões, canal, `upload_date`, curtidas/comentários e descrição são da consulta de 2026-12-14. Ressalva de explicitação no achado A02.
- **Handles novos** (V016 `janisjoplin`, V017 `s3rlofficial`, V018 `andikaatry`, V019 `iam.izko`, V020 `bonjovi`): a análise não os grafava; o dossiê os apresenta como canal de hoje (seta na tabela, “handle hoje” nas seções) e nas observações de conjunto como acréscimo, não correção — tratamento correto, sem divergência.
- **Verticalidade:** classificações e medições transcritas fielmente, inclusive ressalvas (V013 mín. 31% em faixa; V015 fades/vinheta; V016 mín. 0% em amostra escura; V019 FORTE COM RESSALVA pós-auditoria; **V020 proveniência vertical INDETERMINADA** na tabela, na seção e no estado, conforme `CORRECOES-AUDITORIA-V001-V025.md` item 3 — o dossiê não promove formato final 9:16 a criação nativa e mantém a hipótese recorte/recomposição do lyric video do YouTube). Lacunas de janela de amostragem nos achados A04/A06/A08/A10.
- **Autoria separada e estados:** 6 comprovado (V011, V012, V013, V014, V015, V017) e 4 indício (V016, V018, V019, V020), coerentes com o critério declarado no fragmento (comprovado exige legenda/marca/crédito sustentando a edição; conta oficial sem nomear animador = indício). Autoria da obra de base separada da edição em todos (filme/série/manhwa/jogo/anime sem licença; animador BAIXA em V016/V019/V020; crédito Trouman ALTA em V017; obra MÉDIA por inferência em V018). Única tensão de redação: V013 (A03).
- **Licenças:** nenhuma de reutilização demonstrada nos 10, no dossiê e nas análises; nenhuma presunção a partir de conta oficial, acesso público ou download (“download não é licença” preservado no conjunto). Correto.
- **Correções pós-auditoria aplicadas:** V019 reclassificado e V020 indeterminado estão incorporados ao dossiê e às análises alinhadas, conforme `CORRECOES-AUDITORIA-V001-V025.md` itens 2–3; nenhuma ressalva dessas foi perdida. Itens 1, 4 e 5 do arquivo de correções não tocam V011–V020, exceto o item 5 (tracking/áudio/sincronismo não demonstrados), que o dossiê não alega em nenhum dos 10.
- **Achados:** 12 no total — 0 crítica, 0 alta, 5 média, 7 baixa; por tipo: 3 afirmação não sustentada, 6 lacuna, 2 inconsistência, 1 diferença temporal, 0 erro factual, 0 limitação de ferramenta nova (a limitação `duration`/`fps` nulos já está declarada no dossiê). Nenhum achado altera classificação, estado ou contagem do lote; são correções de explicitação/escopo.

## Tabela por ID

| ID | URL/ID/perfil/obra | Data | Arquivo (res./prop./dur./fps/codec/frames/SHA) | Vertical/área ativa | Autoria × estado | Licença | Ressalvas |
|---|---|---|---|---|---|---|---|
| V011 | Confere (`DK04-0Oz4Ch`, @_zx_tabrej_king_, Joker) | 2025-06-13 confere | 360×640 9:16, 24,915 s, 30 fps, H.264, 744 f., SHA e bytes conferem | FORTE, mediana 100%, 23 amostras, cropdetect integral — confere | ALTA edição (software+áudio declarados) → comprovado, coerente | Nenhuma demonstrada | Direitos das imagens preservados; ver A11 |
| V012 | Confere (`DGTqZg_sXMM`, @ragnar.mix, Vikings) | 2025-02-20 confere | 1080×1920, 25,9 s, 30 fps, VP9, 777 f., SHA/bytes conferem | FORTE, mediana 100%, mín. 86%, cropdetect em 23/26 — confere | ALTA edição (marca+legenda) → comprovado; áudio não verificado preservado | Nenhuma demonstrada | Áudio não verificado mantido no estado |
| V013 | Confere (`DZM3dD8PUxZ`, @eren_44.fx, Solo Leveling; créditos Chugong/Dubu preservados) | 2026-06-05 confere | 1080×1920, 39,733 s, 30 fps, VP9, 1192 f., SHA/bytes conferem | FORTE com ressalva, mediana 100%, mín. 31%, cropdetect 38/40 — confere | MÉDIA-ALTA edição (marca) → comprovado; tensão de redação A03 | Nenhuma demonstrada (painéis) | Trechos em faixa declarados; “fortes com ressalva” pós-auditoria registrado |
| V014 | Confere (`DWGycarmvzm`, @noxuire_, Wuthering Waves/Kuro) | 2026-03-20 confere | 1080×1920, 17,633 s, 60 fps, VP9, 1058 f., SHA/bytes conferem | FORTE, cropdetect 16/16; janela/cartela final omitidas (A04) | ALTA edição → comprovado, coerente | Nenhuma demonstrada (clipes do jogo) | Falha do script em quadro preto preservada; cartela de ~2,3 s não citada |
| V015 | Confere (`DSB-oEEDOWw`, @vyling.c, Spy x Family) | 2025-12-09 confere | 720×1280, 24,753 s, 30 fps, H.264, 740 f., SHA/bytes conferem | FORTE, mediana 100%, cropdetect 23/25, fades/vinheta declarados | ALTA edição (#capcut+assinatura) → comprovado | Nenhuma demonstrada (anime) | “Episode 206” não verificado preservado; “4K/HD” omitido (A05); ver A11 |
| V016 | Confere (`DdB5Pq7kf-W`, conta oficial Janis Joplin → `janisjoplin` hoje, “Move Over”) | 2026-09-08 confere | 1080×1920, 25,515 s, 30 fps, VP9, 765 f., SHA confere; bytes ausentes declarados | FORTE, mediana 100%, mín. 0% amostra escura — confere | MÉDIA-ALTA origem / BAIXA animador → indício, coerente | Nenhuma demonstrada; não redistribuído preservado | Animador não creditado mantido como limite |
| V017 | Confere (`DG1kaYfBy-K`, conta oficial S3RL → `s3rlofficial` hoje, crédito Trouman) | 2025-03-06 confere | 720×1280, 43,967 s, 30 fps, VP9, 1319 f., SHA confere; bytes ausentes declarados | FORTE, 79–100% mediana 100%; janela 0,5–28,5 s omitida (A06) | ALTA crédito de vídeo → comprovado, coerente | Nenhuma demonstrada; redação “faixa de terceiro” (A07) | Crédito explícito reconfirmado na legenda de hoje |
| V018 | Confere (`Dfmp0MPTpZz`, Tri Andika → `andikaatry` hoje, “Training Season”) | 2026-11-11 confere | 1076×1914 (0,5622), 30,000 s, 60 fps, VP9, 1800 f., SHA confere; bytes ausentes declarados | FORTE, altura 97–100%; janela omitida (A08) | MÉDIA-ALTA edição / MÉDIA obra (legenda vazia) → indício, coerente e explicado | Nenhuma demonstrada | Inferência da obra e legenda vazia preservadas |
| V019 | Confere (`DgQB1YBN7NP`, conta oficial IZKO → `iam.izko` hoje, “Move Like That”) | 2026-11-27 confere | 720×1280, 27,767 s, 30 fps, H264, 833 f., SHA confere; bytes ausentes declarados | FORTE COM RESSALVA, altura 100% em 28 amostras, y≈0,80 — confere, detalhe parcial (A09) | MÉDIA-ALTA origem / BAIXA animador → indício, coerente | Nenhuma demonstrada | Reclassificação pós-auditoria incorporada |
| V020 | Confere (`DOybPTgDlYZ`, conta oficial Bon Jovi → `bonjovi` hoje, “Living Proof”) | 2025-09-19 confere | 1080×1920, 45,140 s, 30 fps, VP9, 1354 f., SHA confere; bytes ausentes declarados | FORTE no formato final; **proveniência vertical INDETERMINADA** preservada; janela omitida (A10) | MÉDIA-ALTA origem / BAIXA animador → indício, coerente | Nenhuma demonstrada | Indeterminação e ponteiro p/ lyric video no YouTube preservados |

Observação transversal sem achado próprio: em V013–V015 a autoria do áudio/faixa não é graduada nem na análise nem no dossiê (diferente de V011, áudio declarado, e V012, áudio expressamente não verificado); o “comprovado” desses três cobre fonte + edição visual sustentada por marca/legenda, não autoria integral da peça — o dossiê não afirma o contrário.

## Achados

| # | ID | Campo | Valor no dossiê | Valor na análise/fonte | Evidência (arquivo + trecho) | Tipo | Gravidade | Impacto | Correção recomendada |
|---|---|---|---|---|---|---|---|---|---|
| A01 | V011–V020 (conjunto) | Evidência da consulta atual (handles, dimensões, datas, curtidas, descrições de hoje) | Valores de hoje afirmados por ID, comando yt-dlp citado, “exit 0” nos 10 | Análises só trazem valores da coleta; nenhum output bruto da consulta de hoje arquivado no staging (busca por `janisjoplin`/`70.697` etc. só retorna o próprio dossiê) | `DOSSIE-PROVENIENCIA-V001-V050.md` cabeçalho V011–V020: “cada URL foi consultada… As 10 URLs responderam com sucesso (exit 0)” | Lacuna | Média | A metade “verificação de hoje” do dossiê não é reproduzível a partir do staging; auditor externo depende da afirmação | Arquivar o JSON de metadados (ou extrato com id/canal/data/dimensões/contadores) por ID junto às evidências, ou declarar expressamente que o output não foi arquivado |
| A02 | V011–V020 (conjunto) | Distinção arquivo local × consulta atual p/ codec/frames/SHA/bytes | Cabeçalho declara só `duration`/`fps` nulos hoje; seções separam “Arquivo medido” de “Verificação hoje”, mas não dizem que codec/frames/SHA/bytes também não foram reconfirmados hoje | Análises registram esses campos como medição do arquivo local baixado em 2026-12-14 | Dossiê, cabeçalho: “duração/fps abaixo são os do arquivo local medido na análise”; ex. `ANALISE-V014.md`: “Arquivo: 1080×1920, 60 fps, VP9, 1058 frames, 6.998.456 bytes, SHA-256 …” | Lacuna | Baixa | Leitura rápida pode supor que a consulta de hoje reconfirmou o arquivo inteiro, inclusive o encode local (VP9/H.264), que é artefato do download | Acrescentar ao cabeçalho: codec, frames, SHA e bytes são só do arquivo local; hoje foram reconfirmados apenas id/canal/data/dimensões/contadores/descrição |
| A03 | V013 | Estado × autoria graduada | Tabela: autoria MÉDIA-ALTA + estado **comprovado**; seção: “comprovado quanto à fonte; autoria da edição permanece MÉDIA-ALTA (marca + conta, sem declaração de processo)” | `ANALISE-V013.md`: “confiança de autoria: MÉDIA-ALTA para a edição (marca no vídeo + conta do editor; a legenda é informativa, não declara software)” | Dossiê V013, campo Estado; critério do fragmento: comprovado = autoria “sustentada por legenda, marca no vídeo ou crédito explícito” | Inconsistência | Média | Escopo do estado fica ambíguo (“quanto à fonte” × fonte+edição nos demais comprovados) e a tabela isolada parece incoerente ao lado de V018 (MÉDIA-ALTA → indício) | Uniformizar a justificativa: marca visível sustenta a edição pelo critério (logo comprovado de fonte+edição, com grau MÉDIA-ALTA registrado), explicitando a diferença p/ V018 (sem marca nem legenda); ou, se o entendimento for outro, rebaixar a indício com justificativa |
| A04 | V014 | Verticalidade — janela de medição e cartela final | “FORTE; cropdetect 1080:1920:0:0 em 16/16 amostras 1 fps (script falhou num quadro preto do fecho…)”; tabela idem, sem janela nem duração da cartela | `ANALISE-V014.md`: cropdetect “em 16/16 amostras 1 fps” e “Só o fecho (15,25–17,63 s) é preto com o logo do jogo — cartela, não faixa”; contato 1 fps tem 18 thumbs p/ 17,633 s | `ANALISE-V014.md`, Identificação e acesso (Vertical FORTE) e Inventário item 5 | Afirmação não sustentada | Média | “16/16” sem janela sugere cobertura do arquivo integral, mas as 16 amostras não cobrem os ~2,4 s finais de cartela preta (contato tem 18); FORTE vale p/ o corpo do edit, não medido no fecho | Declarar a janela amostrada (ex.: 0,5–15,5 s) e a cartela final de 15,25–17,63 s como exceção, como já feito p/ fades/vinheta em V015 |
| A05 | V015 | Ressalva de resolução declarada na legenda | Dossiê preserva “Episode 206 não verificado”, mas omite a ressalva “4K/HD” | `ANALISE-V015.md` Veredito: “‘4K/HD’ da legenda não confere com o arquivo 720×1280 baixado” | `ANALISE-V015.md`, Veredito; dossiê V015, Autoria/Estado | Lacuna | Baixa | Perde-se ressalva individual relevante à verificação de resolução (rótulo da legenda × arquivo medido), embora o valor medido esteja correto | Acrescentar à seção V015: rótulo “[4K/HD]” da legenda não confere com os 720×1280 medidos/retornados hoje |
| A06 | V017 | Verticalidade — janela de medição | “altura ativa 79–100% (mediana 100%) a 1 fps, x 0,00–1,00 na maioria”; tabela: “mediana 100% (79–100%)”, sem janela | `ANALISE-V017.md`: “altura 79–100% (mediana 100%) nas amostras de 0,5–28,5 s” p/ arquivo de 43,967 s; trechos finais 33–41 s cobertos só qualitativamente | `ANALISE-V017.md`, Verificação vertical — FORTE | Afirmação não sustentada | Média | Mediana/faixa medidas cobrem ~65% da duração; sem a janela, a tabela sugere medição do arquivo inteiro | Restaurar “amostras de 0,5–28,5 s” na seção e na tabela, mantendo a observação qualitativa dos trechos finais separada da medição |
| A07 | V017 | Autoria separada — referente de “faixa de terceiro” | “ALTA para o crédito de vídeo…; faixa de terceiro sem licença de reutilização” | `ANALISE-V017.md`: mesma redação; obra é de S3RL ft. SONJA, publicada na conta oficial de S3RL, vídeo de Trouman | `ANALISE-V017.md`, Identificação e acesso; dossiê V017, Autoria graduada | Inconsistência | Baixa | “Terceiro” sem referente confunde a separação: a faixa é do artista da conta (terceira em relação ao animador, não à conta); a conclusão de licença (nenhuma demonstrada) está correta | Reformular: “faixa do artista da conta, sem licença de reutilização demonstrada; vídeo creditado a Trouman” |
| A08 | V018 | Verticalidade — janela de medição | “altura ativa 97–100% em todas as amostras 1 fps, x 0,00–1,00”, sem janela | `ANALISE-V018.md`: “altura 97–100% em todas as amostras de 0,5–28,5 s” p/ 30,000 s | `ANALISE-V018.md`, Verificação vertical — FORTE | Lacuna | Baixa | Omissão menor (cauda de 1,5 s de objetos abstratos descrita qualitativamente até 29 s), mas quebra a rastreabilidade da medição | Restaurar “amostras de 0,5–28,5 s” na seção |
| A09 | V019 | Ressalva pós-auditoria — detalhe da re-medição | “conteúdo relevante termina em y≈0,80 (re-medição: mediana ≈10% dos pixels da metade inferior)”, sem extremos nem qualificador | `ANALISE-V019.md` Correção pós-auditoria: “mediana ≈10%… máximo 22,8% a 1 s, mínimo 0,6% a 12 s… termina em torno de y≈0,80… na quase totalidade das amostras”; `CORRECOES…` item 2 idem | `ANALISE-V019.md`, Correção pós-auditoria; `CORRECOES-AUDITORIA-V001-V025.md` item 2 | Lacuna | Baixa | Sem máx./mín. e sem “quase totalidade”, a ressalva parece mais uniforme do que a medição; classificação FORTE COM RESSALVA não muda | Acrescentar máx. 22,8% (1 s), mín. 0,6% (12 s) e “na quase totalidade das amostras” |
| A10 | V020 | Verticalidade — janela de medição (com proveniência indeterminada preservada) | “altura ativa 100% nas amostras 1 fps, ativo 79–100%”, sem janela; tabela: “FORTE no formato final; proveniência vertical INDETERMINADA” | `ANALISE-V020.md`: “altura 100% em todas as amostras de 0,5–28,5 s (e fundo de cartaz integral até o fim), ativo 79–100%” p/ 45,140 s | `ANALISE-V020.md`, Verificação vertical; `CORRECOES-AUDITORIA-V001-V025.md` item 3 | Afirmação não sustentada | Média | Medição cobre ~63% da duração; sem janela e sem o parêntese do fundo integral, “100% nas amostras” pode ser lido como medição integral — justamente no ID cuja proveniência vertical já é indeterminada e exige precisão máxima | Restaurar janela 0,5–28,5 s e o qualificador “fundo de cartaz integral até o fim (observação qualitativa)”, mantendo INDETERMINADA |
| A11 | V011, V015 | Duração citada × frames/fps | Duração e frames transcritos fielmente, sem indicar se a duração é de contêiner/áudio ou do stream de vídeo | V011: 744 frames/30 fps = 24,800 s × duração 24,915 s; V015: 740/30 = 24,667 s × 24,753 s; log da passagem registra posição final = duração citada | `ANALISE-V011.md`/`ANALISE-V015.md`, Arquivo e Registro da passagem integral | Lacuna | Baixa | Diferenças de 0,115 s e 0,086 s ficam inexplicadas; convenção de duração (contêiner × stream) já foi explicitada p/ V025 nas correções, mas não aqui | Declarar a convenção (duração citada = contêiner/player; stream de vídeo = frames/fps) ou registrar os dois valores, como em V025 |
| A12 | V012, V014, V020 | Contadores vivos de curtidas | V012 19.472→19.471; V014 70.703→70.697; V020 10.206→10.207, tratados como variação de contador vivo, sem impacto | Análises registram os valores da coleta de 2026-12-14; demais 7 IDs iguais nos dois registros | Dossiê, contagem sob a tabela-resumo e seções V012/V014/V020; `ANALISE-V012/V014/V020.md`, Popularidade | Diferença temporal | Baixa | Nenhum: tratamento correto, registrado aqui só p/ fechar a verificação; não é contradição de proveniência | Nenhuma correção; manter a distinção temporal explícita |

## Conclusão da frente

O fragmento V011–V020 é fiel às análises nos campos de proveniência: nenhuma divergência de URL/ID, perfil, obra, data, resolução/proporção, duração, FPS, codec, frames ou SHA; estados e licenças coerentes e sem presunção; ressalvas estruturais (V013 faixa, V019 reclassificação, V020 indeterminação) preservadas. As correções recomendadas são de explicitação — arquivar a evidência da consulta atual (A01), fechar o escopo do estado de V013 (A03) e restaurar janelas de amostragem da área ativa (A04, A06, A10) — sem efeito sobre classificações ou contagens.

---

# Auditoria cruzada documental — frente V021–V030

**Escopo:** seções V021–V030 (incl. tabela-resumo e "Contradições") de
`etapa-4-pesquisa-visual/etapa-vertical/DOSSIE-PROVENIENCIA-V001-V050.md`
(staging local `~/workspace/github-relatorios/`, dossiê datado 2026-12-14)
× análises originais `lote-v1/V021–V025/ANALISE-*.md`,
`lote-v2/V026–V030/ANALISE-*.md` e
`lote-v1/CORRECOES-AUDITORIA-V001-V025.md`. Staging não editado.
Sem re-consulta às URLs: a "verificação hoje" do dossiê é tratada como
alegação documental, não como fato re-verificado nesta frente.

**Verificações aplicadas** (1–7 e 9, conforme tarefa; 8 fora do escopo):
1 URL/plataforma/ID/perfil/obra · 2 data · 3 resolução/proporção/duração/
FPS/codec/frames/SHA (arquivo local × consulta) · 4 verticalidade ·
5 autoria e estado comprovado/indício · 6 licenças · 7 ressalvas ·
9 consistência interna (tabela-resumo × detalhamento × resumo executivo,
contagens vivas, método declarado).

## Síntese

Transcrição dossiê←análise é fiel nos campos duros: **10/10 URLs, IDs,
perfis, datas, resoluções, FPS, codecs, frames e SHA-256 idênticos**
(SHA e URL conferidos programaticamente, caractere a caractere).
Não há erro factual material de transcrição nesta frente. Os achados são
de **critério e sustentação**: o estado "comprovado" de V024 (e, em menor
grau, V026) contraria o critério que o próprio fragmento declara;
V024×V028 recebem tratamento de autoria divergente para a mesma situação
(performance oficial multicâmera, editor não creditado); a tabela-resumo
omite ressalvas que o detalhamento mantém (indeterminado V024/V028, IA
aparente V026); e a verificação de hoje não tem evidência arquivada
(JSON/logs) no staging, além de ter sido feita no mesmo dia da coleta.

## Tabela por ID

Legenda: ✓ confere · ⚠ confere com ressalva/achado · ✗ divergência.

| ID | 1 URL/perfil/obra | 2 Data | 3 Arquivo/SHA | 4 Vertical | 5 Autoria/estado | 6 Licença | 7 Ressalvas | 9 Consistência |
|---|---|---|---|---|---|---|---|---|
| V021 | ⚠ tabela omite Leo Lotho (A-08) | ✓ 2018-11-27 | ⚠ frames/fps≠duração (A-11); cropdetect 58/60 inferido (A-12) | ⚠ "não é crop" sem prova (A-06) | ✓ MÉDIA→indício | ✓ nenhuma | ✓ oficialidade | ⚠ |
| V022 | ✓ | ✓ 2026-11-07 | ⚠ Δ15 ms (A-11) | ✓ FORTE | ✓ ALTA visual→comprovado | ✓ nenhuma (música 3º) | ✓ | ⚠ contagem só em "Contradições" (A-14) |
| V023 | ✓ | ✓ 2025-03-05 | ✓ exato | ✓ FORTE | ✓ ALTA→comprovado | ✓ nenhuma (áudio 3º) | ✓ | ✓ |
| V024 | ✓ faixa sem título declarado | ✓ 2026-12-14 = coleta | ✓ exato | ⚠ indeterminado fora da tabela (A-04) | ✗ MÉDIA edição→comprovado (A-01) | ✓ nenhuma | ⚠ | ⚠ |
| V025 | ✓ não-oficial declarado | ✓ 2026-07-22 | ✓ dupla duração alinhada c/ correções | ✓ FORTE | ✓ ALTA→comprovado | ✓ nenhuma (marca 3º) | ✓ | ✓ |
| V026 | ⚠ "título" é refrão (A-09) | ✓ 2026-08-22 | ⚠ 2 casas decimais (A-11) | ✓ FORTE | ✗ animação s/ autoria→comprovado (A-02) | ✓ nenhuma | ⚠ IA aparente fora da tabela; popularidade (A-04/A-15) | ⚠ |
| V027 | ⚠ grafia Camunguelo×Comunguelo preservada | ✓ 2026-06-06 | ⚠ Δ27 ms (A-11) | ✓ FORTE | ✓ ALTA IA declarada→comprovado | ✓ nenhuma (obra 3º) | ✓ | ✓ |
| V028 | ✓ | ✓ 2026-08-21 | ⚠ fps sem fração exata (A-11) | ⚠ indeterminado fora da tabela; análise afirma "recortada" (A-05) | ⚠ ALTA sem editor, ≠ V024 (A-03) | ✓ nenhuma | ⚠ | ⚠ |
| V029 | ✓ | ✓ 2026-12-09 | ⚠ Δ20 ms (A-11) | ✓ FRACO justificado | ✓ MÉDIA-ALTA→indício | ✓ nenhuma (obra 3º) | ✓ fraco sem inflar | ✓ |
| V030 | ⚠ "entre outros" sem fonte (A-10) | ✓ 2026-12-08 | ⚠ Δ13 ms (A-11) | ✓ FORTE c/ ressalva de método/teaser | ✓ ALTA creditada→comprovado | ✓ créditos≠licença | ✓ | ⚠ tipo de ressalva conflado na tabela (A-04) |

Contagem de estados no fragmento (dossiê): comprovado 8 (V022–V028,
V030), indício 2 (V021, V029) — aritmética e lista conferem com a tabela.
Se o critério declarado fosse aplicado ao pé da letra à autoria da
edição, V024 migraria para indício (7/3) e V026 ficaria no mínimo
condicional (ver A-01/A-02); isso afetaria o resumo executivo global
(32 comprovado/18 indício), que esta frente não re-audita por inteiro.

## Achados

Tipos: erro factual · inconsistência · não sustentada · lacuna ·
temporal · ferramenta. Gravidade: alta/média/baixa.

| # | ID | Campo | Valor no dossiê | Valor na análise | Evidência | Tipo | Grav. | Impacto | Correção recomendada |
|---|---|---|---|---|---|---|---|---|---|
| A-01 | V024 | Estado de proveniência | **comprovado** (tabela e seção), autoria "ALTA publicação; MÉDIA edição" | ALTA publicação oficial; editor/captador não creditado, edição MÉDIA | Dossiê fragmento: critério "indício = autoria MÉDIA ou MÉDIA-ALTA"; tabela V024; ANALISE-V024 l.6 | inconsistência | alta | Estado não decorre do critério declarado; infla contagem 8/2 e o 32/18 global | Reclassificar p/ indício **ou** reescrever o critério p/ escopar "comprovado = publicação oficial", declarando que edição MÉDIA não rebaixa — e aplicar a todos |
| A-02 | V026 | Estado/autoria da animação | **comprovado**; tabela só ressalva popularidade | ALTA publicação/composição; animação "aparência de IA, sem declaração — aparência, não fato"; veredito: "autoria da animação por aparência" | ANALISE-V026 l.6, veredito; dossiê V026 | inconsistência / não sustentada | alta | Autoria criativa da peça (animação) não demonstrada, mas estado é o máximo; leitor da tabela não vê a ressalva de IA | Estado condicional/indício p/ animação, ou escopo explícito "comprovado quanto a publicação/composição" também na tabela; incluir ressalva IA na tabela |
| A-03 | V024×V028 | Critério de autoria (editor) | V024 edição MÉDIA (não creditado); V028 ALTA (oficial), sem menção a editor | Idem nas análises: V028 legenda oficial, nenhum editor creditado citado | ANALISE-V024 l.6; ANALISE-V028 l.6; dossiê V024/V028 | inconsistência | média | Mesma situação (performance oficial multicâmera s/ crédito de edição) graduada de dois jeitos; sustenta A-01 | Uniformizar: ou editor não creditado rebaixa os dois, ou publicação oficial basta p/ os dois, com justificativa |
| A-04 | V024, V028, V026, V030 | Tabela-resumo × detalhamento | Tabela: "FORTE c/ ressalva" (V024/V028/V030) sem dizer qual; V026 sem ressalva de IA | Indeterminado (V024/V028), método/teaser (V030), IA aparente (V026) | Tabela-resumo do fragmento; seções V024/V026/V028/V030; resumo executivo lista V024/V028 como indeterminados | lacuna | média | Quem lê só a tabela perde a ressalva que importa (proveniência vertical) e confunde tipos de ressalva | Tabela: "FORTE c/ ressalva — captação indeterminada" (V024/V028), "— método/teaser" (V030); V026: acrescentar "IA aparente" |
| A-05 | V028 | Verticalidade (proveniência) | "Captação nativa × recorte indeterminada" | Seção vertical: indeterminada; mas seção Tracking: "edição multicâmera convencional **recortada**/composta para coluna" | ANALISE-V028 l.10 e Tracking; dossiê V028 | inconsistência (na análise, não flagrada) | média | Análise afirma numa seção o que declara indeterminado noutra; dossiê herda só a versão prudente sem registrar o conflito | Corrigir Tracking p/ "composta para coluna (recorte × nativo indeterminado)" ou justificar a afirmação |
| A-06 | V021 | Verticalidade (concepção) | FORTE; "não é crop de horizontal nem letterbox, segundo a análise" | "Não é crop nem letterbox — respiros laterais mínimos e eixo centrado"; título "(Clipe Vertical)", 2018 | ANALISE-V021 l.6/l.10, veredito "concebido para a coluna" | não sustentada | média | Concepção nativa é inferência visual + título, sem prova documental; critério mais frouxo que o aplicado a V024/V028 (indeterminado) | Manter FORTE (área ativa) mas rotular concepção como indício forte, não fato; explicitar por que V021 difere de V024/V028 |
| A-07 | V021–V030 | Evidência da verificação de hoje | IDs, upload_date, dimensões, contagens, `license: null`, channel_id (V021), legendas "idênticas" | Análises trazem só os valores da coleta | Dossiê fragmento (método) e seções; nenhum JSON/log de yt-dlp/curl referenciado no staging | lacuna / ferramenta | média | Re-verificação não é auditável a partir do repo; "legenda idêntica" e license null repousam em alegação | Arquivar saídas (JSON resumido + hash) por ID ou declarar explicitamente "sem evidência arquivada" |
| A-08 | V021 (V027) | Obra/perfil na tabela | "Ele Parecia Você — AKA Tomato"; V027 sem Cláudio Camunguelo | Artista Leo Lotho, uploader AKA Tomato; V027 homenageado nomeado | Tabela-resumo; ANALISE-V021 l.6; ANALISE-V027 l.6 | lacuna | baixa | Tabela sugere AKA Tomato como artista; justamente o elo canal–artista é o não demonstrado | "Ele Parecia Você (Leo Lotho) — canal AKA Tomato" |
| A-09 | V026 | Título da obra | Samba autoral "Se fosse fácil, qualquer um faria" (aspas de título) | Refrão legível nas legendas queimadas; título não declarado na legenda | ANALISE-V026 l.6; dossiê V026 | não sustentada | baixa | Refrão promovido a título sem declaração | "Samba autoral (refrão 'Se fosse fácil…', título não declarado)" |
| A-10 | V030 | Créditos | "direção criativa Veneno, animação Francisco Bianchi, **entre outros**" | Só os dois créditos nomeados | ANALISE-V030 l.6; dossiê V030 | não sustentada | baixa | "Entre outros" sem fonte na análise (pode vir da legenda de hoje, mas não é dito) | Citar a fonte (legenda de hoje) e listar, ou remover "entre outros" |
| A-11 | V021, V022, V026–V030 | Duração × frames/fps; precisão | Durações repetidas sem nota (exceto V025) | Idem; lote-v2 com 2 casas decimais (79,73; 77,46; 59,99; 21,32; 44,98) × lote-v1 com 3 | Cálculo: V021 1441/23,976=60,102 vs 60,134 (Δ32 ms); V022 Δ15 ms; V027 Δ27 ms; V029 Δ20 ms; V030 Δ13 ms; V023/V024 exatos; V028 fps 29,97 sem fração (30000/1001) | lacuna / ferramenta | baixa | Mesmo fenômeno contêiner×stream explicado em V025 (correções) fica implícito nos demais; precisão heterogênea entre lotes | Nota única: duração = contêiner, pode diferir de frames/fps; padronizar casas ou declarar a convenção por lote |
| A-12 | V021 (geral) | Denominadores cropdetect | V021 "58 de 60 amostras"; V026 "em 78", V027 "em 75" sem denominador | V021 "em 58 amostras" (área ativa: 60); denominadores de cropdetect < amostras de área em quase todos (22/23, 37/38, 57/58, 19/20, 43/44) sem explicação | ANALISE-V021–V030, linhas de vertical; dossiê idem | não sustentada / lacuna | baixa | "58 de 60" é inferência do dossiê, não dado da análise; base do cropdetect não documentada | Reproduzir denominador só onde a análise o dá; documentar por que cropdetect amostra menos |
| A-13 | V021–V030 | Temporalidade da re-verificação | "Verificação hoje (2026-12-14)": 10/10 URLs vivas | Coleta/download também em 2026-12-14 (V024 publicado no mesmo dia) | Dossiê fragmento; análises l.7 | temporal | média | Re-checagem horas depois da coleta prova pouco sobre permanência; "hoje" soa como auditoria posterior independente | Declarar no fragmento: "re-verificação no mesmo dia da coleta" |
| A-14 | V022 (geral) | Contagens vivas | Seção V022 só traz 6.756/27 de hoje; coleta 6.735 só em "Contradições" item 4 | Coleta: 6.735 curtidas, 27 comentários | ANALISE-V022 l.11; dossiê V022 e Contradições | lacuna | baixa | Comparação coleta×hoje assimétrica entre IDs (V024/V028/V030 mostram os dois valores na seção) | Padronizar "coleta → hoje" em cada seção |
| A-15 | V026 | Popularidade | 3 curtidas/31 comentários hoje = coleta; ~4,8 mil no resumo de busca, "não resolvido" | Idem, registrado sem resolver | ANALISE-V026 l.11; dossiê V026/Contradições | lacuna (persistente, declarada) | baixa | Divergência de 3 ordens de magnitude segue aberta; não afeta ID/perfil/data, como o dossiê diz | Manter declarado; se for usado como sinal de alcance, resolver antes |
| A-16 | V021–V030 | Método declarado (curl) | Fragmento: `curl -I -L` em cada URL, 10× HTTP 200; resumo executivo/método geral: curl "em parte dos casos" | — | Dossiê: Método (geral) × fragmento V021–V030 × Contradições item 5 | inconsistência | baixa | Método geral subestima o que o fragmento alega; 200 de Instagram sem login é evidência fraca (a prova é o yt-dlp) | Alinhar método geral; rebaixar curl a sinal auxiliar |
| A-17 | V021–V030 | Licenças | "Nenhuma localizada", `license: null` nas 10 consultas | "Nenhuma de reutilização demonstrada; download não é licença" (incl. música/marca/obra de terceiros em V022/V023/V025/V027/V029) | Dossiê fragmento; análises l.8 | lacuna (declarada) | média | Correto não provar licença, mas `license: null` do extrator não é busca de licença (termos da plataforma, legenda completa, créditos V030); risco de leitura como "sem licença existe" | Manter "não localizada nesta verificação (análise + metadados)"; não tratar null como resultado de busca |
| A-18 | V026 | IA no título da análise | Dossiê corrige p/ "aparência de IA, sem declaração" | Título da análise: "(curta narrativo animado, **IA**)"; corpo: aparência, não fato. V027: IA declarada ("multiverso da IA") — dossiê fiel | ANALISE-V026 título/l.6/veredito; ANALISE-V027 l.6 | inconsistência (na análise) | baixa | Título afirma o que o corpo nega como fato; dossiê acerta ao rebaixar, mas não flagra a divergência de origem | Ajustar título da análise p/ "IA aparente" em correção futura |

## Conferências sem achado (registradas para não reabrir)

- **V025 duração:** dossiê (tabela 17,578 s contêiner; seção com stream
  17,542 s) = análise corrigida = `CORRECOES-AUDITORIA-V001-V025.md`
  item 1 (421 frames/24 fps, AAC 17,578005 s, mesmo SHA). Convenção
  respeitada. Dossiê omite bytes/time_base — omissão sem impacto.
- **V024 nas correções:** "FORTE com ressalva" + proveniência
  indeterminada (itens 2–3 das correções, contagem 19+3+3) = dossiê
  (detalhamento e resumo executivo). O problema de V024 é só o estado
  (A-01) e a tabela (A-04).
- **Datas:** 10/10 idênticas análise×dossiê, incl. upload_date numérico
  no lote-v2; V024 publicado no dia da coleta declarado nas duas pontas.
- **SHA/URL/ID/resolução/codec/frames:** 10/10 idênticos; proporção 9:16
  em todos (720×1280, 1080×1920, 1440×2560). Consulta de hoje só
  re-confirma dimensões nos 9 reels (duração/fps null do extrator,
  declarado); SHA/duração/fps seguem sendo medição do arquivo local —
  o fragmento declara isso, embora a coluna "metadados conferem" da
  tabela possa ser lida de forma mais ampla (ver A-07/A-16).
- **V021 arredondamento** (60 s/24 fps hoje × 60,134 s/23,976 fps local)
  e **contagens vivas** (V024 164→259, V028 61.738→61.742,
  V030 9.427→9.438; idênticas em V021/V023/V025/V026/V027/V029):
  explicados e consistentes com as análises.
- **V029 FRACO justificado** e **V027 IA declarada**: fiéis nas duas
  pontas, sem inflar; estado indício de V029 decorre da autoria
  MÉDIA-ALTA, não do fraco — tabela não deixa isso explícito, mas a
  seção deixa.
- **Grafia V027** "Claudio Comunguelo" (legenda) × Cláudio Camunguelo
  (análise/dossiê): preservada e sinalizada nas duas pontas.

## Contagens

- Achados: **18** (A-01–A-18).
- Por gravidade: alta 2 (A-01, A-02) · média 7 (A-03–A-07, A-13, A-17)
  · baixa 9 (A-08–A-12, A-14–A-16, A-18).
- Por tipo (principal): inconsistência 6 · lacuna 7 · não sustentada 4 ·
  temporal 1 · erro factual material 0 (ferramenta aparece como tipo
  secundário em A-07/A-11).
- Por ID afetado: V021 4 · V022 2 · V023 0 · V024 3 · V025 0 ·
  V026 6 · V027 1 · V028 4 · V029 1 · V030 3 · transversais 4
  (A-07, A-13, A-16, A-17; soma > 18 por achados multi-ID).
- Estados contestados: 1 diretamente (V024), 1 condicionalmente (V026);
  os demais 8 estados decorrem do critério declarado.

---

# Auditoria cruzada documental — frente V031–V040

**Escopo:** seções V031–V040 (incl. tabela-resumo e “Contradições e observações”) de `etapa-4-pesquisa-visual/etapa-vertical/DOSSIE-PROVENIENCIA-V001-V050.md` no staging local `~/workspace/github-relatorios/`, confrontadas com `lote-v2/V031..V040/ANALISE-V0XX.md` completas. Campos comparados: URL/plataforma/ID/perfil/obra; data; resolução/proporção/duração/FPS/codec/frames/SHA (arquivo local × consulta); verticalidade/área ativa; autoria separada e estado comprovado/indício; licenças; ressalvas individuais. Staging não editado. Esta auditoria é documental: não reabriu URLs nem remediou arquivos; “consulta” refere-se à verificação de 2026-12-14 relatada no próprio dossiê.

**Resultado geral:** nenhuma divergência factual de transcrição nos campos centrais (URL/ID, perfil, data, dimensões, duração, FPS, codec, frames, SHA-256 conferem caractere a caractere entre dossiê e análise nas dez). Os achados são de escopo de estado, lacunas de separação (autoria/obra/licença), limites da consulta por metadados e ressalvas omitidas ou métricas não homogêneas. **17 achados: 0 críticos, 1 alto, 9 médios, 7 baixos.**

## Tabela por ID

Legenda: ✓ confere · △ confere com ressalva/lacuna (ver achado) · — não aplicável.

| ID | URL/plataforma/ID/perfil/obra | Data | Arquivo local × consulta | Vertical/área ativa | Autoria separada × estado | Licença | Ressalvas individuais |
|---|---|---|---|---|---|---|---|
| V031 | ✓ Shorts `qxcFwDuPasg`, BK’ @BKttlapa, “Entregas” | ✓ 2022-09-08 | ✓ 1080×1920, 23,976 fps, VP9, 1437 fr., 59,96 s, SHA idêntico; consulta 60 s/24 fps = arredondamento declarado | △ FORTE c/ ressalva, altura med. 92%, ativo med. 55,0%, crop 52/60 — escala do crop omitida (F08) | △ ALTA só p/ publicação; editor não creditado, mas tabela diz “Comprovado” sem escopo (F01, F02) | ✓ nenhuma demonstrada; `license=None` | △ moldura/quadros escuros registrados; legenda miúda omitida |
| V032 | ✓ Reel `DIOxwuIRFvh`, @luanpereiracantor; △ obra musical não nomeada, parceira não creditada (F04) | ✓ 2025-04-09 | ✓ 720×1280, 30 fps, H.264, 1048 fr., 34,93 s, SHA idêntico; △ duração/fps/codec/frames/SHA não reconferidos na consulta (F06) | ✓ FORTE, altura 100% (35 amostras), ativo med. 83,7%, crop 33/35 | △ ALTA publicação oficial; filmagem/edição não separadas (F01, F02) | ✓ nenhuma demonstrada | △ enquadramento corta pernas omitido |
| V033 | ✓ Reel `DgfXjfCOyh0`, @pedrosampaio; △ faixa não nomeada (F04) | ✓ 2026-12-03 | ✓ 1080×1920, 30 fps, VP9, 946 fr., 31,53 s, SHA idêntico; △ idem F06 | ✓ FORTE, altura 100% (32), ativo med. 59,8%, crop 30/32 | △ idem F01/F02 | ✓ nenhuma demonstrada | ✓ legenda conferida (dossiê traz “//” e emoji que a análise normalizou) |
| V034 | △ Reel `DezL274tJ7H`, @supercombooficial; “Testa” vem do balão de comentário, não da legenda/metadados (F04) | ✓ 2026-10-22 | ✓ 1080×1920, 30 fps, VP9, 2536 fr., 84,54 s, SHA idêntico; △ idem F06 | ✓ FORTE, altura 100% (85), ativo med. 82,9%, crop 83/85 | △ idem F01/F02 | ✓ nenhuma demonstrada | △ duração acima da preferida (<90 s) omitida no dossiê (F13) |
| V035 | ✓ Reel `DE98Pe-xg_b`, @oituyo; △ faixa não nomeada, só verso na legenda (F04) | ✓ 2025-01-18 | ✓ 720×1280, 30 fps, H.264, 2020 fr., 67,33 s, SHA idêntico; △ idem F06 | ✓ FORTE c/ ressalva, altura med. 87% (mín. 41%), ativo med. 59,6%, crop 27/67; base escura = silhueta, não letterbox | △ idem F01/F02; quem filmou o ao vivo não separado | ✓ nenhuma demonstrada | ✓ ressalva da base escura preservada |
| V036 | ✓ Reel `DWd_xzqiVLK`, @gun_edits0, *Lookism* (Park Tae-joon/PTJ) | ✓ 2026-03-29 | ✓ 1080×1920, 30 fps, VP9, 718 fr., 24,03 s, 4.413.680 bytes, SHA idêntico; △ idem F06 | △ FORTE, crop 22/22 e área mín. 100% só no subconjunto amostrado (contato: 24); fade final ~1,5 s omitido (F09, F10) | ✓ MÉDIA → **Indício**, coerente | △ painéis sem licença; faixa de áudio não identificada (F05) | △ fade/abertura parada omitidos |
| V037 | ✓ Reel `DctlnhLzJkl`, @yureiedits9, *NieR: Automata*; fonte exata indeterminada preservada | ✓ 2026-08-31 | ✓ 720×1280, 30 fps, H.264, 339 fr., 11,33 s, 3.556.573 bytes, SHA idêntico; △ idem F06 | △ FORTE, crop 9/9 “retornadas” (contato: 11), área med. 100%; duração curta registrada (F09) | ✓ MÉDIA-BAIXA → **Indício**, coerente; é a autoria mais fraca da frente | △ idem F05 | ✓ curta + fonte indeterminada preservadas |
| V038 | ✓ Reel `DJMck_do7pI`, @_windbreakerx, *Wind Breaker* cap. 546 | ✓ 2025-05-03 | ✓ 1080×1920, 30 fps, VP9, 480 fr., 16,0 s, 4.651.653 bytes, SHA idêntico; △ idem F06 | △ FORTE, crop 14/14 (contato: 16), área mín. 100% no subconjunto; fade final omitido (F09, F10) | △ MÉDIA-ALTA na análise, mas estado **Comprovado**; critério do fragmento pede autoria “alta” (F03) | ✓ nenhuma; proibição de repost registrada como restrição, não licença; △ áudio F05 | △ slideshow de painéis ~2 s e “nenhuma bicicleta em movimento” omitidos (F14) |
| V039 | ✓ Reel `DOIbnMNkvok`, @orewaakito, *Sweet Home* (Kim Carnby/Hwang Young-chan) | ✓ 2025-09-03 | ✓ 360×640, 30 fps, H.264, 500 fr., 16,77 s, 769.281 bytes, SHA idêntico; △ idem F06 | △ FORTE, área med. 100%; crop 360:640 em 14 amostras + 360:638 em 1 (total ambíguo na redação), contato 17 (F09, F16); baixa resolução registrada | ✓ MÉDIA → **Indício**, coerente; pedido de seguir outro perfil registrado sem inflar | △ painéis sem licença; áudio F05 | ✓ baixa resolução preservada |
| V040 | ✓ Reel `DWYhIVGEak0`, @bluiru (shai), *Violet Evergarden*, remake de @prowerrr | ✓ 2026-03-27 | ✓ 720×1280, 24 fps, H.264, 624 fr., 26,03 s, 8.319.921 bytes, SHA idêntico; △ idem F06 | △ FORTE, crop 24/24 (contato: 26), área mín. 100% no subconjunto (F09); formato como tema registrado | ✓ ALTA p/ remake → **Comprovado** com escopo no detalhe; conceito original só creditado, não verificado — registrado | ✓ crédito a @prowerrr tratado como atribuição, não licença; △ áudio F05 | △ “edit de 2018” da análise sem evidência no texto; dossiê omite, corretamente (F15) |

Contagem de estados no dossiê (7 comprovado, 3 indício) é aritmeticamente correta; as ressalvas são sobre o que “comprovado” cobre (F01–F03), não sobre a soma.

## Achados

### F01 — V031–V035 · Autoria separada × estado
- **Campo:** estado de proveniência / autoria da edição e da filmagem.
- **Valor no dossiê:** tabela-resumo “**Comprovado**” sem escopo para V031–V035; detalhe só escopa em parte (“postagem oficial conferida”, V032–V035; ressalva de editor não creditado apenas em V031).
- **Valor na análise:** “ALTA **para publicação oficial**” nas cinco; V031 “editor/montador não creditado nos metadados”; V032 parceira de duo não creditada; nenhuma separa filmagem/edição nas demais.
- **Evidência:** critério do fragmento define Comprovado por URL que abre + uploader/data/dimensões conferindo + autoria alta “(conta oficial ou declaração explícita…)”, ou seja, prova de postagem, não de quem editou/filmou.
- **Tipo:** não sustentada (se lido como proveniência da edição). **Gravidade:** alta.
- **Impacto:** leitor da tabela pode tomar as cinco como edição autoral comprovada; para o motor, o que está provado é a publicação oficial.
- **Correção recomendada:** escopar na tabela e no detalhe: “Comprovado (postagem oficial); edição/filmagem não creditadas” nas cinco, como já feito para V038/V040.

### F02 — V031–V035 · Perfil “conta oficial”
- **Campo:** perfil/oficialidade.
- **Valor no dossiê:** “canal oficial”/“conta oficial” repetido; verificação de hoje relata uploader, canal/handle, data e dimensões.
- **Valor na análise:** mesma afirmação de oficialidade, sem campo de verificação relatado.
- **Evidência:** nenhum dos dois textos relata selo/verificação ou vínculo canal–artista conferido na consulta; o que conferiu hoje foi o handle.
- **Tipo:** lacuna. **Gravidade:** média.
- **Impacto:** o pilar “conta oficial” do critério de Comprovado repousa na afirmação da análise, não em reconfirmação de hoje.
- **Correção recomendada:** registrar “handle confere; oficialidade conforme análise, não reconfirmada por campo de verificação” ou relatar o campo, se obtido.

### F03 — V038 (e escopo na tabela de V040) · Estado × graduação
- **Campo:** estado de proveniência.
- **Valor no dossiê:** V038 “**Comprovado** (para a edição/postagem)”; tabela-resumo “Comprovado” sem escopo também para V040.
- **Valor na análise:** V038 confiança **MÉDIA-ALTA** (legenda “my new edit”, marca nos painéis, pedido de não repostar); V040 ALTA só para o remake.
- **Evidência:** critério do fragmento exige autoria “alta (conta oficial ou declaração explícita do próprio editor…)”; V038 entra pelo segundo ramo, mas a graduação registrada não é ALTA — a ponte não é explicitada.
- **Tipo:** inconsistência. **Gravidade:** média.
- **Impacto:** aparente promoção de MÉDIA-ALTA a Comprovado sem regra declarada; enfraquece a comparabilidade com V036/V039 (MÉDIA → Indício).
- **Correção recomendada:** explicitar a regra (“declaração explícita + marca ⇒ Comprovado da edição, mesmo com graduação média-alta”) ou rebaixar para Indício forte; escopar V038/V040 também na tabela.

### F04 — V032, V033, V035, V034 · Obra musical
- **Campo:** obra/faixa.
- **Valor no dossiê:** títulos sem faixa em V032/V033/V035, sem registrar que a faixa não foi nomeada; V034 intitulado “‘Testa’ em estúdio” e verificação de hoje cita só legenda de show/lenços.
- **Valor na análise:** V032/V033/V035 também não nomeiam a faixa (V035 só o verso da legenda); V034: “balão de comentário em tela pede a música ‘Testa’”.
- **Evidência:** em V034 a identificação da obra vem de elemento em tela, não de legenda/metadados conferidos hoje; nas outras três não há identificação a conferir.
- **Tipo:** lacuna. **Gravidade:** média.
- **Impacto:** proveniência da obra musical fica implícita; V034 pode ser lido como faixa confirmada por metadados.
- **Correção recomendada:** registrar “faixa não nomeada na análise/metadados” (V032, V033, V035) e “‘Testa’ identificada pelo balão em tela, não pela legenda” (V034).

### F05 — V036–V040 · Licença separada (áudio × imagem)
- **Campo:** licenças.
- **Valor no dossiê:** “nenhuma demonstrada; painéis/footage sem licença”, `license=None` nas dez.
- **Valor na análise:** idem para painéis/footage; nenhuma das cinco identifica a faixa de áudio do fan edit.
- **Evidência:** a separação feita é só imagem; áudio (faixa, artista, licença) não aparece em nenhum dos dois textos.
- **Tipo:** lacuna. **Gravidade:** média.
- **Impacto:** “nenhuma licença localizada” está correto, mas incompleto como mapa de direitos: falta declarar o áudio como não identificado/não licenciado.
- **Correção recomendada:** acrescentar por ID “faixa de áudio não identificada; nenhuma licença de áudio localizada”, mantendo a regra de que ausência/`license=None` não prova licença nem ausência definitiva.

### F06 — V032–V040 (V031 parcial) · Arquivo local × consulta
- **Campo:** duração/FPS/codec/frames/SHA.
- **Valor no dossiê:** limite declarado só para duração/fps (“extrator do Instagram não retornou `duration`/`fps`”); codec, frames e SHA apresentados na linha “Arquivo medido”.
- **Valor na análise:** mesmos valores, medidos no arquivo local baixado em 2026-12-14.
- **Evidência:** método do fragmento: só metadados, “nenhum vídeo baixado nesta verificação” — logo codec/frames/SHA também não foram reconferidos hoje, e não há hash da plataforma para provar que o arquivo local é idêntico ao servido hoje; em V031 duração/fps de hoje são arredondamentos (60 s/24 fps × 59,96 s/23,976 fps), corretamente tratados como não-divergência.
- **Tipo:** ferramenta. **Gravidade:** média.
- **Impacto:** correspondência das nove repousa em canal/data/dimensões/legenda; quem lê rápido pode supor arquivo reconfirmado.
- **Correção recomendada:** estender a frase de limite a codec/frames/SHA/bytes e à área ativa (medição local, não da consulta).

### F07 — V031–V035 · Tamanho em bytes ausente
- **Campo:** arquivo medido.
- **Valor no dossiê:** sem bytes em V031–V035; com bytes em V036–V040.
- **Valor na análise:** idem (a lacuna nasce na análise e é herdada sem nota).
- **Evidência:** linhas “Arquivo” das dez análises.
- **Tipo:** lacuna. **Gravidade:** baixa.
- **Impacto:** ficha técnica não homogênea na frente; SHA continua sendo o identificador forte.
- **Correção recomendada:** registrar “bytes não registrados na análise” ou completar a partir do arquivo local, sem inventar.

### F08 — V031–V035 · Cropdetect em escala não declarada
- **Campo:** verticalidade/área ativa (cropdetect).
- **Valor no dossiê:** “cropdetect 360:640:0:0” em arquivos de 1080×1920 (V031, V033, V034) e 720×1280 (V032, V035), sem dizer que é escala reduzida.
- **Valor na análise:** V031 diz “cropdetect **em escala** 360:640:0:0”; V032–V035 também só dão 360:640.
- **Evidência:** retângulo 360×640 não é o quadro nativo dessas cinco; em V036–V040 o cropdetect é nas dimensões nativas.
- **Tipo:** inconsistência. **Gravidade:** baixa.
- **Impacto:** pode ser lido como área ativa de 360×640 dentro de quadro maior (letterbox), o oposto do pretendido.
- **Correção recomendada:** restaurar “em escala 360×640” nas cinco e declarar a escala de medição.

### F09 — V036–V040 · Denominador das amostras de área ativa
- **Campo:** verticalidade/área ativa.
- **Valor no dossiê:** “área ativa mediana e mínima 100%” (V036, V038, V040) e mediana 100% (V037, V039), com cropdetect 22/22, 9/9, 14/14, 14+1, 24/24 no detalhe.
- **Valor na análise:** mesmos denominadores, mas contato 1 fps maior: 24, 11, 16, 17, 26 amostras respectivamente; V037 diz “9/9 amostras **retornadas**” sem explicar as 2 ausentes.
- **Evidência:** em V031–V035 o denominador cobre a duração inteira (60, 35, 32, 85, 67); em V036–V040 cobre ~2 amostras a menos que o contato, sem critério de exclusão declarado.
- **Tipo:** lacuna/ferramenta. **Gravidade:** média.
- **Impacto:** “mínima 100%” vale só para o subconjunto medido; trechos excluídos (ex.: fade final) não entram no mínimo.
- **Correção recomendada:** declarar quais segundos foram amostrados/excluídos e por quê, ou rebaixar a redação para “100% nas amostras medidas (n de N)”.

### F10 — V036, V038 · Fade final omitido
- **Campo:** ressalva individual/área ativa.
- **Valor no dossiê:** FORTE sem ressalva na tabela; detalhe não menciona fade.
- **Valor na análise:** V036 “último ~1,5 s é fade para preto (22–24 s), não letterbox” e defeito “fade final longo”; V038 “fade final” no fecho 14–15,77 s.
- **Evidência:** inventários temporais das duas análises.
- **Tipo:** lacuna. **Gravidade:** média (V036) / baixa (V038), registrada como média.
- **Impacto:** combinado a F09, o “100% mínimo” esconde justamente o trecho escuro final.
- **Correção recomendada:** registrar o fade como ressalva declarada (não letterbox) nas duas fichas.

### F11 — V031–V040 · Métrica de área ativa não homogênea
- **Campo:** verticalidade/área ativa (comparabilidade).
- **Valor no dossiê:** mesma coluna mistura “altura ativa” + “ativo mediano %” (V031–V035) com só “área ativa % da altura” (V036–V040).
- **Valor na análise:** idem — as duas metades da frente foram medidas/reportadas com conjuntos diferentes.
- **Evidência:** linhas “Vertical (medição)” das dez análises.
- **Tipo:** inconsistência. **Gravidade:** baixa.
- **Impacto:** FORTE das duas metades não é diretamente comparável; “ativo mediano” (55,0–83,7%) não existe para os fan edits.
- **Correção recomendada:** nota de não-homogeneidade na tabela ou coluna separada por métrica.

### F12 — V031–V040 · Vertical medido × concepção nativa
- **Campo:** verticalidade (proveniência do formato).
- **Valor no dossiê:** FORTE/FORTE com ressalva por medição; nenhuma separação explícita entre arquivo 9:16 medido e concepção nativa nesta frente (o resumo executivo lista proveniência vertical indeterminada só em V020, V024, V028, V043, V044).
- **Valor na análise:** afirmações de concepção em parte das fichas (“plano concebido para a coluna”, V032; “vertical nativa da fonte”, V036; “coluna cheia vem da página vertical, não de crop”, V038; “design editorial concebido para a coluna”, V040), sem prova além da composição observada.
- **Evidência:** metadados de hoje (dimensões) e área ativa medida não provam concepção nativa; só V040 tem o formato como tema declarado em tela.
- **Tipo:** não sustentada/lacuna. **Gravidade:** média.
- **Impacto:** a ausência de V031–V040 da lista de indeterminadas pode ser lida como natividade comprovada das dez.
- **Correção recomendada:** declarar na frente “verticalidade medida forte; concepção nativa não demonstrada por metadados, exceto indício composicional/declarado por ID”.

### F13 — V034 · Ressalva de duração omitida
- **Campo:** ressalva individual.
- **Valor no dossiê:** FORTE sem ressalva; 84,54 s registrado sem comentário.
- **Valor na análise:** “Duração acima da preferida, abaixo do teto de 90 s”; defeitos “84,5 s estáticos, legenda miúda”.
- **Evidência:** linha de vertical e leitura humanizada da análise.
- **Tipo:** lacuna. **Gravidade:** baixa.
- **Impacto:** perde-se o enquadramento da referência no critério de duração da etapa.
- **Correção recomendada:** restaurar a ressalva na ficha/tabela.

### F14 — V038 · Natureza do trecho omitida
- **Campo:** ressalva individual.
- **Valor no dossiê:** “fan edit do manhwa *Wind Breaker* (… capítulo 546)”, FORTE, sem nota de movimento.
- **Valor na análise:** “é esporte pela obra (ciclismo), mas o trecho é conversa pós-corrida: **nenhuma bicicleta em movimento**”; diff mediano 0,01, “slideshow — movimento é quase zero”.
- **Evidência:** identificação, inventário e veredito da análise (“movimento mínimo declarado (slideshow)”).
- **Tipo:** lacuna. **Gravidade:** média.
- **Impacto:** para o motor, V038 prova painel parado/conversa, não ação esportiva vertical; sem a nota, a referência pode ser contada no território errado.
- **Correção recomendada:** registrar “slideshow de painéis ~2 s; trecho de conversa, sem bicicleta em movimento”.

### F15 — V040 · Data do edit original na análise
- **Campo:** obra/proveniência do conceito.
- **Valor no dossiê:** remake creditado a @prowerrr, legenda “started this 5 years ago…”, sem datar o original; conceito “não verificado de forma independente” — correto.
- **Valor na análise:** leitura humanizada fala em “remake de um edit de **2018**”, sem evidência apresentada no texto (a legenda citada sugere início do remake ~5 anos antes de 2026).
- **Evidência:** identificação × leitura humanizada da análise.
- **Tipo:** não sustentada (na análise; não propagada pelo dossiê). **Gravidade:** baixa.
- **Impacto:** nenhum no dossiê atual; risco só se a data for reutilizada depois.
- **Correção recomendada:** manter a omissão; se a data importar, exigir fonte antes de registrar.

### F16 — V039 · Redação do total de amostras de crop
- **Campo:** verticalidade/área ativa.
- **Valor no dossiê:** “cropdetect 360:640:0:0 em 14 amostras (360:638 em 1)”.
- **Valor na análise:** “360:640:0:0 em **14 amostras** e 360:638 em 1” — total 15.
- **Evidência:** comparação literal; a redação do dossiê admite leitura de total 14.
- **Tipo:** inconsistência (redação). **Gravidade:** baixa.
- **Impacto:** denominador ambíguo justamente onde F09 já pede clareza.
- **Correção recomendada:** “14 de 15 amostras em 360:640; 1 em 360:638”.

### F17 — V032–V034 · Popularidade (temporal, tratado corretamente)
- **Campo:** curtidas/comentários.
- **Valor no dossiê:** V032 207.888/1.538 (análise 207.890/1.538); V033 449.532/7.067 (análise 448.854/7.066); V034 2.988/100 (análise 2.987/100), classificados como variação/crescimento no mesmo dia.
- **Valor na análise:** valores observados em 2026-12-14, mesmo dia da verificação do dossiê.
- **Evidência:** seção “Contradições e observações” do fragmento; demais IDs idênticos.
- **Tipo:** temporal. **Gravidade:** baixa.
- **Impacto:** nenhum sobre proveniência; registro apenas para fechar a conferência — a classificação do dossiê está correta e não deve virar “contradição”.
- **Correção recomendada:** nenhuma; manter a nota temporal.

## Observações positivas (conferido, sem achado)

- URL/ID, plataforma, handle, data (`upload_date`), dimensões e SHA-256 idênticos entre dossiê e análise nas dez; proporção 9:16 exata em todos os arquivos medidos.
- V036/V037/V039 (MÉDIA/MÉDIA-BAIXA) → Indício e a justificativa de cada um estão coerentes; V037 preserva fonte exata indeterminada e duração curta; V039 registra o pedido de seguir @hemlo_._bro sem inflar autoria.
- Licença: redação “nenhuma demonstrada/localizada” + `license=None` sem transformar ausência em licença; proibição de repost de V038 e crédito de V040 tratados corretamente (ressalva só quanto ao áudio, F05).
- Limite do extrator do Instagram (duração/fps) declarado no fragmento e na tabela; arredondamento de V031 explicitado (extensão pedida em F06).
- Informações novas da consulta (nomes de exibição, legenda exata de V033, @yongseok_j0 em V038) não contradizem as análises; apenas não são cruzáveis com elas — em V038, “legenda conferindo integralmente” é mais forte do que a paráfrase da análise permite afirmar.

## Contagens

- **Por gravidade (primária):** crítica 0 · alta 1 (F01) · média 9 (F02, F03, F04, F05, F06, F09, F10, F12, F14) · baixa 7 (F07, F08, F11, F13, F15, F16, F17). Total: 17 achados (F01–F17).
- **Por tipo (primário):** erro factual 0 · inconsistência 4 (F03, F08, F11, F16) · não sustentada 2 (F01, F15; F12 é lacuna/não sustentada, contado em lacuna) · lacuna 9 (F02, F04, F05, F07, F09, F10, F12, F13, F14) · temporal 1 (F17) · ferramenta 1 (F06; F09 também tem componente de ferramenta). Total: 17.

---

# Auditoria cruzada documental — frente V041–V050

**Escopo:** verificações 1–7 e 9, nos campos indicados na tarefa: URL/plataforma/ID/perfil/obra; data; resolução/proporção/duração/FPS/codec/frames/SHA local vs. consulta; verticalidade; autoria e estado comprovado/indício; licenças; ressalvas; e a conferência de hoje (id/canal/data/dimensões, descrição e contagens) registrada no dossiê.

**Fontes comparadas (staging local, não editado):**

- `~/workspace/github-relatorios/etapa-4-pesquisa-visual/etapa-vertical/DOSSIE-PROVENIENCIA-V001-V050.md` — resumo executivo/método (linhas 1–24) e fragmento V041–V050 integral (linhas 906–1067), incluída a tabela-resumo (linhas 923–938).
- `~/workspace/github-relatorios/etapa-4-pesquisa-visual/etapa-vertical/lote-v2/V041/ANALISE-V041.md` … `V050/ANALISE-V050.md` — análises originais completas.

**Método:** leitura integral das seções do dossiê e das 10 análises; confronto campo a campo (tabela-resumo × seção do ID × análise); conferência caractere a caractere de URL/ID e SHA-256; checagem aritmética proporção e frames÷fps≈duração. Esta frente é documental: não reexecutou a consulta às URLs nem recalculou hash de arquivo local (os valores de consulta são os declarados no dossiê; ver achado A14).

## Resumo e contagens

- **IDs auditados:** 10 (V041–V050), todos Instagram/reel.
- **Conferência transcrição análise → dossiê:** URL/ID 10/10 idênticos; plataforma 10/10; data de publicação 10/10; resolução e proporção 10/10 (todas 9:16 exato: 1080×1920, 720×1280 ou 360×640); duração/FPS/codec/frames/SHA-256 10/10 idênticos aos da análise; classificação vertical 10/10 preservada; autoria graduada 10/10 preservada; licença “nenhuma localizada” 10/10; curtidas/comentários 10/10 idênticos.
- **Reconfirmação pela consulta de 2026-12-14 (conforme declarado no dossiê):** id/canal/`upload_date`/dimensões 10/10; duração e FPS 0/10 (`duration: None`, `fps: None` nos 10 — limite da ferramenta corretamente declarado); codec/frames/SHA/área ativa não são retorno da consulta (ver A08).
- **Estado de proveniência no dossiê:** comprovado 6 (V044, V046–V050) · indício 4 (V041, V042, V043, V045) · não verificável 0 · contraditório 0 — aritmética da contagem correta.
- **Verticalidade:** FORTE 3 (V042, V048, V049) · FORTE com ressalva 6 (V041, V043, V044, V046, V047, V050) · FRACO justificado 1 (V045). **Proveniência vertical indeterminada preservada em V043 e V044** na tabela, nas seções, nas “Contradições e limites” e no resumo executivo global. **V045 FRACO justificado preservado** com a razão (composição pobre apesar de mediana de área ativa 100%).
- **Achados:** **14** no total — erro factual **0** · inconsistência **3** · não sustentada **4** · lacuna **4** · temporal **1** · ferramenta **2**. Gravidade: alta **0** · média **3** · baixa **11**.
- **Leitura geral:** nenhum achado exige corrigir ID, data, dimensões, duração, FPS, codec, frames, SHA ou classificação vertical de qualquer item. Os achados de gravidade média são de **critério/escopo do estado “comprovado”** (A01–A03), não de transcrição: se o critério do fragmento for aplicado literalmente, V044 mudaria de estado; os demais pedem qualificador de escopo ou justificativa corrigida, sem troca de classificação vertical.

## Tabela por ID

Legenda: “local” = arquivo medido na análise e transcrito no dossiê; “consulta” = retorno declarado do yt-dlp/curl em 2026-12-14. SHA abreviado aqui; íntegro e idêntico nos dois documentos (apêndice).

| ID | URL / ID / perfil / obra | Data | Arquivo local vs. consulta | Vertical / área ativa | Autoria graduada → estado | Licença / ressalvas | Veredito cruzado |
|---|---|---|---|---|---|---|---|
| V041 | instagram.com/reel/DaoOViuR_9W/ · @chiodos (só no dossiê, A06) · “Ole Fishlips Is Dead Now” — Chiodos | 2026-07-10 = `20260710` ✓ | 1080×1920 (9:16), 30 fps, 27,0 s, VP9, 810 frames, SHA `16a08810…57f187` = análise ✓; consulta confirma id/canal/data/dimensões, duração/fps `None` | FORTE c/ ressalva; mediana 100%, mín. 100%, 27 amostras, cropdetect 1080:1920:0:0; proveniência concebida p/ coluna, confiança média-alta ✓ | MÉDIA-ALTA origem oficial; BAIXA animador → **indício** ✓ | Nenhuma localizada ✓; palavra protagonista no terço central (motivo da ressalva só na seção, A10) | Confere; ressalvas A06/A07/A10 |
| V042 | instagram.com/reel/DacHv2JS0Og/ · @callmebigboy · “Hell's Door” — Big Boy (Sergiofeld Sylvestre na análise) | 2026-07-06 = `20260706` ✓ | 1080×1920, 30 fps, 53,6 s, VP9, 1609 frames, SHA `35f67889…10c47` ✓; consulta id/canal/data/dimensões, descrição `None` | FORTE; mediana 100%, mín. 10% em transição escura, 54 amostras ✓ | MÉDIA-ALTA origem do artista; BAIXA animador → **indício** ✓ | Nenhuma localizada ✓; sem descrição retornada, sem contradição | Confere; ressalva A07 |
| V043 | instagram.com/reel/DJc1yKrSj6x/ · @treysongz (só no dossiê, A06) · “I Can't Stay Mad At You” — Trey Songz | 2025-05-09 = `20250509` ✓ | 1080×1920, 24 fps, 28,8 s, VP9, 691 frames, SHA `63f8a5a4…751b` ✓; consulta id/canal/data/dimensões, descrição só “lyric video out” | FORTE c/ ressalva, **proveniência vertical indeterminada**; mediana 100%, mín. 89%, 29 amostras ✓ preservado em todos os níveis | MÉDIA-ALTA origem oficial; BAIXA animador → **indício** ✓ | Nenhuma localizada ✓; tipografia pequena/central, possível crop/reframe | Confere; ressalvas A06/A07 |
| V044 | instagram.com/reel/DJnzrhEyg6y/ · @moccaofficial (só no dossiê, A06) · “Just Say Yes” — MOCCA | 2025-05-14 = `20250514` ✓ | 1080×1920, 30 fps, 44,0 s, VP9, 1319 frames, SHA `d280098e…cb68` ✓; consulta id/canal/data/dimensões e créditos na descrição | FORTE c/ ressalva, **proveniência vertical indeterminada** (teaser de lyric maior no YouTube); mediana/mín. 100%, 44 amostras ✓ preservado | ALTA origem oficial e créditos nomeados da obra maior; **MÉDIA recorte vertical** → **comprovado** ⚠ A01/A02 | Nenhuma localizada ✓; créditos são do lyric completo, não necessariamente deste recorte | Campos conferem; **estado em tensão com o critério escrito** |
| V045 | instagram.com/reel/Dd6oapmyT4v/ · @alphvex.music (análise sem @; dossiê sinaliza) · “EGO” — ALPHVEX | 2026-09-30 = `20260930` ✓ | 720×1280 (9:16), 30 fps, 14,8 s, H.264, 445 frames, SHA `b56dcf47…df3` ✓; consulta id/canal/data/dimensões, descrição só hashtags | **FRACO justificado** ✓; mediana 100%, mín. 1,2% em transição, 15 amostras, mas tipografia no terço superior e capa quadrada central, gradiente vazio | MÉDIA origem do artista; BAIXA animador → **indício** ✓ | Nenhuma localizada ✓; composição vertical pobre sem letterbox — razão preservada | Confere; ressalvas A07/A10 |
| V046 | instagram.com/reel/DRM4rJ6DX5A/ · @yana_collage_art · mixed media sem título musical — Yana | 2025-11-18 = `20251118` ✓ | 360×640 (9:16), 30 fps, 12,98 s, H.264, 389 frames, SHA `c5a8b1a6…5773` ✓; consulta id/canal/data/dimensões e legenda em 1ª pessoa | FORTE c/ ressalva de orientação (cena girada 90°); altura ativa 100%, 13 amostras, cropdetect 360:640:0:0 em 11 ✓ | ALTA animação/colagem; BAIXA obra musical não nomeada → **comprovado** (escopo: peça visual) ⚠ A03 | Nenhuma localizada ✓; música não identificada mantida como ressalva | Confere; qualificar escopo do estado |
| V047 | instagram.com/reel/DXCui60DLQl/ · @nayayeira · “Beat breakdown” — Naya Yeira | 2026-04-12 = `20260412` ✓ | 360×640, 24 fps, 18,13 s, H.264, 435 frames, SHA `8adc82c6…e7c2c` ✓; consulta id/canal/data/dimensões, 0 curtidas/0 comentários | FORTE c/ ressalva; altura ativa 100%, 18 amostras, cropdetect em 16; céu quase vazio infla área ativa e bloco único central (motivo só na seção, A10) ✓ | ALTA animação e música → **comprovado** ⚠ justificativa “primeira pessoa” não se sustenta na legenda citada (A04) | Nenhuma localizada ✓ | Campos conferem; corrigir justificativa de autoria |
| V048 | instagram.com/reel/DgCxnwdhkXu/ · @davizinhodoacordeon · forró instrumental ao vivo — Davizinho do Acordeon | 2026-11-22 = `20261122` ✓ | 1080×1920, 30 fps, 31,60 s, VP9, 948 frames, SHA `a621adfe…d34` ✓; consulta id/canal/data/dimensões e descrição | FORTE; altura ativa 100%, 32 amostras, cropdetect (escala 360) em 30; filmado vertical, confiança média-alta ✓ | ALTA performance; BAIXA título/compositor → **comprovado** (escopo: fonte/performance) ⚠ A03/A12 | Nenhuma localizada ✓; obra/compositor não creditados | Confere; qualificar escopo; filmagem/edição sem autor identificado |
| V049 | instagram.com/reel/DWbZ0e3iBlz/ · @mattiacupelli_ · modular synth / audio-reactive visualizer — Mattia Cupelli | 2026-03-28 = `20260328` ✓ | 720×1280, 30 fps, 22,51 s, H.264, 674 frames, SHA `8b07118c…a4` ✓; consulta id/canal/data/dimensões e descrição | FORTE; altura ativa 100%, 22 amostras, cropdetect (escala 360) em 20; split concebido p/ coluna ✓ | ALTA → **comprovado** ⚠ justificativa “primeira pessoa” não se sustenta na legenda citada (A05) | Nenhuma localizada ✓; sincronismo fino não alegado sem escuta, preservado na seção | Campos conferem; corrigir justificativa de autoria |
| V050 | instagram.com/reel/DJECA9ux_XN/ · @sam_kenneally · “Blue” (Jackson Wang), animação de Sam Kenneally | 2025-04-30 = `20250430` ✓ | 360×640, 30 fps, 66,71 s, H.264, 2001 frames, SHA `c343b37f…a6f` ✓; consulta id/canal/data/dimensões e descrição | FORTE c/ ressalva (desenho esparso, fundo infla área ativa); altura ativa 100%, 67 amostras, cropdetect em 65 ✓ | ALTA animação; música de terceiro creditada → **comprovado** (escopo: animação) ⚠ A03 | Nenhuma localizada ✓; dossiê explicita que crédito não é licença; 66,71 s acima dos 60 s preferidos (só na seção, A10) | Confere; qualificar escopo do estado |

Checagens aritméticas: proporção 0,5625 = 9:16 nos três tamanhos; frames÷fps difere da duração declarada em no máximo 0,043 s (V049), compatível com arredondamento/duração de contêiner — sem anomalia.

## Achados

| # | ID(s) | Campo | Valor no dossiê | Valor na análise | Evidência | Tipo | Gravidade | Impacto | Correção recomendada |
|---|---|---|---|---|---|---|---|---|---|
| A01 | V044 | Critério do estado × estado atribuído | Critério: **indício** quando “a origem vertical é indeterminada”; mas V044, com proveniência vertical indeterminada, está **comprovado** | FORTE com ressalva (proveniência vertical indeterminada); teaser de lyric maior | Dossiê linhas 915–919 (critério), 930 e 976–986 (V044); análise V044 linha 11. O resumo executivo global (linha 8) usa critério só de fonte+autoria, sem o ramo vertical | inconsistência | média | Aplicado literalmente, o critério do fragmento rebaixaria V044 para indício e mudaria a contagem da frente para 5/5; o leitor não sabe qual critério vale | Alinhar o critério do fragmento ao global: estado = fonte + autoria; proveniência vertical é eixo separado de ressalva. Ou reclassificar V044 — não os dois textos como estão |
| A02 | V044 | Autoria da peça vertical específica | **comprovado** — “fonte e autoria nomeada reconfirmadas hoje” | ALTA para origem oficial e créditos da **obra maior**; **MÉDIA para este recorte vertical específico**; créditos da legenda referem-se ao lyric video do YouTube | Dossiê linhas 930, 982–986; análise V044 linhas 6–7. A consulta reconfirma os créditos na descrição, não quem fez o teaser/recorte | não sustentada | média | “Comprovado” cobre a obra maior; a autoria do artefato efetivamente analisado (recorte 9:16) segue em grau MÉDIO, como a própria análise declara | Rotular “comprovado (fonte e créditos da obra maior; autoria do recorte MÉDIA, origem vertical indeterminada)” na tabela e na seção, ou rebaixar o estado |
| A03 | V046, V048, V050 | Escopo do estado “comprovado” na tabela-resumo | Tabela: **comprovado** sem qualificador | V046: ALTA animação / **BAIXA obra musical não nomeada**; V048: ALTA performance / **BAIXA título/compositor**; V050: ALTA animação / **música de terceiro creditada** | Dossiê linhas 932, 934, 936 (tabela) vs. seções 1000–1058, que qualificam o escopo (“para a peça visual”, “para fonte e performance”, “para a animação”); análises V046 linha 6, V048 linha 6, V050 linha 6 | inconsistência | média | Quem lê só a tabela (e a contagem 6 comprovados) pode entender proveniência completa, incluindo a obra musical — que segue não identificada/não licenciada nos três casos | Acrescentar o qualificador de escopo na célula Estado da tabela: “comprovado (visual)”, “comprovado (performance)”, “comprovado (animação)”, mantendo a ressalva musical visível |
| A04 | V047 | Justificativa de autoria ALTA | “ALTA para animação e música (primeira pessoa, ferramenta declarada)” | Mesma afirmação; legenda citada: “Beat breakdown!!! wdyt #Blender3d #digitalart #musicproduction” | Dossiê linhas 1018–1022 (reproduz a legenda, ainda com #newmusic #alt); análise V047 linha 6. Não há primeira pessoa na legenda; a sustentação real é conta da artista + texto no quadro “How to make a Naya Yeira song” + hashtag da ferramenta | não sustentada | baixa | A justificativa escrita não prova o grau; o grau em si é defensável por outros sinais já registrados, mas o dossiê repete a fórmula sem conferir a citação que ele mesmo traz | Trocar a justificativa por “postagem na conta da artista, texto no quadro e ferramenta indicada em hashtag; autoria declarada indiretamente”, sem necessariamente mudar grau/estado |
| A05 | V049 | Justificativa de autoria ALTA | “ALTA (primeira pessoa, ferramenta declarada — TouchDesigner)” | Mesma afirmação; legenda citada: “modular_synth // audio-reactiv_visualizer #experimentalmusic #touchdesigner” | Dossiê linhas 1042–1046; análise V049 linha 6. Idem A04: sem primeira pessoa; sustentação é conta do artista + hashtag da ferramenta | não sustentada | baixa | Idem A04; enfraquece a fórmula “legenda em primeira pessoa” do critério de comprovado (só V046 e V050 a cumprem literalmente nesta frente) | Idem A04: justificar por conta do artista + ferramenta indicada, ou apresentar declaração de autoria adicional se existir |
| A06 | V041, V043, V044 | Perfil (@) — origem do campo | Tabela/seções apresentam @chiodos, @treysongz, @moccaofficial como perfil da referência | Análises dizem apenas “conta oficial Chiodos / do artista / da banda”, **sem @** | Análises V041 linha 7, V043 linha 7, V044 linha 7; dossiê linhas 927, 929, 930. Só em V045 o dossiê sinaliza que “a análise não registra o @” (linha 990) | lacuna | baixa | O @ veio da consulta de hoje, não da análise; sem sinalização, a tabela mistura campo transcrito com campo novo, e uma futura divergência de handle não teria origem rastreável | Marcar nos três casos “@ conforme canal retornado na consulta; análise sem @”, como já feito em V045 |
| A07 | V041–V045 | “Conta oficial / do próprio artista” | “conta oficial” (V041, V043, V044) e “conta do próprio artista” (V042, V045), com origem graduada MÉDIA-ALTA/ALTA/MÉDIA | Mesmas afirmações, sem evidência de oficialidade registrada (selo, link oficial, site) | Dossiê linhas 942, 954, 966, 978, 990: a consulta retorna apenas `channel`/`uploader` (ex.: “conforme canal retornado hoje”), que prova o handle, não a oficialidade; em V042 o nome Sergiofeld “bate com o coautor citado”, o que é indício de identidade, não confirmação | não sustentada | baixa | A graduação de origem apoia-se numa oficialidade assertada e não demonstrada nos documentos comparados; não afeta ID/data/arquivo | Rebaixar a redação para “conta com handle X (oficialidade conforme análise, não reconfirmada pelos metadados apresentados)” ou anexar a evidência de oficialidade |
| A08 | V041–V050 | Alcance da reconfirmação pela consulta | Introdução declara não reconfirmados “duração, fps e hash” | Análises registram também codec, frames, área ativa e cropdetect como medição local | Dossiê linha 913; seções “Arquivo medido” e “Vertical/área ativa” de cada ID. Codec/frames/área ativa/cropdetect tampouco são retorno do yt-dlp descrito, mas não entram na lista de não reconfirmados | ferramenta | baixa | Leitor pode supor que codec, frames e a medição de área ativa foram reconfirmados pela URL; na verdade só id/canal/data/dimensões (e descrição/contagens) foram | Estender a frase de limite: “duração, fps, codec, frames, hash e área ativa/cropdetect são do arquivo local; a consulta reconfirma id/canal/data/dimensões” |
| A09 | V041–V050 | Temporalidade da “reverificação” | “Verificação hoje (2026-12-14)”; contagens idênticas às da análise, com aviso de que isso não prova estabilidade | Cópia local baixada e popularidade observada também em 2026-12-14, nos 10 casos | Dossiê linha 913 e seções; análises linhas 8/12 (V041–V045) e 7/11 (V046–V050). `upload_date` é só a data, sem hora/fuso | temporal | baixa | É conferência no mesmo dia da análise, não reverificação independente no tempo: não detecta remoção/edição posterior nem variação de contagens; o aviso existente cobre só as contagens | Rotular explicitamente “conferência no mesmo dia da análise” no fragmento e prever uma reverificação futura datada se a estabilidade importar |
| A10 | V041, V045, V047, V050 | Ressalvas truncadas na tabela/seção | Tabela V041: “FORTE c/ ressalva” sem o motivo; V047 idem; V050 sem sinalizar duração acima da preferida; seção V045 omite a proveniência “concebido para reel, confiança média” | V041: palavra no terço central com respiro; V047: céu vazio infla área ativa, bloco único central; V050: 66,71 s acima dos 60 s preferidos; V045: proveniência média | Dossiê linhas 927, 933, 936, 994 vs. análises V041 linha 11, V047 linha 10, V050 linha 9, V045 linha 11. Os motivos estão nas seções do dossiê (exceto V045), só não na tabela | lacuna | baixa | A tabela-resumo, que é a superfície de leitura rápida, perde justamente o conteúdo da ressalva em dois casos e um desvio de duração em outro | Acrescentar o motivo curto na célula Vertical da tabela (como já feito em V043/V044/V045/V046/V050) e a marca de duração em V050; incluir a confiança de proveniência na seção V045 |
| A11 | V047, V049 | Citação da descrição/legenda | V047: “…#musicproduction #newmusic #alt”; V049: “modular_synth // audio-reactiv_visualizer”, #touchdesigner (sem #experimentalmusic) | V047: legenda citada termina em “#musicproduction”; V049: inclui “#experimentalmusic” | Dossiê linhas 1020, 1044 vs. análises V047 linha 6, V049 linha 6; dossiê linha 1062 afirma que as descrições “conferem com as citadas nas análises (V044, V046–V050)” | inconsistência | baixa | Citações parciais sem reticências divergem entre os documentos; não muda obra/autoria, mas a afirmação de conferência fica imprecisa no detalhe | Citar a descrição integral nos dois documentos ou marcar o corte com reticências; ajustar a frase de conferência para “conferem no conteúdo, com citações parciais” |
| A12 | V048 | Autoria de filmagem/edição | **comprovado** pelo critério “performer identificável”; editor/uploader é o próprio músico | Confiança ALTA **para a performance**; quem filmou/editou não é tratado | Dossiê linhas 915–917 (critério), 1030–1034; análise V048 linha 6. Performance comprovada não identifica o autor da captação/edição do reel | lacuna | baixa | O estado cobre fonte e performance; a autoria criativa do registro em vídeo permanece sem autor identificado, sem que isso seja declarado | Declarar na seção/tabela: “filmagem/edição sem autor identificado; comprovado refere-se a fonte e performance” |
| A13 | V041–V050 | Cropdetect — amostras residuais | Repete “predominante” (V041–V045) ou “360:640:0:0 em 11/13, 16/18, 30/32, 20/22, 65/67” (V046–V050), sem os valores das demais amostras | Idêntico nas análises | Dossiê seções V041–V050; análises linhas 11 (V041–V045) e 10 (V046–V050). Em cada caso 2 amostras (ou uma fração não contada) têm cropdetect diferente e não reportado | lacuna | baixa | A evidência de área ativa fica incompleta no detalhe: não dá para saber se as amostras residuais são transição escura, letterbox breve ou outra coisa; a classificação FORTE/FRACO não depende só disso (mediana/mínimo reportados) | Reportar a distribuição do cropdetect (valores e contagens) ou ao menos o valor das amostras fora do predominante |
| A14 | V041–V050 | Rastreabilidade da consulta | Valores de hoje declarados (exit 0, HTTP 200, campos retornados) sem referência a log/dump salvo, horário ou versão da ferramenta | Análises idem quanto aos metadados baixados; arquivo local identificado só por SHA (não redistribuído) | Dossiê linhas 908–913 e “Verificação hoje” de cada ID; nenhum artefato de consulta é citado no fragmento nem nas análises comparadas | ferramenta | baixa | Dentro dos documentos comparados, a verificação de hoje é assertada, não reproduzível: um auditor não consegue reexecutar a conferência a partir do staging documental | Citar o artefato dos dumps/logs da consulta (caminho/release + hash) ou registrar horário e versão do yt-dlp junto ao fragmento |

## O que confere sem ressalva

- **Identidade da postagem:** URL e ID do reel idênticos entre análise, tabela e seção nos 10; o `id` retornado na consulta é o mesmo da URL. Como o ID é o mesmo, a correspondência com a obra descrita se sustenta mesmo onde a descrição de hoje é vaga ou ausente (V041 não nomeia música/animador; V042 sem descrição; V043 só “lyric video out”; V045 só hashtags) — o dossiê registra isso corretamente e não infla a descrição em prova de título.
- **Datas:** `upload_date` da consulta igual à data da análise nos 10, incluindo os anos que as análises V041–V046 dizem ter conferido.
- **Arquivo:** resolução/proporção/duração/FPS/codec/frames/SHA transcritos sem divergência nos 10; dimensões da consulta iguais às do arquivo local nos 10. Duração/FPS/hash corretamente apresentados como medição local não reconfirmada (ressalva A08 é só de completude da lista).
- **Verticalidade:** classificações e métricas (mediana, mínimo, nº de amostras) idênticas; **V043/V044 indeterminado** e **V045 FRACO justificado** preservados em tabela, seção, limites do fragmento e resumo global — sem inflação para “concebido 9:16”.
- **Autoria graduada:** graus idênticos aos das análises nos 10, incluindo BAIXA para animador (V041, V042, V043, V045), MÉDIA do recorte (V044) e BAIXA/terceiro na música (V046, V048, V050). Os problemas são de critério/escopo/justificativa (A01–A05, A12), não de transcrição do grau.
- **Licenças:** “nenhuma localizada” nos 10, com a formulação correta de que ausência de licença, acesso público e download para análise não provam permissão; em V050, crédito ao músico explicitamente distinguido de licença. O escopo da busca (análise + descrição retornada) está declarado.
- **Contagens:** curtidas/comentários idênticos nos 10, com o aviso temporal adequado para esse campo (ver A09 para o restante).

## Apêndice — SHA-256 do arquivo local (dossiê = análise, caractere a caractere)

| ID | SHA-256 |
|---|---|
| V041 | `16a0881015573f27690da96c8d90f317b9b69aa30be0dab5756c68abb157f187` |
| V042 | `35f67889c53dbea1eca9cb89299c747c7c10f54f426c434f8709e5378d710c47` |
| V043 | `63f8a5a43ea618d16b6f2da77303468d48dc166566750f2413dd27158c61751b` |
| V044 | `d280098e085a78a9745a4dc56e9928f5fd98b2b93594fafc2008fe1d73cdcb68` |
| V045 | `b56dcf470edb5aa3ac6bcf350c73c762281915528db8d08209835481fb5fcdf3` |
| V046 | `c5a8b1a61201370c48f8e365423691cc94a693899cb165d039e98d47984d5773` |
| V047 | `8adc82c64720f5fda7017a7ef21523b67b78e354434ad6031b04c90cf41e7c2c` |
| V048 | `a621adfef26de461794b9428f7ee03123bb93bc6b377947c1f916280c3b47d34` |
| V049 | `8b07118cf3cc20730e323c41675e3d81cf041ebd4d5ceaf1ca28cf6b45c331a4` |
| V050 | `c343b37fc01b92746a86ba7b8bf8efe52820f5d4cdd194ae6ac0303f3cb12a6f` |

*Staging não editado nesta frente; este relatório é o único arquivo produzido.*
