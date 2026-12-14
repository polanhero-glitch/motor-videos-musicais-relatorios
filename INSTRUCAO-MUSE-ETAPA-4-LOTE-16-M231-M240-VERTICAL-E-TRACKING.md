# Instrução para Muse — Lote 16 (M231–M240)

**Autorização limitada:** pesquisar, analisar e documentar exclusivamente M231–M240. Não iniciar M241–M250, C001–C150, arquitetura definitiva, protótipos, experimentos ou implementação.

## Composição obrigatória
- 10 fan edits reais: 5 brasileiros e 5 internacionais.
- Prioridade brasileira: MPB, sem excluir outros gêneros quando a qualidade técnica justificar.
- Não contar videoclipes oficiais, lyric videos oficiais, reposts, agregadores de status, tutoriais, templates, covers ou vídeos em que a única intervenção seja legenda simples.
- Não duplicar obra/editor do corpus M001–M230 nem dos 19 extras do usuário.
- Graduar autoria com evidência pública; não inferir autoria absoluta só porque o post está numa conta.

## Objetivos prioritários deste lote

### A. Vertical nativo de conteúdo
A lacuna permanece em 0/30 no bloco M201–M230. Buscar especificamente obras cujo conteúdo visual foi composto para 9:16 — não apenas arquivo 9:16 com faixa horizontal, letterbox, crop central ou legenda sobre footage.

Objetivo de busca: encontrar pelo menos dois candidatos 9:16 nativos fortes, preferencialmente MPB. Isso é um alvo de pesquisa, não uma quota que justifique baixar a régua. Se não houver exemplos que cumpram os critérios, documentar as buscas, os candidatos inspecionados, por que foram descartados e manter a lacuna explicitamente aberta.

Para cada candidato vertical, registrar:
- dimensões do arquivo e proporção do canvas;
- limites da área de conteúdo ativa em múltiplos momentos;
- se a composição usa de fato a altura do quadro;
- se texto, imagem, movimento e hierarquia foram pensados para vertical;
- distinção entre 9:16 nativo, crop, letterbox, faixa dentro de canvas e simples legenda.

### B. Tracking real sobre footage móvel
M221–M230 melhorou a taxonomia, mas não demonstrou tracking real de footage móvel. Buscar pelo menos um candidato que possa comprovar aderência de texto/elemento a um objeto ou região de uma filmagem que se move.

Não chamar de tracking:
- texto fixo em screen-space com o rosto passando atrás;
- z-order ou recorte estático;
- máscara animada desenhada manualmente;
- objeto coreografado ao redor de um aparelho parado;
- texto ancorado em plano de cena 3D inteiramente construído;
- parallax de camadas sem rastreamento de footage.

Quando houver candidato:
- selecionar janela que mostre movimento suficiente da câmera e/ou do objeto;
- registrar quadros antes/durante/depois, com coordenadas/posição relativa do elemento e pontos de referência do footage;
- demonstrar aderência persistente apesar de translação, rotação, escala, perspectiva ou oclusão;
- identificar se o método provável é planar, ponto/feature tracking, máscara assistida ou outro;
- declarar limites e confiança. Se nenhum caso passar, declarar “não demonstrado”; não promover um caso aproximado por conveniência.

### C. Variedade e qualidade
Evitar dez variações de tipografia central sobre fundo estático. Procurar combinações que ampliem o repertório do motor: integração com pessoas/objetos, profundidade, 2.5D/3D, deformação, transições com matéria, colagem, composição vertical, máscaras e movimento de câmera. Não sacrificar qualidade, autoria ou rastreabilidade para preencher categorias.

## Protocolo de inspeção
Manter:
- passagem integral em velocidade normal, áudio muted quando não houver validação de áudio, log JSON completo;
- contato 1 fps;
- 4 fps cobrindo 100% da duração;
- três janelas 8 fps escolhidas por eventos relevantes;
- microevento 12 fps quando houver transformação rápida que justifique;
- crops ampliados para tipografia, tracking, máscaras, oclusões ou detalhes pequenos.

Não aumentar a taxa indiscriminadamente. A seleção inteligente de janelas é mais importante que produzir imagens em excesso.

Separar numericamente:
1. FPS original e frames totais do arquivo;
2. inventário computacional do vídeo;
3. quadros gerados em cada taxa;
4. quadros efetivamente inspecionados pela Muse;
5. capturas/crops adicionais.

Não usar “frame a frame” para descrever uma amostragem. Registrar intervalos, timestamps e quantidades por referência.

## Evidências e estrutura
Para cada M231–M240, publicar:
- análise individual com identificação, fonte direta, autoria graduada, status de acesso, dimensões, FPS, duração e SHA-256 local;
- inventário temporal e análise antes/durante/depois dos eventos importantes;
- leitura humanizada, defeitos e limitações;
- distinção explícita entre tracking, máscara, screen-space, z-order, parallax, ancoragem planar e cena 3D;
- transferência para o motor sem copiar obra, fonte, personagem ou asset;
- Style Card, Technique Card e Creative Principle Card relacionados;
- log JSON de passagem e player/evidências;
- registro de descartados, trocas e buscas de 9:16.

Entregar síntese do lote com três briefings originais e atualizar corpus, mapa de lacunas, índice e README. Os 19 extras continuam fora da contagem.

## Pacote verificável
- ZIP de evidências com contatos, folhas 4 fps, janelas 8 fps, microeventos 12 fps, crops e capturas de passagem.
- README e SHA256SUMS com caminhos relativos corretos.
- Conferir todos os hashes antes da publicação.
- Publicar Release, workflow e Actions Artifact; o workflow deve conferir tamanho/hash do ZIP de origem, quantidade de imagens e manifesto antes de subir o artifact.
- Parar e aguardar auditoria independente após publicar M231–M240.

## Regra de honestidade
Não inventar 9:16 nativo, tracking, autoria, licença, sincronismo ou inspeção. Resultado negativo documentado vale mais que evidência inflada. Não redistribuir os vídeos integrais protegidos; download para análise não é licença.

**Autorização termina em M240. Nenhuma etapa posterior está liberada por esta instrução.**