# Parecer independente da Fase 3A e instrução para Fase 3B — REQ-SIN-06

**Data:** 14/12/2026  
**Commit revisado:** `d0430f5ec49b8aabbf7509b3ea67246cf3a9ad29`  
**Escopo:** revisão documental do relatório Fase 3A, README e estado do projeto. Não houve reprodução independente do processamento acústico nem audição perceptiva do áudio.

## 1. Veredito

**Fase 3A aceita como evidência exploratória promissora, com ressalvas importantes. Não é validação, não demonstra generalização e não aprova REQ-SIN-06 nem G1/G2/G3.**

O resultado informado para o stem — fim contínuo em 5,617 s, contra referência parcial de Angelo em 5,6 s — é compatível dentro da margem declarada de ±0,15 s. Também recupera, neste evento, a continuação que o CTC B0 encerrava em 4,34 s. Isso justifica investigar a continuidade vocal como sinal auxiliar para o fim do núcleo vocálico.

O relatório também registra limites que não podem ser tratados como detalhes:
- na mixagem, o método não detectou os eventos;
- em “chove → sem → parar”, a continuidade vozeada atravessou limites lexicais;
- o segundo “chuva” não tem referência humana independente;
- a separação Demucs pode alterar ou introduzir artefatos, portanto o stem não é verdade-terreno;
- um único prolongamento com referência parcial não estima precisão, recall, taxa de erro nem desempenho geral.

## 2. Ressalvas de rastreabilidade que impedem reprodução independente

O commit publica o relatório, README e estado, mas não publica os artefatos necessários para auditar a execução:
1. O JSON de critérios congelados é citado por hash, mas não está no commit.
2. O script exato que produziu os resultados não está no commit.
3. Não há log bruto por quadro/evento nem tabela completa dos valores de vozeamento, F0 e RMS usados na decisão.
4. Os hashes de mixagem e stem aparecem truncados no relatório; faltam hashes completos, tamanho, formato, taxa de amostragem, canais e duração.
5. Não está explicitada a conversão completa de índice de quadro para tempo: taxa de amostragem, hop, centralização/padding do pYIN, origem temporal do recorte e qualquer offset do stem.
6. O relatório dá precisão de 1 ms (5,617 s), embora declare hop de 10 ms. A precisão exibida precisa ser explicada; não deve ser confundida com resolução ou exatidão.
7. O piso RMS calculado por percentil do clipe pode ser dominado por silêncio digital no stem. O próprio relatório reconhece que o valor em dB não é comparável entre fontes.
8. A regra de estabilidade de F0 precisa declarar como trata oitavas/harmônicos, saltos de pitch, frames sem vozeamento, falhas do pYIN e possível F0 instrumental.

Essas lacunas não invalidam automaticamente o resultado, mas impedem que este parecer o certifique como reproduzível. O hash de um arquivo não publicado prova apenas a identidade declarada, não permite conferir seu conteúdo.

## 3. Interpretação técnica correta

A medição de 5,617 s deve ser descrita como **último quadro que satisfez a regra operacional de continuidade vozeada no stem**, e não como prova isolada do fim lexical da palavra ou como medição perceptiva independente.

Separar explicitamente:
- continuidade do núcleo vocálico/produção vocal;
- fim fonético e lexical da palavra;
- cauda de reverberação;
- fim da sílaba cantada, que pode não coincidir com o fim da palavra.

A continuidade pode ajudar a recuperar uma vogal sustentada/melisma, mas não pode avançar sozinha sobre a próxima fronteira lexical. A âncora lexical/CTC também não pode ser tratada como verdade absoluta: deve haver estado de conflito e revisão humana quando a continuidade vocal e a evidência lexical discordarem.

A concordância de 17 ms com a referência de Angelo é uma concordância com referência de desenvolvimento conhecida, não uma avaliação cega. Não ajustar parâmetros nem reivindicar tolerância validada com base nesse mesmo evento.

## 4. Próximo passo autorizado — Fase 3B, reprodutibilidade e fronteira lexical

Muse deve executar **somente** as atividades abaixo, no mesmo recorte já autorizado e com os arquivos locais já existentes. Não ampliar corpus nesta fase.

### 4.1 Fechar o pacote de evidências da Fase 3A
Publicar no GitHub, sem publicar áudio protegido:
- `CRITERIOS-CONGELADOS.json` exato, com o SHA-256 informado;
- script exato executado, sem alterações retroativas;
- logs brutos por frame e resumo por evento (CSV/JSON);
- manifesto técnico de mixagem e stem com hashes SHA-256 completos, bytes, duração, sample rate, canais, codec/formato e origem temporal do recorte;
- versão exata de librosa, Python e dependências relevantes já instaladas;
- registro de como os tempos de frame foram convertidos em segundos, incluindo center/padding, hop, sample rate, crop offset e alinhamento temporal mixagem↔stem;
- saída original do CTC B0 e parâmetros usados para a comparação;
- comando exato de execução e status/erros.

Não publicar áudio, stems, letras extensas ou material protegido. Não expor caminhos locais que revelem dados pessoais.

### 4.2 Reprodução congelada
Executar o mesmo script, sem alterar critérios ou parâmetros, sobre os mesmos arquivos locais. Comparar os resultados reproduzidos com os números publicados. Registrar divergências, determinismo, dependência de ordem/estado e eventuais warnings. Se os arquivos originais ou o ambiente exato não estiverem disponíveis, declarar não reproduzível e parar; não substituir por outro áudio/arquivo.

### 4.3 Auditoria da regra de continuidade e do tempo
Documentar e testar, sem otimizar contra a referência:
- conversão quadro→tempo e possível deslocamento por janela centralizada/padding;
- estabilidade de F0 diante de oitava/harmônico, vibrato e saltos;
- comportamento em frames não vozeados e falhas do estimador;
- limiar RMS em stem quase silencioso e sua dependência do piso;
- sensibilidade a lacunas de 120/250 ms já definidas, sem escolher retrospectivamente o melhor resultado;
- distinção entre continuidade de núcleo, fim lexical e cauda/reverb.

Não alterar os parâmetros congelados para “melhorar” o resultado. Qualquer hipótese nova deve ser registrada como nova versão de protocolo, antes de um teste separado.

### 4.4 Teste lexical restrito
No mesmo recorte, avaliar a proposta de limitar a continuidade pela próxima âncora lexical, mantendo os resultados B0 e B1 originais imutáveis. O relatório deve mostrar:
- fim do núcleo vocálico;
- candidato a fim lexical;
- próxima âncora e sua incerteza;
- conflitos e casos em que a âncora CTC parece inadequada;
- nenhuma decisão silenciosa quando mixagem e stem divergirem.

Não alegar que o limite lexical foi validado: os poucos eventos e a referência parcial permitem apenas depuração local.

## 5. Proibições e gates mantidos

- Sem download, instalação, atualização de dependências ou novos modelos.
- Sem novo áudio, novo stem ou ampliação de corpus.
- Sem novo vídeo ou implementação definitiva.
- Sem publicar áudio, stem ou conteúdo protegido.
- Sem substituir a referência humana por Muse/ChatGPT ou por concordância entre modelos.
- Sem alterar E4 humano REV2, G1/G2/G3 ou declarar REQ-SIN-06 aprovado.
- Sem transformar o segundo “chuva” inferido em ground truth.

Se qualquer atividade exigir novo recurso, arquivo, licença ou autorização, parar e solicitar decisão de Angelo.

## 6. Entregáveis e critério de parada

Publicar:
1. pacote de rastreabilidade da Fase 3A;
2. relatório de reprodução exata;
3. auditoria de timebase/F0/RMS;
4. resultado do teste lexical restrito;
5. README e estado atual atualizados, mantendo as ressalvas e gates.

**Critério de aprovação desta etapa:** reprodução rastreável dos resultados publicados, ou declaração explícita e fundamentada de não reprodutibilidade; timebase documentada; falhas e conflitos preservados; nenhuma afirmação além do escopo exploratório. Mesmo que tudo reproduza, o resultado continua sendo evidência local, não validação geral.

**Estado final:** parado para nova revisão independente após a Fase 3B. Não iniciar Fase 4, novo corpus, vídeo ou implementação sem nova instrução explícita de Angelo.
