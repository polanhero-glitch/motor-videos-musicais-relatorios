# Parecer independente — Auditoria do Lote 4 (M031–M050)

Data: 2026-12-13

## Veredito

**Aprovação condicionada; não liberar M051–M070 ainda.**

A nova direção estratégica foi seguida de forma substancial. A composição publicada é exatamente 2 videoclipes/performance, 7 lyric/tipografia, 7 edits autorais e 4 motion/visualizers. A síntese cumulativa M001–M050 e a reclassificação M001–M030 foram publicadas. Entretanto, faltam seis fichas obrigatórias e o índice de aprendizado está desatualizado.

## 1. Evidências verificadas

- Workflow 49146750232: job publicar-artifact concluído com sucesso; as etapas de validação do ZIP, extração, conferência das evidências e upload terminaram com sucesso.
- Artifact etapa4-lote-04-evidencias, ID 16690132054, 31.204.703 bytes.
- SHA-256 do ZIP baixado: cc04ee0f07113f8ec8eaf37e95f7fa12b04792abbc42a006e1a90009a9770234, igual ao digest publicado pelo GitHub Actions.
- ZIP com 82 entradas: 80 JPGs + README + SHA256SUMS.
- Conferência independente do manifesto: **80/80 imagens com hash válido**.
- Inspecionei visualmente o mosaico das 20 folhas de contato 1 fps e conferi folhas densas/capturas disponíveis.

O ZIP do Release e o ZIP do Actions Artifact têm hashes externos diferentes porque são arquivos ZIP distintos. O workflow valida o arquivo do Release antes do upload; o artifact baixado tem digest próprio e seus 80 arquivos internos passam no manifesto. Isso não é, por si, divergência de evidência.

## 2. Aderência e qualidade

A distribuição está correta:
- M031–M032: videoclipes/performance;
- M033–M039: lyric/tipografia musical;
- M040–M046: edits autorais;
- M047–M050: motion/visualizers/experimentação.

Pontos fortes:
- Lyric/tipografia: M033 explora escala semântica; M034 transforma letra em placa, rótulo e mapa; M035 usa papel e personagem; M036 é contemplativo; M039 apresenta tategaki vertical; M047 integra palavra, personagem, máscara e glitch.
- Edits: M040 organiza por taxonomia; M041 constrói argumento por acúmulo; M042 usa capítulos de cor; M043 transforma um arquivo em mundo; M044 trabalha planos longos e luz crescente; M045 repete um gesto como refrão; M046 é a referência mais diretamente ligada ao formato vertical contemporâneo e ao gancho de feed.
- Motion: M038 oferece deformação tipográfica contínua; M048 projeção sobre relevo; M049 objetos vivos/stop-motion; M050 palavra física e gesto de descarte.
- Brasil/MPB: M031 e M032 oferecem intimidade sem palco; as transferências para samba/MPB são úteis e evitam copiar literalmente as obras.

A síntese M001–M050 contabiliza 24 referências A, 9 B, 8 C e 9 D; B+C+D passam a 52% do corpus, ante 27% em M001–M030. É um avanço real, mas a pesquisa ainda precisa preencher as lacunas diretamente ligadas ao produto.

## 3. Pendências bloqueadoras

### 3.1 Seis fichas ausentes — M044, M045 e M046

A regra exige três fichas por referência: Style Card, Technique Card e Princípio Criativo. As análises de M044, M045 e M046 só apontam para o Princípio Criativo. Buscas no repositório por STYLE-M044, TECH-M044, STYLE-M045, TECH-M045, STYLE-M046 e TECH-M046 não retornaram os arquivos correspondentes.

Criar uma Style Card e uma Technique Card para cada uma dessas três referências, com observações, timestamps/evidências, princípio transferível, limitações e alerta contra cópia. Atualizar as análises e o índice com os links reais. Não preencher fichas com generalidades ou hipóteses não sustentadas.

### 3.2 Índice desatualizado

INDICE-DE-APRENDIZADO.md ainda diz que o Lote 3 aguarda auditoria, embora README, corpus e síntese M001–M050 registrem M001–M050 como completas e o Lote 3 tenha sido aprovado. Atualizar estado e incluir M031–M050 e as fichas depois de criadas. O nome legado CORPUS-150-REFERENCIAS.md também deve ser descrito como corpus expandido M001–M200; não é necessário renomeá-lo agora.

## 4. Ressalvas para a curadoria seguinte

1. Áudio: todas as passagens integrais foram muted. Isso foi declarado com honestidade, mas não houve escuta nem validação de sincronismo fino. RMS/onsets não provam alinhamento de palavra, sílaba, respiração ou corte com a música.
2. Categorias adjacentes: M037 é tipografia infográfica/diegética, não lyric video com transcrição da letra; M038 é tipografia musical de frase única, não lyric video de canção extensa. São referências válidas para linguagem tipográfica, mas não devem ser contabilizadas como exemplos puros de lyric video.
3. Lacuna do produto: a síntese registra que ainda não foi localizado edit autoral de MPB verificável e que M046 é a exceção vertical mais próxima do feed. Manter essas lacunas como prioridade de busca.
4. Cópias: várias referências são SD/derivativas: M032 640×480; M042 320×240; M043 640×360; M044 360×240; M045 854×480; M031 854×480. Não extrapolar detalhes de master/alta resolução.
5. Direitos: licenças declaradas por uploaders de fanvids ou mashups não cobrem automaticamente filmes, programas, músicas e performances incorporados. Download não é licença de reutilização.
6. Gancho vertical: M040 e M041 são obras de convenção/fanvid com aberturas lentas; M042 é AMV 4:3 de baixa resolução; M046 é mais útil para o feed. Nas próximas análises, avaliar separadamente o contexto original e a adaptação potencial para 9:16.

## 5. Correções solicitadas antes de liberar M051–M070

1. Criar as seis fichas ausentes (STYLE/TECH M044, M045, M046).
2. Corrigir os links nas análises e no índice; verificar os 60 links de fichas M031–M050 e registrar a validação.
3. Atualizar o estado do Índice de Aprendizado para refletir Lotes 1–3 aprovados e Lote 4 aguardando correção final.
4. Acrescentar à síntese cumulativa uma nota de que M037/M038 são referências tipográficas adjacentes, não lyric videos convencionais.
5. Publicar um pequeno registro de correção e parar para nova conferência.

**Até essa correção, não iniciar M051–M070.** Nenhuma implementação, experimento ou pesquisa C001–C150 deve começar nesta etapa.

## 6. Conclusão

A composição nova foi aplicada com seriedade. Há estudos que ensinam diretamente a linguagem que queremos: palavra como escala, objeto, rótulo, coluna, personagem e cartão; edit como taxonomia, argumento, capítulo de cor, colagem e gesto-refrão.

A aprovação final depende de fechar as seis fichas e atualizar o índice. Depois disso, o Lote 4 poderá ser considerado aprovado e M051–M070 poderá começar sob auditoria normal.
