# Instrução para Muse — correção documental E4 e prontidão do piloto

**Base:** parecer independente da preparação E4, commit `f1eb85c`.  
**Escopo autorizado:** correção documental, registro de decisão de Angelo e preparação de prontidão.  
**Execução do piloto:** NÃO autorizada por esta instrução.

## 1. Corrigir o pacote E4

Atualizar por nova revisão versionada, preservando os documentos e commits anteriores. Não sobrescrever evidência histórica.

Corrigir:
1. Convenção de fronteiras: distinguir início consonantal/aspiração, núcleo vocálico e cauda audível; definir palavra e sílaba com regra comum; tratar reverberação e sobreposição.
2. Incerteza: intervalo temporal inferior/superior obrigatório; confiança qualitativa opcional em campo separado.
3. Adjudicação: pré-registrar procedimento e papéis. Preferir adjudicador terceiro; se A/B acumular o papel, declarar a limitação. O piloto pode calibrar tolerâncias de aceitação futuras, mas não alterar retroativamente como os próprios dados são resolvidos.
4. Amostragem: propor mínimo de ocorrências por caso e diversidade de gravações com racional justificável. Não inventar número mágico nem selecionar corpus sem autorização. Definir quando uma categoria fica insuficiente.
5. Papéis humanos: campos explícitos para duas pessoas anotadoras e adjudicador; não preencher nomes sem confirmação de Angelo.
6. Fases separadas: A) operabilidade/concordância humana; B) automação contra referência congelada; C) correção/override; D) mapeamento tipográfico. Se A falhar, interromper antes de B.
7. IDs: definir identidade persistente de ocorrência e tabela de correspondência para recortes/reanálises; não depender exclusivamente do timestamp.

## 2. Registrar decisão de Angelo sobre render

Atualizar o registro de decisões:
- D-01 deixa de ser decisão em aberto: sem teto de tempo de prévia/render e sem reprovação de gate apenas por demora.
- Medir e reportar tempo, throughput, memória, disco, cache, falhas, retomada e estabilidade para dimensionamento.
- Qualidade, completude, determinismo, integridade e conclusão confiável permanecem obrigatórios.
- Velocidade não pode justificar amputar capacidade ou reduzir qualidade.

Atualizar a matriz de gates e plano-mestre para retirar “orçamento de render aprovado” como dependência de G3. Não remover medição de desempenho/recursos nem requisitos de estabilidade.

## 3. Criar pacote de prontidão

Entregar:
- protocolo E4 revisado;
- plano do piloto revisado com fases e amostragem;
- matriz de anotação revisada;
- manifesto vazio atualizado;
- checklist de prontidão do piloto com três bloqueios: (a) dois anotadores independentes + adjudicador confirmados, (b) corpus/trechos autorizados e documentados, (c) autorização explícita de Angelo para executar;
- README e estado atual atualizados.

Não preencher nomes, direitos ou itens do corpus por inferência. Não escolher música por disponibilidade de download.

## 4. Limites

- Não ouvir/processar/anotar áudio real nesta etapa.
- Não baixar mídia, modelos ou dependências; não instalar nada.
- Não executar benchmark, render, E4, E3 ou E5.
- Não escolher arquitetura/framework.
- Não declarar G1/G2/G3 aprovados.
- Não tratar “tempo de render não é problema” como dispensa de confiabilidade, determinismo, memória, disco ou conclusão bem-sucedida.
- Não iniciar implementação.

## 5. Parada

Ao concluir o pacote documental, parar e solicitar nova revisão independente. Informar exatamente o que ainda falta de Angelo para abrir o piloto. A execução exige autorização explícita separada, mesmo depois da aprovação documental.
