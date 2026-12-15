# Fase 3B — reprodutibilidade, auditoria de timebase/F0/RMS e fronteira lexical (REQ-SIN-06)

**Data:** 2026-12-14. **Escopo:** somente o recorte “Chove Chuva” já autorizado e arquivos locais existentes. Sem baixar/instalar nada, sem novo áudio/stem/corpus, sem novo vídeo, sem implementação. Áudio e stem **não** publicados. Parado para revisão independente. REQ-SIN-06 não validado; G1/G2/G3 pendentes.

## 1. Pacote de evidências da Fase 3A

Publicado em `evidencias-sin06-fase3b/`:

- `CRITERIOS-CONGELADOS.json` exato, SHA-256 `fc971511918896d92b0e8dbda952d84601ee73929fdd53cd431075eaa71e9045` (confere com o hash citado na Fase 3A);
- `continuidade_fase3a_script_exato.py`, script exato executado, SHA-256 `208ca6bdda08dad0b46e7d80cb3a185a738dc8561acf9c8e030840206c74def1`, sem alterações retroativas;
- `resultados_fase3a.json` original, SHA-256 `30231c75be3ed4246db99f261e8975ff945a0f9a38ad450edf513a4bce90b978`;
- `log_quadros_fase3a.csv`: log bruto por quadro das duas fontes (5.012 quadros; tempo, F0, vozeado, probabilidade, RMS, dB rel. piso, estabilidade, contínuo pela regra congelada), SHA-256 `fa9457453b364fc1af5559b0cd29da39d42e9a4d4f16a546ab66bdb7de53365d`;
- `auditoria_fase3b.py` + `auditoria.json` (script novo de auditoria, separado do congelado);
- `manifesto-tecnico.json`: hashes completos/metadados de mixagem e stem, versões, comando, reprodução, CTC B0 e timebase.

Mixagem local (não publicada): WAV pcm_s16le, 44.100 Hz, 2 canais, 16 bits, 25,000 s, 4.410.078 bytes, SHA-256 `e97f6b13876c9d59e5d1c91bbee18dfaba426c4232ed658100310fe38af07c9e`; tempo 0 do clipe = 26,2 s da faixa. Stem Demucs local (não publicado): WAV pcm_s16le, 44.100 Hz, 2 canais, 16 bits, 25,000 s, 4.410.044 bytes, SHA-256 `72aa2e0b26f485e55b10e38102869085271bd7f07df055db5fe664a02b3b9ac1`; mesma origem temporal, nenhum offset aplicado. Ambiente: Python 3.12.3, librosa 1.0.1, NumPy 2.5.5, SciPy 1.18.1, soundfile 0.14.0, venv do projeto já existente.

CTC B0 preservado: modelo `jonatasgrosman/wav2vec2-large-xlsr-53-portuguese`, revisão `634ac655299bcdc46c83bc01da9bab52d2987e4f`; palavras da mixagem usadas como âncoras estão no manifesto (chove 2,42–3,38; chuva 3,66–4,34; chove 5,96–6,28; sem 6,52–6,78; parar 6,90–7,28; segundo chuva 10,86–11,54; próximo chove 13,14).

## 2. Reprodução congelada — reproduziu exatamente

Comando: `python continuidade.py` no venv do projeto, script exato, mesmos arquivos, nenhum parâmetro alterado. Exit code 0, stderr vazio. O `resultados.json` regenerado é **byte a byte idêntico** ao original (mesmo SHA-256 `30231c75…b978`), e o stdout também. Todos os números publicados na Fase 3A reproduziram: stem chuva#1 último contínuo 5,617 s, chuva#2 12,861 s, chove#2 6,685 s, sem 7,094 s, chove#1 3,472 s, controle nenhum; mixagem nenhum evento. Determinismo confirmado neste ambiente; não testado em outro ambiente/versão.

## 3. Auditoria de timebase — precisão exibida ≠ resolução

- Análise a 22.050 Hz (mixagem/stem reamostrados de 44.100 Hz, mono). Hop declarado “10 ms”, mas o script usa `int(22050×0,010)=220` amostras = **9,977 ms exatos**. Tempo do quadro: `t = índice × 220 / 22050`.
- O “5,617 s” é o quadro de índice 563: 563×220/22050 = 5,61746 s, arredondado a 3 casas. A casa de 1 ms é arredondamento de exibição, **não resolução nem exatidão**: a grade é ~10 ms e a janela do pYIN tem 2.048 amostras = 92,9 ms, centrada no quadro (`center=True`, padding de zeros nas bordas); a janela RMS tem 1.014 amostras = 46,0 ms, também centrada. Cada decisão mistura ~93 ms de áudio ao redor do tempo nominal; fronteiras têm incerteza dessa ordem, não de 1 ms. A concordância de “17 ms” com Angelo deve ser lida dentro dessa incerteza e da margem ±0,15 s da referência.
- **Achado de implementação:** o script acumula lacuna somando 0,010 nominal por quadro, não o hop exato. No chove#1 há 25 quadros não contínuos entre 3,472 s e a retomada em 3,732 s (início do “chuva” seguinte): 25×0,010 acumula 0,250000…04 em ponto flutuante, estoura o critério `>0,250` e para — por isso o publicado é 3,472 s. Com o hop exato (25×9,977 ms = 249,4 ms), a regra **não pararia** e a continuidade do chove#1 atravessaria para dentro do “chuva”, até o fim da janela de busca (3,851 s). Ou seja: o resultado “compatível” do chove#1 depende de um artefato numérico; a leitura correta é que a continuidade também atravessa essa fronteira lexical. O número publicado foi preservado; a divergência fica registrada, sem correção retroativa silenciosa.

## 4. Auditoria F0/vozeamento/RMS e sensibilidade (sem otimizar)

Divergências entre critérios congelados e script, preservadas: o JSON fala em “autocorrelação normalizada ≥0,55” e “mediana móvel 150 ms”, mas o script usa probabilidade de vozeamento do pYIN (Viterbi) ≥0,55 e desvio-padrão em semitons ≤1,5 numa janela de ±7 quadros com ≥8 valores finitos. O JSON fala em energia “do stem”; o script aplica o mesmo portão às duas fontes, cada uma com seu piso.

- **F0/oitava:** estabilidade por desvio-padrão não trata oitava explicitamente: um salto de oitava dentro da janela eleva o desvio e reprova o quadro (comportamento conservador), mas F0 travado em harmônico estável passaria. Na mixagem o pYIN segue o baixo (~75 Hz, estável) — F0 estável instrumental não é voz. Quadros sem F0 (NaN): 486/2.506 na mixagem, 765/2.506 no stem; NaN nunca conta como estável nem contínuo. Vibrato moderado passa (desvio pequeno); salto melódico rápido pode reprovar quadros legítimos — não medido neste recorte.
- **RMS:** piso do stem é 0,000142 (quase silêncio digital); o portão piso+12 dB (0,000564) é trivialmente superado por qualquer resíduo — variar o portão de 6 a 40 dB **não muda nenhum evento no stem**. Energia no stem não discrimina nada aqui; quem decide é vozeamento+F0. Na mixagem, piso 0,0836 e portão 0,3329 reprovam quase tudo: baixar para +6 dB faz aparecer continuidade parcial (chuva#1 até 5,078 s, chuva#2 até 12,232 s), ainda longe do fim de Angelo. O falso negativo da mixagem é em grande parte do portão RMS, não só do F0.
- **Sensibilidade no stem** (um parâmetro por vez, sem escolher melhor): probabilidade 0,40/0,55/0,70 move chuva#1 para 5,637/5,617/5,597 s (±20 ms, 2 quadros); estabilidade 1,0/1,5/3,0 semitons não muda chuva#1; lacuna de parada 120 ms mantém chuva#1 em 5,617 s mas encurta chove#2 (6,326 s) e sem (6,834 s); lacuna 400 ms estica chuva#1 até 6,156 s (entra no próximo “chove”) e chuva#2 até o fim da busca (13,340 s). Controle instrumental sem falso positivo em todas as variantes.
- Leitura: o fim do núcleo do “chuva” prolongado é robusto a limiares razoáveis neste evento (±2 quadros), mas a regra de lacuna é o parâmetro frágil: lacuna longa demais funde palavras; curta demais corta ligação legítima. Nenhum parâmetro foi reajustado.

## 5. Teste lexical restrito — limite pela próxima âncora

Proposta testada sem alterar B0/B1: candidato a fim lexical = min(fim do núcleo por continuidade, início CTC da próxima palavra). Stem:

| Evento | Fim CTC B0 | Fim do núcleo | Próxima âncora CTC | Candidato limitado | Ref. Angelo | Conflito |
|---|---|---|---|---|---|---|
| chove#1 | 3,38 | 3,472 publicado (3,851 com hop exato) | 3,66 | 3,472 (3,66 c/ hop exato) | 3,3 | sim, com hop exato |
| chuva#1 prolongado | 4,34 | 5,617 | 5,96 | **5,617** | 5,6 | não |
| chove#2 | 6,28 | 6,685 | 6,52 | 6,52 | 6,5 | sim: núcleo atravessa |
| sem | 6,78 | 7,094 | 6,90 | 6,90 | 6,9 | sim: núcleo atravessa |
| chuva#2 sem ref | 11,54 | 12,861 | 13,14 | 12,861 | — | não |

Na mixagem nenhum núcleo é detectado: conflito mixagem×stem em todos os eventos, preservado sem escolha silenciosa. O limite lexical acerta os candidatos neste recorte porque as âncoras CTC de início são boas aqui; isso **não valida** o limite — onde a âncora CTC de início falhar (como falhou o relógio do Whisper na entrada), o limite cortaria errado, e o estado correto é conflito + revisão humana, não corte silencioso. Fim do núcleo, fim lexical e cauda/reverb seguem conceitos distintos: após 5,617 s resta energia de cauda no stem sem vozeamento.

## 6. Conclusão honesta

A Fase 3A é **reproduzível byte a byte** neste ambiente e o pacote de evidências está fechado. A auditoria corrige a leitura de precisão (grade ~10 ms, janela ~93 ms), expõe um artefato numérico que mascarava travessia lexical no chove#1, mostra que o portão RMS não discrimina no stem e causa o falso negativo na mixagem, e que a lacuna de parada é o parâmetro frágil. O limite lexical funciona como depuração local nestes 5 eventos, sem validação. Continua evidência exploratória local: sem novo vídeo, sem implementação, REQ-SIN-06 e G1/G2/G3 pendentes. Parado para revisão independente.
