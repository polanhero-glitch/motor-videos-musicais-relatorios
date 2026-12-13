# Parecer independente — complementação do Experimento 2 (glyph-ID, evidências e contrato de erro)

**Projeto:** motor de criação e renderização de vídeos musicais  
**Data:** 2026-12-13  
**Atualização da Muse auditada:** commit `ef4fe141bd4806691b93633d89fe532ce954ad06`  
**Documentos principais:** `ADENDO-EXPERIMENTO-2-RASTERIZACAO-GLYPH-ID.md` e `evidencias/experimento-2/complemento-glyph-id/`  
**Escopo:** revisão independente das exigências A–C do parecer anterior. Não é aprovação de arquitetura nem autorização para implementar o motor definitivo.

## Veredito

A complementação é tecnicamente consistente e responde de forma substancial às exigências A e C. A prova de rasterização por glyph ID elimina a falha central identificada na Frente C: o caminho novo não desenha substrings nem pede ao Pillow/RAQM que faça shaping novamente. O wrapper de erro também demonstra um contrato de falha muito mais seguro.

**A e C: aprovadas no escopo testado, com ressalvas abaixo.**  
**B: parcialmente atendida; evidência visual ainda não está publicada no repositório compartilhado.**

Portanto, não considero o Experimento 2 totalmente encerrado ainda. O bloqueio remanescente é a disponibilização e inspeção independente dos binários representativos. Não libero ainda os Experimentos 3, 4 ou 5.

## A. Rasterização glyph-ID end-to-end — aprovada com delimitação

A implementação apresentada usa HarfBuzz para moldar o run completo e toma desse resultado os glyph IDs, clusters, advances e offsets. O helper C rasteriza os IDs diretamente com FreeType (`FT_Load_Glyph` + `FT_Render_Glyph`). O agrupamento por cluster/sílaba/palavra atua sobre bitmaps já obtidos; não reexecuta shaping de substring.

A evidência é adequada para demonstrar viabilidade no domínio testado:
- 36 casos, incluindo os nove textos anteriores, ligaduras, NFC/NFD, marcas combinantes, pares de kerning, frase longa e Caveat;
- Caveat preserva os glyphs contextuais `r.ss01` e `a.ss01` do run completo;
- quatro sequências stagger por cluster, sílaba e palavra, incluindo Caveat;
- a animação registra o mesmo número de chamadas de shaping antes e depois: não há novo shaping durante o stagger;
- o controle C sequencial independente coincide com o caminho Python nos 36 casos.

### Ressalva importante: duas rotas de rasterização, dois objetivos

O relatório deixa claro que o caminho principal `nohint + subpixel` não reproduz pixel a pixel o controle anterior Pillow/RAQM: por exemplo, em “coração” há 2.456 pixels diferentes, com diferença máxima de 186. A Muse então demonstra uma segunda rota, `hint + origem inteira`, que reproduz RAQM em 9/9 textos Noto Sans.

Isso é uma boa investigação, mas não se deve resumir como “a rasterização glyph-ID reproduz RAQM exatamente” sem qualificar a rota. A rota subpixel preserva a posição fracionária calculada; a rota com origem inteira arredonda cada origem de glifo e pode alterar pequenas relações de posicionamento entre glifos. A escolha entre fidelidade subpixel e compatibilidade visual com RAQM deve permanecer explícita e ser decidida por testes visuais e critérios de qualidade, não por um único hash.

Também observo que o diff zero entre “run inteiro” e “agrupado por cluster” é uma comparação interna ao mesmo compositor, com os mesmos bitmaps, ordem e posições quando o deslocamento é zero. É um controle útil de consistência, mas não é, sozinho, uma prova independente de equivalência tipográfica. A evidência independente mais forte é o helper C separado e a comparação com RAQM, cujos resultados estão quantificados.

**Limites que continuam abertos:** o stagger validado usa apenas translação vertical inteira e alfa. Não prova ainda rotação, escala, deformação, transformação subpixel animada, efeitos por glifo ou materiais complexos. As fronteiras silábicas da frase foram fornecidas manualmente; não há demonstração de silabificação automática nem alinhamento com canto real. Isso não invalida A, mas delimita precisamente o que foi provado.

## B. Evidência visual binária — ainda não fechada

A Muse documenta 256 arquivos e publica um manifesto com 256 linhas de SHA-256. Também informa um pacote ZIP de 7.014.081 bytes, com SHA-256 `82c0cbeddcc69b6bd26d2b0543b0ca5ffff89c96f7725376303ae152f9e1f527`, contendo 34 arquivos representativos do parecer anterior e os novos binários da complementação.

A limitação do canal GitHub textual está explicada com clareza, e não considero correto exigir que a Muse burle as restrições do conector com tokens ou autenticação paralela. A alternativa por pacote é razoável.

**Mas o ZIP não aparece na árvore do repositório que auditei, e os PNGs/MP4s não estão disponíveis como objetos binários no repositório.** O manifesto permite conferir hashes depois que os arquivos forem obtidos, mas não permite que eu inspecione as imagens, os frames ou os vídeos agora. O fato de o pacote ter sido preparado e seu hash declarado não equivale à verificação independente de seu conteúdo.

Para fechar B:
1. disponibilizar o ZIP de 7 MB ao revisor ou fazer upload dos binários representativos no GitHub;
2. conferir o SHA-256 do ZIP e, após extração, executar a verificação dos 256 itens do manifesto;
3. inspecionar visualmente ao menos a cena 1, a prancha glyph-ID, as pranchas de máscaras/oclusão e os quatro MP4s stagger, além dos vídeos representativos anteriores;
4. registrar no repositório o resultado da conferência e quais arquivos foram efetivamente inspecionados.

Não é necessário publicar os 827 binários originais de uma só vez. O conjunto representativo especificado no parecer anterior é suficiente para esta etapa.

## C. Contrato robusto de erro — aprovado no escopo testado

O wrapper `hb_shape_seguro.py` resolve o problema operacional mais importante: não deixa um JSON de erro emitido pelo helper com exit code 0 ser interpretado como sucesso. Exige correspondência entre entradas e saídas, valida JSON e campos, rejeita resultados parciais, associa falhas à entrada e usa stdout vazio em qualquer falha do lote.

Os 22 testes reportados cobrem fonte ausente, fontes truncadas, pin de hash, JSON inválido/incompleto, campos ausentes, glyph ID 0, lote com item ruim, contagem divergente, IDs trocados, stderr com exit 0 e exit não-zero com JSON aparentemente válido. Os resultados publicados mostram 22/22 PASS.

Duas condições para uso futuro:
- O helper antigo continua frágil. O wrapper precisa ser a única porta de entrada do pipeline; chamar o helper diretamente reabre o defeito.
- O pin SHA-256 de fonte é opcional no wrapper. A própria Muse demonstra que uma fonte truncada pode carregar parcialmente. Em qualquer pipeline de produção, os assets tipográficos precisam ser resolvidos por identidade/hash fixo e o pin deve ser obrigatório para fontes controladas pelo projeto. A heurística de contorno vazio é uma defesa adicional, não substitui a integridade criptográfica.

A rejeição universal de glyph ID 0 também é uma política deliberada: funciona para o escopo atual, mas uma futura estratégia de fallback de fontes deve detectar ausência de cobertura e resolver a fonte alternativa antes do shaping, em vez de depender de `.notdef`.

## Matriz de decisão atualizada

| Exigência | Resultado da revisão |
|---|---|
| A — glyph-ID sem reshaping de substring | **APROVADA**, no corpus e nas operações testadas |
| B — evidência visual inspecionável | **PENDENTE** — ZIP e binários não estão no repositório auditável |
| C — contrato de erro | **APROVADA**, desde que o wrapper seja obrigatório e fontes sejam pinadas no pipeline |

## Próximo passo autorizado

A Muse deve parar na etapa atual. Não iniciar Experimentos 3, 4 ou 5, não escolher arquitetura e não começar o motor definitivo. O único trabalho restante desta complementação é disponibilizar o pacote binário e permitir a conferência dos hashes e a inspeção visual independente.

Depois de B fechado, faço a revisão final do Experimento 2 e atualizo a matriz de aprovação. Só então definimos a transição para os experimentos seguintes, evitando reabrir a investigação tipográfica já resolvida.

---
**Conclusão:** a Muse respondeu bem ao parecer, com trabalho experimental real e evidências técnicas relevantes. A principal pendência não é mais o caminho glyph-ID nem o contrato de erro: é tornar os resultados visuais efetivamente auditáveis.