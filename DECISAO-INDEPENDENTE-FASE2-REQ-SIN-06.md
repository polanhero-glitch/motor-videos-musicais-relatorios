# Decisão independente — Fase 2 do comparativo REQ-SIN-06

**Data:** 14/12/2026  
**Base revisada:** Fase 1, commit `908345362d935b43e1850fcab0e23673f224e711`.  
**Decisão:** aprovar a seleção de um único candidato CTC em português para avaliação técnica; **não autorizar ainda instalação, download de pesos ou execução da Fase 2**. A autorização depende de aprovação explícita de Angelo.

## 1. Veredito sobre a Fase 1

A Fase 1 está aceita como diagnóstico exploratório, não como validação de método.

- Faster-whisper atrasou os dois primeiros inícios humanos em +1,74 s/+1,34 s na mixagem e +1,60 s/+1,30 s no stem. Isso reforça que timestamps de transcrição não podem ser tratados como relógio final.
- A separação Demucs não corrigiu o atraso principal. O stem é uma visão auxiliar, não substituto da mixagem original.
- Os onsets calculados ficaram próximos dos quatro inícios humanos conhecidos. Porém, o relatório seleciona retrospectivamente o onset mais próximo de cada tempo humano. Isso usa a resposta para escolher o candidato e não demonstra que um algoritmo conseguiria selecionar o ataque correto sem conhecer a referência. O achado é: existem transientes candidatos próximos no sinal; não é: onset já detecta ataques vocais com erro de 17–56 ms.
- 113 onsets na mixagem e 53 no stem não provam que os 60 removidos eram espúrios; é preciso rotular candidatos verdadeiros/falsos em avaliação cega e medir recall/precision.
- N=4, referência conhecida e apenas palavras, sem avaliação de fronteiras silábicas, fim de palavra, melisma ou casos difíceis. Nenhum vencedor, percentil ou acurácia geral pode ser declarado.

## 2. Candidato escolhido

Selecionar para avaliação **`jonatasgrosman/wav2vec2-large-xlsr-53-portuguese`**, modelo Wav2Vec2ForCTC para português. O cartão do modelo declara licença Apache-2.0 e descreve fine-tuning em Common Voice 6.1; a documentação recomenda áudio a 16 kHz. Fontes consultadas:
- https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-portuguese
- https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-portuguese/tree/main

**Correção de identidade:** o relatório Fase 1 menciona o nome `jonatasgrosman/wav2vec2-large-xlsr-53-portuguese`, mas aponta como fonte um repositório diferente (`AxonPod/voxalign-xlsr-53-portuguese`). Não tratar esses IDs como intercambiáveis. Para esta decisão, o candidato é exclusivamente o ID canônico acima; Muse deve corrigir a referência documental e registrar o commit/revisão exata do modelo antes de qualquer download.

A licença Apache-2.0 declarada pelo repositório do modelo é uma condição favorável, não uma auditoria jurídica completa de todos os componentes e dados de treinamento. Registrar separadamente licença do código de alinhamento, dependências, pesos, tokenizer/processor e eventuais modelos de linguagem. Não incorporar componente de licença NC.

## 3. Limite técnico: modelo CTC não é alinhador pronto

O modelo escolhido é um reconhecedor acústico CTC treinado para fala em português. Não é, por si só, um sistema de forced alignment validado para canto, nem fornece automaticamente fronteiras de sílaba cantada.

A Fase 2 precisará implementar ou usar uma rotina explícita de alinhamento forçado CTC (por exemplo, Viterbi sobre a sequência de tokens da letra conhecida), com:
- normalização e tokenização compatíveis com o vocabulário do checkpoint;
- tratamento explícito de repetição de tokens, blank, espaços e pontuação;
- conversão correta de frames/logits para tempo do áudio, respeitando stride, padding e recortes;
- detecção de tokens sem caminho/alinhamento impossível;
- score/confiança e sinalização de trechos ambíguos, sem confiança artificial;
- mapeamento fonema→sílaba→palavra com pronúncia PT-BR revisada; não repartir duração proporcionalmente e chamar isso de alinhamento;
- avaliação separada de mixagem original e stem vocal, sem privilegiar o stem por suposição.

Se a rotina CTC não produzir alinhamentos fonéticos defensáveis em canto, registrar falha/inconclusivo. Não improvisar fronteiras.

## 4. Pré-condições antes da execução

Antes de pedir autorização a Angelo, Muse deve apresentar uma ficha fechada com:
1. ID e revisão imutável do modelo, hashes dos arquivos e tamanho real total do download. A página do repositório lista vários artefatos e o tamanho agregado é multi-GB; não repetir estimativa de “centenas de MB” sem inventário.
2. Licenças separadas de modelo, código de alinhamento, processor/tokenizer, dependências e eventuais dicionários; fonte de cada licença.
3. Plano de instalação em ambiente virtual isolado e descartável, comandos exatos, versões fixadas, espaço em disco, RAM/CPU estimados e plano de rollback.
4. Demonstração mínima de que o checkpoint e a rotina CTC produzem logits e um alinhamento de texto conhecido em áudio de teste autorizado; não usar o áudio protegido de Angelo para depurar instalação antes da aprovação.
5. Proposta de referência de avaliação ampliada, independente e congelada, incluindo palavra e sílaba cantada, e protocolo de anotação/adjudicação.
6. Tolerâncias pré-aprovadas por Angelo antes de avaliar. Não definir ou ajustar tolerância depois de ver os erros.

## 5. Desenho mínimo da Fase 2, após autorização

- Primeiro testar somente a mixagem original. Rodar o mesmo alinhador no stem apenas como condição comparativa secundária.
- Comparar alinhamento CTC sozinho versus CTC + refinamento acústico restrito. O refinamento deve operar por regra pré-registrada, sem consultar tempos humanos nem escolher retrospectivamente o pico mais próximo da resposta.
- Preservar todos os candidatos, incluindo falsos positivos; medir precision, recall e erro temporal. Não selecionar apenas o candidato que coincide com a referência.
- Medir palavra e sílaba separadamente; início e fim separadamente; erro assinado/absoluto, mediana, P90/P95 com N, cobertura, omissões, duplicações e taxa fora da tolerância.
- Estratificar entrada pós-instrumental, consoantes fracas, vogais iniciais, repetição de frase, melisma, elisão, backing vocals/sobreposição, respiração e reverb.
- A revisão humana permanece referência operacional e override versionado. O alinhador não pode apagar ou substituir correção humana.
- Com N pequeno, relatar cada evento e chamar percentis de descritivos. Não proclamar desempenho geral.

## 6. Autorização e próximos passos

**Autorizado agora:**
- corrigir documentação e ID do modelo;
- concluir inventário de licenças, hashes, tamanho e dependências;
- desenhar protocolo de referência ampliada e pré-registro;
- preparar ambiente/roteiro de instalação em papel, sem executar instalação ou download.

**Não autorizado sem aprovação explícita de Angelo:**
- baixar pesos ou dependências novas;
- instalar pacotes, alterar ambientes existentes ou iniciar execução Fase 2;
- usar novos áudios/corpus fora do escopo autorizado;
- implementar o motor definitivo;
- gerar outra versão do vídeo;
- alterar E4 humano REV2 ou declarar G1/G2/G3 aprovados.

A seleção do candidato é uma decisão de pesquisa, não uma aprovação de arquitetura nem evidência de que ele funciona em canto. A próxima versão do vídeo permanece bloqueada até haver referência suficiente, comparativo revisado e aprovação explícita de Angelo.
