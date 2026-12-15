# Instrução à Muse — R8-B1-R3-D1 Fase D: três provas originais de alto nível

Data: 15/12/2026  
Commit de referência revisado: `3fae1f4174ffa1412b432b249ebfa7009120b728`  
Status: `PHASE_D_AUTHORIZED`

## 1. Parecer e autorização

A revisão independente das correções A–C concluiu **PASS DOCUMENTAL COM LIMITAÇÃO DE VERIFICAÇÃO VISUAL DIRETA**. A Fase D está autorizada.

Achados verificados no repositório:
- Os seis edits externos estão explicitamente classificados como `ACCESS_BASIS_UNVERIFIED` e excluídos como base de produção da Fase D. Nenhum novo download foi feito.
- O índice contém exatamente 396 registros de frame: 60 + 60 + 60 + 120 + 36 + 60. Todos estão marcados `VIEWED`; nenhum `UNREADABLE`, `DUPLICATE` ou `MISSING` consta no índice. Timestamps, células de contact sheet e SHA-256 completos das seis fontes estão registrados.
- O dossiê aprofunda transições consecutivas de M236, M241 e M243, separando observações de hipóteses.
- O ChatGPT verificou a estrutura documental e a consistência aritmética do índice; **não teve acesso aos vídeos/contact sheets locais e não afirma ter assistido ou validado visualmente os 396 frames**.

A limitação acima não bloqueia a Fase D porque as seis referências externas não serão usadas como assets, base de composição, coreografia ou modelo direto. A Fase D será inteiramente original, baseada em princípios gerais de motion design e no estudo do material próprio de Angelo (Cigana II) apenas como contexto de direção/linguagem — sem reutilizar quadros, footage, áudio, assets ou sequência. Se o arquivo Cigana II não estiver disponível ou sua proveniência não puder ser confirmada, não bloquear a execução: seguir com material original/sintético da equipe.

## 2. Objetivo: sair da documentação e demonstrar execução

Produzir **três provas originais em movimento**, privadas e locais, distintas entre si, silenciosas, cada uma com 2–4 segundos, 1080×1920, 30 fps. O objetivo não é cumprir uma lista de efeitos no papel: é demonstrar domínio visual e técnico que não apareceu nas provas rejeitadas R3-C1.

A Muse tem autonomia para escolher ferramentas e soluções entre os recursos já disponíveis. Não pedir aprovação intermediária para decisões técnicas/criativas rotineiras. Não voltar a abrir uma rodada de pesquisa documental antes de executar as provas.

## 3. Direções técnicas mínimas — qualidade, não templates

As três provas devem ter problemas visuais e soluções diferentes. Use estas direções como requisitos de diversidade; a execução concreta é decisão da Muse:

1. **Tipografia espacial integrada:** palavra/frase original tratada como objeto no espaço, com perspectiva tridimensional convincente, movimento de câmera ou plano, iluminação/sombreamento coerentes e oclusão real por elemento original. Não basta rotacionar texto plano, aplicar glow ou fazer letras aparecerem.
2. **Transformação contínua de matéria/forma:** transformação não rígida ou morph legível entre estados, com continuidade temporal, volume/material/luz coerentes e estados intermediários convincentes. Não basta trocar uma forma por outra com dissolve, partículas decorativas ou corte.
3. **Cena multicamada com câmera e profundidade:** movimento de câmera ou travelling virtual através de planos com parallax de taxas diferentes, passagem/oclusão de elementos entre profundidades e integração espacial. Tipografia pode participar como elemento do mundo, não como legenda sobreposta. Não basta zoom de uma imagem plana.

Pode combinar técnicas adicionais — deformação, máscaras, refração, distorção, partículas estruturais, fluidos, fumaça, luz, textura, extrusão, tracking — quando contribuírem para a ideia e forem executáveis. Não incluir efeito apenas para marcar checklist.

## 4. Originalidade e proveniência

- Todo asset visual, fonte, modelo, textura, áudio (não usar áudio), dependência e elemento incorporado deve ser próprio, criado pela equipe, sintético ou ter origem/licença compatível documentada.
- Não usar qualquer frame, trecho, áudio, textura, layout, composição, coreografia, timing distintivo ou asset dos seis edits externos. Não os usar como fundo, guia, referência de câmera ou modelo de animação.
- Não usar material de terceiros de Cigana II como asset. O edit pode ser consultado apenas como obra própria de Angelo para entender sua linguagem; a execução deve usar elementos originais/sintéticos.
- Não copiar nem imitar identidade reconhecível de criadores ou artistas.
- Não usar/clonar/sintetizar/imitar voz de Angelo ou de qualquer artista.
- Não baixar novos assets, instalar ferramentas/fontes/plugins/modelos/dependências, contratar, comprar, contatar terceiros ou usar serviços externos.
- Não usar música ou conteúdo do manifesto `R8-B1-R1-M1`. Esta etapa é silenciosa e independente do sincronismo musical.

## 5. Critérios eliminatórios

Reprovar e refazer internamente antes da entrega se qualquer prova:
- parecer básica, cosmética, genérica, estática com movimento superficial, simples colagem ou imitação;
- depender de texto básico sobre fundo, fade/zoom/glitch genérico, partículas decorativas ou transição pronta como efeito protagonista;
- apresentar perspectiva sem coerência, oclusão falsa, sombras/luz inconsistentes, deformação com saltos, flicker, clipping, aliasing severo, frames faltantes ou leitura tipográfica quebrada;
- não tiver estados intermediários visualmente convincentes;
- for apenas uma variação de paleta/texto/fundo da outra prova.

A qualidade deve aparecer no vídeo em movimento, não só em frames bonitos ou na descrição técnica. Se a VM não suportar uma técnica, substituir por outra solução original de complexidade equivalente, sem instalar dependências e sem reduzir silenciosamente o nível pretendido.

## 6. QA obrigatório e evidências

Para cada prova:
- registrar arquivo, duração, resolução, FPS, contagem real de frames, codec, parâmetros, ferramentas/versões já disponíveis, configuração e seed quando aplicável;
- calcular SHA-256 real do arquivo final e dos assets/fontes relevantes;
- inspecionar todos os frames e rever em velocidade normal e lenta os eventos críticos;
- produzir contact sheet sequencial privada/local e relatório de defeitos/correções;
- verificar continuidade, easing, perspectiva, profundidade, oclusão, integração de camadas, luz/material, tipografia/shaping, legibilidade em tela de celular e integridade do render;
- registrar limitações, falhas, tentativas descartadas e qualquer diferença entre plano e resultado;
- entregar os três vídeos e evidências visuais reais a Angelo para avaliação. GitHub recebe apenas documentação sanitizada, nunca mídia protegida ou material local que não deva ser publicado.

Não declarar padrão profissional validado. O resultado será uma demonstração técnica submetida ao julgamento visual de Angelo.

## 7. Entregáveis e parada

- `PROVA-ORIGINAL-01`, `PROVA-ORIGINAL-02`, `PROVA-ORIGINAL-03` (2–4 s cada, 1080×1920, 30 fps, sem áudio), locais/privadas.
- Contact sheets e evidências locais de inspeção frame a frame.
- `RELATORIO-PROVAS-ORIGINAIS-R8-B1-R3-D1.md`, com rastreabilidade princípio→solução, originalidade, QA, hashes, defeitos, correções e limitações.
- Atualizar README, Estado Atual e Plano Mestre.

**Parar após entregar as três provas e evidências a Angelo.** Não iniciar roteiro, storyboard, animatic, vídeo musical, edição de `Chove Chuva`, `DIAGNOSTIC_PREVIEW`, `FINAL_EDIT_RENDER`, escala 30–60 s/faixa completa ou R9. O manifesto `R8-B1-R1-M1` permanece intacto e sem uso nesta fase. E4 humano REV2, REQ-SIN-06 e G1/G2/G3 permanecem inalterados.

O objetivo é simples: menos promessa documental, mais demonstração visual executada.