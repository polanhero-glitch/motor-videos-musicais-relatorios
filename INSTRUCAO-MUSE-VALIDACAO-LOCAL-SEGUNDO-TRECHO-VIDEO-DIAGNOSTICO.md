# Instrução à Muse — validação local exploratória em novo trecho e vídeo diagnóstico v3 — REQ-SIN-06

**Decisão:** Angelo delegou à equipe a escolha do próximo passo e aprovou a proposta de testar primeiro outro trecho já local, sem custo com anotadores, produzir um vídeo diagnóstico e avaliá-lo por escuta. Esta instrução formaliza uma autorização experimental **estreita e única**, sem abrir validação maior.

## 1. Objetivo e interpretação do teste

Verificar se o fluxo exploratório que produziu a v2 transfere-se para um segundo trecho não sobreposto da **mesma gravação/edição de “Chove Chuva” já autorizada para o projeto privado**, usando apenas arquivos e ferramentas que já estejam localmente disponíveis.

Este teste avalia transferência dentro da mesma gravação, não generalização para outras músicas, artistas, gravações, gêneros ou vozes. O julgamento auditivo de Angelo será evidência qualitativa de utilidade/percepção, não ground truth temporal independente nem validação de REQ-SIN-06.

## 2. Gate de identidade, escopo e autorização

Antes de qualquer processamento, fazer inventário somente dos arquivos já locais e registrar:
- identificação exata da gravação/edição e origem do arquivo;
- hash SHA-256, duração, taxa de amostragem, canais e formato;
- confirmação de que é o mesmo material/edição coberto pela autorização privada já registrada;
- arquivos auxiliares já existentes (por exemplo, stem), com hashes e proveniência;
- segmento da v2 anterior e candidatos a novo segmento.

**Só está autorizado outro trecho da mesma gravação/edição de Chove Chuva já coberta pelo escopo privado anterior.** Se o único material disponível for outra gravação, outra edição, outra música, arquivo de origem incerta, ou se a correspondência com a autorização não puder ser demonstrada, parar e pedir confirmação a Angelo. Não inferir que “já local” significa licenciado/autorizado.

Não baixar, copiar de serviços, contornar DRM, obter nova fonte, transcodificar para distribuição, compartilhar ou publicar áudio/vídeo protegido. O artefato diagnóstico permanece local/privado e não deve ser incluído no GitHub nem em releases públicos.

## 3. Seleção do segundo trecho

- Escolher um trecho vocal contínuo, não sobreposto ao intervalo usado na v2 e suficientemente distante para não reutilizar os mesmos eventos.
- Selecionar de forma determinística e registrar a regra e os limites temporais **antes de executar o alinhamento**. Preferir o próximo trecho cronológico elegível da mesma gravação, em vez de escolher retrospectivamente o trecho que pareça mais fácil.
- Registrar duração, conteúdo lexical apenas como referência interna e características difíceis esperadas (ataques fracos, melisma, ligação, vibrato, mascaramento, reverberação).
- Se não houver outro trecho elegível dentro do material já autorizado, parar. Não ampliar a gravação nem escolher outra faixa por conta própria.

O segundo trecho é uma amostra de transferência intra-gravação; não o chamar de conjunto independente de músicas.

## 4. Protocolo congelado antes de executar

Antes de analisar o segundo trecho, publicar ou registrar em arquivo local versionado no pacote interno:
- hash do áudio e do stem existente, se houver;
- limites exatos do trecho;
- versão exata do script e hashes;
- parâmetros, janelas, hop, timebase, padding e conversões quadro→tempo;
- método CTC, modelo/tokenizer/revisão já instalados, se usados;
- critérios de início/fim e estados de incerteza/conflito/censura;
- decisões que serão manuais e decisões automáticas;
- formato de comparação e critérios qualitativos que Angelo usará.

Usar o mesmo fluxo e os mesmos parâmetros da v2 como baseline, sem otimizar parâmetros olhando o novo trecho. Se a v2 exigir adaptação indispensável, registrar como mudança exploratória separada, justificar antes da execução e preservar a saída baseline. Não chamar ajuste posterior de validação cega.

A regra de lacunas 120–250 ms identificada na revisão da Fase 3C deve ser tratada como pendência metodológica: não inventar silenciosamente uma regra nova. Se o script precisar decidir nessa faixa, sinalizar estado inconclusivo/conflito e encaminhar para curadoria manual, sem usar o resultado como medida automática aprovada.

## 5. Execução autorizada

Está autorizado, somente para este segundo trecho:
- executar scripts existentes com dependências já instaladas;
- usar os arquivos locais já autorizados;
- gerar uma única versão de vídeo diagnóstico privado, sem distribuição;
- comparar a saída experimental com a referência/versão anterior somente onde a comparação for válida;
- registrar logs, hashes, parâmetros, tempos, falhas, conflitos e intervenções manuais.

Não está autorizado:
- instalar ou atualizar dependências, baixar modelos/pesos, baixar áudio ou stem;
- gerar novo stem ou obter nova gravação;
- ampliar o corpus ou processar outros trechos após este;
- criar automação definitiva, alterar arquitetura ou declarar método validado;
- publicar áudio/vídeo protegido, inclusive como artefato público de GitHub;
- produzir uma sequência ilimitada de versões. **É um único vídeo diagnóstico nesta rodada.**

Se houver falha técnica, falta de arquivo, divergência não resolvida ou requisito que obrigue download/instalação, parar e reportar; não contornar o limite.

## 6. Comparabilidade e apresentação a Angelo

- Preservar a saída baseline sem correção manual e a saída assistida/curada, com histórico separado.
- Marcar claramente cada fronteira como automática, candidata acústica, curadoria manual ou inconclusiva.
- Não deslocar globalmente o trecho para fazê-lo “parecer certo”.
- Manter tipografia, escala, taxa de quadros e apresentação comparáveis à v2, para que a avaliação se concentre na sincronização.
- Não apresentar timestamps arredondados como precisão real; informar grade temporal, tamanho das janelas e incerteza.
- Apresentar a Angelo o vídeo diagnóstico e um resumo curto das intervenções manuais e pontos de incerteza. Não induzir a resposta com afirmações como “agora está perfeito”.

Angelo avaliará de ouvido a percepção de entrada vocal, ataques/sílabas, vogais prolongadas, limites de palavra e antecipação/atraso. Registrar literalmente o feedback, inclusive críticas, sem converter “gostei/não gostei” em erro temporal numérico.

## 7. Relatório obrigatório após o teste

Publicar no GitHub apenas documentação e metadados não protegidos:
1. identificação e hash do arquivo autorizado, sem anexar áudio/vídeo;
2. regra de seleção e limites do segundo trecho;
3. ambiente, versões, parâmetros e hashes dos scripts;
4. saída baseline e assistida, com tabela por evento e origem de cada tempo;
5. intervenções manuais, conflitos, inconclusivos e censuras;
6. comparação qualitativa com v2, sem alegar generalização;
7. feedback literal de Angelo;
8. falhas, limitações e decisão recomendada para próxima etapa.

Não publicar o vídeo diagnóstico, o áudio, letras extensas ou qualquer material protegido. Não incluir dados pessoais desnecessários.

## 8. Gate após a avaliação

Após entregar o único vídeo diagnóstico e o relatório, **parar e aguardar a avaliação de Angelo**. Não produzir v4, não selecionar terceiro trecho, não iniciar validação humana maior, não contratar anotadores e não implementar.

Se Angelo considerar o resultado satisfatório, a próxima proposta será desenhar uma validação mais ampla com escopo e critérios previamente aprovados. Se ainda houver problemas, fazer diagnóstico localizado com base no feedback; não ajustar parâmetros aleatoriamente.

## 9. Limites de conclusão

O sucesso deste teste pode sustentar apenas a afirmação: “o fluxo exploratório foi aplicado a um segundo trecho local da mesma gravação e avaliado qualitativamente por Angelo”.

Não demonstra:
- acurácia contra referência humana independente;
- detecção automática correta de ataques ou sílabas;
- generalização entre músicas/artistas/gêneros;
- precisão ±100 ms/±80 ms;
- aprovação de REQ-SIN-06, G1, G2 ou G3;
- autorização para implementação definitiva.

**Decisão:** autorizado um único teste local, intra-gravação, sem custo, com ferramentas e arquivos já disponíveis, seguido de um vídeo diagnóstico privado. Ao entregar, parar para avaliação de Angelo.
