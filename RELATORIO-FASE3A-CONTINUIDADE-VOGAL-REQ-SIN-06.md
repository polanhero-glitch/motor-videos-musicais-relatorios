# Fase 3A — continuidade da vogal cantada e protocolo de fronteiras (REQ-SIN-06)

**Data:** 2026-12-14. **Escopo executado:** teste exploratório só com ferramentas já instaladas (librosa 1.0.1 no venv do projeto), só o recorte “Chove Chuva” já autorizado por Angelo para uso pessoal. Sem baixar modelos, dependências ou áudios; sem nova versão de vídeo; CTC da Fase 2 preservado como baseline imutável (B0). Parado para revisão independente. G1/G2/G3 pendentes, REQ-SIN-06 não validado.

## Critérios congelados antes da análise

Arquivo local `CRITERIOS-CONGELADOS.json`, SHA-256 `fc971511918896d92b0e8dbda952d84601ee73929fdd53cd431075eaa71e9045`, registrado antes de rodar o script:

- **H1:** após o fim CTC de “chuva” (4,34 s) há continuidade vozeada até perto do fim de Angelo (5,6 s ±0,15 s), detectável por vozeamento+F0+energia no stem, não por energia isolada.
- **H2:** palavras curtas não mostram continuidade longa além de 0,3 s após o fim CTC.
- **H3:** mixagem e stem divergem; vozeamento/F0 no stem é mais específico que RMS.
- **Parâmetros:** hop 10 ms; F0 por pYIN 65–600 Hz; quadro contínuo = vozeado (prob. ≥0,55) **e** F0 estável (desvio ≤1,5 semitom em janela de 150 ms) **e** RMS ≥ piso+12 dB (piso = percentil 10 do clipe); lacunas ≤120 ms toleradas; fim = último quadro contínuo antes de lacuna >250 ms; busca do fim CTC até min(início CTC da próxima palavra+0,2 s, fim CTC+2,0 s). **Nenhum descritor isolado decide.**
- Referência de Angelo com margem ±0,15 s (ele avisou que pode ter errado por milissegundos; não é verdade absoluta): Chove 2,2–3,3 · Chuva 3,5–5,6 · Chove 6,0–6,5 · Sem 6,5–6,9 s do clipe.

## Resultado principal — fim do “chuva” prolongado

| Fonte | Último quadro contínuo | Extensão após CTC (4,34 s) | F0 mediana | Leitura |
|---|---|---|---|---|
| **Stem Demucs** | **5,617 s** | **+1,277 s** | 300,4 Hz (p10–p90: 298,7–302,1) | **Bate com Angelo (5,6 s) dentro de 17 ms** |
| Mixagem | nenhum | — | F0 travado ~75 Hz (baixo/instrumental) | Falso negativo: vozeamento da voz mascarado |

No stem, a série a cada 100 ms mostra continuidade ininterrupta de 3,8 s a 5,6 s (F0 ~300 Hz estável, prob. de vozeamento 0,69–0,95) e quebra em 5,7 s (prob. cai para 0,06). Ou seja: **a vogal sustentada que o CTC cortou em 4,34 s continua vozeada e estável até 5,62 s** — o erro de fim de −1,26 s da Fase 2 é recuperável por continuidade vozeada no stem, neste evento. É um evento, não validação geral.

O segundo “chuva” (sem referência humana) repetiu o padrão: continuidade até 12,861 s, extensão de +1,321 s após o CTC (11,54 s), F0 mediana 302,1 Hz. Consistente com a inferência anterior de fim ~12,9 s, sem virar ground truth.

## Eventos curtos, falsos positivos/negativos e inconclusivos

| Evento | Fim CTC | Ref. Angelo | Último contínuo (stem) | Leitura |
|---|---|---|---|---|
| chove#1 | 3,38 | 3,3 | 3,472 (+0,09) | Compatível; cauda curta pode ser reverb/articulação, não prolongamento |
| chuva#1 | 4,34 | 5,6 | **5,617 (+1,28)** | **Continuidade real recuperada** |
| chove#2 | 6,28 | 6,5 | 6,685 (+0,41) | **Atravessa a fronteira**: a continuidade entra no “sem” seguinte (6,52–6,78). Continuidade vozeada ≠ fim da palavra quando há ligação lexical |
| sem | 6,78 | 6,9 | 7,094 (+0,31) | Idem: entra no “parar” seguinte. Fim lexical precisa da âncora CTC/próxima palavra |
| controle instrumental 0,5–2,0 | — | — | nenhum quadro | Sem falso positivo no trecho sem voz, nas duas fontes |

- **Falso negativo:** mixagem inteira — nenhum evento detectado; o pYIN segue o baixo (~75 Hz) e a energia fica abaixo do limiar congelado. Energia/F0 na mixagem não servem isolados aqui.
- **Falso positivo de fronteira:** chove#2 e sem — a regra de continuidade sozinha estica a palavra para dentro da seguinte. H2 **não se confirmou** nesses dois casos; o fim da palavra precisa ser limitado pela próxima articulação (âncora CTC + onset da palavra seguinte), não só pelo fim do vozeamento.
- **Inconclusivo:** divergência mixagem×stem em todos os eventos (>0,3 s) — pela regra congelada, conflito marcado, não escolha silenciosa. O stem venceu neste recorte porque a voz está isolada; isso não prova que stem sempre vence (artefato de separação pode apagar/inventar ataque).
- **Limite do descritor de energia:** no stem o piso RMS é quase silêncio digital, então “dB acima do piso” (~60 dB) não é comparável entre fontes. Energia só entrou como portão, nunca como prova.

## Fim da voz × fim da palavra × reverb

- **Fim da produção vocal/núcleo:** último quadro vozeado estável (5,617 s no “chuva”). É o que a continuidade mede.
- **Fim fonético/lexical:** transição para a próxima palavra; em palavra ligada (chove→sem→parar) o vozeamento não cessa, então continuidade não delimita palavra.
- **Cauda/reverb:** após 5,62 s resta energia no stem (prob. de vozeamento desaba, RMS continua alto em dB relativo) — cauda acústica separada, não duração articulada. Não esticar a palavra até o fim da cauda.

## Protocolo Fase 3A (desenho para validação, não executado além do exploratório acima)

1. **Fronteiras distintas por evento:** início consonantal, início de vozeamento/núcleo, continuidade do núcleo (melisma/vibrato sem criar sílaba nova por nota), fim fonético/lexical, cauda de reverb — cada uma com intervalo de incerteza e estado ambíguo permitido.
2. **Braços:** B0 CTC Fase 2 imutável; B1 CTC + continuidade vozeada no stem limitada pela próxima âncora lexical; B2 mixagem e stem em paralelo com conflito explícito se divergirem >0,3 s; B3 revisão humana versionada (original, corrigido, autor, justificativa, confiança).
3. **Casos obrigatórios:** vogal longa, melisma com mudança de nota, vibrato, consoante fraca, ataque aspirado, palavra ligada, elisão, pausa respiratória, backing/vozes sobrepostas, instrumental cobrindo consoante, reverb/eco, rubato. No recorte atual existem: prolongamento, palavra ligada, entrada após introdução, consoante fraca. Ausentes exigem corpus autorizado adicional.
4. **Referência e cegamento:** os 4 tempos de Angelo são depuração, não avaliação; congelar regra/parâmetros em material de desenvolvimento e avaliar em eventos reservados com referência humana independente e adjudicação. Muse/ChatGPT não substituem ouvintes humanos.
5. **Métricas pré-registradas:** erro assinado/absoluto por tipo de fronteira, mediana/P90/P95 com N, taxa dentro/fora de tolerância definida antes, precisão/recall de candidatos com regra de pareamento, taxa de conflito mixagem/stem, taxa encaminhada à revisão, tempo humano de correção. Sem escolher tolerância depois de ver resultado.
6. **Rastreabilidade:** áudio autorizado e hash local (mixagem `e97f6b13…`, stem `72aa2e0b…`), modelo/revisão CTC da Fase 2, script e critérios congelados com hash, parâmetros, resultados brutos locais, incerteza e falhas. Nenhum áudio publicado.

## Conclusão honesta

Neste único prolongamento com referência, **continuidade vozeada (vozeamento+F0 estável+energia) no stem recuperou o fim do “chuva” em 5,62 s contra 5,6 s de Angelo**, corrigindo a falha de −1,26 s do CTC. Ao mesmo tempo, a mesma regra atravessa fronteiras lexicais em palavra ligada e falha por completo na mixagem. É evidência exploratória promissora para B1 com limite lexical, não validação de sincronismo. Nova versão de vídeo segue bloqueada até revisão e aprovação. Parado para revisão independente.
