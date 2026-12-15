# Fase 1 do comparativo de sincronismo REQ-SIN-06 — relatório exploratório

**Data:** 2026-12-14. **Escopo:** somente ferramentas/modelos já instalados e em cache local. Nada instalado, nenhum modelo baixado, nenhuma nova versão de vídeo, nenhuma implementação definitiva. Áudio e stem só locais, não publicados.

**Áudio:** recorte “Chove Chuva” (Jorge Ben), 26,2–51,2 s da faixa, uso pessoal autorizado por Angelo. Arquivo WAV 25,0 s, 44,1 kHz, 2 canais, SHA-256 `e97f6b13876c9d59e5d1c91bbee18dfaba426c4232ed658100310fe38af07c9e`. MP3 SHA-256 `2fdc86fddb67434b04e9e11704d21a157d9dba095c796ad3e65d05b19585295d`.

**Referência humana congelada (parcial, já conhecida, só calibração/depuração):** Chove 2,2–3,3 · Chuva 3,5–5,6 · Chove 6,0–6,5 · Sem 6,5–6,9 s relativos ao clipe, ditados por Angelo. Quatro tempos não sustentam vencedor, percentis nem conclusão de superioridade. Correções do segundo trecho seguem inferência, não ground truth. Sílaba proporcional não é medição.

## O que foi rodado

- **B0 baseline:** faster-whisper 1.2.1, modelo medium em cache, na mixagem e no stem vocal. Falha de ambiente registrada: PyAV incompatível nos dois venvs (`metadata_errors`); contornado passando áudio decodificado por ffmpeg como array, sem instalar nada.
- **B1 separação:** Demucs 4.1.0 / HTDemucs em cache local, CPU, stem vocal gerado localmente em ~54 s. Segunda vista do mesmo áudio, não fonte de verdade.
- **B2 descritores/onsets:** librosa 1.0.1, onset com backtrack na mixagem e no stem, apresentados como candidatos sem atribuir sílaba.
- **B3 combinado exploratório:** leitura conjunta abaixo, saídas brutas preservadas separadas localmente (`resultados_fase1.json`, script `comparativo_fase1.py` na VM), conflitos explícitos.

## Métricas evento a evento contra os 4 tempos de Angelo

Erro assinado = método − referência. Início/fim de palavra.

| Evento | Ref. início–fim | B0 mix início (erro) | B0 mix fim (erro) | B0 stem início (erro) | B0 stem fim (erro) | Onset mix mais próximo do início (delta) | Onset stem mais próximo (delta) |
|---|---|---|---|---|---|---|---|
| chove | 2,2–3,3 | 3,94 (+1,74) | 4,84 (+1,54) | 3,80 (+1,60) | 4,80 (+1,50) | 2,252 (+0,052) | 2,252 (+0,052) |
| chuva | 3,5–5,6 | 4,84 (+1,34) | 5,74 (+0,14) | 4,80 (+1,30) | 5,80 (+0,20) | 3,483 (−0,017) | 3,460 (−0,040) |
| chove | 6,0–6,5 | 6,10 (+0,10) | 6,48 (−0,02) | 6,10 (+0,10) | 6,48 (−0,02) | 5,968 (−0,032) | 5,944 (−0,056) |
| sem | 6,5–6,9 | 6,48 (−0,02) | 6,92 (+0,02) | 6,48 (−0,02) | 6,92 (+0,02) | 6,455 (−0,045) | 6,525 (+0,025) |

Leitura honesta:

1. **Timestamp do Whisper não é relógio.** Na entrada vocal após introdução, atrasa +1,74 s/+1,34 s na mixagem e continua +1,60 s/+1,30 s no stem. Separação vocal **não** corrigiu o erro principal; melhorou só 0,14 s no primeiro início. Depois que a frase engrena, converge para ±0,10 s. Confiança alta coexistiu com erro grande.
2. **Onset candidato existe perto de cada início humano** (deltas de 17–56 ms nos quatro eventos, mixagem e stem). Isso confirma que a evidência acústica do ataque está no sinal. Mas onset sozinho não sabe qual pico é a sílaba: foram 113 onsets na mixagem e 53 no stem em 25 s. O stem reduz candidatos espúrios pela metade, o que ajuda o refinamento restrito, sem virar identificador autônomo.
3. **Conflito central preservado:** Whisper diz que “chove” começa em 3,94 s; onset e Angelo dizem ~2,2 s. Escolher o pico mais conveniente sem alinhador seria chute; a Fase 1 mostra o conflito, não o resolve.
4. Custo medido: Demucs ~54 s CPU para 25 s de áudio; Whisper medium dezenas de segundos; onsets <1 s; pico de RAM do processo combinado ~3,2 GB. Tempo de render não é critério eliminatório (decisão de Angelo); estabilidade e conclusão confiável continuam exigidas.

## Limitações

- N=4 palavras, referência conhecida durante o desenho: diagnóstico exploratório, sem vencedor, sem percentis, sem tolerância aprovada aplicada como veredito.
- Nenhum alinhador fonético foi testado; a hipótese principal (letra conhecida + forced alignment CTC/fonético + refinamento acústico restrito + correção humana) continua **não demonstrada**.
- Stem pode apagar consoantes/respirações ou criar transientes; aqui não resolveu a entrada vocal.
- Fim de palavra prolongada/melisma não foi avaliado por método acústico; onset mede ataque, não fim audível.

## Ficha técnica para eventual alinhador fonético (Fase 2, gate de instalação)

Nada abaixo foi instalado ou baixado. Instalação exige aprovação explícita de Angelo após esta ficha.

### Candidato 1 — CTC forced alignment com texto conhecido (prioridade da instrução)

- **Opção 1a, licença limpa:** wav2vec2-large-xlsr-53-portuguese (jonatasgrosman), **Apache-2.0**, CTC em português; uso como alinhador exige código de forced alignment (Viterbi/CTC) próprio ou biblioteca, e normalização PT-BR auditada. Fonte: https://huggingface.co/AxonPod/voxalign-xlsr-53-portuguese
- **Opção 1b, multilingue forte mas restritiva:** torchaudio MMS_FA, pesos **CC-BY-NC-4.0 (não comercial)**, ~1,2 GB, APIs do torchaudio em depreciação (removidas na 2.9). Para projeto pessoal pode servir de comparação, mas contamina uso comercial futuro do motor. Fontes: https://huggingface.co/xycld/lyric-align-mms-fa e https://docs.pytorch.org/audio/2.9.0/tutorials/forced_alignment_for_multilingual_data_tutorial.html
- Requisitos estimados: torch já existe na VM; faltam torchaudio ou transformers/ctc-forced-aligner conforme a rota; download de centenas de MB a ~1,2 GB; CPU viável para trechos curtos, RAM de alguns GB. Riscos: modelo de fala aplicado a canto, romanização, melisma. Reversão: venv isolado descartável, apagar modelo/cache.

### Candidato 2 — MFA (alternativa fonética PT-BR)

- Montreal Forced Aligner + modelo `portuguese_mfa` (Brasil/Portugal), modelo **CC-BY-4.0**, dicionário/G2P com licenças próprias a conferir item a item. Fonte: https://huggingface.co/MontrealCorpusTools/portuguese_mfa
- Instalação pesada via conda-forge (Kaldi, OpenFst, Pynini): https://montreal-forced-aligner.readthedocs.io/en/v3.2.1/installation.html
- Produz fronteira de palavra/fonema com pronúncia explícita; treinado em fala, melisma pode virar silêncio. Reversão: ambiente conda isolado removível.

### Não prioritários

WhisperX só se demonstrar capacidade distinta; stable-ts continua ligado ao Whisper e não substitui alinhamento fonético independente. UFPAlign segue como alternativa PT-BR a verificar manutenção/licença antes de qualquer proposta.

## Próximo passo

Revisão independente deste relatório. Depois, decisão de Angelo sobre autorizar a Fase 2 com **um** candidato (recomendação: CTC português Apache-2.0 primeiro, mixagem antes do stem), tolerâncias e referência de avaliação maior e independente. Nova versão do vídeo continua bloqueada até comparativo concluído, revisão e aprovação explícita de Angelo. G1/G2/G3 pendentes.
