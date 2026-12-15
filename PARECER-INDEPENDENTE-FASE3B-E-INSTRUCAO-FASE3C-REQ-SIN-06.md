# Parecer independente da Fase 3B e instrução para Fase 3C — REQ-SIN-06

**Data:** 14/12/2026  
**Commit revisado:** `8b1216764a6ebe1c7f46fc1783177180352818e5`  
**Escopo:** revisão documental do commit, relatório, manifesto, critérios congelados, scripts e auditoria publicados. Não houve execução independente dos scripts nem audição perceptiva do áudio.

## 1. Veredito

**Fase 3B aceita como fechamento de rastreabilidade e reprodução local do script congelado, com ressalvas metodológicas impeditivas para validar o método.**

O resultado original da Fase 3A foi reproduzido byte a byte no ambiente reportado: exit code 0, stderr vazio e SHA-256 idêntico de `resultados_fase3a.json` (`30231c75be3ed4246db99f261e8975ff945a0f9a38ad450edf513a4bce90b978`). O valor do stem para o evento “chuva” reaparece em 5,617 s. Isso sustenta determinismo/reprodutibilidade local do pipeline executado, não exatidão perceptiva nem generalização.

**Distinção obrigatória:** a reprodução byte a byte prova que o mesmo script, com as mesmas entradas e ambiente, gera a mesma saída. Não prova que o script implementa os critérios congelados, que os descritores identificam voz em outros arranjos, nem que 5,617 s seja uma fronteira lexical medida com precisão de 1 ms.

## 2. Achados críticos

### 2.1 Critérios congelados não correspondem ao código executado

O JSON `CRITERIOS-CONGELADOS.json` declara:
- vozeamento por “autocorrelação normalizada no lag de F0 (yin) ≥ 0,55”;
- estabilidade por “mediana móvel 150 ms”;
- energia descrita como RMS do stem.

O script exato usa, em vez disso:
- `librosa.pyin` e sua probabilidade/decisão de vozeamento (`prob >= 0.55`, `voiced == True`), não a métrica de autocorrelação declarada;
- desvio-padrão em semitons numa janela de ±7 quadros, não mediana móvel;
- o mesmo portão RMS em mixagem e stem, com piso calculado separadamente em cada arquivo.

A Fase 3B identificou a divergência corretamente, mas ela significa que **a execução não pode ser considerada uma execução fiel do protocolo congelado**. A saída foi reproduzida fielmente pelo código; o protocolo escrito e o código não são equivalentes. Não reescrever retroativamente os critérios nem declarar que a discrepância é irrelevante.

### 2.2 Timebase e resolução

- Hop efetivo: 220/22.050 = 9,9773 ms, não 10 ms exatos.
- A janela pYIN de 2.048 amostras equivale a ~92,9 ms e é centrada; RMS usa janela de ~46 ms também centrada.
- O valor 5,617 s é a coordenada temporal nominal do quadro 563, não uma medição com resolução/exatidão de 1 ms. O relatório reconhece corretamente que a concordância de 17 ms com Angelo está dentro da incerteza da janela e da tolerância de referência.
- O contador de lacuna do script soma 0,010 s nominal por quadro, não o hop efetivo. Isso muda a decisão em `chove#1`: com o contador nominal para em 3,472 s; com o hop exato a continuidade atravessa a fronteira e chega à janela seguinte. O número histórico não deve ser sobrescrito; a interpretação precisa manter o conflito.

### 2.3 Descritores e interpretação

- O portão RMS piso+12 dB é praticamente não discriminativo no stem, cujo piso é quase silêncio digital; variar 6–40 dB não altera eventos. Na mixagem, o portão elimina quase tudo e explica parte relevante do falso negativo.
- F0 estável não prova voz: o relatório observou o pYIN seguindo o baixo (~75 Hz) na mixagem. F0 travado em harmônico pode passar; saltos de oitava e melodia rápida podem reprovar voz legítima.
- A continuidade no stem cruza limites de “chove → sem → parar”. A limitação pela próxima âncora CTC produz candidatos locais, mas depende de a âncora seguinte estar correta. Não pode ser aplicada como corte automático silencioso.
- O stem Demucs é uma transformação da mixagem, não ground truth. A mixagem e o stem divergiram; preservar ambos e marcar conflito é obrigatório.
- O segundo “chuva” continua sem referência humana. Não usar o fim inferido de 12,861 s como verdade-terreno.

## 3. O que está efetivamente demonstrado

1. O pacote publicado permite rastrear critérios, script, logs, versões e hashes declarados, sem distribuir o áudio.
2. O script original reproduz a saída original byte a byte no ambiente reportado.
3. Neste recorte e neste stem, o algoritmo operacional detecta continuidade vozeada após o fim CTC de “chuva” até o quadro nominal de 5,617 s.
4. A regra é sensível à contagem de lacunas, ao portão RMS e à fonte usada.
5. O teste lexical revela conflitos reais entre continuidade e âncoras de palavra.

Não está demonstrado: precisão geral, recall, F1, robustez em mixagem, separação entre voz e instrumentos em repertório variado, fronteiras silábicas fonéticas, validade perceptiva, nem cumprimento de REQ-SIN-06.

## 4. Próximo passo autorizado — Fase 3C: reconciliação metodológica e desenho de avaliação independente

**Fase 3C é documental.** O objetivo é corrigir a especificação e preparar uma avaliação válida, não continuar ajustando parâmetros contra o mesmo evento conhecido.

### 4.1 Congelar a história da Fase 3A/3B

- Manter intactos critérios, script, resultados e logs originais.
- Não alterar os hashes nem substituir o resultado 5,617 s.
- Registrar explicitamente que houve divergência entre protocolo declarado e implementação.
- Identificar a Fase 3A como “exploratória, código reproduzível, protocolo/código divergentes”, não como teste fiel de critérios congelados.

### 4.2 Criar especificação v2 coerente antes de executar qualquer teste

Muse deve elaborar uma especificação que escolha e defina sem ambiguidade:
- estimador de vozeamento: qual saída exata do pYIN será usada, sua semântica e limitações; não chamar probabilidade de vozeamento de autocorrelação;
- estabilidade de F0: janela, estatística, unidade, tratamento de oitavas/harmônicos, vibrato, saltos melódicos e NaN;
- energia: se é apenas evidência auxiliar ou um gate; não usar piso global de stem quase silencioso como critério de voz;
- timebase: hop inteiro, tempo por índice, centralização/padding, janela efetiva e incerteza temporal;
- lacunas: contar em amostras/quadros com a duração efetiva, incluindo regra de início/fim e histerese;
- separação explícita de estados: núcleo/continuidade vocal, limite fonético/lexical, cauda/reverb e conflito entre fontes;
- saída por evento: candidato, confiança, incerteza, fonte, descritores, âncora lexical, conflito e necessidade de revisão humana.

Nenhum parâmetro pode ser escolhido por produzir 5,6 s no evento de Angelo. O resultado conhecido deve ser tratado como dado de desenvolvimento já visto, não como conjunto de validação.

### 4.3 Matriz de testes e referência independente

Preparar plano de avaliação com:
- referência humana independente, anotada sem visualizar saídas do algoritmo e com adjudicação/versionamento;
- conjunto de desenvolvimento separado do conjunto reservado de avaliação;
- critérios de seleção de eventos e cobertura de casos: vogal sustentada/melisma, vibrato, salto de nota, consoante fraca/aspirada, ligação/elisão, respiração, backing vocal/sobreposição, máscara instrumental, reverberação e silêncio;
- métricas por tipo de fronteira: erro assinado/absoluto em ms, mediana/P90/P95 com N, taxa dentro/fora de tolerância, precisão/recall/F1 de candidatos quando houver rótulos, conflitos entre mixagem/stem, taxa/tempo de revisão manual;
- tolerâncias pré-registradas e regra de aprovação/reprovação, sem extrapolar N pequeno;
- plano de cegamento e prevenção de vazamento entre desenvolvimento e avaliação.

Angelo já informou que não será o anotador do projeto. O plano deve propor como obter anotadores humanos independentes, custos/autorizações e esforço, sem assumir que Muse ou ChatGPT substituem percepção humana. Não contratar, pagar ou contatar terceiros sem autorização explícita de Angelo.

### 4.4 Gate antes de qualquer execução

Ao final da Fase 3C, parar e solicitar revisão independente. Nenhuma nova execução acústica, ajuste de parâmetros, novo áudio/stem, ampliação de corpus, download/instalação, novo vídeo ou implementação fica autorizada por esta instrução. A execução de uma versão v2 só poderá ser autorizada após:
1. especificação v2 e código/protocolo alinhados;
2. desenho e disponibilidade de referência humana independente;
3. conjunto de desenvolvimento e avaliação separados;
4. critérios e tolerâncias congelados;
5. decisão explícita de Angelo sobre recursos, escopo e execução.

## 5. Gates e restrições mantidos

- REQ-SIN-06 continua **não validado**.
- G1/G2/G3 continuam pendentes.
- E4 humano REV2 não é alterado nem substituído.
- Sem novo vídeo, implementação definitiva ou arquitetura aprovada.
- Sem downloads, instalações, novos modelos ou novos áudios.
- Sem publicação de áudio/stem ou material protegido.
- Não transformar concordância entre Muse/ChatGPT ou resultado do algoritmo em referência humana.

**Estado final:** Fase 3B aceita como pacote reproduzível localmente, com ressalva crítica de divergência protocolo/código. Próxima etapa: Fase 3C documental. Parar para revisão independente antes de qualquer execução posterior.
