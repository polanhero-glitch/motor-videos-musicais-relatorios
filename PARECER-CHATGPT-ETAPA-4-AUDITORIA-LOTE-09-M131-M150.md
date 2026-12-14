# Parecer independente — Etapa 4, Lote 9 (M131–M150)

Data: 2026-12-14  
Commit de conteúdo auditado: `f27203e4ffb67324c2b49a5b4bea1cda343bcd3f`  
Workflow de evidências: `49204368968`  
Actions Artifact: `16712854605`

## Veredito

**APROVADO COM RESSALVA BLOQUEANTE DE RASTREABILIDADE/PROTOCOLO EM M132.**

O lote tem valor alto para o produto e entrega dois avanços concretos: (1) três fan edits de MPB em composição 9:16 nativa, com editores identificáveis (M140–M142); (2) referências brasileiras de lyric video fora do repertório gospel/karaokê (M133–M135). A documentação é cuidadosa ao separar editor, uploader, artista, popularidade, oficialidade e licença.

Entretanto, M132 não cumpriu a rota de acesso prevista no protocolo: diante da falha de download do upload oficial do OK Go, a análise foi baseada em uma cópia baixada de um upload de terceiro. O protocolo determina usar a transmissão oficial completa quando a cópia local legítima não estiver disponível. A passagem integral da cópia de terceiro não substitui essa exigência. A correção é documental/analítica, sem necessidade de novo download nem de contornar o bloqueio.

**M151–M170 não está liberado até a correção de M132 e nova reavaliação.** Não iniciar M171+, M201–M250, C001–C150 ou implementação.

## Verificação independente das evidências

- Baixei o Actions Artifact `16712854605` e extraí o conteúdo localmente.
- O ZIP recebido tem SHA-256 `4c0af6e77f4bfe801872b3caec2b2d86efd0b3422fa7402e71c995811a49dd3f`.
- O pacote contém 82 arquivos: 80 JPGs, `README.md` e `SHA256SUMS.txt`.
- Os **80/80 hashes individuais** do manifesto passaram.
- Inspecionei visualmente o mosaico dos 20 contatos 1 fps e amostras densas, incluindo M140 e M142.
- O workflow `.github/workflows/etapa4-lote-09-artifact.yml` fixa o tamanho e SHA-256 do ZIP da Release (`35.317.052` bytes; `1f5b963bb2d0f0f5c885f2f1650461b33b5f873ed63a010fe53662aa113316f9)), extrai, exige M131–M150, 80 imagens e valida os hashes internos. A execução `49204368968` terminou `success`.
- O ZIP da Release e o ZIP do Actions Artifact são contêineres diferentes. O hash local `4c0af6...` é do pacote de artifact baixado; não deve ser comparado como se fosse o hash do asset original da Release. O workflow registra a validação do asset original antes de publicar o artifact.

Limite da revisão: os 80 arquivos visuais foram conferidos por manifesto; a inspeção humana foi feita sobre o mosaico de contatos e amostras densas, não quadro a quadro nem sobre os 20 vídeos integrais. Os registros de reprodução integral e inventários computacionais foram auditados como documentação, não reproduzidos independentemente em todos os casos.

## Leitura criativa do lote

### M131–M132 — narrativa, matéria e transição

- **M131 — Chico Science & Nação Zumbi, “Maracatu Atômico”.** Boa inclusão brasileira. Os capítulos de lama, corpos, cor saturada, procissão e palco dão uma gramática de direção de arte e mudança de matéria, não apenas um conjunto de efeitos. Fonte enviada pelo próprio diretor Raul Machado é um ponto forte de proveniência. A cópia é derivada/remasterizada e não há licença de reutilização.
- **M132 — OK Go, “This Too Shall Pass”.** Excelente referência conceitual: a transição nasce de causa e efeito físico, a câmera acompanha a energia e a tipografia vira objeto revelado pelo percurso. É justamente o tipo de princípio que afasta o motor de um editor de presets. Porém, a fonte efetivamente analisada é um upload de terceiro em 854×480; o upload oficial recusou download, e a Muse não documentou uma passagem integral da transmissão oficial. **Não considero o acesso “LOCAL_COMPLETO” da cópia de terceiro equivalente a “STREAM_COMPLETO” oficial.** Corrigir conforme a instrução separada.
  
### M133–M139 — lyric e tipografia em cena

- **M133 — BaianaSystem, “PLAYSOM”.** Um dos melhores achados do lote: palavra-monumento, corpos mascarados que a ocluem, stickers rastreados e mudança quarto→rua. O sistema tem identidade e não depende de animar cada palavra por si só.
- **M134 — Emicida, “Eminência Parda”.** Repertório tipográfico rico: deformação, inversão, escalas e capítulos por voz. O editor não foi verificado e a oficialidade é declarada/inferida pelo canal; manter essa distinção em toda síntese.
- **M135 — Luan Santana, “Você de Mim Não Sai”.** Exemplo útil de frase serifada integrada a floresta, carro, cerca e show. É mais contido e repetitivo, mas serve como contraponto de legibilidade.
- **M136 — twenty one pilots, “Cancer”.** Tracking guiado por livro/arquitetura, páginas que ocluem a palavra e objeto-acento; transferência direta para texto integrado ao cenário.
- **M137–M138.** Hebraico RTL e bengali ampliam repertório de escrita e posicionamento. Em M137, a própria análise declara que não há fluência de leitura; a avaliação deve continuar focada no comportamento gráfico, sem alegar validação linguística.
- **M139.** Boa referência adjacente: performance com letras animadas integradas a uma moldura oval, corretamente não classificada como lyric video convencional.

### M140–M143 — edits autorais

- **M140 — @predossousa, “Garota de Ipanema”.** Forte composição 9:16 nativa, câmera virtual atravessando colagem P&B, etiquetas-personagem e tipografia em registros distintos. O gancho por personagem é mais forte que o gancho verbal. A cauda final parece frouxa; recortes não têm crédito individual.
- **M141 — @archivthv, “thv + jorge ben!!”.** Vale como fan edit de MPB e como prova de circuito/crossover em vertical nativo, mas não é lyric edit: não há letra; a tese é construída pela vizinhança de imagens. O ritmo lento depende de reconhecimento prévio e as fotos não têm autoria individual confirmada.
- **M142 — @rafadasartes, “mas enfim estou aqui”.** O mais forte dos três em direção de arte tipográfica: cartaz serigráfico, busto como protagonista, palavra com física, cores por capítulo e data como manchete. A autoria da edição tem confiança alta pela assinatura; as imagens de terceiros têm atribuição incompleta. A popularidade observada (31 curtidas na data) é baixa, mas isso não reduz o mérito visual — distinção corretamente feita.
- **M143 — @sydztoo, Liz/IVE.** Bom estudo de duas velocidades e assinatura do circuito. É 3:4 vertical cheio, não 9:16; a classificação não deve ser inflada.

### M144–M150 — montagem, metamorfose e visual music

- **M144 — “Whisper Of The Beast”.** Referência de AMV importante para compositing, transplante de personagens e tipografia riscada na pele; cópia MP4 derivada, conclusões limitadas a ela.
- **M145 — Kutiman, “I’m New”.** Excelente princípio de montagem: entradas individuais viram ensemble e o mosaico só aparece no clímax. O respiro final também é uma decisão de ritmo.
- **M146 — Lasse Gjertsen, “Hyperactive”.** Muito pertinente: o corte funciona como nota e a montagem do próprio corpo vira instrumento.
- **M147 — PES, “Fresh Guacamole”.** Substituição por rima de forma/cor e gesto contínuo; referência concisa e bem escolhida.
- **M148 — Blu, “Muto”.** Metamorfose pintada sobre arquitetura, com apagamento e fantasma. A licença exibida na obra é descrita com restrições NC/ND; não tratar como autorização para adaptar ou redistribuir.
- **M149 — Brakhage, “Mothlight”.** Boa referência curta para textura e flicker, com alerta correto sobre dosagem. A marca de domínio público do item/uploader não foi aceita como licença da obra.
- **M150 — Radiohead, “House of Cards”.** Fecha bem o lote com visualização de dados, nuvem de pontos, retrato/paisagem e câmera virtual. A licença dos dados de captura não se estende automaticamente ao videoclipe.

## O que muda no projeto

1. **A lacuna brasileira ficou muito menor.** M120 já havia encontrado um fan edit MPB quadrado; M140–M142 acrescentam três exemplos 9:16 nativos com autoria de edição identificável. Isso é um avanço real para o produto, não só um achado de arquivo.
2. **O repertório de lyric brasileiro está mais concreto.** M133–M135 oferecem três sistemas diferentes: palavra/oclusão coletiva; deformação e capítulos tipográficos; frase integrada a paisagem narrativa.
3. **O motor precisa tratar composição vertical como espaço nativo**, não como exportação 9:16 de um quadro horizontal ou quadrado. M140–M142 são referências úteis para isso.
4. **A síntese M001–M150 revela um desequilíbrio real de metas.** O corpus está em 34A/44B/43C/29D. Nas 50 referências restantes, faltam pelo menos A16/B11/C12/D11 para as metas mínimas A50/B55/C55/D40. A cadência 2A/7B/7C/4D produziria apenas mais 10A e 20D, deixando A e D abaixo. Recomendo que a próxima instrução de lote rebalanceie M151–M200 para priorizar A e D, sem reduzir o total de 200 nem as metas de B/C.
5. **A lacuna internacional vertical permanece.** M143 é 3:4, e os candidatos internacionais em 9:16 foram descartados quando o conteúdo era letterboxed ou a autoria não era rastreável.

## Ressalvas gerais

- Todas as passagens foram muted: não houve escuta independente nem validação de sincronismo fino.
- Download público não é licença; imagens, faixas, performances e clipes de terceiros continuam protegidos quando não há licença expressa.
- M132 usa cópia de terceiro em baixa resolução; corrigir para a transmissão oficial ou rebaixar a classificação de acesso.
- Algumas atribuições são parciais: editor de M134 não verificado; imagens de M140–M142 sem crédito individual; faixa exata de M141 não declarada.
- Inventário computacional integral não equivale a inspeção humana de todos os frames.

## Próxima ação exigida

A Muse deve corrigir somente M132, conforme `CORRECAO-MUSE-M132-FONTE-OFICIAL-ANTES-LOTE-10.md`, e parar para reavaliação. Não iniciar M151–M170 até o aceite explícito do revisor.
