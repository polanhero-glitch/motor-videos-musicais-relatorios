# Fase 3C — especificação operacional v2, reconciliação JSON×código, protocolo de validação, plano de anotadores e rastreabilidade (REQ-SIN-06)

**Data:** 2026-12-14. **Natureza:** exclusivamente documental, conforme [parecer do fechamento v2 e instrução da Fase 3C](PARECER-INDEPENDENTE-FECHAMENTO-V2-E-INSTRUCAO-FASE3C-REQ-SIN-06.md) (commit `675522d3e1631eca27acb0a7c65dfa7140b97517`) e parecer da Fase 3B (commit `2355384208b7f9f1f1fde77117f2de612640875b`). Sem v3, sem teste acústico, sem execução de scripts, sem instalar/baixar, sem novo áudio/stem/corpus, sem vídeo, sem implementação, sem contatar/contratar/pagar anotadores. Angelo avaliou a v2 com “Wow, ficou MUITO bom” — evidência perceptiva em um recorte, não validação. REQ-SIN-06 e G1/G2/G3 seguem pendentes; E4 humano REV2 inalterado. Parado para revisão independente ao final.

Entregáveis desta fase: (1) [adendo corretivo C1–C5](ADENDO-CORRETIVO-FECHAMENTO-V2-REQ-SIN-06.md); (2) especificação operacional v2 (seção 1); (3) reconciliação JSON×código da Fase 3A (seção 2); (4) protocolo de validação independente/cega (seção 3); (5) plano de obtenção de anotadores (seção 4); (6) matriz de rastreabilidade (seção 5); (7) README e estado atualizados.

## 1. Especificação operacional v2 — o que realmente foi executado

Esta especificação descreve o procedimento **executado** nas Fases 2, 3A, 3B e no diagnóstico v1/v2, reconciliado com o código. É receita exploratória de **assistência à curadoria** (ver adendo C5), não algoritmo automático validado. Parâmetros são ponto de partida histórico, não verdade: qualquer mudança futura vira versão nova, congelada antes do teste.

### 1.1 Entradas e pré-condições

- Letra conferida antes de alinhar; dúvida de letra não se resolve pelo alinhador.
- Áudio autorizado e identificado por hash; tempo zero do recorte registrado (no caso histórico: clipe de 25,0 s = 26,2–51,2 s da faixa).
- Duas vistas concorrentes quando disponíveis: **mixagem** e **stem vocal** (Demucs). Nenhuma é ground truth; divergências são preservadas e reportadas, nunca resolvidas em silêncio.

### 1.2 Âncora CTC e seus limites

- Alinhamento forçado CTC com letra conhecida (modelo histórico: `jonatasgrosman/wav2vec2-large-xlsr-53-portuguese`, revisão `634ac655299bcdc46c83bc01da9bab52d2987e4f`, Apache-2.0 declarada no model card, sem LICENSE separado — ressalva preservada). Rotina de alinhamento própria; o modelo é ASR CTC, não forced aligner pronto.
- Papel: localizar aproximadamente palavras/caracteres e delimitar janelas de busca para o refino acústico. Erro medido na entrada vocal: +0,22 s/+0,16 s contra a referência parcial de Angelo (margem ±0,15 s), contra +1,74 s/+1,34 s do relógio do Whisper — **timestamp de transcritor nunca é relógio da entrada vocal**.
- Limites demonstrados: o CTC marca a vogal, não o ataque consonantal/fricativo (inícios atrasados na v1); encerra vogal prolongada/melisma cedo demais (blank ≠ silêncio; “chuva” cortado em 4,34 s contra continuidade até ~5,62 s); pode iniciar palavra em silêncio (linha 17 “pra” da v1); sílabas por agrupamento ortográfico de caracteres **não** são fronteiras fonéticas medidas.

### 1.3 Fronteiras distintas (não confundir)

Cada evento pode ter, separadamente:

1. **Início consonantal/ataque** — início do ruído/articulação (ex.: fricativa “ch”, “s”); é o que o olho deve acompanhar na letra.
2. **Início de vozeamento** — primeira vibração periódica detectável.
3. **Início do núcleo** — vogal estabilizada (F0/energia).
4. **Continuidade vocálica/melisma** — núcleo sustentado além do fim CTC.
5. **Fim fonético** — fim da articulação/vibração da sílaba.
6. **Fim lexical** — fronteira da palavra; em palavra ligada a continuidade atravessa a fronteira, então o fim lexical depende da âncora da próxima articulação.
7. **Cauda de reverberação** — energia residual sem vozeamento após o fim vocal; não prolonga a palavra.

### 1.4 Refino de início (ataque)

- Candidatos por **fluxo espectral** (média da parte positiva da diferença de `log1p(|STFT|*10)`, `n_fft=2048`) + **subida de RMS**, procurados **só na vizinhança da âncora CTC**, no stem (histórico v2).
- Incerteza declarada de fricativa: ~50–100 ms entre ataque do ruído e vogal.
- Estado honesto: na v2 a escolha do candidato foi **curadoria manual** (constantes após inspeção). Seleção automática do ataque correto entre candidatos **não demonstrada**; seleção retrospectiva usando a referência não é prova.

### 1.5 Continuidade e fim de vogal prolongada

Regra executada (Fase 3A, reproduzida byte a byte na 3B; variante de curadoria na v2):

- Descritores: librosa, SR 22.050 Hz (reamostrado de 44.100 Hz, mono), hop de 220 amostras = **9,977 ms exatos**, pYIN `fmin=65`, `fmax=600`, `frame_length=2048` (janela de 92,9 ms, centrada, padding de zeros nas bordas); RMS com janela de 1.014 amostras = 46,0 ms, centrada.
- Quadro contínuo se, em conjunto (nenhum descritor isolado decide): `voiced` verdadeiro **e** probabilidade de vozeamento pYIN ≥ 0,55 **e** F0 estável (desvio-padrão em semitons ≤ 1,5 numa janela de ±7 quadros, com ≥8 valores finitos; NaN nunca é estável) **e** RMS ≥ piso + 12 dB, piso = percentil 10 do RMS da própria fonte.
- Busca do fim a partir do fim CTC, até `min(início CTC da próxima palavra + 0,2 s, fim CTC + 2,0 s)` (Fase 3A); na curadoria v2, limitado a `próximo início + 0,05 s`, com fim RMS auxiliar (mediana de 5 quadros ≥ 0,02 até `próximo início + 0,02 s`) apenas como evidência comparativa.
- Lacunas: toleradas até 120 ms na descrição; parada após lacuna > 250 ms. **Artefato histórico:** o script acumulava lacuna somando 0,010 nominal/quadro em vez do hop exato; com hop exato a continuidade do chove#1 atravessaria a fronteira lexical (auditoria 3B). Especificação v2 exige acumulação em tempo exato (`índice × hop/SR`) e registro do artefato como divergência histórica, sem correção retroativa dos números publicados.
- Limite lexical candidato = `min(fim do núcleo por continuidade, início CTC da próxima palavra)`, sempre com conflito explícito quando o núcleo atravessa; corte silencioso é proibido. Se a âncora CTC de início estiver errada, o estado correto é **conflito + revisão humana**.

### 1.6 Papel e limites de cada descritor

- **RMS/energia:** auxiliar. No stem quase silencioso o portão piso+12 dB não discrimina (variar 6–40 dB não muda eventos); na mixagem o mesmo portão causa falso negativo. Energia isolada nunca prova sílaba (pico pode ser instrumental).
- **Fluxo espectral:** localiza ataques candidatos; não identifica qual pico é a sílaba (113 onsets na mixagem × 53 no stem em 25 s, Fase 1).
- **F0/vozeamento (pYIN):** continuidade e núcleo; na mixagem pode seguir o baixo (~75 Hz estável) — F0 estável instrumental não é voz. Estabilidade por desvio-padrão reprova salto de oitava (conservador), mas F0 travado em harmônico estável passaria; vibrato moderado passa; salto melódico rápido pode reprovar quadro legítimo (não medido).
- **Stem Demucs:** vista auxiliar que limpa candidatos e viabiliza vozeamento; artefato de separação pode apagar/inventar ataque; custo histórico ~54 s de CPU e ~3,2 GB de RAM para 25 s. Mixagem preservada como vista concorrente.

### 1.7 Timebase, janelas e precisão

- Tempo do quadro: `t = índice × hop_amostras / SR` (histórico: `índice × 220 / 22050`). Grade ~9,977 ms; janela pYIN 92,9 ms centrada mistura ~93 ms de áudio ao redor do tempo nominal; RMS 46,0 ms centrada; padding de zeros nas bordas afeta os primeiros/últimos quadros.
- “5,617 s” é o quadro 563 arredondado a 3 casas: **1 ms é exibição, não resolução nem exatidão**. Tempos com duas casas na v2 são arredondamento de curadoria. Toda fronteira reportada carrega incerteza da ordem da janela/grade, além da incerteza da referência humana.

### 1.8 Confiança, incerteza e estados

- Cada fronteira sai com: valor, tipo de fronteira (seção 1.3), fonte (mixagem/stem/CTC/curadoria), descritores que a sustentam, divergências entre vistas e estado: **aceita**, **conflito** (vistas divergem > limiar pré-registrado), **inconclusiva** (F0 instável/sem vozeamento claro) ou **censurada** (limite do recorte, como o último “parar”).
- Correção humana é versionada: feedback literal, tempos antes/depois, classe de erro por evento, hashes; sem deslocamento global para corrigir trecho local; sem reescrever histórico.
- Tolerâncias numéricas: **pendentes de aprovação de Angelo** (proposta ±100 ms palavra / ±80 ms sílaba, ver adendo C4).

## 2. Reconciliação formal — JSON congelado × script executado (Fase 3A)

Artefatos históricos preservados em `evidencias-sin06-fase3b/`: `CRITERIOS-CONGELADOS.json` (SHA-256 `fc971511918896d92b0e8dbda952d84601ee73929fdd53cd431075eaa71e9045`) e `continuidade_fase3a_script_exato.py` (SHA-256 `208ca6bdda08dad0b46e7d80cb3a185a738dc8561acf9c8e030840206c74def1`). **Qual versão descreve o experimento histórico: o script executado.** O JSON descreve a intenção congelada antes da análise; onde divergem, o resultado publicado (5,617 s etc.) veio do script. Não se altera retroativamente o JSON nem se declara conformidade inexistente; a especificação v2 (seção 1) já nasce reconciliada com o código.

| Campo | JSON congelado especificava | Script executou | Impacto / leitura |
|---|---|---|---|
| Vozeamento | “autocorrelação normalizada no lag de F0 (yin) ≥ 0,55” | `voiced` do pYIN (Viterbi) **e** probabilidade de vozeamento pYIN ≥ 0,55 | Grandezas diferentes com o mesmo limiar numérico; o limiar 0,55 foi aplicado à probabilidade pYIN, não à autocorrelação. |
| Estabilidade de F0 | “mediana móvel 150 ms, desvio em semitons ≤ 1,5 dentro da janela de continuidade” | Desvio-padrão em semitons ≤ 1,5 em janela de ±7 quadros (~150 ms), ≥8 valores finitos, sem mediana móvel | Janela equivalente em duração, estatística diferente (desvio-padrão bruto × desvio em torno de mediana móvel). |
| Energia | “RMS **do stem** ≥ piso + 12 dB, piso = percentil 10 do RMS do stem” | Mesmo portão aplicado às **duas fontes**, cada uma com seu piso (mixagem piso 0,0836, portão 0,3329; stem piso 0,000142, portão 0,000564) | Na mixagem o portão virou causa principal do falso negativo; no stem é trivial. A comparação mixagem×stem não é só de vozeamento. |
| Hop / grade | `hop_ms: 10` | `int(22050×0,010)=220` amostras = 9,977 ms; lacuna acumulada somando 0,010 nominal/quadro | Grade real ≠ declarada; artefato de lacuna mascarou travessia lexical do chove#1 (25 quadros: 250,0 ms nominal param, 249,4 ms exatos não parariam). |
| Janela | `janela_ms: 46` | RMS 1.014 amostras = 46,0 ms centrada; pYIN `frame_length=2048` = 92,9 ms centrada (não declarada no JSON) | Decisão mistura ~93 ms; precisão de 1 ms é só exibição. |
| Continuidade | “quadro vozeado E F0 estável E energia; lacunas ≤ 120 ms toleradas; fim = último quadro contínuo antes de lacuna > 250 ms” | Implementado como descrito, mas lacuna só conta **depois** do primeiro quadro contínuo e a parada usa acumulação nominal (acima) | Semântica de lacuna inicial não especificada no JSON; comportamento histórico é o do código. |
| Janela de busca | “do fim CTC até min(próximo início CTC + 0,2 s, fim CTC + 2,0 s)” | Idêntico, exceto controle instrumental fixo 0,5–2,0 s | Conforme. |
| Fontes | `["mixagem", "stem Demucs"]`, “nenhum descritor isolado decide” | Idêntico na estrutura (E lógico dos três descritores) | Conforme na estrutura; divergência está nas definições dos descritores. |
| Referência/eventos | Angelo ±0,15 s; 5 eventos listados | 6 eventos no código (inclui controle instrumental 0,5–2,0 s) com os mesmos tempos CTC/ref | Controle extra é acréscimo coerente com a definição de falso positivo do JSON; registrado aqui. |
| Falso positivo/negativo/inconclusivo | Definições qualitativas no JSON | Não codificados como veredito automático; interpretados no relatório | Julgamento humano sobre a saída, não saída do script. |

Conclusão da reconciliação: a Fase 3A é **reproduzível byte a byte** (Fase 3B) como execução do script, mas **não** é execução fiel do JSON congelado. Hipóteses H1–H3 foram testadas pela regra do script. Qualquer validação futura congela especificação e código juntos, com hash dos dois, antes de rodar.

## 3. Protocolo futuro de validação independente/cega (desenho, não execução)

### 3.1 Separação desenvolvimento × reservado

- **Desenvolvimento:** recortes já usados (incl. “Chove Chuva” 25 s) servem só para depurar; nenhum número deles entra em veredito.
- **Reservado:** recortes novos, autorizados, nunca vistos pelo ajuste de parâmetros; especificação, código, parâmetros e tolerâncias congelados (hash registrado) **antes** de abrir o reservado. Mudança pós-resultado = versão nova e reservado novo.
- Composição mínima a aprovar por Angelo antes de coletar: vários artistas/gêneros/vozes, com casos difíceis pré-registrados e estratificados: fricativa inicial, consoante fraca, melisma/vogal prolongada, vibrato, ligação/elision entre palavras, entrada após introdução instrumental, sobreposição/dueto/coro, mascaramento instrumental, fim com reverberação, palavra cortada pelo limite do recorte (censura).
- Direitos: só material com autorização/licença registrada por recorte; áudio/vídeo protegido não é publicado; anotadores acessam em ambiente controlado (seção 4).

### 3.2 Referência humana independente e cega

- Anotadores marcam fronteiras **sem ver** saída do sistema, versões anteriores, tempos de Angelo nem marcações uns dos outros (cegamento), ouvindo o áudio com ferramenta de marcação por evento e tipo de fronteira (seção 1.3).
- Cada marcação traz **intervalo de incerteza** (início/fim plausíveis), não só ponto; evento sem consenso perceptivo é registrado como ambíguo, não forçado.
- **Adjudicação pré-registrada:** divergência entre anotadores acima de limiar pré-registrado vai a terceiro anotador/adjudicador cego às identidades; preservam-se marcações originais A/B e o registro adjudicado separadamente (mesmo princípio do E4 REV2, sem alterá-lo).
- Angelo é avaliador perceptivo final (ouve vídeos diagnósticos), **não** anotador da referência; tempos ditados por ele são referência parcial histórica, com margem, não ground truth do reservado.
- Concordância entre anotadores é reportada (dispersão por tipo de fronteira) antes de qualquer comparação com o sistema; se a referência humana for instável num estrato, o resultado naquele estrato é inconclusivo.

### 3.3 Braços comparativos

1. **B-CTC:** âncora CTC sozinha.
2. **B-AUTO:** CTC + refino acústico **automático, sem curadoria** — único braço que pode demonstrar automação.
3. **B-ASSIST:** CTC + refino + correção humana versionada — mede qualidade assistida e custo de correção.

Mesmos recortes, mesma referência, mesmos critérios nos três braços; conflitos/inconclusivos preservados por braço.

### 3.4 Métricas (pré-registradas, ainda não executadas)

- Erro **assinado** e **absoluto** por tipo de fronteira (início consonantal, vozeamento, núcleo, fim fonético, fim lexical), em ms, contra o ponto adjudicado e contra o intervalo de incerteza (dentro/fora).
- Mediana, P90 e P95 sempre com **N** e distribuição por caso/estrato; média sozinha não decide.
- Cobertura (eventos com saída), taxa de inconclusivos/conflitos/censurados, falsos positivos/negativos de candidatos quando houver rótulos independentes.
- Taxa de eventos que exigem correção humana e **tempo de correção** por evento/minuto de áudio (B-ASSIST).
- Estratificação obrigatória pelos casos difíceis da seção 3.1; resultado agregado sem estrato não aprova.
- **Palavra × sílaba separados:** sílaba só entra com anotação fonética válida por anotador competente; agrupamento ortográfico não gera métrica de sílaba.
- Tolerâncias numéricas (proposta ±100 ms palavra / ±80 ms sílaba) só viram critério após aprovação explícita de Angelo, antes do reservado; proibido escolher limite depois de ver resultado.
- **Regra de parada:** se nenhum braço atingir os critérios pré-registrados, o resultado é inconclusivo/reprovado naquele escopo, sem aprovação forçada, sem reajuste sobre o reservado. REQ-SIN-06/G1/G2/G3 só mudam com essa evidência + revisão independente.

## 4. Plano de obtenção de anotadores humanos (planejamento, sem contato)

Angelo **não** será anotador. Ninguém será contatado, contratado ou pago sem autorização explícita dele. Opções a decidir:

| Opção | Vantagem | Risco/custo |
|---|---|---|
| A. Profissionais de fonética/transcrição musical (freelancers ou laboratório universitário) | Competência em fronteira fonética/sílaba, protocolo maduro | Custo maior, prazo, contrato/NDA |
| B. Músicos/editores de lyric video experientes | Ouvido treinado em sincronia percebida | Viés de “sincronia bonita” ≠ fronteira fonética; treinar no protocolo |
| C. Plataforma de anotação com tarefa desenhada + qualificação | Escala e cegamento fáceis | Qualidade variável; áudio protegido em terceiro exige direitos/privacidade resolvidos |
| D. Painel pequeno recorrente (2 anotadores + 1 adjudicador) treinado | Consistência, concordância mensurável | Dependência de poucas pessoas; custo fixo por rodada |

Requisitos mínimos em qualquer opção:

- **Competência:** português brasileiro nativo ou fluente, audição normal declarada, experiência demonstrável com transcrição/fonética ou edição musical; teste de qualificação em material de desenvolvimento (nunca no reservado) com critério pré-registrado.
- **Cegamento:** sem acesso a saídas do sistema, versões, hipóteses, tempos de Angelo ou marcações alheias; ordem dos recortes randomizada; identificadores neutros.
- **Conflito de interesse:** declarar vínculo com o projeto/artistas; quem desenvolve o sistema não anota o reservado; adjudicador não conhece identidades dos anotadores.
- **Privacidade e direitos:** acesso mínimo necessário, ambiente controlado, proibição de cópia/redistribuição, descarte ao fim; base legal/licença por recorte registrada antes do acesso; dados pessoais dos anotadores tratados com consentimento e finalidade definida.
- **Custo (só planejamento, sem cotação):** estimar por minuto de áudio × número de anotadores × rodadas, mais adjudicação e qualificação; valores reais só após Angelo autorizar prospecção. Nenhum número neste documento é compromisso.
- **Qualidade:** dupla anotação integral do reservado, concordância reportada, requalificação se a dispersão estourar o pré-registrado; pagamento não condicionado a “aprovar” o sistema.

## 5. Matriz de rastreabilidade — afirmação × evidência × limitação × teste futuro

| # | Afirmação técnica | Evidência disponível | Limitação | Teste futuro necessário |
|---|---|---|---|---|
| 1 | Relógio do Whisper atrasa a entrada vocal (+1,74/+1,34 s) | Fase 1, contra 4 tempos de Angelo | N=4, um recorte, referência parcial com margem | Reservado multi-artista, referência cega (seção 3) |
| 2 | CTC com letra conhecida aproxima inícios (+0,22/+0,16 s) | Fase 2, mixagem e stem | Fora da margem ±0,15 s; N=4; modelo de fala, não de canto | B-CTC no reservado, estratificado |
| 3 | CTC encerra melisma cedo (−1,26 s em “chuva”) | Fase 2 + continuidade 3A até 5,617 s | Um evento com referência; segundo “chuva” sem referência | Estrato melisma com anotação de fim fonético |
| 4 | Continuidade vozeada+F0+energia recupera fim prolongado no stem | Fase 3A/3B, reproduzível byte a byte | Regra do script ≠ JSON congelado; mixagem falha; atravessa fronteira lexical | B-AUTO congelado (spec+código) no reservado |
| 5 | Ataque fricativo refinado por fluxo+RMS melhora início percebido | Diagnóstico v2, feedback literal de Angelo | Escolha do candidato foi curadoria manual; avaliador não cego | B-AUTO com seleção automática de ataque, sem referência visível |
| 6 | Fim lexical limitado pela próxima âncora funciona | Teste lexical 3B (5 eventos) + curadoria v2 | Depende da âncora CTC estar certa; conflito quando atravessa | Reservado com âncoras erradas incluídas de propósito |
| 7 | RMS não discrimina no stem e causa falso negativo na mixagem | Auditoria 3B (sensibilidade 6–40 dB) | Um recorte, um stem, um piso | Sensibilidade pré-registrada em vários recortes/gêneros |
| 8 | Lacuna de parada é o parâmetro frágil | Auditoria 3B (120/250/400 ms) + artefato de acumulação | Sem otimização permitida; valores históricos | Varredura só no desenvolvimento; congelar antes do reservado |
| 9 | Grade ~9,977 ms, janela pYIN 92,9 ms; 1 ms é exibição | Auditoria de timebase 3B | Ambiente/versões únicos | Reprodução em ambiente distinto declarado |
| 10 | Sílabas fonéticas medidas | **Nenhuma** — só agrupamento ortográfico | Letra sílaba a sílaba não demonstrada | Anotação fonética competente + métrica própria |
| 11 | Automação sem curadoria | **Nenhuma** — v2 teve curadoria evento a evento | “MUITO bom” é fluxo assistido | B-AUTO isolado no reservado |
| 12 | Generalização (vozes/gêneros/casos difíceis) | **Nenhuma** — 1 artista, 1 música, 23 palavras | Risco total de overfit ao recorte | Reservado estratificado (seção 3.1) |
| 13 | Tolerâncias ±100/±80 ms adequadas | Proposta herdada, sem aprovação nem dado | Não são critério | Decisão de Angelo + justificativa operacional pré-reservado |
| 14 | Licença do modelo CTC permite uso pretendido | Apache-2.0 no model card, sem LICENSE separado | Incerteza documental preservada | Conferência jurídica/licença antes de uso além de teste |

## 6. Estado e parada

Fase 3C documental concluída nos sete entregáveis, com divergências históricas rastreadas e tolerâncias/decisões não aprovadas marcadas como pendentes. Nada foi executado acusticamente nesta fase. **Parado para revisão independente**; não iniciar validação experimental, v3, corpus, contratação ou implementação sem nova decisão explícita de Angelo. REQ-SIN-06 e G1/G2/G3 permanecem pendentes.
