# Parecer independente — ajuste de autorização: Fase 3E em paralelo com um piloto privado inter-gravação

**Decisão do proprietário comunicada nesta conversa:** Angelo autorizou testar uma outra música já local, para uso pessoal, sem publicar o áudio, e delegou à equipe a decisão do melhor caminho.  
**Decisão:** autorizo um único piloto diagnóstico privado em uma gravação local de voz/artista diferente, em paralelo com a Fase 3E documental. Esta autorização é uma exceção estreita e posterior à proibição experimental da instrução Fase 3E anterior; não revoga as demais restrições.  
**Limite:** uma gravação/edição exata, um trecho, uma execução congelada e no máximo um vídeo diagnóstico privado. Sem publicar ou distribuir áudio protegido.

## 1. Por que aceito a proposta

A transferência intra-gravação já foi demonstrada qualitativamente em dois trechos de “Chove Chuva”, mas não testa mudança de voz/gravação. Um piloto em uma gravação local de outra voz pode revelar problemas de transferência que repetir a mesma faixa não mostraria. O custo pode permanecer zero se forem usados somente arquivos e ferramentas já disponíveis.

A Fase 3E documental deve continuar em paralelo, pois corrige problemas de interpretação do score, rastreabilidade e semântica da trava. O piloto não pode esperar pela validação humana maior para produzir um sinal exploratório, mas também não substitui essa validação.

## 2. Escopo autorizado

- Uma única gravação/edição que já esteja localmente disponível no projeto e tenha voz/artista diferente de Jorge Ben.
- Seleção pela Muse entre os candidatos já inventariados, priorizando a primeira opção determinística que satisfaça as condições de elegibilidade; não buscar nem baixar outra cópia.
- Uso exclusivamente pessoal/privado por Angelo para avaliar o vídeo diagnóstico. Não publicar, distribuir, enviar a terceiros ou incluir o áudio em repositório, release, artefato público ou relatório.
- Um único trecho não sobreposto, escolhido por regra determinística antes do processamento.
- Ferramentas, modelos, dependências e stems já existentes; nenhum download, instalação, atualização, separação de fonte nova ou gasto.
- Parâmetros, letra por ocorrência, recorte, versão do código e critérios congelados antes da execução.
- Um único vídeo diagnóstico privado. Após entregar, parar e aguardar o julgamento de Angelo.

A autorização de Angelo é para este uso privado de teste; não deve ser descrita como licença pública, transferência de direitos ou autorização para usos comerciais. Se a origem local for ilícita, houver DRM a contornar, ou existir restrição conhecida incompatível com a análise privada pretendida, não processar esse candidato; selecionar outro candidato já local somente se estiver dentro do mesmo escopo autorizado. Se nenhum candidato puder ser usado licitamente sem contornar restrições, parar e informar.

## 3. Pré-condições antes de abrir/processar

Criar manifesto privado/documental com:
- título, artista, álbum/edição e identificação exata da gravação;
- identificador/caminho local, formato, duração e hash calculado localmente após a seleção (não publicar hash que revele/acompanhe áudio em artefato público);
- origem conhecida e base para considerar o acesso local lícito;
- declaração de escopo: uso pessoal privado autorizado por Angelo, sem publicação/distribuição do áudio;
- voz diferente de Jorge Ben;
- trecho e regra determinística de seleção;
- presença/ausência de stem já existente;
- arquivos/modelos/dependências já disponíveis e versões;
- parâmetros congelados, tolerâncias ainda exploratórias e plano de parada.

Não subir áudio, stem, vídeo com áudio, letra integral protegida ou qualquer derivado que permita reconstruir a gravação ao GitHub. Repositório recebe apenas relatório textual sanitizado, sem conteúdo protegido, identificadores sensíveis ou caminhos locais privados.

## 4. Execução e avaliação

- Fase 3E documental e piloto devem ser trilhas separadas, com commits/artefatos distintos.
- No piloto, preservar baseline CTC e resultados automáticos; auditar integridade da letra por ocorrência antes do alinhamento.
- Aplicar a trava operacional fail-closed. O score CTC permanece estatística exploratória, não confiança calibrada nem critério de acurácia. Se a semântica/código da trava ainda não estiver implementada e comprovada, aplicar revisão manual explícita e não alegar que existe bloqueio automático.
- Preservar conflitos mixagem/stem, incerteza, censura e curadoria manual. Não deslocar globalmente tempos para esconder deriva.
- Produzir no máximo um vídeo diagnóstico privado, sem publicar ou anexar ao GitHub.
- Angelo julga de ouvido e fornece feedback qualitativo. Não chamar isso de ground truth, avaliação cega ou validação de precisão.
- Relatar falhas e resultado mesmo que o vídeo seja ruim; não ajustar repetidamente até obter aprovação. Qualquer segunda iteração exige nova decisão de Angelo.

## 5. Proibições mantidas

Não publicar/distribuir áudio, stem ou vídeo protegido; não enviar áudio a serviços externos; não baixar outra cópia, modelo ou dependência; não instalar/atualizar software; não gerar novo stem; não gastar; não ampliar para segunda música/segundo trecho/segundo vídeo; não contatar titulares ou anotadores; não contratar/pagar anotadores; não implementar arquitetura definitiva; não alterar E4 humano REV2; não declarar REQ-SIN-06/G1/G2/G3 aprovados.

## 6. Decisão e parada

**Autorizado:** Fase 3E documental em paralelo com um único piloto privado de uma gravação local de voz diferente, sob os limites acima.

**Não autorizado:** qualquer ampliação além desse piloto. Após um vídeo diagnóstico privado, entregar relatório sanitizado e parar para julgamento de Angelo e revisão independente.

O piloto mede apenas se a receita assistida consegue produzir um diagnóstico útil em uma segunda voz/gravação. Não demonstra generalização estatística, acurácia contra referência humana nem valida REQ-SIN-06. A validação independente/cega permanece necessária para essas alegações.
