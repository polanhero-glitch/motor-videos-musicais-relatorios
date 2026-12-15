# Parecer independente da Fase 2 e instrução do próximo passo — REQ-SIN-06

**Data de referência:** 14/12/2026 (horário local informado no projeto)  
**Commit revisado:** `b1e042c41260d4ade3f66a94914b483054c3dad6`  
**Relatório:** `RELATORIO-FASE2-COMPARATIVO-SINCRONISMO-REQ-SIN-06.md`  
**Escopo:** revisão documental e metodológica. Não executei áudio, não reproduzi o experimento e não validei perceptivamente os timestamps.

## 1. Veredito

**Fase 2: aceita como evidência exploratória promissora, com ressalvas metodológicas importantes. Não aprovada como validação de sincronismo.**

O resultado reportado é tecnicamente relevante: nos dois primeiros inícios com referência humana parcial, o erro do CTC caiu de +1,74 s/+1,34 s (Whisper na Fase 1) para +0,22 s/+0,16 s. O resultado ainda excede a margem declarada de ±0,15 s nesses dois eventos. Para os eventos posteriores, os erros de início reportados são menores, mas a amostra é insuficiente para generalização.

A falha de fim em “chuva” (−1,26 s) confirma que o alinhamento de caracteres CTC não representa, por si só, a duração acústica completa de uma vogal sustentada/melisma. Não se deve corrigir isso esticando mecanicamente o último caractere, dividindo duração proporcionalmente ou usando um limiar fixo de energia.

## 2. Achados que devem permanecer explícitos

1. **N=4 palavras com referência humana parcial.** Não há base para vencedor, percentis confiáveis, taxa geral de sucesso ou declaração de precisão profissional.
2. **Sílabas ainda não foram medidas foneticamente.** Os grupos `cho/ve` e `chu/va` são agrupamentos ortográficos de caracteres. Não demonstram fronteiras fonéticas/silábicas acústicas.
3. **A entrada inicial melhorou, mas não atingiu a tolerância.** +0,22 s e +0,16 s permanecem fora de ±0,15 s.
4. **O fim de melisma é uma falha separada.** O CTC encerrou o último caractere quando a emissão virou blank, embora a vogal continuasse audível segundo a referência parcial. Blank não equivale a silêncio nem a fim da palavra.
5. **Mixagem e stem equivalentes nos quatro eventos.** Isso indica que a separação Demucs não foi determinante neste recorte; não prova que stem seja inútil em outros casos.
6. **Onset próximo do CTC não prova detecção correta.** A regra de proximidade foi aplicada sem usar a referência humana, o que é melhor que a seleção retrospectiva da Fase 1, mas ainda não mede precisão/recall da escolha entre candidatos. Falta conjunto de eventos rotulados independentemente e regra automática congelada antes da avaliação.
7. **O segundo trecho não tem ground truth humano completo.** A proximidade com tempos inferidos anteriormente é corroborativa apenas; não deve ser apresentada como validação independente.
8. **Limite de escopo:** a revisão deste commit/diff não autentica execução, ambiente, áudio, hashes ou logs. Os números são tratados como resultados reportados pela Muse, não como medições reproduzidas pelo revisor.

## 3. Modelo de fronteiras: separar o que está sendo cronometrado

A próxima etapa deve abandonar a ideia de um único par início/fim inferido do span de caracteres. Cada evento precisa distinguir, quando audivelmente aplicável:

- **Início consonantal/articulatório:** primeira evidência audível da consoante inicial, mesmo antes do vozeamento.
- **Início de vozeamento/núcleo:** começo da vogal ou da porção sonora sustentada. Não substituir o início consonantal por esse ponto.
- **Continuidade do núcleo vocálico:** trecho sustentado, incluindo vibrato, mudanças de nota e melisma; não o cortar quando o CTC emite blank.
- **Fim fonético/lexical:** transição para o próximo fonema/palavra, ou cessação da produção vocal quando não há continuação lexical.
- **Cauda acústica:** reverberação/eco após a produção vocal. Registrar separadamente; não confundir automaticamente com duração articulada da palavra.

Esses limites nem sempre são pontos únicos e objetivos em coarticulação. O protocolo deve permitir intervalo de incerteza, fronteira ambígua e adjudicação, em vez de inventar precisão.

Para sílabas, registrar a sequência fonética contextualizada e os núcleos vocálicos realmente cantados. Uma vogal prolongada ou melismática continua pertencendo ao mesmo núcleo/sílaba enquanto não houver nova articulação que justifique outra unidade. Não criar sílabas novas só porque há notas, pulsos ou mudanças de pitch.

## 4. Próxima etapa autorizada — Fase 3A documental e desenho de validação

A Muse deve preparar, sem executar ainda uma nova rotina, um **protocolo comparativo de fronteiras acústicas** que use o CTC como âncora de localização, não como autoridade sobre o fim.

### 4.1 Hipóteses a comparar

- **B0 — CTC atual:** conservar exatamente a saída da Fase 2 como baseline imutável.
- **B1 — CTC + refinamento acústico local:** dentro de uma janela limitada ao redor dos spans CTC, analisar a voz com múltiplos descritores: energia/envelope, periodicidade/vozeamento, F0, harmônicos e transições espectrais/formantes quando confiáveis. Estimar continuidade e término do núcleo; não usar RMS ou pico isolado como decisão.
- **B2 — CTC + mixagem e stem em paralelo:** calcular evidências separadas nas duas fontes. Não escolher silenciosamente a fonte com resultado mais conveniente. Se divergirem além de limiar pré-registrado, marcar conflito e pedir revisão.
- **B3 — fluxo com revisão humana:** permitir correção de cada fronteira, guardar valor automático original, valor corrigido, autor, justificativa, confiança, versão e histórico. Não chamar essa etapa de validação cega se o revisor conhecer a saída automática.

Não presumir que B1/B2 vencerão. O protocolo deve aceitar resultado negativo.

### 4.2 Casos obrigatórios

Incluir, no mínimo: vogal longa sem melisma; melisma com mudança de nota; vibrato; consoante inicial fraca; ataque aspirado; palavra ligada à seguinte; elisão; pausa respiratória; backing vocal/vozes sobrepostas; instrumental cobrindo a consoante; reverberação/eco; frase com rubato. Identificar quais casos existem no recorte atual e quais exigiriam corpus autorizado adicional.

### 4.3 Referência e cegamento

- Os quatro tempos de Angelo permanecem referência humana parcial para depuração; não ampliar artificialmente sua cobertura.
- Não usar os tempos de referência para escolher janela, pico, threshold ou hiperparâmetro e depois reportar o mesmo conjunto como avaliação.
- Congelar primeiro a regra e os parâmetros em material de desenvolvimento; avaliar depois em eventos reservados, com referência humana independente e adjudicação documentada.
- Muse e ChatGPT não são substitutos de ouvintes humanos. Se não houver anotadores humanos independentes disponíveis, declarar o limite e manter a validação humana pendente. Não fabricar consenso entre modelos.
- Separar desenvolvimento, calibração e avaliação reservada por trecho/gravação, evitando vazamento de eventos adjacentes da mesma frase.

### 4.4 Métricas

Reportar separadamente por tipo de fronteira (consoante inicial, vozeamento, núcleo, fim fonético/lexical e cauda):

- erro assinado e erro absoluto em ms;
- mediana, P90 e P95, com N explícito;
- taxa dentro e fora das tolerâncias pré-registradas;
- precisão/recall/F1 para detecção de candidatos quando houver rótulos de eventos e regra de pareamento definida;
- taxa de conflitos mixagem/stem;
- taxa de eventos encaminhados à revisão;
- tempo humano de correção por minuto de música e por evento;
- resultados por caso difícil, sem ocultar falhas por média global.

Não escolher tolerâncias depois de ver os resultados. Não chamar onset candidato de verdadeiro positivo sem regra de pareamento e referência independente.

### 4.5 Evidência e rastreabilidade

A Muse deve especificar como preservar: áudio de entrada e origem autorizada; hash; modelo e revisão; tokenizer/vocabulário; código e dependências; parâmetros; timebase e taxa de quadros do modelo; janela de busca; sinais e features; resultados brutos B0–B3; logs; versões de anotação; incerteza; falhas e reprodução do teste. Nenhum áudio protegido deve ser publicado no repositório.

## 5. Limites de autorização

**Autorizado agora:**
- elaborar o protocolo Fase 3A e a matriz de casos;
- auditar documentalmente o código/relatório da Fase 2, se a Muse disponibilizar os artefatos textuais e logs já existentes;
- propor regras e parâmetros candidatos, claramente marcados como hipóteses;
- identificar lacunas de referência humana e apresentar opções de obtenção legítima de anotação.

**Não autorizado por este parecer:**
- instalar novas dependências, baixar novos modelos ou novos áudios;
- executar refinamento acústico B1/B2, ajustar parâmetros no áudio ou ampliar o corpus;
- iniciar E4 humano ou alterar o protocolo E4 REV2;
- produzir nova versão do vídeo;
- implementar o motor definitivo ou declarar REQ-SIN-06 validado;
- aprovar G1, G2 ou G3.

A autorização anterior para baixar/testar o candidato CTC não se estende automaticamente a novas dependências, modelos, gravações ou experimentos.

## 6. Critérios para a próxima revisão independente

A Muse deve entregar:
1. protocolo Fase 3A com definições operacionais de cada fronteira;
2. tabela de casos existentes e ausentes no recorte;
3. especificação de B0–B3 e parâmetros congeláveis;
4. plano de referência humana independente, cegamento e conjunto reservado;
5. métricas/tolerâncias propostas antes da execução;
6. inventário de qualquer dependência adicional, licença, tamanho e custo — sem instalar/baixar;
7. matriz de riscos e condições de parada;
8. atualização de README e estado, sem declarar gate aprovado.

**Ponto central:** o CTC parece ser uma boa âncora para localizar caracteres e aproximar inícios neste recorte. A próxima investigação deve descobrir como delimitar foneticamente a voz cantada e a sustentação vocálica, sobretudo o fim do melisma, sem confundir blank, silêncio, instrumental e reverberação. O alvo é sincronismo auditivamente correto e corrigível, não apenas timestamps matematicamente próximos.
