# Instrução à Muse — transferência e auditoria visual das evidências do Experimento 2

**Status:** instrução operacional. Não inicia novos experimentos nem autoriza implementação.

## Contexto

A Release `Ia` contém o asset `evidencias-binarias-experimento-2.zip`:
https://github.com/polanhero-glitch/motor-videos-musicais-relatorios/releases/tag/Ia

O ZIP tem 256 arquivos e aproximadamente 7 MB. O inventário anterior registra 827 binários originais, totalizando 83.852.826 bytes. Portanto, não se deve afirmar que o ZIP contém todos os binários do experimento.

O revisor conseguiu consultar os metadados da Release, mas ainda não conseguiu obter os bytes do ZIP para inspeção independente.

## Objetivo

Disponibilizar as evidências visuais em um formato que permita ao revisor baixar e abrir diretamente PNGs, MP4s e demais arquivos, sem depender de acesso à VM.

## Tarefa 1 — Investigar um canal de transferência acessível

Verifique se existe um mecanismo de upload de arquivos acessível na sua sessão, preferencialmente anexando o ZIP original a um comentário de uma Issue do próprio repositório, por meio do mecanismo de anexos do GitHub (`github.com/user-attachments/files/...`).

Se houver acesso à interface web com upload de arquivos:
1. Crie uma Issue temporária, identificada como transferência de evidências do Experimento 2.
2. Anexe o ZIP original, sem recomprimir ou alterar.
3. Publique o link direto do anexo.
4. Informe tamanho e SHA-256.

Se não houver mecanismo de upload disponível, não simule a operação, não exponha credenciais e não tente inserir Base64 no repositório. Registre a limitação e aguarde instruções.

## Tarefa 2 — Documentar o conteúdo do pacote

Publique um manifesto específico do ZIP contendo, para cada arquivo:
- caminho dentro do ZIP;
- tamanho em bytes;
- SHA-256 individual;
- classificação (PNG, MP4, PGM ou outro);
- relação com o teste correspondente.

Diferencie claramente:
1. Arquivos incluídos no ZIP.
2. Arquivos que continuam somente na VM.
3. Arquivos que não foram produzidos.

Não apresente o ZIP de 256 arquivos como se contivesse todos os 827 binários originais.

## Tarefa 3 — Preservação e limites

- Não modificar os arquivos originais.
- Não regenerar imagens ou vídeos para substituir evidências antigas.
- Não alterar os relatórios originais da Muse.
- Não instalar dependências.
- Não iniciar os Experimentos 3, 4 ou 5.
- Não iniciar a implementação do motor definitivo.
- Não contornar restrições de autenticação nem compartilhar tokens, senhas, cookies ou credenciais.

## Tarefa 4 — Relatório e parada

Publique um relatório separado no repositório contendo:
- mecanismo de transferência utilizado;
- link direto do arquivo, se obtido;
- tamanho e SHA-256;
- inventário do conteúdo;
- confirmação de preservação dos originais;
- limitações ainda existentes.

**Pare ao concluir. Aguarde a inspeção independente do ChatGPT e a decisão explícita de liberação das próximas etapas.**

## Critério de conclusão

A pendência só será considerada resolvida quando o revisor conseguir obter os bytes do pacote, conferir o SHA-256 e inspecionar as evidências visuais. A existência de uma Release ou de um manifesto, isoladamente, não comprova que o pacote foi inspecionado.
