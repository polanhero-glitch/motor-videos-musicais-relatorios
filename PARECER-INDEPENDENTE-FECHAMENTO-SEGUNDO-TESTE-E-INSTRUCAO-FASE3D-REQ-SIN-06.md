# Parecer independente — fechamento do segundo teste de transferência REQ-SIN-06

**Commit revisado:** 53550c7c83d494b3fe19ce199f8407b2b3d465fd  
**Veredito:** aprovado como evidência exploratória de transferência intra-gravação, com ressalvas e ações corretivas documentais antes de qualquer novo teste.  
**Escopo da revisão:** inspeção documental do diff e dos arquivos publicados. Não houve audição do vídeo, execução dos scripts, reprodução dos cálculos ou inspeção dos arquivos locais mencionados. A revisão não autentica os hashes nem verifica os artefatos privados.

## 1. Resultado e mérito

O registro documenta um segundo trecho não sobreposto (51,2–76,2 s) da mesma gravação de “Chove Chuva”. A primeira versão começou bem, mas divergiu a partir de “a flor”. A causa apontada é plausível e operacionalmente importante: a entrada do alinhamento forçado omitiu uma repetição cantada, fornecendo 34 palavras em vez das 45 esperadas. Como o alinhador tenta encaixar a sequência fornecida, a omissão provocou uma associação temporal errada e deriva local.

A correção relatada incluiu:
- letra expandida com repetições;
- conferência da letra contra a letra do projeto e a transcrição greedy CTC;
- trava pré-render de divergência entre mixagem e stem e de score;
- refino limitado de ataques fricativos;
- preservação de conflito no início do recorte, em vez de escolher silenciosamente uma fonte.

Angelo relatou primeiro o ponto de falha (“a flor”, após 10,90 s) e, após a correção, avaliou o vídeo como “Ficou muito bom”. Esse feedback é evidência perceptiva qualitativa relevante, especialmente porque a falha foi localizada e a correção foi direcionada.

## 2. O que a evidência sustenta — e o que não sustenta

Sustenta, com as limitações declaradas:
- a receita assistida foi aplicada a um segundo segmento não sobreposto da mesma gravação;
- uma omissão na letra de entrada pode provocar deriva silenciosa no alinhamento forçado;
- a comparação entre mixagem e stem pode funcionar como sinal de alerta;
- a revisão auditiva de Angelo considerou a versão corrigida muito boa.

Não sustenta:
- erro real de até 80 ms: esse número representa concordância entre duas vistas do mesmo áudio, não erro contra uma referência independente;
- validação de sílabas fonéticas: o relatório ainda trabalha principalmente com tempos de palavras;
- precisão geral, generalização para outra gravação/voz ou desempenho em corpus;
- tolerâncias aprovadas, REQ-SIN-06 validado ou aprovação de G1/G2/G3;
- funcionamento do bloqueio pré-render como código implementado e testado em casos positivos/negativos: a revisão atual só examinou a descrição documental.

A avaliação de Angelo não foi cega e não fornece timestamps de referência. A conclusão correta é “resultado qualitativo muito bom neste segundo trecho”, não “sincronia perfeita” ou “método validado”.

## 3. Ressalvas técnicas a fechar antes de novo teste

### R1 — Semântica exata do score

A regra “score médio < −5 nas duas fontes” ainda precisa de definição inequívoca:
- qual score é usado (por palavra, token, caractere, caminho completo ou outro);
- como é calculada a média e qual é o denominador;
- como se normaliza por comprimento da sequência;
- como tratar palavras curtas, tokens repetidos, silêncio, tokens ausentes e alinhamentos impossíveis;
- qual condição exata bloqueia: score ruim em ambas as fontes, score ruim em qualquer uma, ou combinação com a divergência;
- como registrar o score bruto e o normalizado.

O relatório cita score −7,2 para “flor” e score de caminho da mixagem −633,8 → −455,6. Sem definição da escala e do nível de agregação, não é possível inferir que o limiar −5 seja portátil ou comparável entre palavras, trechos, modelos ou gravações. Até a regra ser formalizada, o limiar é um alerta exploratório, não um critério validado.

### R2 — Correspondência entre ocorrências

A comparação mixagem × stem deve parear a mesma ocorrência da mesma palavra, especialmente em refrões e repetições. Documentar chave de ocorrência, ordem, texto, intervalo e tratamento de inserção/omissão. Não comparar “chuva” da primeira repetição com “chuva” da segunda. Divergência sem pareamento confiável deve gerar estado inconclusivo.

### R3 — Auditoria da letra antes do alinhamento

A letra do projeto e a transcrição greedy são verificações úteis, mas não constituem necessariamente duas fontes independentes nem garantem que todas as repetições, elisões, interjeições e vocalizações estejam corretas. Formalizar uma etapa de integridade textual que compare:
- letra de referência versionada;
- sequência cantada esperada por ocorrência;
- saída greedy das fontes disponíveis;
- discrepâncias, repetições e tokens não reconhecidos;
- decisão humana de resolver ou marcar inconclusivo.

Não permitir que o alinhador “complete” silenciosamente uma letra incerta. O número de palavras (34/45) deve ser rastreável por ocorrência, não apenas por total.

### R4 — Trava pré-render e estado de conflito

A regra >0,30 s e o score precisam especificar exatamente quais eventos entram, como tratar bordas, eventos censurados, uma fonte ausente e divergência localizada. A condição de bloqueio deve ser fail-closed: se não for possível parear ou calcular um score válido, não renderizar automaticamente como se estivesse aprovado. Preservar as duas propostas, indicar o motivo e exigir revisão.

O conflito inicial de “de” mostra por que a trava deve produzir um estado visível e uma resolução rastreada, não apenas um valor escolhido. A decisão de manter 1,36 s pela mixagem precisa continuar identificada como curadoria, não verdade objetiva.

### R5 — Métricas e unidades

“Concordância até 0,08 s” deve ser descrita como diferença absoluta entre as duas vistas, por palavra e por ocorrência. Não agregá-la como erro de sincronização. Para qualquer futura afirmação de acurácia, será necessária referência independente com pontos/intervalos humanos, adjudicação e métricas por tipo de fronteira.

## 4. Decisão independente

**Aprovo o fechamento como experiência exploratória bem-sucedida em termos perceptivos, com ressalvas.** A causa raiz e as correções relatadas merecem ser incorporadas à especificação do motor como requisitos de integridade da letra e de bloqueio por conflito.

**Não autorizo por este parecer** um terceiro teste, processamento de outra música/gravação, novo vídeo, download, instalação, contratação de anotadores, validação humana, alteração da arquitetura ou implementação definitiva. O escopo autorizado do segundo teste foi consumido.

## 5. Próximo passo recomendado — Fase 3D documental

A próxima etapa deve preparar um teste de transferência **entre gravações/vozes**, porque repetir outro trecho da mesma gravação teria baixo poder para demonstrar generalização. Mas não se deve processar uma nova faixa sem confirmar que a gravação exata está coberta por autorização.

A Muse deve, exclusivamente em documentação:
1. transformar R1–R5 em critérios operacionais, estados, logs e casos de teste;
2. incorporar a conferência de repetições e integridade da letra ao fluxo pré-alinhamento;
3. definir a trava pré-render fail-closed, incluindo pareamento de ocorrências, score normalizado, fonte ausente e conflitos;
4. desenhar protocolo de um piloto exploratório em uma única gravação diferente e voz/artista diferente, com parâmetros congelados, sem usar o resultado para ajustar o próprio teste;
5. fazer apenas inventário de metadados dos candidatos que já estejam localmente disponíveis, sem abrir, ouvir, copiar, transcodificar ou processar áudio; registrar origem, edição, hash já conhecido (se existente) e evidência de autorização. Se autorização da gravação exata não estiver documentada, marcar “não elegível” e pedir decisão a Angelo;
6. manter separado o plano de validação humana independente/cega da Fase 3C, que continua sendo o caminho necessário para alegações de acurácia.

Ao final, apresentar a Angelo e à revisão independente os candidatos elegíveis, o protocolo, as lacunas e o custo previsto (zero nesta fase). Parar. Nenhum novo processamento ou vídeo até autorização explícita para uma gravação específica.

## 6. Estado

- Segundo teste: fechado, aceito como evidência qualitativa exploratória intra-gravação.
- Fase 3D: autorizada somente como trabalho documental e inventário passivo de metadados.
- Novo áudio, novo processamento, vídeo, instalação/download, contratação e implementação: não autorizados.
- REQ-SIN-06, G1/G2/G3: pendentes.
- E4 humano REV2: inalterado.
