# Parecer independente — Lote 12 (M191–M200) e correções dos 19 extras

Data: 2026-12-14  
Commit auditado: `54c18988a5ebf22374cc45c171603a07f30192b5`  
Artifact Actions: `16774514986`  
Workflow: `49328022582`

## Veredito

**APROVADO COM RESSALVAS. M201–M250 LIBERADO exclusivamente.**

O Lote 12 fecha corretamente o corpus principal em 200 referências, com a distribuição final declarada de 50A/55B/55C/40D. A entrega está documentalmente organizada, tem evidência visual verificável e corrige de forma substancial a rastreabilidade dos 19 extras. Não há motivo para bloquear M201–M250.

A aprovação não autoriza C001–C150, protótipo, implementação ou experimento. Esses continuam bloqueados até a conclusão e auditoria do bloco M201–M250.

## 1. Integridade do pacote e evidências visuais

Baixei o Actions Artifact `16774514986`:

- ZIP recebido: 13.380.892 bytes.
- SHA-256 local: `8cbe0ca9ea99892eb2c374508763527811db7c86a9c841e36ba71355177d311b`, igual ao digest publicado pelo GitHub.
- 42 entradas: 40 JPGs + README + SHA256SUMS.
- 41 entradas do manifesto interno verificadas, sem divergências.
- Inspecionei visualmente a montagem das 10 folhas de contato de 1 fps.

O ZIP do Actions Artifact não é byte a byte o ZIP da Release. São embalagens distintas: a Release declarada tem 13.380.220 bytes e SHA-256 `382beeb852473490d59092a55c444093a336c7f46bec811204dee742c86b7806`; o workflow baixa essa Release, confere tamanho e SHA, extrai, exige 40 JPGs e valida o manifesto interno antes de publicar o Actions Artifact. O workflow `49328022582` e seu job `publicar-artifact` terminaram com sucesso. A diferença de tamanho/hash entre as duas embalagens é esperada e não constitui falha de integridade.

## 2. Auditoria documental do Lote 12

Conferi as dez análises M191–M200, síntese do lote, síntese cumulativa, corpus, índice, nota de evidências e estrutura do commit. O repositório contém:

- 10 análises individuais;
- 10 Style Cards;
- 10 Technique Cards;
- 10 Creative Principle Cards;
- 10 logs de passagem integral;
- 40 imagens de evidência, quatro por referência.

A distribuição está correta:

| ID | Referência | Território |
|---|---|---|
| M191 | Duda Beat — “Bixinho” | A |
| M192 | Elza Soares — “Mulher do Fim do Mundo” | A |
| M193 | Missy Elliott — “The Rain (Supa Dupa Fly)” | A |
| M194 | Jamiroquai — “Virtual Insanity” | A |
| M195 | Djavan — “Fato Consumado” (lyric oficial) | B |
| M196 | Cee Lo Green — “FUCK YOU” (lyric oficial) | B |
| M197 | Glass Animals — “Heat Waves” (lyrics) | B |
| M198 | Alcione — “A Loba”, @kah.editvm | C |
| M199 | “Singular”, @ravelly_oiedits | C |
| M200 | Boogarins — “Corredor Polonês” | D |

Os dez logs oficiais foram lidos: todos registram `ended=true`, posição final igual à duração e amostras de reprodução. Isso confirma a consistência documental dos logs; não significa que eu tenha reproduzido independentemente os dez vídeos integrais. A inspeção visual independente aqui foi das folhas de contato e capturas publicadas, não de cada frame.

## 3. Qualidade e valor de aprendizagem

### Referências mais valiosas para o motor

- **M194 — Virtual Insanity:** talvez a referência espacial mais forte deste lote. A regra é simples e difícil: o cenário se move enquanto o corpo negocia com ele. É diretamente transferível para composições com câmera virtual, camadas e texto ancorado em espaço móvel. A análise corretamente separa a observação da hipótese sobre os mecanismos de produção.
- **M195 — Fato Consumado:** referência brasileira direta de lyric video. A frase ondula, aparece progressivamente e se dissolve em poeira. O mérito é a economia; a fraqueza, também corretamente registrada, é a abertura longa e a repetição sem evolução.
- **M196 — FUCK YOU:** demonstra escala tipográfica como composição: frase maior que o quadro, empurrão de uma frase pela seguinte, tracking como pontuação e capítulos de cor. Excelente referência para tipografia cinética, desde que o motor mantenha legibilidade e repouso.
- **M197 — Heat Waves:** cada frase recebe um único truque semântico (espelho, sorriso, balão, ondulação) dentro de uma moldura persistente. É um bom exemplo de sistema visual coerente, mas a abertura de cerca de 28 segundos antes da letra não deve ser copiada para conteúdo de feed.
- **M198 — A Loba:** muito útil para MPB: pictograma por verso e substituição de letra por objeto. A autoria da edição está bem delimitada, sem atribuir automaticamente os pictogramas ao editor.
- **M200 — Corredor Polonês:** fecha o corpus com uma regra de metamorfose causal e escalada de escala, em paleta fechada. É um bom exemplo de como uma única regra sustenta uma peça longa sem depender de uma coleção aleatória de efeitos.

M191, M192 e M193 ampliam o repertório de performance, intimidade, presença e figurino-objeto. M199 acrescenta uma gramática de marcador de cor e câmera que atravessa texto, mas foi corretamente classificado como canvas 9:16 com conteúdo 4:5 letterboxed — não como conteúdo 9:16 nativo.

### O que o lote não prova

As análises são visuais. Os vídeos foram reproduzidos muted e não houve escuta independente. Portanto, nenhum sincronismo fino, acento de sílaba, batida ou correspondência palavra–canto foi validado. As medições de envelope/onsets são dados computacionais, não substitutos de audição humana.

As folhas de 1 fps e densas ajudam a cobrir a estrutura, mas não equivalem a inspeção humana de todos os frames. Cópias de plataforma de até 720p (M196 em 480p) não são masters. Download público não concede licença de reutilização.

## 4. Correção da rastreabilidade dos 19 extras

A correção é substancial e atende ao pedido documental que ficou pendente no Lote 11:

- 19 análises individuais continuam presentes;
- 19 logs JSON foram publicados;
- manifesto MD e CSV apresentam URL, arquivo, tamanho, codec, dimensões, FPS, duração, horário de coleta e hashes;
- os 19 logs foram lidos e parseados nesta auditoria;
- nos 19, `ended=true` e posição final = duração;
- os 19 itens permanecem fora das quotas M001–M200 e M201–M250.

**Ressalva de independência:** não recebi os 19 MP4s originais nem os logs originais separados do workspace de origem. Assim, pude verificar a presença, legibilidade e consistência dos 19 logs publicados, e conferir que o manifesto registra 19/19 hashes coincidentes; não pude recalcular pessoalmente os hashes dos MP4s nem comparar byte a byte cada log publicado com seu original no workspace. A afirmação de recálculo/cópia íntegra fica aceita como rastreabilidade documental fornecida pela Muse, não como reprodução independente minha. Isso não bloqueia o avanço.

## 5. Estado final do corpus

A contagem declarada está matematicamente correta: 50A + 55B + 55C + 40D = 200; B+C+D = 150 (75%). M132 original continua PARCIAL e fora da conta; M132S ocupa sua vaga. Os 19 extras seguem separados e não alteram as quotas.

O arquivo `CORPUS-150-REFERENCIAS.md` conserva o nome legado, mas o título e o conteúdo já o identificam como corpus de 200. Não é erro funcional; não renomear sem necessidade.

## 6. Autorização

A Muse está autorizada a iniciar **somente M201–M250**, no escopo já definido:

- 25 fan edits brasileiros, priorizando MPB;
- 25 fan edits internacionais;
- os 19 extras do usuário continuam fora dessa contagem;
- analisar e registrar autoria do editor, artista/faixa, fonte, proporção real do conteúdo, gancho, montagem, tipografia, máscaras, tracking, oclusão, profundidade, câmera, efeitos, cor, textura, relação com música (sem afirmar sincronismo sem escuta), payoff e originalidade;
- separar conteúdo 9:16 nativo de canvas letterboxed, 4:5, 3:4, quadrado ou paisagem;
- publicar evidências e três fichas por referência;
- trabalhar em lotes de dez e parar para auditoria ao final de cada lote.

**C001–C150, implementação, protótipo e experimentos continuam bloqueados.** A próxima autorização será decidida após a auditoria das 50 fan edits M201–M250.

---
Parecer independente do ChatGPT. A aprovação é documental e visual nos limites descritos; não equivale a validação auditiva, legal ou de implementação.
