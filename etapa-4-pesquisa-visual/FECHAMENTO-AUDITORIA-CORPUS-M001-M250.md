# Fechamento das pendências de auditoria do corpus M001–M250

**Data:** 2026-12-14/15 · **Instrução:** `INSTRUCAO-MUSE-FECHAMENTO-AUDITORIA-CORPUS-M001-M250.md` (commit ccbd6eb) · **Natureza:** inventário e consolidação documental da Muse — **não é auditoria independente** e não apaga ressalvas. Matriz completa: [MATRIZ-STATUS-M001-M250-FECHAMENTO.md](MATRIZ-STATUS-M001-M250-FECHAMENTO.md). Índice de acesso V: [etapa-vertical/INDICE-ACESSO-AUDITORIA-VISUAL-V001-V050.md](etapa-vertical/INDICE-ACESSO-AUDITORIA-VISUAL-V001-V050.md).

## Achado central (divergência com a premissa da instrução)

A instrução registrava M191–M200 (Lote 12) e M241–M250 (Lote 17) como “aguardando auditoria final”. Conferindo o repositório remoto, **ambos já têm parecer independente publicado e aprovado com ressalvas**:

- Lote 12: `PARECER-CHATGPT-ETAPA-4-AUDITORIA-LOTE-12-M191-M200-E-19-EXTRAS.md` — “APROVADO COM RESSALVAS”, corpus de 200 fechado em 50A/55B/55C/40D, artifact e manifesto verificados pelo revisor.
- Lote 17: `PARECER-CHATGPT-ETAPA-4-AUDITORIA-LOTE-17-M241-M250.md` — “APROVADO COM RESSALVAS. CORPUS PRINCIPAL M001–M250 ENCERRADO”, 25+25, 127 JPGs e manifesto verificados, logs conferidos.

Portanto não há lote M aguardando auditoria. O que restava era defasagem de cabeçalhos de estado (README da Etapa 4 ainda dizia Lote 17 aguardando; corpus/LOTE-12/síntese M200 ainda diziam aguardando auditoria) — corrigida neste fechamento apenas nos documentos de estado/índice, sem tocar análises, sínteses históricas ou classificações.

**Opinião da Muse para alinhar com o revisor:** o corpus M está fechado com ressalvas e não deve ser reaberto por perfeccionismo documental. As pendências restantes são editoriais menores e limites declarados (áudio muted, licença, tracking, vertical raro), que devem virar requisitos/hipóteses da especificação, não novas rodadas de auditoria caso a caso.

## Status por lote

| Lote | Faixa | Parecer independente | Status de fechamento |
|---|---|---|---|
| Piloto+1 | M001–M010 | Aprovado com ressalvas | Fechado com ressalvas |
| 2 | M011–M020 | Aprovado com ressalvas | Fechado com ressalvas |
| 3 | M021–M030 | Aprovado com ressalvas | Fechado com ressalvas |
| 4 | M031–M050 | Aprovado com ressalvas (após correção de ligação de fichas) | Fechado com ressalvas |
| 5 | M051–M070 | Aprovado com ressalvas | Fechado com ressalvas |
| 6 | M071–M090 | Aprovado com ressalvas | Fechado com ressalvas |
| 7 | M091–M110 | Aprovado com ressalvas (correção M104 aceita) | Fechado com ressalvas |
| 8 | M111–M130 | Aprovado com ressalvas | Fechado com ressalvas |
| 9 | M131–M150 | Aprovado com ressalva bloqueante M132, resolvida por substituição M132S | Fechado com ressalvas; M132 PARCIAL fora, M132S conta |
| 10 | M151–M170 | Aprovado com ressalvas | Fechado com ressalvas |
| 11 | M171–M190 + 19 extras | Aprovado com ressalvas | Fechado com ressalvas; extras fora da conta |
| 12 | M191–M200 | Aprovado com ressalvas | Fechado com ressalvas (200 = 50A/55B/55C/40D) |
| 13 | M201–M210 | Aprovado com ressalvas | Fechado com ressalvas (amostragem pré-correção) |
| 14 | M211–M220 | Aprovado com ressalvas | Fechado com ressalvas |
| 15 | M221–M230 | Aprovado com ressalvas | Fechado com ressalvas |
| 16 | M231–M240 | Aprovado com ressalvas | Fechado com ressalvas |
| 17 | M241–M250 | Aprovado com ressalvas, corpus encerrado | Fechado com ressalvas (25 BR + 25 intl) |

## Fechamento dirigido

- **M191–M200:** 10/10 análises, fichas, logs `ended=true`, síntese e índice coerentes (4A/3B/2C/1D; 5 profundos/5 intermediários); evidências 40 JPGs com manifesto verificado pelo revisor. Ressalvas coerentes entre análise e síntese (480p M196, animadores não creditados, direção por fonte secundária, proporções C sem inflar).
- **M241–M250:** 10/10 completas, fichas completas, evidências 127 JPGs/manifesto verificados pelo revisor. **Os 2.677 quadros são inspeção visual humana amostral declarada** (soma dos totais por ID: BR 1.600 + intl 1.077), separados do inventário computacional de 12.274 frames decodificados; a descrição publicada está correta e não infla. Imprecisão menor de convenção: crops entram no total na frente BR e ficam fora na intl — registrada, sem recontagem.
- **Demais lotes:** inventário mecânico completo na matriz; nenhuma ficha/análise ausente; nenhum link Markdown quebrado dentro da Etapa 4 (o link para o redirecionamento estratégico resolve na raiz do repositório remoto).

## Pendências fechadas neste documento

1. Estado real dos 250 IDs inventariado linha a linha (matriz), com M132/M132S e 19 extras explícitos.
2. Premissa “lotes 12 e 17 aguardando auditoria” corrigida com evidência dos pareceres publicados.
3. Cabeçalhos de estado harmonizados (README Etapa 4, índice de aprendizado, estado do projeto) apontando para este fechamento.
4. Índice de acesso V001–V050 preparado para a auditoria visual independente, sem antecipar veredito.

## Pendências restantes (explícitas, não bloqueantes do fechamento M)

- **Editoriais menores, sem reabrir aprovação:** ligação Style/Technique citada só pelo Princípio em 17 análises antigas (M001–M004, M011–M020, M024–M026; fichas existem e índice linka M031+); manifesto do Lote 4 sem tabela por arquivo (hashes dentro do ZIP); `metricas-resumo` sem campo `sha256` em 14 IDs (hash consta na análise); fps das densas não declarado em 14 IDs antigos; duplicatas genéricas idênticas em M071/M072; convenção de contagem de crops BR×intl no bloco fan edits. Correção só se revisor/proprietário pedirem, em escrita agrupada.
- **Limites declarados do corpus:** áudio muted em todo o corpus (sem escuta, sincronismo fino, beat/palavra/sílaba validados); licença de reutilização não localizada em geral (download/publicação ≠ licença; exceções declaradas caso a caso); inventários integrais frame a frame só no workspace, resumos publicados; cópias de plataforma não são masters; vertical 9:16 nativo forte raro (3/50 no bloco fan edits); tracking fotográfico móvel não demonstrado (M238 é aderência com método indeterminado); amostragem do Lote 13 anterior à correção 4/8/12 fps.
- **Fora do M:** auditoria visual independente V001–V050 segue com o revisor (parecer individual/consolidado pendente); V3 de proveniência segue proposta pendente de aprovação do proprietário (E 0/47/3), frente caso a caso encerrada.

## O que o corpus sustenta — e o que não sustenta

- **Observação:** gramáticas visuais e técnicas documentadas por referência/lote (tipografia protagonista e integrada, câmera viva, oclusão/z-order, máscaras, colagem/pôster, kinetic type, recomposição vertical), com evidências e timestamps.
- **Inferência:** princípios e briefings transferíveis registrados nas sínteses; devem virar capacidades/requisitos verificáveis na especificação, não cópia de obras/assets.
- **Hipótese a testar (E3/E4/E5):** sincronismo fino palavra/sílaba, tracking fotográfico, legibilidade formal, desempenho em 40–60 s, foto/vídeo real complexo. Nada disso está provado pelo corpus.

## Parecer de fechamento da Muse

**Corpus M001–M250 fechado com ressalvas** (250 contabilizadas; M132 PARCIAL fora; 19 extras fora), pronto para o revisor confirmar o encerramento e para, depois do parecer visual V e de decisão do proprietário, alimentar a Especificação Integrada. Não iniciar especificação, arquitetura ou implementação automaticamente. Parada para revisão do revisor e do proprietário.
