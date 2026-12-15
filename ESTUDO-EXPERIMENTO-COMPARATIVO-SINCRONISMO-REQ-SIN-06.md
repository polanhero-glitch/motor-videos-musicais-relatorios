# Estudo e experimento comparativo de sincronização letra–música — REQ-SIN-06

**Estado:** estudo e plano para revisão independente do ChatGPT. **Nenhuma nova versão do vídeo foi gerada.** Angelo avaliou o vídeo corrigido2 ainda bem errado e fora do tempo e determinou que a próxima versão só venha depois de obter novos conhecimentos. Método não precisa ser só onda; deve-se escolher o melhor. Nada correndo, pode demorar, quer perfeito.

**Base normativa:** [PRIORIDADE-REFORCADA-SINCRONISMO-ACUSTICO.md](PRIORIDADE-REFORCADA-SINCRONISMO-ACUSTICO.md), REQ-SIN-01 a REQ-SIN-06. Este documento não aprova G1/G2/G3, não altera E4 REV2 e não autoriza implementação definitiva.

## 1. O que aprendemos com o erro

No trecho de “Chove Chuva”, o faster-whisper medium atrasou o início de “Chove” em +1,740 s e o de “Chuva” em +1,340 s frente aos tempos ditados por Angelo. A correção do segundo trecho por padrão repetido + onda também foi rejeitada por Angelo como bem errada. Conclusões obrigatórias:

1. Timestamp de ASR não é medição acústica confiável de início cantado, sobretudo após introdução instrumental.
2. Repetição de frase é pista, não prova; o segundo refrão pode ter respiração, rubato e ataque diferentes.
3. Onda/RMS isolados não identificam sílaba; pico pode ser instrumento.
4. Sílaba derivada proporcionalmente da palavra não é sílaba medida.
5. Confiança alta do modelo não calibra erro temporal.

## 2. Métodos reais pesquisados

### 2.1 Whisper / faster-whisper com word timestamps

Whisper transcreve e estima tempos por tokens/atenção; faster-whisper expõe tempos de palavra. É útil para descobrir letra e ordem, mas canto, vogal sustentada, melisma, acompanhamento e silêncio/introdução deslocam fronteiras. Foi exatamente a rota que falhou. Deve permanecer apenas como baseline e fonte de texto quando a letra não é conhecida, nunca como relógio final sem validação.

### 2.2 stable-ts

stable-ts modifica Whisper para timestamps mais estáveis, oferece alinhamento de texto conhecido em nível de palavra, supressão de silêncio, regrouping e refinamento iterativo. Continua dependente da atenção do Whisper; não é alinhador fonético independente. Pode ser baseline barato de comparação, mas não resolve por princípio o atraso de entrada vocal. Fonte: https://pypi.org/project/stable-ts/2.14.0/

### 2.3 WhisperX + wav2vec2 CTC

WhisperX separa transcrição e alinhamento: VAD, Whisper e forced alignment com modelo wav2vec2 por idioma. Isso é estruturalmente melhor que timestamp de atenção porque o alinhador pontua frames acústicos contra a sequência esperada. Limites: modelo de fala aplicado a canto; depende de modelo de alinhamento do idioma; palavras fora do vocabulário/caracteres podem falhar; segmentação errada contamina o alinhamento. Em benchmark recente de letra cantada, WhisperX medium no caminho ASR teve cobertura baixa e erro médio alto por palavras perdidas, enquanto forced alignment com letra conhecida foi muito melhor em mediana, ainda com cauda relevante. Fonte do benchmark: https://huggingface.co/datasets/Alcadramin/signalign-bench

### 2.4 CTC forced alignment direto com letra conhecida

Quando a letra cantada é conhecida e conferida, forced alignment é a formulação correta: não perguntar ao ASR o que foi cantado, e sim onde cada caractere/fonema da sequência conhecida ocorre. Implementações incluem torchaudio MMS_FA/wav2vec2 e bibliotecas CTC forced aligner. O tutorial oficial do torchaudio descreve emissões por frame, trellis e caminho ótimo, com token especial para trechos ausentes. Limites: APIs do torchaudio em transição/depreciação; modelo MMS pode ter licença restritiva para uso comercial; romanização/normalização PT-BR precisa ser auditada; canto continua fora do domínio de fala. Fonte: https://docs.pytorch.org/audio/main/tutorials/ctc_forced_alignment_api_tutorial.html

### 2.5 Montreal Forced Aligner (MFA)

MFA usa modelo acústico HMM-GMM/Kaldi, dicionário de pronúncia e G2P, produzindo fronteiras de palavra e fonema. Há modelo de português com viés brasileiro. É candidato forte para fronteira fonética porque modela pronúncia explicitamente. Limites: treinado em fala, não canto; melisma pode ser rotulado como silêncio; exige instalação pesada/Kaldi/conda e download de modelo/dicionário; pronúncia cantada, elisão e vogal sustentada violam durações típicas de fala. Fontes: https://huggingface.co/MontrealCorpusTools/portuguese_mfa e https://arxiv.org/pdf/2409.14619

### 2.6 UFPAlign

UFPAlign é específico para português brasileiro, com G2P, silabificação e modelos Kaldi; em avaliação de fala manual, modelos Kaldi/UFPAlign tiveram bom desempenho de fronteira de fonema. É especialmente relevante porque já pensa em sílaba PT-BR, não só palavra. Limites: fala, não canto; dependência de Kaldi/Praat e instalação; manutenção/versões precisam ser verificadas antes de adotar. Fonte: https://link.springer.com/article/10.1186/s13634-022-00844-9

### 2.7 Separação vocal (Demucs/HTDemucs)

Separar voz antes de alinhar reduz interferência instrumental e permite onset vocal mais limpo. Não é verdade acústica: é reconstrução estimada, com bleed e artefatos, podendo apagar ataques fracos, respiração e consoantes ou criar transientes falsos. Deve ser tratado como uma vista adicional do sinal, sempre comparada à mixagem original, nunca substituindo a evidência original. Fonte de limites/artefatos: https://www.clintjohnson.cloud/patchbay/ai-music/separate-stems-with-demucs/

### 2.8 Onset acústico e descritores

Fluxo espectral, energia, derivada de envelope, mudança de pitch/harmonicidade e novelty medem onde algo muda. A documentação do librosa é explícita: onset strength é representação suave de que algo novo pode estar acontecendo, não decisão de evento. Em voz separada, onset ajuda a refinar ataque dentro da janela proposta pelo alinhador; na mixagem, serve como candidato e controle de sanidade. Fonte: https://librosa.org/doc/dev/auto_tutorials/01-intro/05-onsets.html

### 2.9 Modelos específicos de canto

Pesquisa de transcrição/alinhamento de letra cantada mostra que fala e canto diferem em pitch, duração de fonema, vibrato e acompanhamento; adaptar modelo de fala ao canto melhora muito, mas exige dados anotados. Modelos unificados recentes ainda dependem de pipelines e dados que não temos para PT-BR/MPB. Não são caminho imediato sem dataset e licença claros. Fontes: https://zenodo.org/record/1492487/files/30_Paper.pdf e https://arxiv.org/pdf/2409.14619

## 3. Disponibilidade nesta VM, sem instalar

Inventário somente-leitura em 2026-12-14:

- Python do sistema: numpy e scipy; sem torch, librosa, faster-whisper, WhisperX, stable-ts, Demucs ou MFA.
- `~/workspace/tools/gatuno-venv`: faster-whisper 1.2.1, ctranslate2, onnxruntime, numpy; modelo faster-whisper-medium em cache.
- `~/workspace/tools/mpb-tools/venv`: torch 2.15.0, faster-whisper 1.2.1, librosa 1.0.1, demucs 4.1.0, scipy, soundfile, onnxruntime, ctranslate2, numpy; HTDemucs em cache.
- Ausentes em todos os ambientes conferidos: torchaudio, transformers, whisperx, stable_whisper, MFA/Kaldi, UFPAlign, aeneas, ctc_forced_aligner.
- FFmpeg 8.1.2 disponível. VM com 4 CPUs e cerca de 7,8 GiB de RAM, sem GPU presumida.

Portanto, sem nova autorização de instalação/download, já dá para testar: baseline faster-whisper, separação vocal Demucs, onset librosa na mixagem e no stem vocal, e fusão onda+modelo com código próprio. WhisperX, stable-ts, MFA, UFPAlign e CTC wav2vec2/MMS exigem instalação e/ou download de modelos e licenças conferidas antes.

## 4. Recomendação de método

Recomendação principal: **letra conhecida e conferida + separação vocal como vista auxiliar + forced alignment fonético/CTC + refinamento de ataque por onset vocal + correção humana versionada**.

Ordem de preferência para o experimento:

1. **CTC forced alignment com letra conhecida** sobre stem vocal e, em paralelo, sobre mixagem, para medir se separação ajuda ou prejudica.
2. **MFA ou UFPAlign** como alinhador fonético PT-BR concorrente, se instalação for autorizada, porque fronteira de fonema/sílaba é o produto desejado.
3. **WhisperX** como pacote pronto de comparação, não como verdade.
4. **stable-ts/faster-whisper** só como baseline do erro atual.
5. **Onset acústico** nunca sozinho: refina e audita fronteiras dentro de janela do alinhador, com conflito sinalizado.

A sílaba cantada deve nascer de fonemas agrupados pela silabificação cantada conferida, não de divisão proporcional da palavra. Melisma, elisão, síncope, prolongamento e backing vocal são eventos próprios.

## 5. Experimento comparativo desenhado

### 5.1 Referência humana congelada

Referência inicial congelada, ditada por Angelo para o clipe de 25 s:

| palavra | início | fim |
|---|---:|---:|
| Chove | 2.2 | 3.3 |
| Chuva | 3.5 | 5.6 |
| Chove | 6.0 | 6.5 |
| Sem | 6.5 | 6.9 |

Esses quatro eventos são referência parcial, não corpus completo. Para decidir método, o experimento precisa ampliar a referência com marcações humanas independentes e adjudicadas em mais trechos, incluindo entrada após instrumental, repetição, melisma, vogal sustentada, elisão, backing e voz enterrada. Nenhum método pode ver a referência de avaliação durante ajuste.

### 5.2 Braços do experimento

- **A — alinhador sozinho:** cada alinhador candidato recebe áudio e letra conhecida, sem onset e sem correção. Sub-braços: A1 faster-whisper/stable-ts, A2 CTC wav2vec2/MMS, A3 MFA, A4 UFPAlign, A5 WhisperX, conforme autorização de instalação.
- **B — onda + modelo de voz:** mesmo alinhador, com candidatos de onset da mixagem e do stem vocal refinando inícios dentro de janela pré-declarada; conflito entre alinhador e onset é registrado, não escondido.
- **C — onda + modelo + correção humana:** editor mostra waveform, stem, espectrograma, palavra/sílaba, incerteza e loop; humano corrige; mede-se erro residual e tempo de correção por palavra/minuto de áudio.

Cada braço roda em mixagem original e stem vocal quando aplicável, para separar efeito da separação.

### 5.3 Métricas obrigatórias

Para palavra e sílaba, separadamente, início e fim:

- erro assinado, erro absoluto, média, mediana, P90 e P95;
- taxa fora de tolerância pré-declarada: propor palavra ±100 ms e sílaba ±80 ms como tolerância inicial de trabalho, a aprovar antes de rodar, sem escolher limiar depois;
- cobertura: eventos produzidos / eventos de referência, faltantes e espúrios;
- falhas por caso: entrada após instrumental, repetição, melisma, sustentação, elisão, backing, voz enterrada;
- calibração de confiança/incerteza: erro real dentro do intervalo declarado;
- tempo de correção humana, número de nudges e eventos aceitos sem correção;
- custo computacional, memória, determinismo e reprodutibilidade.

Com só quatro palavras de referência, percentis são ilustrativos e não decidem sozinhos; o relatório deve mostrar todos os erros individuais.

### 5.4 Regras anti-autoengano

- Congelar referência e tolerâncias antes de rodar.
- Separar trecho de calibração e trecho de avaliação; não ajustar parâmetro no mesmo trecho avaliado.
- Não usar repetição como referência do segundo trecho.
- Não declarar sílaba medida quando for derivação proporcional.
- Preservar saída automática original, correção humana, autor, motivo e versão.
- Nova versão de vídeo só depois que o método escolhido passar na referência congelada e Angelo aprovar a conferência.

## 6. Decisões necessárias antes de executar

1. Autorizar ou não instalar/baixar WhisperX, stable-ts, MFA/UFPAlign e modelo CTC, com licenças conferidas.
2. Aprovar tolerâncias iniciais palavra ±100 ms e sílaba ±80 ms, ou definir outras.
3. Ampliar referência humana além das quatro palavras, com anotadores/adjudicação conforme E4 REV2.
4. Confirmar corpus autorizado e casos difíceis.

Sem essas decisões, o trabalho para aqui: estudo e plano prontos para revisão do ChatGPT, nenhuma nova versão do vídeo.
