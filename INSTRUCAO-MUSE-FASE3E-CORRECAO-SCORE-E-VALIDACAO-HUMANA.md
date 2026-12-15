# Instrução à Muse — Fase 3E documental corretiva e preparação da validação independente

Base: parecer independente da Fase 3D, commit 918fbd6.  
Autorização: somente documentação e inspeção de código já versionado. Nenhum áudio será aberto ou processado.

## 1. Corrigir score CTC sem superinterpretar

- Renomear conceitualmente S_path, s_i e S_w como estatísticas internas de compatibilidade do alinhamento condicionado à sequência-alvo.
- Declarar que não são probabilidades calibradas, confiança perceptiva, acurácia nem medida de erro temporal.
- Não usar −5 para aprovar/reprovar ou como gate definitivo. Pode permanecer como alerta histórico exploratório, sem inferência estatística.
- Explicar viés da média de médias: caracteres com quantidades diferentes de frames recebem o mesmo peso; guardar mínimo por caractere como diagnóstico, não como solução de calibração.
- Não afirmar comparabilidade entre recortes, modelos, gravações ou fontes sem estudo próprio.

## 2. Rastrear fórmula até o código ou rebaixar a afirmação

Inspecionar somente arquivos de código já versionados, sem executar script e sem acessar áudio. Registrar:
- commit do código;
- caminho do script e SHA-256, se o hash já puder ser calculado apenas sobre o arquivo de código versionado;
- função/linhas que calculam caminho Viterbi e scores;
- tokenizer/vocabulário e mapeamento de estados;
- atribuição de frames a caracteres, blanks e separadores;
- escopo de agregação (por fonte, ocorrência, palavra, trecho).

Se não houver evidência verificável, escrever que a fórmula é uma reconstrução documental não reproduzida, e corrigir a seção que afirma ser extraída do código executado. Não inferir implementação a partir de descrição ou saída final.

## 3. Resolver normalizações

- Retirar a formulação ambígua “N_chars inclui separadores? registrar os dois”.
- Definir nomes e denominadores inequívocos para todo campo descritivo.
- Armazenar separadamente score bruto, número de frames, duração, número de caracteres-alvo, separadores, blanks e quantidade de estados.
- Não chamar divisão por frames/caracteres de normalização calibrada nem presumir comparabilidade.
- Documentar limitações de score path condicionado a alvos de comprimentos diferentes.

## 4. Corrigir a trava

Criar tabela de precedência e transições:
1. integridade textual não resolvida → bloqueio;
2. pareamento ausente/ambíguo ou fonte inválida → inconclusivo/bloqueio;
3. dados impossíveis ou censura sem decisão → bloqueio/revisão;
4. conflito temporal não resolvido → bloqueio;
5. score → somente triagem/revisão, nunca aprovação ou barreira calibrada;
6. decisão manual → mantém bloqueio original no histórico, registra resolução, autor, motivo e valores antes/depois.

Renomear estado final para LIBERADO_PARA_RENDER_DIAGNOSTICO (ou equivalente), explicitando que significa apenas que bloqueios operacionais foram resolvidos para produzir um diagnóstico privado. Não equivale a sincronização validada, precisão, qualidade aprovada ou gate REQ-SIN-06. Nenhum render novo está autorizado nesta fase.

## 5. Preparar validação humana independente/cega no papel

Desenvolver plano sem contato externo:
- população-alvo e unidades independentes (gravações, artistas/vozes, trechos, eventos);
- estratificação de casos comuns e difíceis (ataque fraco, melisma, vibrato, elisão, respiração, backing/overlap, mascaramento, reverberação, rubato);
- número proposto de gravações/trechos/anotadores, justificativa de precisão/poder ou rótulo exploratório caso não haja base estatística;
- anotação separada de início consonantal, início de núcleo vocálico, continuidade/melisma, fim lexical e cauda de reverberação;
- ponto anotado, intervalo plausível, confiança e rótulo ambíguo/censurado;
- treinamento/calibração de anotadores em material de desenvolvimento, congelamento do manual e conjunto reservado;
- adjudicação sem apagar anotações originais;
- confiabilidade interanotador por tipo de fronteira e distribuição de desacordos;
- métricas ponto-a-ponto e distância ao intervalo plausível, mediana/P90/P95 com N, proporção dentro de tolerâncias ainda não aprovadas, cobertura, ambiguidade e tempo de anotação;
- cegamento dos anotadores quanto às saídas do motor e, quando possível, cegamento do adjudicador;
- critérios de parada e casos em que a referência humana não é consensual.

Não declarar tolerâncias ±100 ms/±80 ms aprovadas; podem constar apenas como candidatas para discussão.

## 6. Inventário e autorização

Manter a conclusão de Fase 3D: nenhum candidato local com autorização documentada para gravação/edição exata. Não selecionar outra faixa nem inferir autorização a partir de arquivo local. A autorização privada de “Chove Chuva” não se estende a outras faixas ou edições.

Na conclusão, apresentar a Angelo o caminho futuro: indicar material próprio/licenciado ou autorizar explicitamente uma gravação/edição específica dentro de escopo definido, respeitando origem e restrições; decisão separada sobre eventual contato/contratação de anotadores e limite de custo. Não contatar ninguém, pedir cotações ou contratar.

## 7. Proibições e entrega

Não abrir/ouvir/processar novo áudio/stem; não executar scripts; não gerar vídeo; não baixar/instalar; não gerar stem; não ampliar corpus; não contatar titulares, plataformas ou anotadores; não solicitar cotações; não contratar/pagar; não implementar; não alterar E4 humano REV2; não declarar REQ-SIN-06/G1/G2/G3 aprovados.

Publicar adendo corretivo, protocolo de validação humana, README e estado. Ao concluir, parar para revisão independente e Angelo. Se a rastreabilidade do código não puder ser comprovada, registrar a limitação sem reconstrução especulativa.

Estado: Fase 3E documental corretiva autorizada. Nenhum novo teste acústico ou vídeo autorizado.
