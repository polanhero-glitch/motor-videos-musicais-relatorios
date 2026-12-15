# Fase 2 do comparativo de sincronismo REQ-SIN-06 — alinhamento CTC com letra conhecida

**Data:** 2026-12-14. **Autorização:** Angelo autorizou baixar e testar o alinhador em 2026-12-14, após a decisão independente da Fase 2. **Escopo executado:** um único candidato, mixagem e stem Demucs do recorte “Chove Chuva” já autorizado para uso pessoal. Nenhuma nova versão de vídeo, nenhuma implementação definitiva, G1/G2/G3 pendentes.

## Modelo, identidade, licença, hashes

- Candidato único: `jonatasgrosman/wav2vec2-large-xlsr-53-portuguese`, revisão `634ac655299bcdc46c83bc01da9bab52d2987e4f` (última modificação declarada 2022-12-14). Não é o ID AxonPod citado por engano na Fase 1.
- Licença: **Apache-2.0 declarada no model card** (`cardData.license` e tag `license:apache-2.0` na API do Hugging Face). Ressalva honesta: o repositório do modelo **não contém arquivo LICENSE separado**; a declaração cobre o repositório/pesos no cartão, sem documento jurídico adicional localizado. Base `facebook/wav2vec2-large-xlsr-53`, fine-tune em Common Voice pt.
- Baixados somente 6 arquivos (config, vocab, preprocessor, special tokens, README e pesos). Não baixados: Flax (1,26 GB), LM (1,18 GB) e logs.
- Pesos `pytorch_model.bin`: 1.262.122.456 bytes, SHA-256 `c244caf8395a0c333bdc877e7b62ce5efea12ad8cfec0851c0fe6efb844b834e`, idêntico ao OID LFS declarado antes do download.
- Ambiente isolado do projeto (`sin06-fase2/venv`, herdando torch/librosa do venv MPB por `.pth`): instalados apenas `transformers 4.57.6`, `tokenizers` compatível e `scikit-learn`/`pandas` (contorno de import quebrado do ambiente base, registrado). Torch 2.15.0 já existia. Reversão: apagar a pasta da Fase 2.

## Método

Rotina própria de forced alignment CTC por Viterbi: emissões do modelo a 50 fps (quadro de 20 ms), letra conhecida de 23 palavras normalizada para o vocabulário de caracteres do modelo, separador `|` entre palavras, blanks intercalados. Palavra = primeiro ao último caractere alinhado; sílaba = agrupamento ortográfico declarado dos caracteres (cho/ve, chu/va etc.), **não** fronteira fonética medida. Greedy decode registrado só como sanity check.

Referência parcial de Angelo, com margem declarada de ±0,15 s (ele avisou que pode ter errado por milissegundos; não é verdade absoluta): Chove 2,2–3,3 · Chuva 3,5–5,6 · Chove 6,0–6,5 · Sem 6,5–6,9 s relativos ao clipe.

## Resultados evento a evento

Erro assinado = método − referência. Mixagem e stem deram praticamente o mesmo nos 4 eventos.

| Evento | Ref. início–fim | CTC início (erro) | CTC fim (erro) | Whisper Fase 1 início (erro) |
|---|---|---|---|---|
| chove | 2,2–3,3 | 2,42 (+0,22) | 3,38 (+0,08) | 3,94 (+1,74) |
| chuva | 3,5–5,6 | 3,66 (+0,16) | 4,34 (−1,26) | 4,84 (+1,34) |
| chove | 6,0–6,5 | 5,96 (−0,04) | 6,28 (−0,22) | 6,10 (+0,10) |
| sem | 6,5–6,9 | 6,52 (+0,02) | 6,78 (−0,12) | 6,48 (−0,02) |

Leitura honesta:

1. **Início de palavra melhorou drasticamente na entrada vocal.** O erro de +1,74 s/+1,34 s do Whisper caiu para +0,22 s/+0,16 s com letra conhecida + CTC, na mixagem e no stem. Ainda fora da margem de ±0,15 s nos dois primeiros inícios, mas é outra ordem de grandeza. Depois que a frase engrena, erro de início ≤0,04 s.
2. **Fim de palavra prolongada continua falhando.** Em “chuva” (melisma/prolongamento até ~5,6 s), o CTC encerra o último caractere em 4,34 s, erro de −1,26 s: o prolongamento vocálico vira blank. CTC localiza ataque/caractere, não fim audível de sílaba sustentada. Fim precisa de regra acústica própria (envelope/energia da voz) e validação humana.
3. **Stem não mudou o alinhamento** nos 4 eventos (diferenças ≤0,02 s); score do caminho melhor no stem (−214 contra −335), mas tempos iguais. Separação não é o gargalo aqui.
4. **Segundo trecho corroborado sem usar a inferência anterior:** CTC marcou chove 9,58–10,54 e chuva 10,86–11,54, próximo da correção inferida por padrão+onda (9,5–10,6 e 10,8–12,9 nos inícios). Não é ground truth, mas é evidência independente de que o Whisper (11,08/11,98) estava atrasado também ali.
5. **Greedy decode é fraco em canto** (mixagem: “jo biuxuva shobhey para…”; stem mais legível). O modelo é de fala; o alinhamento com letra conhecida funciona apesar disso nos inícios, mas consoantes fracas têm score baixo (c/h iniciais com log-prob média −6,5/−4,3 contra vogal −0,02). Ataque consonantal pode ficar deslocado para a vogal.
6. **Onsets sem seleção retrospectiva como prova:** comparando onset mais próximo do início CTC (regra definida sem olhar a referência), deltas de −65 ms a +78 ms nas 10 primeiras palavras da mixagem e −16 ms a +186 ms no stem. Isso mostra concordância acústica frequente, não prova de escolha automática do pico certo entre 113/53 candidatos.
7. Custo: carga do modelo ~1,2 s; inferência+alinhamento ~29 s (mixagem) e ~24 s (stem) de CPU para 25 s de áudio; pico de RAM ~2,5 GB. Tempo não é critério eliminatório por decisão de Angelo; estabilidade segue exigida.

Sílabas dos 4 eventos (mixagem, agrupamento ortográfico): cho 2,42–2,54 · ve 3,30–3,38 · chu 3,66–3,78 · va 4,26–4,34 · cho 5,96–6,06 · ve 6,22–6,28 · sem 6,52–6,78. Os vãos entre sílabas são prolongamento/blank do CTC, não silêncio necessariamente; sílaba cantada sustentada não está resolvida por este método sozinho.

## Casos exigidos

- **Entrada após introdução:** resolvida em ordem de grandeza (+0,22 s contra +1,74 s), ainda não perfeita.
- **Melisma/prolongamento:** falha no fim (−1,26 s em “chuva”); início correto.
- **Consoante fraca:** scores baixos em c/h; risco de ataque marcado na vogal.
- **Canto contra fala:** greedy fraco, alinhamento forçado útil nos inícios; não generalizar para MPB inteiro com N=4.

## Limitações

N=4 palavras de referência parcial conhecida; nenhum vencedor declarado, sem percentis nem tolerância como veredito. Letra conhecida veio da transcrição do projeto, não de edição crítica independente. Sílaba é agrupamento ortográfico de caracteres, não fonema. Fim audível, melisma e ataque consonantal seguem abertos. Áudio e stem só locais, não publicados.

## Próximo passo

Revisão independente. Depois, decisão sobre: regra acústica de fim/prolongamento, refinamento de ataque por onset restrito à janela do CTC, referência humana ampliada e independente, e só então nova versão do vídeo para Angelo julgar de ouvido. G1/G2/G3 pendentes.
