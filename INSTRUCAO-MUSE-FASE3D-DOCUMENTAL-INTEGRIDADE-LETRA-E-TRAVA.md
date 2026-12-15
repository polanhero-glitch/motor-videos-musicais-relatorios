# Instrução à Muse — Fase 3D documental: integridade da letra, trava pré-render e preparação de transferência inter-gravação

**Base:** parecer independente do fechamento do segundo teste REQ-SIN-06.  
**Decisão:** autorizada exclusivamente a preparação documental da próxima etapa. Nenhum novo teste acústico foi autorizado.

## 1. Objetivo

Consolidar a lição do segundo teste — letra incompleta com repetição omitida provocou deriva silenciosa — em requisitos operacionais verificáveis. Preparar, sem executar, um único piloto futuro de transferência para uma gravação e voz/artista diferentes. Não confundir o sucesso perceptivo em dois trechos da mesma gravação com generalização.

## 2. Trabalho autorizado agora

### A. Integridade da letra antes do alinhamento

Especificar uma etapa pré-alinhamento que:
- mantenha letra de referência versionada e sua proveniência;
- represente cada repetição cantada como ocorrência distinta;
- compare a sequência esperada com transcrições greedy disponíveis, sem tratá-las como ground truth;
- registre omissões, duplicações, elisões, interjeições, vocalizações, palavras incertas e diferenças entre mixagem/stem;
- permita estado INCONCLUSIVO e revisão humana;
- proíba alinhamento/renderização silenciosa quando a sequência textual não estiver resolvida;
- preserve letra de entrada, versão expandida, diferenças e decisão humana com hashes.

O total de palavras (como 34 versus 45) pode ser um alerta, mas não substitui comparação ordenada por ocorrência. Não assumir que transcrição greedy confirma a letra: pode compartilhar os mesmos erros ou omitir trechos.

### B. Formalizar o score

Definir sem ambiguidade:
- nome e origem do score;
- unidade (token/caractere/palavra/caminho);
- fórmula, sinal, denominador e normalização por comprimento;
- comparabilidade entre mixagem e stem;
- comportamento para tokens repetidos, ausentes, curtos, inválidos ou sem alinhamento;
- regra de limiar e sua calibração exploratória;
- armazenamento de score bruto e normalizado.

Não perpetuar −5 como limiar validado. Tratar como hipótese/alerta histórico até que escala, normalização e comportamento sejam reproduzíveis e justificados.

### C. Pareamento e trava pré-render

Definir pareamento de ocorrência entre mixagem e stem com identificador estável (sequência, texto, índice da repetição e intervalo). Especificar:
- divergência de início e fim;
- limiar histórico de 0,30 s, explicitamente exploratório;
- score ruim em uma ou ambas as fontes;
- fonte ausente ou inválida;
- falha de pareamento;
- bordas/censura;
- conflito local e conflito que se propaga;
- estado de bloqueio, revisão necessária e trilha de resolução.

A trava deve ser fail-closed: dúvida, dado ausente ou conflito não resolvido gera INCONCLUSIVO/BLOQUEADO, nunca aprovação automática. A decisão de curadoria deve ser explícita, com autor, motivo, antes/depois e timestamp. Não apagar a alternativa rejeitada.

### D. Casos de teste documentais

Criar uma matriz de casos, sem executar áudio:
1. letra correta com refrão repetido;
2. repetição omitida;
3. repetição duplicada indevidamente;
4. elisão/contração;
5. vocalização não lexical;
6. backing vocal/voz sobreposta;
7. uma fonte sem evento correspondente;
8. duas ocorrências da mesma palavra próximas;
9. score inválido ou não comparável;
10. divergência >0,30 s;
11. divergência abaixo do limiar mas letra incoerente;
12. início/fim censurado pela borda do recorte.

Para cada caso, especificar entrada sintética/documental, comportamento esperado, estado, log e critério de aprovação. Não gerar áudio sintético nem executar script nesta fase.

### E. Preparar futuro piloto inter-gravação — somente no papel

Desenhar um piloto futuro com **uma gravação diferente e voz/artista diferente**, parâmetros congelados antes do processamento e avaliação auditiva de Angelo como feedback qualitativo, sem chamá-la de ground truth. Definir seleção determinística, condições de elegibilidade, baseline, saídas, conflitos, métricas exploratórias e regra de parada.

Fazer apenas inventário passivo de metadados de candidatos já existentes:
- nome/identificação da gravação e edição;
- origem e caminho/identificador do arquivo, se já constar de manifesto;
- duração, formato e hash somente se esses metadados já estiverem registrados;
- evidência documental de autorização/licença para a gravação exata e o uso privado pretendido;
- existência documentada de stem, sem abrir ou processar o arquivo;
- motivo de elegibilidade ou inelegibilidade.

**Não abrir, ouvir, copiar, mover, extrair, transcodificar, hashear, baixar ou processar novos áudios/stems.** Não presumir que “arquivo local” equivale a autorização. Se não houver candidato com autorização demonstrável para a gravação exata, reportar ausência de candidato elegível e pedir decisão a Angelo. Não contatar titulares, plataformas ou anotadores.

## 3. Protocolo de validação humana maior

Manter como trilha separada o protocolo de validação independente/cega da Fase 3C. Não substituir a validação humana por feedback de Angelo, concordância entre mixagem/stem ou concordância entre modelos. Não recrutar, contratar, pagar, solicitar cotação ou contatar anotadores.

## 4. Proibições nesta fase

Não:
- processar outra música, outra gravação ou outro trecho;
- abrir/escutar áudio ou stem de candidato;
- executar scripts ou modelos;
- gerar vídeo diagnóstico;
- baixar áudio/modelos/dependências ou instalar/atualizar software;
- criar ou ampliar corpus;
- contatar/contratar/pagar anotadores;
- alterar E4 humano REV2;
- implementar o motor ou declarar REQ-SIN-06/G1/G2/G3 aprovados.

## 5. Entregáveis e encerramento

Publicar:
1. parecer/registro de fechamento do segundo teste com ressalvas R1–R5;
2. adendo à especificação com integridade da letra, score, pareamento e trava fail-closed;
3. matriz de casos de teste documentais;
4. protocolo do piloto inter-gravação ainda não autorizado;
5. inventário passivo de candidatos e evidência de autorização, ou declaração explícita de nenhum candidato elegível;
6. README e estado atualizados.

Ao concluir, parar para revisão independente e decisão de Angelo. O próximo teste só poderá ocorrer após autorização explícita da gravação/edição específica e do escopo. Sem essa autorização, não processar.

**Estado:** Fase 3D documental autorizada. Novo processamento, vídeo, validação humana, download/instalação, contato externo e implementação não autorizados. REQ-SIN-06 e G1/G2/G3 permanecem pendentes.
