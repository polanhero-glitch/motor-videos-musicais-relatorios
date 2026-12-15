# Instrução à Muse — R8-B1-R2: prévia visual diagnóstica de alto nível

Data: 15/12/2026  
Base: execução R8-B1-R1 e aprovação explícita de sincronismo comunicada por Angelo para o manifesto exato `R8-B1-R1-M1`.  
Escopo: uma prévia visual diagnóstica privada/local de 14,2 s. Não é render final nem autorização de publicação.

## 1. Estado de aprovação — registrar sem ampliar

Angelo assistiu ao teste de sincronismo de “Chove Chuva” e declarou: **“Está perfeito. Sincronia aprovada para o manifesto exato.”**

Registrar no ambiente privado/local um evento append-only `SYNC_APPROVED`, ligado ao identificador exato `R8-B1-R1-M1`, incluindo:
- identidade do aprovador e declaração literal;
- data/hora da aprovação, conforme registro disponível;
- referência inequívoca ao teste entregue e ao manifesto;
- hash/identificador do manifesto completo local, sem publicar o hash de mídia no GitHub;
- indicação de que a aprovação cobre somente o fonograma, recorte, letra, tempos e parâmetros congelados nesse manifesto.

Não inferir nem inventar timestamp, hash, assinatura ou evidência ausente. Se a ligação inequívoca ao manifesto/teste exato não puder ser demonstrada, parar e reportar a lacuna; não pedir repetição da aprovação já comunicada sem antes identificar a divergência concreta.

## 2. Trabalho autorizado agora

Gerar **somente uma `DIAGNOSTIC_PREVIEW` visual**, privada/local, para o piloto musical congelado:
- Música/fonograma: a mesma gravação de “Chove Chuva” já estudada.
- Manifesto: `R8-B1-R1-M1`.
- Recorte: 28,0–42,2 s da faixa, duração exata 14,2 s.
- Formato: 1080×1920, 30 fps, 426 quadros nominais, duração preservada conforme manifesto/timebase.
- Áudio: usar exatamente o áudio aprovado, sem substituir, regravar, recortar novamente, deslocar, acelerar, desacelerar, equalizar, remixar, separar novamente ou alterar ganho/tempo. Não gerar stems novos.
- Voz: nenhuma voz de Angelo; nenhuma clonagem, síntese, imitação ou separação isolada da voz de Jorge Ben.
- Escopo: visualização e avaliação privadas/local por Angelo e equipe autorizada.

A aprovação de sincronismo é um gate satisfeito para este manifesto; não é aprovação visual, licença de terceiros, autorização para render final ou autorização para publicar.

## 3. Direção de qualidade — máximo nível profissional

A Muse tem autonomia para escolher e executar a melhor direção de arte, composição, paleta, tipografia, linguagem de movimento, ritmo visual e narrativa para este trecho, sem pedir aprovação para decisões criativas rotineiras. O objetivo não é apenas demonstrar que o motor renderiza: é produzir uma peça curta que pareça um edit musical deliberado, autoral e profissional, com identidade visual memorável e acabamento consistente.

Critérios obrigatórios:
- Conceito visual unificado, com ideia central legível e progressão visual intencional ao longo dos 14,2 s.
- Hierarquia tipográfica forte, composição precisa, espaçamento, alinhamento, contraste e legibilidade em tela de celular.
- Sincronismo perceptível entre eventos visuais e as ocorrências já aprovadas, sem alterar os tempos do manifesto.
- Movimento com aceleração/desaceleração deliberadas, continuidade, peso e repouso; nada de animação genérica ou movimento gratuito.
- Transições motivadas pela música e pela composição; evitar cortes, flashes, tremores, zooms ou partículas usados apenas como decoração.
- Profundidade e camadas quando agregarem sentido; preservar leitura e foco do elemento protagonista.
- Cor, textura, luz, máscaras, deformações e efeitos usados com controle; sem clipping, banding, serrilhado, artefatos, flicker, ghosting ou elementos que disputem com a mensagem.
- Consistência de design entre quadros; nenhum elemento deve surgir, desaparecer, saltar ou mudar de escala/posição sem intenção.
- Safe areas de interface de TikTok/Reels, sem texto ou elemento essencial encostado às bordas ou coberto por controles.
- Acessibilidade visual: contraste suficiente, texto legível, sem flashes rápidos ou padrões perigosos. Evitar estrobos e cortes de luminância agressivos.
- Nada de marcas, imagens, fontes, vídeos, samples ou assets de terceiros sem proveniência/licença adequada. Preferir criação original e recursos já disponíveis/autorizados localmente.
- Não usar letra integral ou acrescentar texto que não esteja autorizado no manifesto. Se houver texto de letra, usar somente as ocorrências estritamente necessárias já cobertas pelo manifesto e manter fidelidade literal; não inventar versos.

A Muse deve escolher uma direção criativa coerente com a música e com o repertório visual do projeto, em vez de imitar literalmente um vídeo de referência ou empilhar efeitos. A prioridade é impacto visual com clareza, sofisticação e intenção.

## 4. Processo de produção e inspeção

1. Congelar uma ficha de direção de arte/treatment antes do render, com conceito, paleta, tipografia, composição, gramática de movimento, cenas e relação com os eventos sincronizados. Pode ser sucinta, mas específica.
2. Verificar disponibilidade e proveniência dos assets locais. Não baixar, instalar, comprar, contratar, contatar prestadores ou usar serviços externos.
3. Produzir a prévia diagnóstica em ambiente privado/local, mantendo o manifesto de áudio imutável.
4. Inspecionar o vídeo inteiro em velocidade normal e quadro a quadro; gerar contact sheets em momentos representativos e verificar todas as transições e eventos tipográficos críticos.
5. Executar QA técnico: resolução, orientação, fps/timebase, duração, integridade de áudio, ausência de drift introduzido, decodificação integral, quadros duplicados/perdidos, black frames, corrupção, clipping, sincronismo A/V, safe areas e integridade do arquivo.
6. Executar QA visual: tipografia, acentos/diacríticos, shaping, legibilidade, hierarquia, composição, continuidade, ritmo, transições, contraste, artefatos, flicker, flashes, consistência e acabamento em tela de celular.
7. Registrar defeitos por severidade, corrigir e renderizar nova revisão da prévia, se necessário. Cada revisão deve ter ID/hash próprios e histórico preservado; nunca substituir silenciosamente a versão avaliada.
8. Reinspecionar a versão corrigida integralmente. Não declarar aprovado o que não foi efetivamente visto/medido.

## 5. Limites e gates

- `DIAGNOSTIC_PREVIEW` é o único render autorizado nesta instrução.
- **Não executar `FINAL_EDIT_RENDER`** nesta etapa. Após a prévia, entregar evidências e parar para revisão independente e avaliação visual de Angelo.
- Não iniciar versão de 30–60 s, faixa completa, R9 ou qualquer etapa subsequente automaticamente.
- Não publicar, postar, transmitir, distribuir, monetizar, enviar a terceiros, colocar em portfólio ou compartilhar áudio, vídeo, stems ou derivados.
- Não subir mídia, áudio, stems, letra integral, hashes de mídia ou URLs privadas ao GitHub. O repositório recebe somente documentação sanitizada.
- Não contratar, comprar, gastar, instalar dependências/modelos/fontes, baixar novos assets ou usar serviços externos.
- Não contornar DRM, paywall ou controles de acesso.
- A ressalva `RIGHTS_LICENSE_NOT_ESTABLISHED` permanece. A autorização interna `USER_AUTHORIZED_PRIVATE_USE` não é licença dos titulares. Manter `NO_PUBLICATION`.
- E4 humano REV2 permanece intacto; REQ-SIN-06/G1/G2/G3 continuam pendentes; não alegar validação independente de precisão.

## 6. Entregáveis e parada

Publicar no GitHub apenas documentação sanitizada:
- esta instrução executada, com status real;
- treatment/ficha de direção de arte;
- relatório de execução e QA;
- manifesto visual da prévia com versão, parâmetros e hashes do arquivo de saída, sem hashes/identificadores que exponham a mídia de origem;
- contact sheets ou evidências visuais não sensíveis, se apropriado e sem áudio/letra integral;
- lista de defeitos encontrados, correções e limitações;
- atualização de README, Estado Atual e Plano Mestre.

A prévia e todos os arquivos de mídia permanecem locais/privados. Ao concluir, parar. A próxima decisão será a revisão visual independente e a avaliação de Angelo; só depois poderá ser considerada a autorização separada para `FINAL_EDIT_RENDER`.

## 7. Critério de sucesso

Sucesso significa entregar uma prévia privada que:
1. preserve integralmente o sincronismo aprovado no manifesto exato;
2. apresente direção de arte coerente, original e profissional;
3. seja legível, estável, fluida e tecnicamente íntegra;
4. tenha QA visual e técnico documentado e reproduzível;
5. mantenha todas as restrições de privacidade, direitos, assets e escopo.

Um render concluído ou rápido, isoladamente, não constitui sucesso. Se algum critério não puder ser atendido, documentar a falha e parar sem mascará-la.
