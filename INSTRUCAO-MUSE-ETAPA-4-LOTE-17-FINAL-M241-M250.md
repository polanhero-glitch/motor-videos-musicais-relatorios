# Instrução para Muse — Lote 17 final (M241–M250)

**Autorização limitada:** executar exclusivamente M241–M250. Este é o último lote do corpus M201–M250. Ao concluir, parar para auditoria. Não iniciar C001–C150, arquitetura, protótipos, experimentos ou implementação.

## Composição
- 10 fan edits reais: 5 brasileiros + 5 internacionais.
- Prioridade brasileira: **buscar pelo menos três referências fortes de MPB** como objetivo de seleção. Não é quota que justifique material fraco, agregadores, reposts ou legendas simples.
- Não duplicar obra/editor do corpus M001–M240 nem os 19 extras do usuário. Retorno de editor só com obra nova e justificativa clara.
- Graduar autoria e registrar evidência pública; não inferir autoria absoluta pela conta.

## Objetivos finais de pesquisa
1. Consolidar repertório transferível para MPB e formatos curtos, sem repetir excessivamente a mesma solução tipográfica.
2. Continuar a busca por 9:16 nativo real. Distinguir composição vertical concebida para a altura de canvas vertical com faixa horizontal, crop, letterbox ou legenda.
3. Buscar tracking de footage móvel em que seja possível esclarecer melhor o método ou, se não for possível, registrar exatamente o que a evidência permite afirmar.
4. Procurar diversidade: tracking/aderência, máscara, oclusão, câmera virtual, 2.5D/3D, tipografia em objeto, matéria, colagem, partículas/transições, interface e integração com pessoas/cenários. Não tentar cobrir cada categoria artificialmente.
5. Identificar lacunas que impedem uma decisão de arquitetura. Não propor solução técnica definitiva nesta etapa.

## Requisitos para tracking
Se houver candidato:
- mostrar antes/durante/depois em quadros consecutivos ou amostragem suficientemente densa;
- acompanhar coordenadas relativas do texto/elemento e referências do footage;
- documentar perspectiva, escala, rotação, oclusão e movimento de câmera;
- separar aderência visual demonstrada de método de produção conhecido;
- método só pode ser chamado de tracker/planar/3D se houver evidência independente; resultado visual isolado não prova software nem algoritmo;
- se não houver caso melhor que M238, declarar que M238 continua sendo a melhor evidência, com método indeterminado.

## Protocolo
Manter passagem integral muted em velocidade normal com log JSON; contato 1 fps; 4 fps cobrindo 100%; três janelas 8 fps; 12 fps em microevento justificado; crops ampliados quando necessário.

Não aumentar indiscriminadamente a taxa. Registrar separadamente:
- FPS original e frames totais;
- inventário computacional;
- quadros gerados por taxa;
- quadros efetivamente inspecionados;
- crops/capturas adicionais.

Não chamar amostragem de inspeção frame a frame.

## Entrega final
Para cada M241–M250:
- análise individual completa, fonte direta, status de acesso, duração, dimensão, FPS, SHA-256 local, autoria graduada e situação de licença;
- Style Card, Technique Card e Creative Principle Card;
- log JSON, player de passagem, nota de inventário, CSV e métricas;
- fontes e descartados documentados, com motivos de rejeição;
- distinção explícita entre vertical nativo/canvas vertical/faixa/crop;
- distinção explícita entre tracking, keyframes, screen-space, máscara, z-order, parallax e 3D;
- transferência criativa sem copiar obra, personagem, fonte ou asset.

Atualizar:
- síntese LOTE-17;
- corpus M201–M250 fechado em 25 brasileiros + 25 internacionais;
- mapa final de lacunas;
- índice de aprendizado;
- README;
- três briefings originais finais que combinem aprendizados do bloco sem repetir simplesmente os briefings anteriores.

## Evidências e parada
- ZIP de evidências, README e SHA256SUMS.
- Verificar todos os hashes, quantidade de imagens, caminhos e manifesto.
- Release, workflow e Actions Artifact com validação de integridade.
- Parar imediatamente após publicar M241–M250 e aguardar auditoria independente.

## Limite
Nenhuma etapa além de M250 está autorizada. C001–C150, arquitetura definitiva, protótipos, experimentos e implementação permanecem bloqueados até auditoria final e nova decisão.

**Honestidade > quota:** se não houver vertical nativo ou tracking de método conhecido, declarar a lacuna. Não fabricar certeza, licença, autoria ou sincronismo.