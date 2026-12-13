# Parecer independente — piloto M001 da Etapa 4

**Data:** 2026-12-13  
**Escopo:** auditoria metodológica do piloto M001, sem avaliar o vídeo como padrão estético definitivo e sem autorizar implementação ou expansão automática do corpus.

## Decisão

**Aprovação condicional do método, com complementação obrigatória antes de iniciar os 150 estudos.**

O piloto demonstra que a Muse compreendeu a estrutura central do protocolo: análise técnica apoiada em evidências, interpretação humana, registro persistente do aprendizado e transferência para ideias originais. A organização em Style Card, Technique Card e Princípio Criativo é adequada e deve ser mantida.

Entretanto, os artefatos que permitiriam conferir independentemente parte importante das afirmações do relatório ainda não estão acessíveis no repositório nem em um Actions Artifact identificável. Portanto, não considero a validação documental concluída.

## Pontos aprovados

1. **Separação entre observação e interpretação.** O relatório combina medições e descrições visuais com leitura de atmosfera e intenção percebida, sem tratar toda interpretação como fato.
2. **Aprendizado persistente.** As três fichas — estilo, técnica e princípio — transformam a referência em conhecimento reutilizável, em vez de apenas resumir o vídeo.
3. **Leitura temporal.** A divisão por segmentos e a atenção a momentos de entrada, transição, pico e saída são úteis para compreender ritmo e composição.
4. **Transferência criativa.** A proposta original da parede brasileira de quadros/fotografias para versos de samba demonstra tentativa de transformar princípios da referência em linguagem própria, sem simplesmente copiar sua aparência.
5. **Honestidade metodológica.** A autoavaliação reconhece que processamento de todos os frames não equivale a inspeção visual humana detalhada de cada frame. Essa distinção deve continuar explícita em todos os estudos.

## Pendências obrigatórias

### 1. Disponibilizar as evidências visuais citadas

O índice menciona hashes para duas folhas de contato, mas não aponta um arquivo baixável, execução do GitHub Actions, ID de artifact ou release que permita obtê-las.

Publicar um GitHub Actions Artifact identificável, contendo pelo menos:
- folha de contato a 1 fps;
- sequência densa da transição da mão, aproximadamente de 13,3 s a 14,3 s;
- README curto com nomes, dimensões e SHA-256 de cada evidência;
- link para a execução do workflow e ID/nome do artifact.

Não incluir o vídeo protegido completo nem áudio de terceiros no repositório. As evidências devem ser apenas as imagens reduzidas e os dados permitidos pelo protocolo.

### 2. Tornar verificável o inventário dos 580 frames

O relatório afirma que todos os 580 frames foram decodificados e medidos. Disponibilizar:
- inventário com índice e timestamp de cada frame;
- dados ou resumo reproduzível das métricas efetivamente calculadas;
- script utilizado, quando existente;
- método e versão das ferramentas;
- distinção entre métricas calculadas automaticamente e observações visuais humanas.

Não é necessário afirmar que cada frame foi inspecionado manualmente em detalhe. É necessário demonstrar o processamento integral e permitir conferir as sequências críticas.

### 3. Registrar as duas passagens completas de visualização

Acrescentar ao relatório ou a um anexo:
- confirmação de uma passagem integral em velocidade normal;
- confirmação da segunda passagem com pausas e inspeção dos momentos relevantes;
- quais momentos foram revistos em detalhe e por quê;
- limitações de acesso ou de observação, se houver.

Não inventar registros retroativos. Se alguma passagem não ocorreu como descrito, realizá-la agora e registrar a data real.

### 4. Demonstrar transferência criativa com combinações

Produzir três propostas curtas e distintas que combinem M001 com outras linguagens visuais, por exemplo:
- cartaz/fanzine + arquivo documental ou fotografia analógica;
- câmera em movimento + tipografia editorial ou colagem de recortes;
- transição por objeto/oclusão + performance corporal, dança ou animação.

Cada proposta deve explicar o princípio extraído de M001, a segunda linguagem, como as duas se transformam na combinação e uma ideia original aplicável a uma música brasileira. Não usar uma referência secundária fictícia: se mencionar outra obra, identificá-la e documentar sua fonte; caso contrário, nomear a linguagem como exploração conceitual.

## Critério para liberar a escala

Após a complementação:
- as evidências precisam estar acessíveis e corresponder aos hashes declarados;
- o inventário deve conter os 580 frames, sem lacunas não explicadas;
- as duas passagens devem estar documentadas com honestidade;
- as três combinações devem demonstrar transferência, não mera repetição de M001.

Se esses itens forem atendidos, o método poderá ser aprovado para os 15 lotes de 10 referências, mantendo a auditoria por etapas e sem reduzir a profundidade nas referências posteriores.

## Limites deste parecer

Este parecer **não**:
- aprova M001 como referência estética superior ou modelo a ser copiado;
- comprova a qualidade visual de evidências que ainda não foram disponibilizadas;
- valida a generalização das métricas para outros vídeos;
- autoriza implementação, experimentos do motor ou início dos 150 estudos;
- substitui a auditoria individual das referências.

**Conclusão:** o piloto está bem estruturado e é promissor. Falta fechar a rastreabilidade das evidências e demonstrar melhor a transferência criativa. A Muse deve executar somente as quatro complementações acima e aguardar nova auditoria.
