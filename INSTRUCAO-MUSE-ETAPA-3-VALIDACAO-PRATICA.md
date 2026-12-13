# Instrução à Muse — Etapa 3: validação prática integrada (vertical slice)

**Autorização:** iniciar a próxima etapa de validação prática e prototipagem controlada do motor de criação e renderização de vídeos musicais.

**Escopo:** construir e executar uma prova vertical integrada, pequena mas real, que demonstre um trecho audiovisual completo. Isto NÃO é autorização para implementar o motor inteiro, congelar a arquitetura definitiva ou avançar diretamente para uma produção de 40+ segundos.

## 1. Estado de entrada e decisões preservadas

- A etapa documental de levantamento e matriz de riscos está encerrada.
- No Experimento 2, as provas A (shaping integral do run e rasterização por glyph ID) e C (contrato de erro via wrapper) foram aprovadas no escopo descrito nos pareceres anteriores.
- A transferência do pacote binário foi concluída por GitHub Actions Artifact; o ZIP interno teve tamanho de 7.014.081 bytes e SHA-256 `82c0cbeddcc69b6bd26d2b0543b0ca5ffff89c96f7725376303ae152f9e1f527`.
- A evidência B foi disponibilizada para inspeção. Não declarar que isso prova um motor completo: a sincronização musical anterior usava onsets simulados e os efeitos avançados ainda não foram integrados numa cena final.
- Preferências confirmadas: `vm_first`, prioridade `flexibility`, liberdade visual `open`, formato inicial 1080×1920 a 30 fps. GPU pode ser usada se necessária, mas a VM sem GPU é o primeiro ambiente de referência.
- O objetivo continua sendo liberdade criativa elevada, não um editor limitado a presets.

## 2. Primeira entrega: plano operacional curto

Antes de codificar, publique um plano objetivo (não outro estudo amplo) contendo:
1. A cena vertical que será construída, com storyboard temporal e lista de camadas.
2. Quais componentes existentes do Experimento 2 serão reutilizados literalmente e quais precisam de adaptação.
3. A tecnologia mínima escolhida para cada função (shaping/rasterização tipográfica, timeline, composição, mídia, efeitos e codificação), com justificativa baseada no ambiente real.
4. Comandos reproduzíveis para preparar, executar, testar e renderizar.
5. Critérios quantitativos de aprovação/reprovação e limites conhecidos.
6. Lista de dependências e licenças verificadas. Não instalar bibliotecas ou baixar assets sem registrar versões, origem e licença.

Não reabrir comparações teóricas já encerradas, salvo se um teste concreto revelar bloqueio.

## 3. Prova vertical integrada obrigatória

Construir uma cena original de **8 a 12 segundos**, 1080×1920, 30 fps, renderizada offline em arquivo MP4. A cena deve ser curta para permitir iteração, mas visualmente representativa do destino final.

A composição deve conter, no mínimo:

- Uma frase em português com acentos, cedilha e pontuação, usando shaping de run completo.
- Animação tipográfica em pelo menos duas granularidades distintas (por exemplo, palavra e cluster/glifo), sem reshaping ingênuo de substrings.
- Pelo menos uma fonte variável com eixo animado, sem reflow acidental ou mudança de layout não intencional.
- Uma camada de foto ou vídeo real/licenciado, com recorte ou máscara.
- Texto ou elemento gráfico com textura/vídeo preenchendo a forma tipográfica, ou uma alternativa tecnicamente equivalente claramente demonstrada.
- Pelo menos dois efeitos combinados na mesma composição (por exemplo, blur + displacement, sombra + perspectiva, máscara + blend), mantendo controles independentes.
- Uma transição entre dois estados visuais e uma timeline determinística.
- Áudio com um trecho musical/vocal de uso autorizado ou uma fonte pública/licenciada identificada. Não usar gravação comercial sem autorização. Se não houver áudio adequado disponível, documentar o bloqueio e usar uma fonte legalmente utilizável; não apresentar onset sintético como sincronização musical real.

A cena não precisa conter todos os efeitos imagináveis. Deve, porém, demonstrar que o sistema combina camadas e efeitos de forma composável, sem depender de um preset fechado.

## 4. Sincronização musical — teste real, não simulado

Se houver áudio legalmente utilizável:
- Detectar e registrar onsets/segmentos relevantes com timestamps.
- Criar ao menos três eventos de animação ligados a timestamps reais do áudio.
- Registrar a origem dos timestamps, método de detecção e possibilidade de ajuste manual.
- Renderizar e revisar o resultado audiovisual, incluindo sincronismo perceptível.
- Distinguir onset instrumental, início de palavra cantada e limite silábico. Não inferir sílabas cantadas apenas por energia acústica.
- Permitir override manual dos eventos; a automação não pode ser a única forma de sincronizar.

Se o áudio utilizado não tiver voz, declarar que o teste valida batida/onset instrumental, não sincronização silábica vocal.

## 5. Testes e métricas obrigatórios

Registrar pelo menos:
- Duração do render, FPS médio e tempo por frame.
- Pico de RAM, uso de CPU e espaço temporário.
- Resolução, FPS, codec, bitrate e duração do arquivo final.
- Reprodutibilidade: renderizar novamente e comparar hashes ou diferenças de frames, explicando qualquer não determinismo.
- Teste de seek/render fora de ordem em timestamps selecionados, se a arquitetura alegar render determinístico.
- Comparação de repouso tipográfico com o controle estático, incluindo pixels/diferenças e inspeção visual.
- Verificação de clipping, margens, legibilidade, acentos, kerning, ligaduras e estabilidade de layout.
- Logs completos e códigos de saída: falha deve falhar explicitamente; nunca retornar sucesso com arquivo parcial ou inválido.

Não inventar metas de desempenho antes da primeira medição. Medir primeiro, depois propor metas justificadas.

## 6. Entregáveis no GitHub

Criar pasta própria, sem sobrescrever documentos ou evidências anteriores:

`etapa-3-validacao-pratica/`

Publicar:
- `PLANO-ETAPA-3.md`
- `RELATORIO-VERTICAL-SLICE.md`
- `README.md` com instruções exatas de reprodução.
- Código-fonte do protótipo e arquivos de configuração.
- Logs, métricas brutas e manifests de assets.
- Imagens de frames-chave e vídeo MP4 final (preferencialmente como GitHub Actions Artifact/Release se o tamanho não for adequado ao Git).
- SHA-256 de todos os artefatos e versões das ferramentas.
- Uma tabela requisito → evidência → resultado → limitação.

Os artefatos devem ser realmente executáveis e verificáveis por terceiros. Não publicar apenas capturas ou descrições como substituto do código e do vídeo.

## 7. Limites de autorização

- Está autorizado construir e executar o protótipo vertical e os auxiliares estritamente necessários.
- **Não** está autorizado implementar o motor completo, migrar para produção, apagar ou reescrever os experimentos anteriores, ou declarar arquitetura definitiva.
- Não avançar para uma bateria extensa de novos experimentos independentes (antigos Experimentos 3–5) antes de entregar e avaliar esta prova integrada.
- Não gastar a etapa em mais uma matriz documental. Se houver bloqueio, demonstrar com teste mínimo reproduzível e propor a alternativa.
- Não pedir ao usuário para copiar e colar arquivos ou fazer transferências manuais; centralizar entregas no GitHub.
- Ao concluir, parar e aguardar revisão independente.

## 8. Critério de conclusão

A etapa só pode ser marcada como concluída quando houver:
1. Código executável no repositório.
2. Vídeo MP4 real da cena vertical.
3. Logs e métricas reproduzíveis.
4. Evidências visuais e hashes.
5. Relatório que separe claramente aprovado, reprovado, não testado e limitado.
6. Lista curta das decisões técnicas que a prova permite tomar e dos bloqueios que ainda impedem produção de vídeos longos.

**Prioridade:** demonstrar uma cena audiovisual integrada que se aproxime do tipo de edit musical que queremos produzir. Não otimizar prematuramente; não reduzir a liberdade visual para facilitar a demonstração.
