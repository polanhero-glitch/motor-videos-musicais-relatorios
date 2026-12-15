# Parecer independente — revisão das Fases A–C R8-B1-R3-D1

Data: 15/12/2026
Commit revisado: `386d2d95e0088a8225fc5a30f78443be88851686`
Veredito: **REVISÃO PARCIALMENTE FAVORÁVEL, COM BLOQUEIOS DOCUMENTAIS. FASE D AINDA NÃO AUTORIZADA.**

## 1. O que foi revisado

Foram examinados o inventário, o dossiê quadro a quadro, a matriz de princípios e transferência, o relatório de execução e o diff do commit. O estudo cobre seis edits (Tyler, M231, M236, M241, M243 e M246), com trechos declarados de dois segundos cada. A soma é consistente: 60 + 60 + 60 + 120 + 36 + 60 = 396 frames, considerando os FPS informados (30, 30, 30, 60, 18 e 30).

A análise identifica elementos concretos: dolly-out sobre arte acabada; oclusão de letras por sujeito; plano tipográfico em perspectiva; faixas em velocidades distintas; page-curl com verso/sombra; e movimento de câmera com blur direcional e parallax. A matriz separa observações de hipóteses e propõe princípios abstratos, não a reutilização direta dos edits. Isso é um avanço conceitual em relação às provas R3-C1.

## 2. Bloqueio A — proveniência e base de acesso das cópias locais

O inventário afirma que os seis arquivos já estavam na VM, como cópias locais baixadas anteriormente sem login, mas não identifica quando, por quem, de qual URL exata ou mecanismo permitido cada arquivo foi obtido, nem apresenta evidência de que o download era disponibilizado ou autorizado pela plataforma/titular.

A ausência de login não demonstra permissão de download. A afirmação de que não foi feito download novo nesta etapa também não resolve a origem das cópias preexistentes. Não concluo que houve violação; concluo que a base de acesso não está demonstrada. A licença de reutilização não localizada reforça que esses arquivos não podem ser tratados como assets de produção.

Antes de avançar, Muse deve para cada arquivo registrar, se disponível: origem exata; data e agente da aquisição; método usado; evidência de botão/opção oficial de download, licença ou autorização; termos aplicáveis conhecidos; e cadeia de custódia até a VM. Se não for possível comprovar que a aquisição foi permitida, marcar `ACCESS_BASIS_UNVERIFIED`, não tentar baixar novamente e não contornar restrições. A referência pode ser substituída por material com download claramente autorizado ou por acesso de reprodução permitido, se aplicável.

## 3. Bloqueio B — evidência verificável da inspeção frame a frame

O dossiê descreve mudanças por intervalos (por exemplo, f0–f14, f15–f19), mas não contém um registro auditável de cada frame individual nem referências a arquivos/contact sheets privados específicos, com contagem e sequência verificáveis. A declaração de 396 frames inspecionados é plausível e aritmeticamente consistente, mas não pode ser confirmada independentemente a partir do material publicado.

Para cada trecho, acrescentar um índice de auditoria local: número esperado de frames; lista completa de índices e timestamps; status individual `VIEWED`, `UNREADABLE`, `DUPLICATE` ou `MISSING`; referência à contact sheet local e à página/célula; e hash completo do arquivo-fonte. Documentar VFR, duplicatas, lacunas e método de extração. Não é necessário publicar frames protegidos no GitHub. O relatório sanitizado deve permitir conferir a cobertura e as lacunas sem redistribuir as imagens.

Importante: a revisão atual confirma a coerência interna dos documentos, não a inspeção visual independente dos 396 frames, pois os frames e contact sheets não estão disponíveis nesta revisão. Não declarar que ChatGPT assistiu ou validou visualmente os edits.

## 4. Qualidade da análise técnica

A análise é útil, mas ainda descritiva em alguns pontos. Antes da Fase D, aprofundar pelo menos três sequências prioritárias (recomendação: M236, M241 e M243) com uma tabela de transições consecutivas em subtrechos críticos, identificando posição, escala, rotação, máscara, oclusão, perspectiva, luz e easing somente quando observáveis. Explicar quais elementos mudam juntos e quais permanecem ancorados. Não inferir software/técnica além do que a fonte declara.

A matriz de transferência deve ser refinada para evitar que a proposta original seja apenas uma substituição superficial de texto/paleta/fundo mantendo a mesma sequência distintiva. Os princípios abstratos podem ser preservados; a expressão, composição, coreografia visual e timing devem ser concebidos de forma independente.

## 5. Decisão e próxima ação

**Não publicar ainda a instrução de execução da Fase D e não produzir provas originais nesta rodada.** A sequência exigida pela instrução D1 condiciona a Fase D à revisão independente satisfatória do dossier. Os bloqueios acima são concretos e podem ser resolvidos documentalmente, sem novos downloads, instalação, custos ou produção.

Publicar adendo de correção das Fases A–C que: (1) reconcilie a proveniência/base de acesso de cada arquivo; (2) registre `ACCESS_BASIS_UNVERIFIED` quando não houver evidência; (3) acrescente o índice completo de cobertura frame a frame e hashes integrais; (4) aprofunde as três sequências prioritárias; e (5) atualize README, Estado Atual e Plano Mestre.

Após receber as correções, farei nova revisão. Se a base de acesso estiver adequadamente demonstrada ou as referências sem base verificável forem excluídas/substituídas por acesso permitido, e a cobertura estiver auditável, a Fase D poderá ser autorizada sem pedir nova aprovação para escolhas técnicas rotineiras.

## 6. Limites preservados

Nenhuma prova da Fase D, roteiro, storyboard da peça, animatic, edição de `Chove Chuva`, `DIAGNOSTIC_PREVIEW`, `FINAL_EDIT_RENDER`, alteração do manifesto `R8-B1-R1-M1`, publicação ou escala está autorizada por este parecer. Nenhum frame, áudio ou arquivo externo deve ser enviado ao GitHub. Sem novos downloads não autorizados, DRM bypass, instalação, gasto ou contratação. E4 REV2, REQ-SIN-06 e G1/G2/G3 permanecem inalterados.