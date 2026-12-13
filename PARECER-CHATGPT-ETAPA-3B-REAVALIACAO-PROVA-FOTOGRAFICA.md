# Parecer técnico independente — reavaliação da Etapa 3B (prova fotográfica)

Data: 2026-12-13  
Repositório: `polanhero-glitch/motor-videos-musicais-relatorios`  
Artifact inspecionado: `etapa3b-foto-real-e-evidencias` (ID `16677980681`)  
Workflow: [49117519476](https://github.com/polanhero-glitch/motor-videos-musicais-relatorios/actions/runs/49117519476)  
Release: [etapa3b-foto-real](https://github.com/polanhero-glitch/motor-videos-musicais-relatorios/releases/tag/etapa3b-foto-real)

## Veredito

**APROVADA COM RESSALVAS COMO PROVA TÉCNICA DE INTEGRAÇÃO DE FOTOGRAFIA REAL, RECORTE, MÁSCARA E OCLUSÃO TIPOGRÁFICA.**

A pendência de transferência apontada no parecer anterior foi resolvida: o pacote próprio da Etapa 3B foi publicado, baixado e inspecionado. A prova visual funciona e demonstra de forma concreta o objeto fotográfico recortado em composição com tipografia atrás e na frente.

A aprovação é restrita a esse objetivo. Não é aprovação estética de nível profissional, não demonstra recorte universal, não prova vídeo real/rotoscopia e não transforma a Etapa 3 em teste de criatividade. A cena continua deliberadamente simples e controlada.

## 1. Integridade e inspeção dos binários

- Release `etapa3b-foto-real` publicada com asset `etapa3b_foto_real_para_artifact.zip` (12.686.200 bytes; SHA-256 informado pela Release: `9fcff2e8fcf29f444b19ed7771f3a6fc7f683374329108a12460b24975b71f82`).
- Workflow run `49117519476`: `completed / success`.
- Artifact baixado: `etapa3b-foto-real-e-evidencias`, ID `16677980681`, tamanho 12.685.930 bytes.
- ZIP do Artifact baixado: SHA-256 `91e1764d2b80db59f4afb0a05afcae9f60e8a723daa3897199cd6fc40999694b`.
- ZIP contém 15 entradas: relatório, origem/licença, manifesto, fotografia original, máscara alpha, recorte RGBA, seis imagens de conferência/chave e MP4.
- `sha256sum -c SHA256SUMS.txt`: **14/14 arquivos listados passaram**. O ZIP do Artifact e o ZIP da Release têm hashes diferentes porque são empacotamentos distintos; os arquivos internos cobertos pelo manifesto conferem.
- ffprobe no MP4: H.264, 1080×1920, 30 fps, 150 frames, 5,000 s, AAC. O áudio é declarado silencioso e não é parte da prova funcional de áudio.

## 2. Inspeção visual independente

Inspecionei a foto original, máscara, recorte RGBA sobre xadrez, composição em frames de 0,9 s, 2,0 s e 3,5 s, além do frame final de 4,6 s fornecido no pacote. Extraí também frames diretamente do MP4.

### Recorte

**Resultado positivo para este asset específico.**

- A silhueta geral do violão está preservada.
- Tarraxas, cabeça, fita azul, braço, corpo, ponte e detalhes principais continuam presentes.
- Os vãos da mão do violão aparecem transparentes no recorte.
- Não encontrei halo branco grosseiro ao redor da silhueta nas conferências em xadrez/magenta.
- Há resíduo claro/sombra sob a base e pequenas bordas suavizadas; no fundo creme ele se lê como sombra de contato. Isso é aceitável nesta prova, mas não deve ser confundido com alpha matting de precisão.
- As cordas claras sobre fundo branco podem desaparecer em trechos, conforme o próprio relatório reconhece.

O método GrabCut com sementes de cor funciona porque a foto tem fundo branco relativamente uniforme e o objeto tem cor/saturação distinta. A regra localizada para sombra inferior é específica à imagem. Não há base para generalizar o resultado a pessoas, cabelo, transparências, fundos complexos ou vídeo.

### Oclusão e composição

**Oclusão tecnicamente demonstrada.**

- A palavra grande “VIOLÃO” está atrás do violão e é encoberta pela máscara do objeto.
- “meu violão” é desenhado em primeiro plano, sobre a região inferior do objeto.
- A foto recortada recebe sombra, entrada com fade/subida e movimento leve de flutuação/escala.
- A composição mantém o crédito da foto visível no rodapé do frame final.

A ordem dos planos é coerente e comprova integração de mídia raster com a tipografia do pipeline. A máscara está realmente participando da composição; não é apenas uma imagem colocada sobre o texto.

### Qualidade estética

O resultado é visualmente limpo, organizado e com uma direção editorial consistente: paleta creme/terracota/verde, objeto central e tipografia serifada de destaque. A leitura está clara.

Mas a cena ainda é bastante estática. O violão permanece quase imóvel; o movimento é uma entrada, flutuação e respiração de escala discretas. A palavra de fundo desliza/assenta, e a tipografia frontal entra por clusters. Não há transformação visual complexa, montagem rítmica, transições elaboradas, deformação, partículas expressivas, vídeo em texto ou narrativa visual em múltiplas cenas.

Minha avaliação: **boa demonstração técnica de composição e recorte; demonstração criativa modesta.** Não considero este vídeo uma referência de qualidade final para os edits musicais pretendidos.

## 3. Código e técnica

A leitura de `recorte.py` confirma:
- GrabCut inicializado por retângulo e refinado com sementes de primeiro plano/fundo;
- classificação de pixels quase brancos/dessaturados como fundo certo;
- núcleo erodido como semente de primeiro plano;
- seleção do maior componente conectado;
- remoção localizada de sombra na faixa inferior;
- fechamento morfológico, erosão de 1 px e feather gaussiano de sigma 0,9.

O relatório não esconde as limitações do algoritmo. Isso é positivo: não vende o resultado como segmentação semântica universal.

A leitura de `cena_foto.py` confirma a ordem dos planos e o reaproveitamento do pipeline de texto HarfBuzz → glyph ID → FreeType. O código chama seis runs/shapings e anima a máscara por cluster sem re-shaping ingênuo de substrings. Isso é coerente com o objetivo tipográfico definido na Etapa 2.

O render reporta 65,9 s para 150 frames, cerca de 2,28 fps. Portanto, permanece renderização offline lenta, não tempo real. O determinismo t=4,6 está declarado e o relatório de clone limpo documenta igualdade byte a byte no ambiente controlado.

## 4. Reprodutibilidade: correção importante, mas não clone direto

A correção anterior foi parcialmente resolvida:
- `glyphid_var.c` agora aparece na árvore Git tanto na pasta principal da Etapa 3 quanto em `etapa-3b/codigo/`.
- O procedimento documenta compilação do helper, hashes das fontes externas e montagem de clone isolado.
- A Muse relata reprodução byte a byte do recorte, frame e MP4 após montar a estrutura esperada, usando a base corrigida da Etapa 3B.

Entretanto, o próprio documento `CLONE-LIMPO-FOTO-REAL.md` demonstra que **executar a prova diretamente a partir do layout publicado do repositório falha** com `ModuleNotFoundError: No module named 'cena'`. É necessário montar a estrutura `etapa-3/` esperada pelo import, copiar a base corrigida da Etapa 3B, instalar/fornecer as fontes externas e os assets.

Também está documentado que:
- a cena fotográfica não chama automaticamente o gate de fontes; o gate foi executado manualmente na demonstração;
- a reprodução integral depende de versões específicas das bibliotecas;
- o procedimento de recorte usa OpenCV e um venv externo;
- as fontes OFL e assets binários precisam ser fornecidos conforme os hashes.

Isso não invalida a demonstração — o procedimento alternativo foi documentado e reportado como reproduzido —, mas significa que ainda não há reprodução simples e autossuficiente a partir do clone público. Recomendo corrigir o caminho de import para a base versionada da Etapa 3B e chamar o gate de fontes antes de construir os runs. Não exijo isso para aceitar a prova limitada já demonstrada, mas registro como dívida técnica.

## 5. Licença e atribuição

O pacote identifica a fotografia como obra de PJ, Wikimedia Commons, CC BY-SA 3.0, informa a origem e exibe crédito no vídeo. O relatório também declara que a imagem foi recortada, redimensionada e composta.

A própria documentação reconhece que a cena e os frames derivados devem respeitar share-alike se forem distribuídos. Isso precisa ser mantido em qualquer publicação futura dos derivados. A presente inspeção verifica a presença do crédito e a documentação fornecida; não constitui parecer jurídico independente sobre a cadeia de licenciamento.

## 6. O que esta aprovação significa — e o que não significa

### Aprovado
1. Transferência do pacote próprio da prova fotográfica e integridade dos arquivos.
2. Integração de uma fotografia real no pipeline.
3. Recorte/máscara de um objeto rígido em fundo branco conhecido.
4. Composição com texto atrás do objeto e texto à frente.
5. Reaproveitamento do pipeline tipográfico baseado em glyph IDs.
6. Demonstração determinística e procedimento alternativo de reprodução documentado.

### Ainda não demonstrado
1. Segmentação robusta em fundos complexos ou sujeitos humanos.
2. Cabelo, transparência, motion tracking, rotoscopia ou vídeo real.
3. Sincronização com música real, voz ou sílabas.
4. Efeitos visuais avançados combinados em uma composição criativa.
5. Performance adequada para produção longa.
6. Qualidade estética comparável a edits profissionais de MPB.
7. Clone direto e autossuficiente sem montagem manual da estrutura e dependências externas.

## 7. Decisão final e próximo limite

**A pendência de evidência binária da Etapa 3B está resolvida. Aprovo a Etapa 3B com ressalvas, encerrando seu objetivo técnico limitado.** A prova de fotografia real, recorte e oclusão está efetivamente entregue e inspecionada.

Não autorizo interpretar isso como aprovação estética ou como sinal de que o motor está pronto para produzir os vídeos desejados. O próximo trabalho deve ser uma etapa separada de pesquisa visual aprofundada e exploração criativa: análise de referências reais, decomposição de técnicas e experimentos visuais deliberadamente ambiciosos. A Etapa 3B não deve ser prolongada indefinidamente para tentar virar esse teste criativo.

**Natureza da auditoria:** inspeção direta do Release, workflow, Artifact baixado, hashes internos, metadados ffprobe, foto original, máscara, recorte, frames e frames extraídos do MP4; leitura do relatório, origem/licença, código e procedimento de clone limpo. Não executei independentemente o render completo da Muse nem refiz o GrabCut nesta sessão; a reprodução em clone é avaliada a partir do procedimento e resultados registrados pela Muse.
