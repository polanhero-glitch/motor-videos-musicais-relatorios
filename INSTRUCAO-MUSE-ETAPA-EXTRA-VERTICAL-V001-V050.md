# Registro de execução e encerramento — pesquisa vertical V001–V050

**Status em 14/12/2026: V001–V050 concluído pela Muse. V026–V050 foi entregue e publicado. Não executar novos vídeos ou buscas; a próxima etapa é auditoria independente.**

Esta etapa é complementar e separada do corpus principal M001–M250, que está encerrado. Use IDs próprios V001–V050. Não renumere, altere ou misture os registros M001–M250. Esta etapa continua sendo exclusivamente pesquisa documental/visual: sem protótipos, código de produto, experimentos executáveis, decisões de arquitetura ou implementação.

## Objetivo

Analisar **50 vídeos cuja obra-fonte seja vertical 9:16 de verdade**, em dois lotes de 25 referências:
- Lote extra 1: V001–V025 — entregue; sujeito a auditoria independente.
- Lote extra 2: V026–V050 — concluído e publicado; aguarda auditoria independente.

O foco é ampliar radicalmente a biblioteca de referências verticais do motor de vídeos musicais. A seleção deve cobrir diferentes temas, linguagens, gêneros e formas de produção: fan edits, lyrical videos, kinetic typography, videoclipes oficiais, visualizers, motion graphics, animação, AMV, manga animation, performance/live edit, colagem, narrativa visual, efeitos e experiências experimentais. Incluir referências brasileiras e internacionais, sem transformar uma divisão nacional rígida em motivo para aceitar material fraco.

## Regra eliminatória: vertical real

**Todos os 50 vídeos devem ser verticais 9:16 no próprio arquivo-fonte e concebidos/compostos para a coluna vertical.** Não basta aparecer dentro de um canvas 9:16.

Aceitar dimensões equivalentes a 9:16, por exemplo 540×960, 720×1280, 1080×1920 ou 2160×3840. Registrar resolução, proporção calculada, duração, fps, codec, fonte e hash do arquivo analisado.

Não aceitar como referência vertical:
- vídeo horizontal dentro de canvas 9:16;
- letterbox, pillarbox ou faixa horizontal ocupando apenas parte da tela;
- vídeo quadrado ou retrato de outra proporção apenas colocado em canvas 9:16;
- crop automático de uma obra horizontal, repost vertical de conteúdo horizontal ou adaptação cuja composição original não foi pensada para vertical;
- slideshow/foto estática com legenda simples, agregador, template genérico ou repost sem autoria/proveniência minimamente defensável.

Para cada vídeo, medir a **área ativa** em vários pontos: proporção do conteúdo relevante que realmente usa a altura e largura da coluna, presença de barras, margens vazias e trechos que abandonam a composição vertical. O arquivo pode ser tecnicamente 9:16 e ainda assim falhar como referência forte se a ação/tipografia ocupar só uma pequena faixa. Classificar separadamente:
1. arquivo 9:16 confirmado;
2. composição concebida para 9:16 confirmada;
3. uso efetivo da área vertical (altura/largura ativa e variação ao longo do tempo);
4. vertical forte ou vertical fraco — sem inflar a contagem.

**A proporção do arquivo é condição necessária, não suficiente.** Se houver dúvida sobre a origem vertical, não conte. Registre como candidato descartado ou pendência, nunca como aprovado.

## Diversidade de conteúdo e tema

Buscar deliberadamente variedade entre:
- fan edits de artistas, cinema, séries, anime, mangá, games, esportes, cultura pop e temas autorais;
- lyrical videos e kinetic typography (palavra, sílaba, verso, refrão);
- videoclipes oficiais e clipes musicais independentes, quando acessíveis publicamente para análise;
- visualizers, motion graphics, 2D/3D, tipografia 3D, colagem, mixed media e animação;
- performances, shows e footage real com edição vertical;
- efeitos, máscaras, recortes, rotoscopia, tracking, profundidade, parallax, câmera virtual, partículas, transições e narrativa.

A lista é campo de busca, não uma quota que justifique selecionar exemplos fracos. Evitar que os 25 de cada lote sejam todos fan edits de anime ou variações da mesma fórmula. Construir uma matriz de diversidade e explicar lacunas quando determinado tipo não render referência válida.

## Protocolo por referência

1. **Proveniência:** URL direta, plataforma, autor/editor/uploader, data/ano, título/obra/faixa, categoria e evidência de autoria. Graduar autoria (alta/média-alta/média/baixa) e excluir repost/agregador sem atribuição suficiente.
2. **Acesso e direitos:** acesso público sem contornar login, DRM, paywall, bot-check ou restrição. Registrar status. Não redistribuir vídeos protegidos. Download para análise não é licença; registrar direitos/licença como não demonstrados quando for o caso.
3. **Verificação de vertical:** ffprobe ou equivalente para resolução, fps, duração, codec e proporção; medir área ativa em diversos momentos; comprovar que não é horizontal embutido, crop ou letterbox. Salvar evidências legíveis da medição.
4. **Passagem integral:** assistir/reproduzir o vídeo completo em velocidade normal, sem áudio se necessário por direitos, com log de início, fim, duração, velocidade, pausas, buffering e seeks. Distinguir reprodução integral de amostragem de quadros.
5. **Inspeção visual:** contato 1 fps; 4 fps cobrindo 100% da duração; três janelas 8 fps (antes/durante/depois de evento relevante); 12 fps em microevento quando a velocidade/transição justificar; crops ampliados de detalhes. Se duração/volume exigir adaptação, explicar e obter aprovação antes de reduzir o protocolo.
6. **Inventário separado:** inventário computacional de frames, quadros gerados, quadros visualmente inspecionados e quadros de reprodução integral devem permanecer como métricas distintas. Nunca chamar amostragem de inspeção frame a frame.
7. **Análise:** inventário temporal; eventos de movimento; antes/durante/depois; direção/easing; camadas; máscara/oclusão; tipografia e legibilidade; câmera; cor/material; ritmo; uso da tela vertical; pontos fortes/fracos; técnica provável e grau de confiança.
8. **Tracking:** só declarar tracking se elemento permanecer espacialmente aderido a região/objeto de footage móvel em múltiplos quadros. Separar tracker, keyframes manuais, parenting em cena composta, planar tracking, screen-space, z-order, máscara, parallax e 3D construído. Se o método não puder ser provado, declarar indeterminado.
9. **Áudio:** se a passagem for muted ou não houver escuta, não afirmar sincronismo fino com voz, sílaba ou batida. Envelopes/onsets são métricas computacionais, não validação auditiva.
10. **Transferência:** extrair princípio visual e capacidade que o motor de vídeos musicais deverá suportar sem copiar personagens, marcas, footage, tipografia proprietária ou composição protegida.

## Entregáveis por lote

Para cada lote de 25:
- 25 análises individuais completas Vxxx;
- fichas de estilo/técnica/princípio quando a referência justificar;
- matriz de diversidade (tema, formato, categoria, gênero, origem, técnica);
- tabela de verificação 9:16 e área ativa por vídeo;
- lista de candidatos descartados, com motivo;
- síntese de padrões e lacunas;
- inventário e métricas computacionais;
- logs de passagem integral;
- folhas de contato 1/4/8/12 fps e crops;
- manifesto SHA-256 de todas as evidências;
- pacote ZIP reproduzível com README e manifesto;
- atualização do índice/README da etapa extra, sem alterar a contagem M001–M250.

A contagem deve separar: candidatos encontrados, candidatos inspecionados, candidatos descartados, vídeos aceitos, vídeos com 9:16 de arquivo confirmado, vídeos com composição vertical confirmada e verticais fortes. O lote só fecha com 25 vídeos aceitos, todos passando a regra eliminatória.

## Seleção e qualidade

A diversidade não substitui qualidade. Preferir referências com identidade visual clara, execução intencional, ritmo consistente, legibilidade, composição vertical bem resolvida e pelo menos uma contribuição transferível. Registrar defeitos e não tratar views/likes como qualidade. Não aceitar uma referência só para completar número. Se 25 não puderem ser encontrados dentro da régua e do prazo razoável de busca, parar e reportar a lacuna — não afrouxar a regra.

## Gate de autorização

### Lote V001–V025
Entregue em 14/12/2026. Não repetir a pesquisa. Aguardar/realizar auditoria independente das evidências conforme o plano-mestre.

### Agora: V026–V050
Executar o segundo lote de 25, já autorizado pela decisão mais recente do usuário. Repetir integralmente o protocolo e os critérios eliminatórios, conferir duplicação contra V001–V025, M001–M250 e extras do usuário, publicar análises/evidências/manifestos e registrar commit, Release, workflow, artifact, tamanho e digest. Não afrouxar a régua para completar a contagem.

### Depois de V050
Parar. Não iniciar V051+, C001–C150, nova busca de referências, pesquisa tecnológica, arquitetura, protótipos, experimentos ou implementação sem nova decisão explícita do usuário e conclusão das auditorias/gates aplicáveis. A busca adicional de referências pelo ChatGPT foi cancelada.

## Regra final

A finalidade desta etapa não é provar que existem 50 vídeos verticais a qualquer custo. É construir uma biblioteca vertical confiável e realmente diversa para o motor de vídeos musicais. **Se o arquivo não for 9:16 real ou a composição não for genuinamente vertical, ele não entra na contagem.**


## Encerramento da busca

V001–V050 está concluído. A busca adicional de referências foi encerrada por decisão do usuário. Não iniciar V051+, C001–C150 ou qualquer lote adicional. A tarefa seguinte é a auditoria independente das 50 referências e de suas evidências; não tratar a entrega da Muse como aprovação final.
