# Parecer independente — substituição do M132 por M132S

Data: 2026-12-14  
Escopo: auditoria da substituição do M132 original (OK Go, fonte oficial parcial) por M132S — A-Trak & Tommy Trash, “Tuna Melt”. Não é aprovação do Lote 9 inteiro novamente nem autorização de implementação.

## Veredito

**APROVADO COM RESSALVAS. M132S aceita como substituta integral do M132. M151–M170 LIBERADO.**

A substituição cumpre a função do slot A: videoclipe narrativo baseado em cadeia física de causa e efeito, câmera acompanhando a ação e transformação de objetos/matérias. O original M132 permanece PARCIAL e fora da contagem; M132S ocupa seu lugar. O corpus continua com 150 referências completas.

## O que foi verificado independentemente

### Repositório e documentação

Li no commit `49f44fab56c6116264d5a9f582b83fd4161a5faa`:
- análise M132S;
- nota de inventário;
- Style Card, Technique Card e Creative Principle Card;
- CSV resumido de inventário;
- JSON de métricas;
- log de reprodução integral;
- síntese cumulativa M001–M150;
- workflow de publicação das evidências.

A comparação com a correção anterior M132 confirmou que a substituição foi acrescentada como novo item e que o M132 original foi preservado como PARCIAL. Os índices e a síntese foram atualizados. Não encontrei tentativa de transferir hash, inventário ou evidência da cópia de terceiro do antigo M132 para M132S.

### Pacote binário

Baixei o Actions Artifact ID `16753472810`:
- tamanho: 2.006.202 bytes;
- SHA-256: `464c0e7fd81d5291a7de173df8b252e39da1dd9488421ee6bf770f5eb772494b`;
- digest igual ao digest publicado pelo GitHub para esse Artifact.

O ZIP contém 4 JPGs + README + SHA256SUMS. Os quatro hashes das imagens e o hash do README passaram na verificação local.

Também conferi o log do workflow `49291822652`: o runner baixou o ZIP da Release, validou tamanho de 2.006.106 bytes e SHA-256 `27f907b9bc8f4d2d5284a1d2d245dd024da8e15710665b47793e126896c97408`, extraiu o pacote, validou as quatro imagens e publicou o Artifact. O ZIP da Release e o ZIP do Actions Artifact são contêineres diferentes; seus tamanhos e hashes diferentes são esperados. Não há divergência de integridade.

### Inspeção visual das evidências

Inspecionei visualmente:
- folha de contato integral a 1 fps, cobrindo os 222 segundos;
- folha densa de 40–55 s;
- folha densa de 100–115 s;
- mosaico de cinco capturas da passagem integral.

A sequência visual é coerente com a análise: toca-discos e dominós no início; passagem por salas e escadas; troca de dominós por pão de forma na cozinha; palitos, penas, brinquedo/submarino e confete; retorno a espaços amplos; sanduíche e título no final. As folhas densas confirmam em detalhe a troca de matéria na cozinha e a sequência de estruturas/objetos em torno de 100–115 s.

O log registra 222 amostras aproximadamente a cada segundo, velocidade 1×, `readyState=4`, sem eventos de seek, waiting ou stalled, e eventos finais `pause`/`ended` na posição 222,374 s. As cinco capturas estão em 8, 53, 98, 143 e 188 s. Isso é evidência coerente de passagem integral, mas não equivale a uma reprodução independente feita por este revisor. Não afirmo ter assistido pessoalmente à obra integral.

## Avaliação da referência

A escolha é funcionalmente adequada. “Tuna Melt” transforma uma regra visual simples — cada objeto dispara o próximo — em percurso por uma casa inteira. A troca de matéria renova a leitura sem abandonar a lógica causal. O pão caindo como dominó (aprox. 48–54 s), o retrato físico que se desfaz ou balança e o título que só aparece no objeto final são transferências especialmente úteis para o motor.

A obra é um videoclipe oficial, não um fan edit nem um lyric video. Isso é correto para substituir uma referência do território A; não deve ser contabilizada como evidência de fan-edit, tipografia cinética ou lyric video.

Fontes externas consultadas confirmam a identificação e os créditos: o upload do canal oficial de A-Trak declara “Official Video” e credita Ryan Staake, Kinetic King/Tim Fort, Pier Pictures e Pomp&Clout; a cobertura contemporânea de 2013 também descreve a máquina de dominós e a direção de Staake:
- https://www.youtube.com/watch?v=VtbY8n6aiCQ
- https://pitchfork.com/news/50359-watch-a-trak-and-tommy-trashs-tuna-melt-video/
- https://stereogum.com/1325312/a-trak-tommy-trash-tuna-melt-video/video
- https://directorsnotes.com/2013/05/08/a-trak-tommy-trash-tuna-melt/

## Ressalvas que permanecem

1. **Versões com durações diferentes:** a rota da produtora no Vimeo informa 210 s no oEmbed, enquanto a cópia do canal de A-Trak analisada tem cerca de 222,37 s. A Muse declarou a diferença e não fingiu ter comparado as versões. Aceito M132S com base na cópia integral do canal oficial do artista, mas não se deve afirmar que ela é idêntica ao master da produtora/diretor.
2. **Áudio muted:** não houve escuta. As 348 detecções de onset são medidas de envelope RMS, não validação de batida, frase, letra ou sincronismo musical. Não usar isso como prova de sincronização.
3. **Plano-sequência:** o relatório foi prudente ao registrar oito cortes candidatos e não declarar que seja um plano-sequência contínuo. O detector não prova nem ausência nem presença definitiva de cortes escondidos.
4. **Inventário completo não publicado:** o inventário de 6.664 frames permanece no workspace da Muse; o repositório contém CSV resumido e métricas, não o CSV integral. A análise humana é por folhas de contato (1 fps + duas janelas densas), não inspeção humana de todos os frames.
5. **Hash do vídeo-fonte:** o hash do MP4 e suas propriedades estão documentados pela Muse, mas este revisor não recebeu o MP4 para recalcular o hash. O que foi verificado independentemente foi o pacote de evidências e sua integridade.
6. **Licença:** não foi declarada licença livre. Download público e análise interna não autorizam reutilizar ou republicar a obra.

Essas ressalvas não invalidam a substituição do slot A, mas precisam acompanhar a referência na biblioteca.

## Qualidade da transferência criativa

A transferência está bem formulada e evita a cópia literal: usar objetos cotidianos de um lugar ligado à canção (cozinha, bar, feira, oficina), encadear ações causais e reservar a frase/título para o desfecho. É uma ideia especialmente promissora para MPB narrativa e lyric edit, desde que o motor permita construir a cadeia com recortes, tracking, física/kinetics e câmera virtual sem depender de filmagem de uma casa real.

## Rebalanceamento obrigatório para M151–M200

A síntese atual registra 34A / 44B / 43C / 29D em 150 referências. Para cumprir as mínimas A50 / B55 / C55 / D40 ao chegar a 200, as 50 restantes precisam entregar exatamente, no mínimo:
- A: 16
- B: 11
- C: 12
- D: 11

A distribuição antiga 2A/7B/7C/4D por lote não alcançaria A e D. Para preservar o total de 200 sem alterar as metas, fica definida esta distribuição mínima:
- M151–M170: 6A / 4B / 5C / 5D.
- M171–M190: 6A / 4B / 4C / 6D.
- M191–M200: 4A / 3B / 3C / 1D.

Total adicional: 16A / 11B / 12C / 12D? **Correção aritmética:** a distribuição acima soma 17D. A distribuição correta e aprovada é:
- M151–M170: 6A / 4B / 5C / 5D.
- M171–M190: 6A / 4B / 4C / 5D.
- M191–M200: 4A / 3B / 3C / 1D.

Total adicional: **16A / 11B / 12C / 11D**, exatamente as faltas. Não alterar a quantidade total de pesquisas nem antecipar M201–M250.

## Autorização

A Muse está autorizada a iniciar **somente M151–M170**, respeitando a distribuição 6A/4B/5C/5D, o protocolo frame a frame e as paradas de auditoria já vigentes. Deve parar ao concluir o lote e publicar evidências para auditoria. M171–M200, M201–M250, C001–C150 e qualquer implementação permanecem bloqueados até novas avaliações.
