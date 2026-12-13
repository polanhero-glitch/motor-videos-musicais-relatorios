# Parecer independente — Etapa 3 / vertical slice

Data: 2026-12-13  
Revisor: ChatGPT  
Escopo desta revisão: auditoria documental e de código-fonte publicado. **O MP4 e os PNGs finais ainda não foram disponibilizados como binários no GitHub nesta revisão; portanto, não houve inspeção visual direta do vídeo.** Este parecer não atribui aprovação estética nem valida a aparência quadro a quadro.

## 1. Veredito

**APROVADO COM RESSALVAS como prova técnica integrada de renderização offline e como base para a próxima iteração. NÃO aprovado como motor pronto para produção nem como demonstração visual final.**

A Etapa 3 cumpriu a finalidade principal da vertical slice: conectou shaping tipográfico por glyph ID, fontes variáveis, composição em camadas, efeitos, timeline determinística, áudio, detecção de onsets e codificação MP4 em um fluxo integrado de 10 segundos.

A prova justifica continuar o desenvolvimento. Não justifica congelar arquitetura, declarar resolvidos os requisitos de mídia fotográfica/recorte, voz/sílaba, desempenho para vídeos longos ou qualidade visual final.

## 2. O que foi confirmado nos arquivos publicados

Foram lidos o plano prévio, relatório, README, código C/Python, configurações, dados JSON, logs, métricas, framemd5 e manifesto SHA-256.

- Cena configurada para 1080×1920, 30 fps, 10 s e 300 frames.
- Shaping do run completo via HarfBuzz e rasterização de glyph IDs via FreeType; o código não usa Pillow `ImageDraw.text` para redesenhar substrings.
- O contador registrado aponta seis chamadas de shaping durante o render principal, uma por run.
- Animação por palavra e cluster; fonte variável com coordenadas repassadas ao helper; origens do layout congeladas.
- Renderização por função temporal `render_frame(t)`, com frames calculados por timestamp, e verificação de seek fora de ordem.
- Quatro controles de efeitos são desligados individualmente e comparados por diferenças de pixels.
- Áudio instrumental sintetizado pela própria etapa; onsets detectados a partir do WAV final; seis eventos de animação ligados aos tempos detectados.
- O relatório declara 300/300 hashes idênticos na segunda passagem, 10/10 seeks iguais e diff zero na máscara alfa de repouso.
- ffprobe reporta H.264, AAC, 1080×1920, 30 fps, 300 frames e 10 s.
- Métricas reportadas: 135,121 s para render+encode, 2,441 fps médio de render, 409,6 ms/frame, pico de RAM de 282,6 MB no processo e 581,4 MB para filhos.

Os dados publicados são internamente coerentes em boa parte e os logs registram saída sem falhas. Isso é uma auditoria de consistência do material publicado, não uma repetição independente do render na VM original.

## 3. Ressalvas e problemas que precisam ser corrigidos

### 3.1 Binários ausentes — bloqueio para revisão visual

A árvore Git atual contém os documentos, fontes, dados, logs e métricas, mas não contém os diretórios/arquivos binários finais `video/etapa3_vertical_slice.mp4`, `frames/*.png` e `audio/trilha.wav`. O próprio README e relatório dizem que esses arquivos permanecem locais.

O único Actions Artifact atualmente listado no repositório é `evidencias-binarias-experimento-2`, do workflow antigo do Experimento 2. Não encontrei Artifact da Etapa 3.

**Ação:** publicar MP4, cinco PNGs-chave e WAV (ou, no mínimo, MP4 + PNGs) em GitHub Actions Artifact. O workflow deve obter os arquivos da origem real, registrar tamanho e SHA-256 antes do upload e falhar se algum estiver ausente. Não basta publicar uma proposta comentada de YAML. Ao publicar, registrar run ID, artifact ID, nomes, tamanhos e hashes.

### 3.2 Reprodutibilidade do repositório ainda não está demonstrada

O código aponta para fontes em caminhos absolutos sob `/home/hatch/workspace/mpb-projeto/...`. O README manda executar em `~/workspace/motor-validacao/etapa-3`, enquanto o log de render aponta para `/home/hatch/workspace/motor-validacao/etapa-3`.

Esses caminhos podem existir na máquina da Muse, mas não estão incluídos no repositório e não são portáveis. O SHA256SUMS lista `audio/trilha.wav`, PNGs, MP4 e binário compilado, embora eles não estejam na árvore Git publicada.

**Ação:** parametrizar a raiz das fontes por configuração/variável de ambiente; documentar exatamente como obter as fontes licenciadas; preferir caminhos relativos ao projeto e verificar os hashes antes do render. README deve funcionar a partir de um clone limpo, ou declarar explicitamente quais assets externos precisam ser montados. Distinguir manifest local de arquivos efetivamente publicados.

### 3.3 Métrica de onset mede uma tarefa controlada

O erro médio de 12,2 ms e máximo de 25 ms é calculado contra eventos plantados na trilha sintética que a própria etapa gerou. Isso é útil para verificar que o detector localiza transientes conhecidos em uma fonte controlada, mas não mede precisão geral de beat tracking em música real.

A seleção de seis eventos também usa alvos temporais escolhidos no storyboard e procura o onset mais próximo. Isso valida a ligação técnica entre detector e timeline, não a capacidade de interpretar intenção musical ou início de palavras cantadas.

**Ação futura:** preservar este teste sintético como teste unitário e adicionar áudio real/licenciado com avaliação anotada manualmente. Separar métricas de onset detection, alinhamento de batida e sincronização vocal/silábica.

### 3.4 Layout congelado em fonte variável é uma decisão, não uma solução universal

O relatório mostra que os avanços teóricos mudam bastante entre pesos, enquanto as origens são mantidas congeladas. Isso evita reflow, mas pode gerar sobreposição, espaçamento visual irregular ou alterações de forma que precisam ser julgadas visualmente.

**Ação:** no próximo teste tipográfico, medir colisões/overlap e legibilidade em peso mínimo, intermediário e máximo; comparar pelo menos duas políticas: layout congelado e relayout controlado. Não presumir que congelar origens será sempre o comportamento desejado.

### 3.5 Performance

2,44 fps equivale a aproximadamente 13,5 vezes o tempo real. A extrapolação linear para 40 s é cerca de 9 minutos e para 60 s cerca de 13,5 minutos, sem contar variações de complexidade. É aceitável para a prova CPU, mas não deve ser tratado como desempenho final.

**Ação:** antes de otimizações grandes, perfilar por passe/camada e medir custo de shaping, raster glyph, textura, máscaras, blur, displacement, blend e encode. Priorizar cache de camadas estáticas, regiões de interesse e texturas em resolução apropriada. Manter uma referência de qualidade para detectar regressões.

## 4. Limites de validade

| Área | Parecer |
|---|---|
| Pipeline tipográfico glyph-ID integrado | Aprovado no escopo demonstrado pelo código/logs |
| Fonte variável e layout fixo | Aprovado como mecanismo experimental; qualidade visual pendente |
| Timeline determinística / seek | Aprovado nos testes registrados; falta repetição independente |
| Áudio/onsets instrumentais sintéticos | Aprovado como teste controlado, não como validação musical geral |
| Composição e efeitos | Implementados no código; inspeção visual direta pendente |
| Foto/vídeo real e recorte fotográfico | Não testado |
| Voz, palavra cantada e sílaba | Não testado |
| Vídeos de 40–60 s | Não testado |
| Preview em tempo real / GPU | Não testado |
| Portabilidade a clone limpo | Não demonstrada |
| Qualidade estética final | Não avaliada; binários ausentes |

## 5. Próxima etapa autorizada: fechar a evidência e atacar duas lacunas

A vertical slice está aprovada como base. A Muse pode avançar para uma **Etapa 3B curta**, com apenas estas entregas:

1. **Publicação verificável:** disponibilizar o MP4 e frames-chave via Actions Artifact, resolver caminhos absolutos e garantir instruções de reprodução a partir de clone limpo. Parar para inspeção independente do vídeo.
2. **Prova de mídia fotográfica real:** criar uma cena curta usando uma fotografia/vídeo com licença explícita, com máscara/recorte real aplicado ao sujeito/objeto e composição com texto em primeiro/segundo plano. Registrar origem, licença, técnica de máscara, limites e frames antes/depois. Não usar rosto ou imagem sem direitos/consentimento apropriados.
3. **Perfil de desempenho:** instrumentar o tempo por passe e testar ao menos uma otimização de ROI/cache, comparando imagem/hash ou diferença visual contra a versão-base.

Não iniciar ainda uma bateria ampla de testes de voz/sílaba nem os antigos Experimentos 3–5. Primeiro precisamos assistir ao resultado real e provar uma camada de mídia fotográfica, porque essas são as duas maiores lacunas da vertical slice.

## 6. Decisão

**A Etapa 3 está aprovada como prova técnica integrada, com a revisão visual ainda pendente da publicação dos binários.** A Muse pode iniciar somente a Etapa 3B descrita acima. Não está autorizada a declarar o motor pronto, congelar arquitetura ou saltar para produção longa.

O próximo checkpoint é: artifact baixável + inspeção do MP4/frames + uma prova real de recorte fotográfico + perfil por passe. Depois disso será possível decidir com mais segurança o caminho para áudio vocal, vídeos longos e expansão dos efeitos.
