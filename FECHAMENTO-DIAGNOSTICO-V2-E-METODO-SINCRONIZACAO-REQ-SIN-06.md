# Fechamento do diagnóstico v2 e consolidação do método de sincronização acústica (REQ-SIN-06)

**Data:** 2026-12-14. **Escopo:** somente o recorte “Chove Chuva” já autorizado, arquivos locais existentes e registro documental. Sem v3, sem instalar/baixar nada, sem implementação definitiva do motor, sem publicar áudio ou vídeo. Histórico anterior preservado; nada foi reescrito. REQ-SIN-06 **não** está validado; G1/G2/G3 seguem pendentes. Parado para revisão independente.

## 1. Feedback humano literal

Angelo ouviu o vídeo diagnóstico v1 e disse: “Está melhor, mas não está perfeito ainda não, precisa melhorar mais”. Perguntado onde, diagnosticou: “No começa ela está um pouco atrasada, no fim um pouquinho adiantada, e tem trechos que a letra some antes dele terminar de falar a palavra, quando ele prolonga a palavra tipo "paraaaaaaaar"”.

Após a correção localizada (v2), Angelo respondeu literalmente:

> “Wow, ficou MUITO bom”

Isto é avaliação humana perceptiva de **um** recorte de 25 s e 23 palavras, feita por quem já conhecia as versões anteriores. É evidência forte de que a direção acústica funciona neste caso; **não** é validação geral, não prova sincronia perfeita, não substitui referência independente/cega e não aprova REQ-SIN-06 nem G1/G2/G3. Angelo também já havia avisado que pode errar por milissegundos e que não se deve confiar 100% nos tempos ditados por ele.

## 2. Comparação v1 × v2

- **v1** (`e4nh_diagnostico_sincronia_experimental.mp4`, privado, não publicado): inícios pelo alinhador CTC; fins pelo CTC, exceto os dois “chuva” prolongados por continuidade vozeada. SHA-256 `7cfd89143f0b463eebc099a377df97c59bcb05c9ed1f9e1d7fddd4cd4e4a9934`, 769.375 bytes, 720×1280, 30 fps, 25,0 s.
- **v2** (`e4nh_diagnostico_sincronia_v2.mp4`, privado, não publicado): correção localizada por evento a partir do diagnóstico de Angelo, sem deslocamento global. SHA-256 `91009b0490f5cca2a373fa9536ff07dca1451f5a6d32523a626e8c2d46f4a6e5`, 691.385 bytes, 720×1280, 30 fps, 25,0 s.
- **Tempos v2** (`tempos_v2.json`, local): SHA-256 `1110e9d34b88cdbb07074687a9b2a910015f7edfcb48557b9573023b35fae557`.
- **Refino bruto** (`refino_bruto.json`, local): SHA-256 `4124696b4ec358fce286219928766ebe7f4f733d3319b2ecbe335a5b906098d7`.
- **Scripts locais:** `analise.py` SHA-256 `2d31ca03f9eec6959a0e25a65f45c7812fac99bab91589a13ef8c2ce3a0b5e0c`; `refinar.py` SHA-256 `3ef83f3eacd024bc56c595932ecac4d7f0c9001ea4adab2a670cad30bcb4b879`; `render.py` SHA-256 `0d959e655772b64aac095f7066a0ba895a0556e00c7e75929904a50c71c40688`.
- **Entradas locais (não publicadas):** mixagem WAV SHA-256 `e97f6b13876c9d59e5d1c91bbee18dfaba426c4232ed658100310fe38af07c9e`; stem vocal Demucs SHA-256 `72aa2e0b26f485e55b10e38102869085271bd7f07df055db5fe664a02b3b9ac1`.

### Tempos antes (v1) → depois (v2), segundos no recorte

| # | palavra | v1 | v2 | Δ início | Δ fim | classe do erro |
|---:|---|---|---|---:|---:|---|
| 1 | chove | 2.42–3.38 | 2.25–3.47 | -0.17 | +0.09 | inicio CTC atrasado: fricativa |
| 2 | chuva | 3.66–5.62 | 3.49–5.62 | -0.17 | +0.00 | inicio atrasado: fricativa; fim prolongado ok |
| 3 | chove | 5.96–6.28 | 5.88–6.44 | -0.08 | +0.16 | inicio atrasado leve |
| 4 | sem | 6.52–6.78 | 6.44–6.92 | -0.08 | +0.14 | inicio atrasado leve: fricativa |
| 5 | parar | 6.90–7.28 | 6.92–8.40 | +0.02 | +1.12 | fim prolongado cortado |
| 6 | chove | 9.58–10.54 | 9.46–10.65 | -0.12 | +0.11 | inicio atrasado: fricativa |
| 7 | chuva | 10.86–12.86 | 10.65–12.93 | -0.21 | +0.07 | inicio atrasado; fim prolongado |
| 8 | chove | 13.14–13.54 | 12.98–13.55 | -0.16 | +0.01 | inicio atrasado: fricativa |
| 9 | sem | 13.68–13.92 | 13.55–14.09 | -0.13 | +0.17 | inicio atrasado: fricativa |
| 10 | parar | 14.06–14.46 | 14.09–15.16 | +0.03 | +0.70 | fim prolongado cortado |
| 11 | pois | 16.26–16.46 | 16.29–16.54 | +0.03 | +0.08 | ok leve |
| 12 | eu | 16.56–16.66 | 16.54–16.78 | -0.02 | +0.12 | ok |
| 13 | vou | 16.78–16.98 | 16.82–17.13 | +0.04 | +0.15 | inicio adiantado leve |
| 14 | fazer | 17.10–17.54 | 17.13–17.54 | +0.03 | +0.00 | inicio adiantado leve |
| 15 | uma | 17.56–17.68 | 17.54–17.85 | -0.02 | +0.17 | fim cortado leve |
| 16 | prece | 17.86–18.38 | 17.90–18.76 | +0.04 | +0.38 | inicio adiantado leve; fim prolongado cortado |
| 17 | pra | 18.82–19.50 | 19.47–19.71 | +0.65 | +0.21 | inicio muito adiantado: silencio antes |
| 18 | deus | 19.68–20.34 | 19.71–20.58 | +0.03 | +0.24 | inicio adiantado leve; fim fricativo |
| 19 | nosso | 20.58–21.02 | 20.61–21.08 | +0.03 | +0.06 | inicio adiantado leve |
| 20 | senhor | 21.20–21.86 | 21.08–22.02 | -0.12 | +0.16 | inicio atrasado; fim prolongado cortado |
| 21 | pra | 23.84–23.94 | 23.87–24.06 | +0.03 | +0.12 | ok leve |
| 22 | chuva | 24.12–24.40 | 24.06–24.58 | -0.06 | +0.18 | inicio atrasado leve |
| 23 | parar | 24.54–24.98 | 24.58–25.00 | +0.04 | +0.02 | inicio adiantado leve; fim truncado pelo recorte |

Leitura: o começo estava atrasado porque o CTC marcava a vogal, não o ataque da fricativa (“ch”, “s”); o fim estava adiantado sobretudo onde havia silêncio antes do ataque real (“pra”, −0,65 s) e ajustes leves de +0,03 a +0,05 s; a letra sumia em palavra prolongada porque o fim CTC encerra o prolongamento (“parar” +1,12 s e +0,70 s recuperados).

## 3. Automático × manual — declaração honesta

A v2 **não** é saída 100% automática de um pipeline fechado:

- **Automático:** âncoras CTC com letra conhecida (Fase 2); descritores acústicos no stem (pYIN F0/vozeamento/probabilidade, RMS, fluxo espectral); candidatos de continuidade vozeada e de fim por RMS (`refino_bruto.json`).
- **Manual/curado:** a lista de inícios refinados entrou como constantes escolhidas a partir da inspeção dos descritores restrita à janela do CTC; os fins finais em `tempos_v2.json`/`render.py` são valores arredondados e limitados pela próxima articulação, decididos evento a evento com as classes de erro acima. Não houve deslocamento global.
- Portanto o que está demonstrado é: **evidência automática + curadoria localizada orientada por feedback humano** produz sincronia percebida como muito boa neste recorte. Automatizar a escolha do ataque e do fim sem curadoria continua sendo o problema em aberto.

## 4. Parâmetros e algoritmos usados na v2

- Descritores (`analise.py`): librosa, SR 22.050 Hz, hop de 220 amostras (~9,977 ms), pYIN `fmin=65`, `fmax=600`, `frame_length=2048`; RMS com janela de ~46 ms; fluxo espectral = média da parte positiva da diferença de `log1p(|STFT|*10)`, `n_fft=2048`, mesmo hop. Calculados em mixagem e stem; o refino usou o stem.
- Continuidade (`refinar.py`): quadro contínuo se `voiced` verdadeiro **e** probabilidade pYIN ≥ 0,55 **e** F0 estável (desvio-padrão em semitons ≤ 1,5 numa janela de ±7 quadros com ≥8 valores finitos) **e** RMS ≥ 0,00056. Fim candidato = último quadro contínuo a partir de `max(fim CTC, início refinado)`, limitado a `próximo início + 0,05 s`, parando após lacuna > 0,25 s. Fim RMS auxiliar = último instante até `próximo início + 0,02 s` com mediana de RMS (janela de 5 quadros) ≥ 0,02.
- Inícios: pico de fluxo espectral + subida de RMS no stem, procurados só na vizinhança da âncora CTC, para capturar o ataque consonantal/fricativo que o CTC atrasa até a vogal.
- Fins finais: continuidade vozeada limitada pela próxima articulação; onde continuidade e RMS divergiam (ex.: “parar” continuidade 8,421 s × RMS 9,478 s, que já é o próximo ataque), valeu a continuidade. Divergências preservadas em `refino_bruto.json`, sem escolha silenciosa apagada.
- Precisão real: grade ~10 ms e janela pYIN ~93 ms; tempos com duas casas são exibição/arredondamento de curadoria, não precisão de 1 ms (auditoria da Fase 3B).

## 5. Especificação operacional reproduzível do método consolidado

Método candidato, na ordem, para qualquer recorte futuro autorizado:

1. **Letra conferida** antes de alinhar; dúvida de letra não se resolve pelo alinhador.
2. **Âncora CTC** com letra conhecida (modelo PT-BR já testado) para localizar palavras/caracteres. Nunca usar timestamp de transcritor (Whisper) como relógio da entrada vocal — erro medido de +1,74 s/+1,34 s.
3. **Stem vocal** como vista auxiliar para descritores; mixagem preservada e divergências registradas. Stem não é ground truth; na mixagem a regra de continuidade já falhou por F0 seguir o baixo.
4. **Início = ataque consonantal**, refinado por fluxo espectral + subida de RMS restritos à janela da âncora CTC; declarar incerteza de fricativa (~50–100 ms entre ruído e vogal).
5. **Continuidade/fim = vozeamento + F0 estável + energia em conjunto** (parâmetros da seção 4 como ponto de partida, não como verdade), limitada pela próxima articulação; blank CTC não é silêncio; vogal prolongada/melisma não termina no fim CTC.
6. **Fronteiras separadas:** início consonantal, início de vozeamento, núcleo sustentado, fim fonético/lexical e cauda de reverberação são eventos distintos; continuidade vocal atravessa fronteira lexical em palavra ligada, então fim de palavra precisa da âncora seguinte.
7. **Correção humana versionada:** feedback literal, tempos antes/depois, classe de erro por evento e hashes preservados; sem deslocamento global para corrigir trecho local; sem reescrever histórico.
8. **Entrega para ouvido humano** em vídeo diagnóstico privado antes de declarar qualquer avanço; percepção registrada literalmente, sem transformar um caso em validação.

Reconciliação pendente da Fase 3C continua valendo: o JSON de critérios congelados da Fase 3A diverge do script executado (autocorrelação/mediana móvel declaradas × pYIN prob/voiced e desvio-padrão de F0 executados). A especificação acima descreve o que foi **executado**, não o que o JSON declarava.

## 6. Problemas restantes

- Sílabas ainda não são medidas foneticamente; agrupamento ortográfico não basta para letra sílaba a sílaba.
- Escolha automática do ataque correto entre candidatos de onset/fluxo não demonstrada sem curadoria; seleção retrospectiva não é prova.
- Regra de continuidade falha na mixagem e atravessa fronteiras lexicais; lacuna de parada é parâmetro frágil; portão RMS não discrimina no stem.
- Fim do último “parar” truncado pelo recorte de 25 s; cauda/reverb × fim vocal ainda exige critério validado.
- Um único artista, uma música, 23 palavras, referência parcial de 4 palavras e avaliador não cego. Generalização desconhecida: outras vozes, gêneros, melismas longos, consoantes fracas, entradas após introdução, duetos/coro.
- Licença do modelo CTC: Apache-2.0 declarada no model card, sem LICENSE separado no repositório do modelo — ressalva preservada.

## 7. Proposta de validação independente (não executada)

1. Congelar esta especificação e parâmetros **antes** de qualquer novo teste; mudanças viram versão nova, sem ajuste pós-resultado.
2. Conjunto reservado separado do desenvolvimento: vários recortes autorizados, artistas/gêneros distintos, casos difíceis pré-registrados (melisma, fricativa inicial, palavra ligada, entrada após introdução, consoante fraca, fim com reverb).
3. Referência humana independente e cega (anotadores sem ver saída do sistema nem versões anteriores), com intervalo de incerteza por evento e adjudicação pré-registrada; Angelo como avaliador perceptivo final, não como único anotador.
4. Métricas pré-registradas: erro de início/fim por palavra e sílaba, mediana/P90/P95, taxa fora de tolerância (proposta herdada: palavra ±100 ms, sílaba ±80 ms, a confirmar antes do teste), cobertura, falsos positivos/negativos por classe e tempo de correção humana.
5. Comparar braços: CTC sozinho; CTC + refino acústico automático sem curadoria; CTC + refino + correção humana versionada. Só o segundo braço prova automação.
6. Critério de parada honesto: se nenhum braço passar, resultado inconclusivo, sem aprovação forçada. REQ-SIN-06 e G1/G2/G3 só mudam com essa evidência e revisão independente.

## 8. Estado

Fechamento documental da v2 concluído. Sem v3, sem instalação, sem implementação definitiva, sem áudio/vídeo publicados. Próximo passo: revisão independente deste fechamento e decisão sobre a validação proposta e a Fase 3C documental já instruída.
