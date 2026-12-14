# Parecer independente — Auditoria do Lote 16 (M231–M240)

Data: 2026-12-14  
Commit de conteúdo auditado: `c14e4c5b126665bc385b394f05c1cf8aa67f2a00`  
Workflow: `49356709840`  
Actions Artifact: `16792792380`

## Veredito

**APROVADO COM RESSALVAS. M241–M250 LIBERADO EXCLUSIVAMENTE.**

A entrega cumpre os objetivos centrais do Lote 16: dez fan edits completos, cinco brasileiros e cinco internacionais; busca específica por 9:16 nativo; análise de aderência de tipografia a footage móvel; amostragem ampliada; dez logs de passagem; fichas, síntese, corpus, índice, trocas/descartados e pacote de evidências.

## 1. Integridade e rastreabilidade

- Commit de conteúdo: `c14e4c5b126665bc385b394f05c1cf8aa67f2a00`.
- Workflow de publicação: `49356709840`; job `publicar-artifact` concluído com sucesso.
- Artifact: `16792792380`, 15.245.288 bytes.
- SHA-256 do ZIP baixado: `3f52586e396556fd5e50487a061a0bbf07af79d3220d345c02ffd2d8c08cb322`, igual ao digest publicado pelo GitHub.
- ZIP: 122 JPGs + README + SHA256SUMS. **122/122 arquivos do manifesto passaram na verificação.**
- Dez análises individuais, 30 fichas (Style/Technique/Creative Principle), síntese, corpus, índice, README, duas listas de trocas/descartados, dez notas de inventário, dez inventários CSV, dez métricas JSON, dez envelopes de áudio, dez logs JSON e dez players HTML.
- Logs M231–M240: todos `ended=true`; posição final igual à duração; velocidade registrada em 1×; zero seeks. M233 teve `waiting` antes de `playing`, mas terminou normalmente.
- A Muse declara 2.491 quadros gerados e inspecionados. A soma é apresentada nas análises por referência. Minha inspeção independente cobriu as folhas de contato, amostragem densa e crops do pacote, não cada um dos 2.491 quadros isoladamente nem reprodução independente dos dez vídeos integrais.

## 2. Composição e qualidade de seleção

Composição correta: cinco brasileiros (2 MPB, 1 pagode, 2 rap) e cinco internacionais. Não há duplicação de obra; o retorno de @predossousa em M231 é justificado por ser obra nova e referência vertical MPB relevante, embora o editor já conste no corpus. Autoria é graduada, não presumida.

O lote tem qualidade desigual, mas isso foi registrado:
- M231 é referência forte de vertical MPB, embora a segunda metade seja quase toda preta e contenha frase pequena por tempo prolongado.
- M232 tem sistema tipográfico disciplinado, mas é quadrado e alguns trechos de palavra isolada se alongam.
- M233 é curta, minimalista e tecnicamente simples; válida como contraste, não como referência de alta complexidade.
- M234 é tipografia 4:3 com repertório maior, mas não é vertical.
- M235 tem canvas 9:16 com faixa horizontal de aproximadamente 1080×606; foi corretamente classificada como não nativa.
- M236 é a segunda referência vertical nativa forte, com frase que tomba/empilha/deita.
- M237 é retrato 0,77:1, não 9:16; tem longa duração e trechos de tipografia pequena.
- M238 é gameplay 16:9, selecionado pela aderência espacial da palavra ao cenário.
- M239 tem linguagem visual coerente de interface/desktop e baixo cortisol, mas é ~5:4.
- M240 é kinetic typography quadrada, longa, com repetição como sistema; a abertura é lenta.

## 3. Resultado vertical nativo

**Meta do lote atingida: 2/10 candidatos fortes; acumulado 2/40 em M201–M240.**

- **M231 — Marina Lima, “Não Sei Dançar”:** 1080×1920, 30 fps, 13,567 s. A análise mediu a área ativa em vários instantes: colagem usa a altura inteira no ato principal; o esvaziamento posterior é uma escolha narrativa, não letterbox. Colagem P&B, câmera virtual/parallax, manuscrita e letras-recorte.
- **M236 — Tame Impala, “Dracula”:** 1080×1920, vertical nativo, tipografia inclinada/tombada e escala que explora a altura.

A classificação de M235 como canvas vertical com faixa horizontal e M237 como retrato 0,77:1 é correta. Não inflar formato foi tão importante quanto encontrar os dois exemplos.

## 4. Aderência/tracking — M238

M238 (Valorant × “NO”, Meghan Trainor) é a melhor evidência de aderência a footage móvel deste lote.

A sequência descrita e documentada mostra a palavra “UNTOUCHABLE” plantada no corredor; a câmera gira, a palavra mantém relação espacial e perspectiva com referências do mapa, encolhe e sai do quadro por movimento de câmera; um personagem atravessa à frente e a oclui. Há uma segunda plantação no piso com a câmera recuando/girando. A folha densa 8/12 fps e o crop permitem acompanhar o evento.

**Classificação independente: aderência espacial a footage móvel demonstrada, com ressalva de método.** O resultado é compatível com objeto ancorado no cenário, mas a evidência visual não distingue tracker automático/3D de keyframes manuais bem ajustados. Portanto:
- não declarar que o editor usou tracking automático;
- não declarar qual software ou algoritmo foi usado;
- não confundir o resultado com texto screen-space ou z-order simples;
- manter método como NÃO DEMONSTRADO.

Este é um avanço real em relação aos lotes anteriores, nos quais a evidência de tracking de footage não era robusta.

## 5. Amostragem e integridade de método

O protocolo 1 fps + 4 fps cobrindo 100% + três janelas 8 fps + microevento 12 fps + crops foi executado. A documentação distingue inventário computacional, quadros gerados e quadros inspecionados. Não há alegação de inspeção de todos os frames originais.

Amostragem é suficiente para a etapa de pesquisa visual. Não elevar indiscriminadamente a taxa no último lote; selecionar janelas com base nos eventos e produzir crops legíveis.

## 6. Ressalvas que permanecem

1. **Vertical ainda raro:** 2/40 no bloco M201–M240. Há exemplos válidos, mas ainda é uma amostra pequena para definir uma linguagem vertical universal.
2. **Método de tracking:** M238 demonstra aderência visual, não prova se o movimento foi produzido por tracker ou keyframes. Tracking em footage fotográfico e tracking com deformação/oclusão complexa seguem sem prova.
3. **Amostragem:** 4/8/12 fps é amostragem, não inspeção humana de cada frame. A contagem de 2.491 é a soma declarada nas análises, não inspeção independente minha de cada quadro.
4. **Qualidade desigual:** M233 é simples; M231 tem longa cauda vazia; M237 é longo com texto pequeno; M240 tem abertura lenta. Referências foram escolhidas por contribuição técnica específica, não como exemplos integrais perfeitos.
5. **Áudio:** muted; nenhum sincronismo fino com voz, sílabas ou batidas foi validado.
6. **Direitos:** não foi demonstrada licença de reutilização para música, gameplay, imagens ou outros elementos de terceiros. Download para análise não é licença.
7. **Autoria:** graduação prudente deve continuar, sobretudo quando não há declaração textual do editor.

## 7. Autorização

**Muse está autorizada a executar somente M241–M250**, o último lote do corpus M201–M250.

Objetivos:
- cinco brasileiros e cinco internacionais, sem repetir obra/editor de M001–M240 nem os 19 extras do usuário;
- prioridade clara para MPB brasileira: buscar pelo menos três referências MPB fortes como objetivo de seleção, sem preencher quota com material fraco ou agregadores;
- continuar procurando 9:16 nativo, mas sem exigir que o lote encontre um número artificial;
- procurar tracking de footage móvel com método mais esclarecido, se houver evidência pública; não inventar método;
- diversificar técnicas e evitar redundância de tipografia central sobre fundo estático;
- manter 1/4/8/12 fps, crops, logs, hashes e separação entre inventário e inspeção;
- publicar síntese final M201–M250, mapa de lacunas atualizado, índice, corpus e pacote verificável;
- parar após M250 e aguardar auditoria independente.

**M241–M250 é a única etapa liberada.** C001–C150, arquitetura, protótipos, experimentos e implementação continuam bloqueados até auditoria final do corpus M001–M250 e autorização posterior.

---
Auditoria independente baseada no commit, análises, logs, folhas/crops e pacote de evidências publicados.