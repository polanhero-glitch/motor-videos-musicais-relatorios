# Parecer independente — Etapa 4, Lote 10 (M151–M170)

Data: 2026-12-14  
Commit auditado: `12fe87cf54d77bc0d776eb1b7e50923c0b0f427a`  
Workflow de evidências: `49303449713`  
Actions Artifact: `16757574900`

## Veredito

**APROVADO COM RESSALVAS. M151–M170 aceito. M171–M190 liberado exclusivamente.**

A entrega cumpre a distribuição rebalanceada de 6A/4B/5C/5D, preserva a contagem de 20 referências oficiais, documenta 20 análises, 60 fichas (Style/Technique/Creative Principle), quatro arquivos de trocas, síntese cumulativa e três briefings originais. O corpus declarado passa a 170 referências completas (40A/48B/48C/34D). A revisão confirma a coerência documental e a integridade do pacote de evidências.

## Auditoria técnica independente do pacote

Baixei o Actions Artifact `16757574900` diretamente do GitHub:

- ZIP recebido: 27.135.078 bytes.
- SHA-256 calculado localmente: `ef7081489df500cc543f4433e126bf8a171c6dbd51baf5e256a3128e0c6dcaad`.
- Digest declarado pelo GitHub: `sha256:ef7081489df500cc543f4433e126bf8a171c6dbd51baf5e256a3128e0c6dcaad`.
- Conteúdo: 82 entradas — 80 JPGs, README e SHA256SUMS.
- Verificação interna: 80/80 imagens e README passaram; 81 entradas verificadas no manifesto, sem falhas.
- Folhas de contato 1 fps das 20 referências foram montadas e inspecionadas visualmente em conjunto.

O ZIP da Release declarado no repositório tem 27.142.010 bytes e SHA-256 `01b786852e8bf961dbf3096472c945047f07b98dc52dc98460be24367720c52c`. Ele não é byte a byte o mesmo arquivo que o ZIP do Actions Artifact: o workflow baixa a Release, valida tamanho e SHA exatos, extrai, verifica as 80 imagens e então publica o Artifact. O job `publicar-artifact` terminou com sucesso. Portanto, a diferença de tamanho/hash entre o ZIP da Release e o ZIP empacotado pelo GitHub Actions não é, por si, divergência de integridade.

## Avaliação do conteúdo

A seleção cumpre o rebalanceamento sem inflar as categorias com referências adjacentes. Os quatro B são lyric videos diretos; a categoria C inclui fan edits identificados por seus editores e formatos corretamente descritos; D traz sistemas visuais contemporâneos com regras legíveis.

### Referências de maior valor para o produto

- **M151 — Emicida, “Boa Esperança”:** espaço como agente narrativo e inversão de poder sem trocar o cenário. Excelente princípio de direção de arte para um edit que faz o ambiente “acusar” o conteúdo da letra.
- **M157 — Céu & Liniker, “Via Láctea”:** letra ancorada em um mundo 3D que evolui; a gota que vira planeta é uma transformação visual memorável. O próprio relatório reconhece riscos de contraste/legibilidade.
- **M158 — Caetano Veloso, “O Quereres”:** antítese semântica convertida em hierarquia tipográfica. É uma das referências mais diretamente transferíveis a lyric edits de MPB.
- **M159 — Dua Lipa, “Levitating”:** câmera que atravessa uma palavra cromada e usa oclusão para dar profundidade à leitura.
- **M161 — @predossousa, “O Velho e a Flor”:** referência mais direta de fan edit MPB vertical deste lote: pergunta inicial, esvaziamento do quadro, objeto por verso e payoff tipográfico. O retorno do mesmo editor de M140 foi justificado por obra e regra visual diferentes; não deve ser tratado como descoberta de um editor novo.
- **M163 — The Weeknd, “The Party & The After Party”:** colagem de papel, objetos que nomeiam versos e câmera sobre uma mesa. Excelente ponte para a estética de recortes, sombras e câmera virtual que o usuário apontou como inspiração complementar. A cauda vazia de aproximadamente nove segundos foi corretamente registrada como defeito, não como virtude.
- **M166 — Rosana Urbes, “Guida”:** metamorfose de desenho sem corte e retorno da cor como mudança emocional.
- **M168 — Max Cooper, “Order From Chaos”:** sistema generativo dividido em capítulos, com regra visual clara.
- **M170 — Robert Löbel, “Wind”:** uma única regra física aplicada ao corpo e ao cenário; bom exemplo de efeito autoral com custo potencialmente menor.

Os três briefings combinam referências sem simplesmente copiar um vídeo: “A pergunta esvazia a casa”, “Centro imóvel, palavra atravessada” e “O vento inclina a letra”. São transferências úteis para MPB e lyric edits.

## Ressalvas e limites

1. **Áudio:** todas as passagens foram muted. Não há validação auditiva, análise de interpretação musical nem sincronismo fino. Envelopes e metadados computacionais não substituem escuta.
2. **Inspeção humana:** 1 fps integral e duas folhas densas por referência são amostragem visual documentada, não inspeção humana de todos os frames. O inventário computacional completo permanece no workspace; o repositório publica CSVs resumidos.
3. **Resolução e origem:** cópias de análise em até 720p/formato de plataforma não equivalem necessariamente a masters. A conclusão visual fica limitada à cópia examinada.
4. **Formato:** M161 é 9:16 nativo; M162 é quase quadrado, M163 quadrado, M164 tem canvas 9:16 com conteúdo letterboxed e M165 é aproximadamente 3:4. O lote não resolve a lacuna de fan edit internacional 9:16 nativo.
5. **Autoria/officialidade:** M158 tem officialidade média-alta, não certeza absoluta; M170 é atribuído via distribuidora; M161 é retorno de editor já presente em M140. Manter essas gradações.
6. **Direitos:** disponibilidade para assistir ou baixar não concede licença de reutilização. Não usar músicas, vídeos, recortes ou ilustrações de terceiros no produto final sem direitos adequados.
7. **Passagens e VM:** o relatório reconhece contenção de CPU e paredes de passagem superiores à duração nominal em algumas execuções. Isso deve permanecer transparente; não transformar o log em prova de playback humano contínuo sem considerar os limites descritos.
8. **Fichas:** confirmei a presença e a ligação documental dos 60 destinos no índice/commit; não abri individualmente os 60 documentos nesta auditoria. A avaliação de conteúdo foi feita pelas 20 análises, síntese, índices e evidências visuais.

## Referências extras enviadas pelo usuário

Os cinco links TikTok e os 14 links YouTube (19 no total) **não foram analisados nesta entrega**. Isso não invalida o lote oficial e é correto mantê-los fora das quotas M001–M200 e M201–M250. Entretanto, a pendência deve ser executada em bloco complementar explícito, com status individual de acesso, autoria, formato, duração, timestamps e observação visual. Não presumir que foram assistidos. A próxima etapa deve prever esse bloco sem substituir nem reduzir as 20 referências oficiais M171–M190.

## Autorização seguinte

A Muse está autorizada a executar **somente M171–M190**, com distribuição obrigatória **6A/4B/5C/5D**, mantendo o protocolo de análise e parada para auditoria.

Em paralelo ou como adendo separado, fica solicitada a análise dos **19 links extras do usuário**, sem numeração M, sem alterar quotas e sem misturar seus resultados às 20 referências oficiais. Se algum vídeo não puder ser acessado integralmente, registrar PARCIAL ou NÃO ACESSÍVEL e não simular análise.

M191–M200, M201–M250, C001–C150 e qualquer implementação continuam bloqueados até novas avaliações e autorizações.