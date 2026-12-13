# Parecer técnico independente — Etapa 3B

Data: 2026-12-13  
Repositório: `polanhero-glitch/motor-videos-musicais-relatorios`  
Base documental principal: commit `28a48e19c485d520617161cd08ecdfcf1e84f42e`.

## Veredito

**APROVADA PARCIALMENTE COMO INVESTIGAÇÃO TÉCNICA E PROGRESSO DE ENGENHARIA; NÃO APROVADA COMO ENTREGA BINÁRIA/REPRODUZÍVEL COMPLETA DA ETAPA 3B.**

A Etapa 3B contém trabalho tecnicamente útil: a correção proposta para localizar e validar fontes é bem direcionada; o perfil de desempenho identifica gargalos reais; e a prova fotográfica foi concebida com composição em planos, oclusão e tipografia reaproveitada do pipeline de glyph IDs.

Entretanto, a principal evidência visual da Etapa 3B — o MP4 de cinco segundos com fotografia real e seus frames — não está no commit nem no Artifact que foi possível baixar. Há também uma divergência material entre o estado declarado no relatório e o estado verificável do GitHub. Portanto, não considero concluída a transferência de evidências nem consigo aprovar visualmente a prova fotográfica.

## 1. O que foi verificado diretamente

### 1.1 Repositório e relatório

- O commit `28a48e19c485d520617161cd08ecdfcf1e84f42e` existe e contém a pasta `etapa-3-validacao-pratica/etapa-3b/`.
- O relatório consolidado descreve três frentes: reprodutibilidade, foto real e desempenho.
- O código e os relatórios textuais dessas frentes estão versionados.
- A árvore Git não contém os binários da prova fotográfica: não aparecem `foto-real/video/etapa3b_foto_real.mp4`, PNGs de conferência, foto original, máscara alpha ou recorte RGBA. O manifesto `foto-real/SHA256SUMS.txt` lista esses arquivos, mas a árvore do commit não os contém.

### 1.2 Release e Actions Artifact

A Release `etapa3-binarios` existe, com o asset `etapa3_binarios_para_artifact.zip`:

- tamanho: 19.937.624 bytes;
- SHA-256: `92933bba0a96993bcb2ca2e896f592c7d67ee085ff9858266ca96793febd4cf5`.

O workflow run `49116369755` terminou com sucesso e publicou o Artifact `etapa3-binarios-vertical-slice`, ID `16676623377`.

Baixei o Artifact e conferi seu SHA-256: `5523de579fcebb7e06e9000cb659af6c6f7c48fcc1a6a615e0ad4468ec21b007`. O ZIP contém exatamente nove entradas: MP4 original da Etapa 3, cinco PNGs-chave, WAV, manifest e LEIA-ME. O `sha256sum -c` passou para todos os itens. O MP4 foi confirmado por ffprobe como H.264, 1080×1920, 30 fps, 300 frames, 10 segundos.

**Esse Artifact comprova a transferência dos binários da Etapa 3 original, não da prova fotográfica da Etapa 3B.** O nome, o conteúdo e o YAML do workflow correspondem à vertical slice original. A Release também descreve explicitamente apenas os binários da Etapa 3.

A divergência é reforçada pelo próprio `RELATORIO-ETAPA-3B-FRENTE1.md`, que diz que o Artifact ainda não havia sido publicado e que a URL do asset e a execução do workflow continuavam pendentes. O workflow versionado na pasta `etapa-3b/workflow/` ainda contém `<TAG_A_DEFINIR>` e publica apenas o pacote da Etapa 3. Assim, o run informado não fecha a pendência de publicação da prova fotográfica.

### 1.3 Inspeção visual possível

Abri um frame real do Artifact baixado (`chave_t5.00_frase.png`). A composição original é limpa, legível e coerente, mas visualmente contida: fundo creme, arco com textura, título e frase. Isso confirma a impressão do usuário de que a vertical slice não era um teste de criatividade ou de sofisticação visual. Não uso esse frame como evidência da qualidade da nova cena fotográfica, pois ele não pertence à Etapa 3B.

## 2. Avaliação técnica por frente

### Frente 1 — reprodutibilidade

**Avaliação: direção correta; prova de clone limpo ainda precisa ser auditada contra o conteúdo efetivamente versionado.**

Pontos positivos:
- substituição de caminhos absolutos de fontes por raiz configurável;
- metadados de fontes com tamanho e SHA-256;
- gate pré-render para impedir uso silencioso de fonte ausente ou divergente;
- testes positivos e negativos descritos, inclusive render de frame em clone.

Pendência importante encontrada na árvore do commit:
- O teste `testar_reprodutibilidade.py` tenta compilar `codigo/glyphid_var.c` no clone.
- A árvore versionada de `etapa-3-validacao-pratica/etapa-3b/codigo/` não contém `glyphid_var.c`.
- O README também lista esse arquivo como parte da pasta de código, mas ele não aparece no commit consultado.

Se a listagem do commit é a fonte da verdade, o teste de clone não pode ser reproduzido como descrito: o compilador não terá o fonte C. O helper binário também não é versionado, o que é aceitável se o fonte estiver presente; neste caso, o fonte está ausente. Isso precisa ser corrigido ou explicado com uma dependência externa explícita e verificável.

Além disso, os testes reportados parecem validar um frame isolado, não um render completo de 300 frames no clone limpo. O relatório reconhece essa limitação. Portanto, a reprodução integral da cena continua não demonstrada.

### Frente 2 — fotografia real, recorte e oclusão

**Avaliação: abordagem promissora no código e na documentação; aprovação visual bloqueada pela ausência dos binários.**

O código descreve uma prova coerente:
- fotografia real de violão, sem pessoa/rosto;
- GrabCut com sementes de cor para fundo branco;
- máscara alpha com erosão e feather leve;
- texto gigante atrás do objeto recortado;
- fotografia animada com entrada, sombra, flutuação e variação de escala;
- texto em primeiro plano sobre a fotografia;
- reaproveitamento de shaping de run completo e rasterização por glyph ID.

O relatório também é honesto sobre os limites: fundo branco conhecido, objeto rígido, ausência de cabelo/pelo, fundo complexo, transparências e vídeo real. O recorte por cor é específico à fotografia escolhida; não deve ser generalizado para um sistema de segmentação universal.

Mas faltam os arquivos necessários para conferir:
- a fotografia original e seus metadados;
- a máscara alpha;
- o recorte RGBA;
- os frames antes/máscara/depois;
- o MP4 final.

O manifesto lista hashes, mas hash listado em texto não substitui o arquivo. Sem baixar os bytes não consigo validar a máscara, conferir halos/bordas, verificar se o objeto realmente oclui o texto como descrito, nem avaliar a qualidade da composição em movimento.

A licença CC BY-SA 3.0 e a atribuição são declaradas no relatório. O crédito no vídeo é uma boa prática, mas a distribuição de material derivado precisa continuar respeitando a obrigação share-alike descrita pela própria Muse. Não considero a conformidade legal inteiramente auditada apenas pelo texto do relatório.

Há também uma questão de portabilidade a esclarecer: `cena_foto.py` importa o pipeline da Etapa 3 por um caminho relativo que pressupõe uma estrutura de diretórios específica do workspace. O README da prova fotográfica não apresenta um procedimento de clone limpo que reconstrua essa relação. A prova fotográfica não está coberta pelo teste de reprodutibilidade da Frente 1.

### Frente 3 — desempenho e layout variável

**Avaliação: perfil útil e relativamente bem instrumentado; ganho obtido é modesto e não resolve a lentidão.**

O relatório registra três repetições de 300 frames por modo e preserva um outlier de contenção da VM. A mediana base é 417,3 ms/frame; otimizada, 386,8 ms/frame. O ganho é 30,5 ms/frame (7,3%), de 2,40 para 2,59 fps. O cache retém cerca de 81 MB.

É positivo que:
- os maiores custos tenham sido identificados por passe;
- a otimização de máscaras e sombras tenha produzido diffs visuais zero;
- os hashes dos 300 frames e do MP4 tenham sido comparados;
- o custo de textura procedural e de operações full-frame tenha sido explicitado;
- o relatório não confunda tempo de bloqueio do pipe com custo total de CPU do encoder.

A conclusão prática, porém, é que a renderização segue muito abaixo do tempo real. A otimização é válida, mas incremental. O perfil também é específico à cena sintética original; não prevê o custo de composições criativas mais pesadas nem da prova fotográfica.

O teste de layout congelado versus relayout é útil como diagnóstico geométrico. Não equivale a avaliação de legibilidade humana, como o próprio relatório reconhece. Colisões pequenas nos extremos de peso e deslocamentos de origem com relayout precisam ser tratados por política de layout/animabilidade, não por uma regra universal.

## 3. Relação com a qualidade criativa desejada

A Etapa 3B não é um teste de criatividade. Ela é uma etapa de robustez e validação técnica. A prova fotográfica amplia a demonstração para um objeto real recortado e ocluindo tipografia, o que é uma capacidade relevante, mas não demonstra por si só um motor capaz de produzir edits sofisticados.

Mesmo que o MP4 fotográfico seja visualmente correto, seu escopo declarado é uma cena de cinco segundos com um objeto estático, movimentos leves, duas camadas tipográficas principais e fundo gerado por código. Isso valida integração de mídia real e composição em planos; não valida liberdade criativa ampla, linguagem visual profissional, efeitos complexos combinados, variedade de transições, vídeo dentro de texto, rotoscopia de pessoas, deformações avançadas ou sincronização com voz/sílabas.

A pesquisa de referências e o teste de criatividade devem ser tratados como uma etapa separada, com critérios visuais próprios. Não se deve usar a aprovação técnica desta Etapa 3B como sinal de que a qualidade visual desejada já foi alcançada.

## 4. Correções exigidas antes de fechar a Etapa 3B

1. Publicar um pacote próprio da prova fotográfica: MP4, foto original, máscara, recorte RGBA, frames de conferência e manifest de hashes. Publicar também os binários originais da Etapa 3 em pacote claramente separado, se ainda forem necessários.
2. Criar um Artifact com nome inequívoco, por exemplo `etapa3b-foto-real-e-evidencias`, e confirmar que ele contém o MP4 de 5 s e todos os arquivos de imagem listados no manifest. O workflow deve validar hashes e falhar se qualquer item estiver ausente.
3. Corrigir a divergência entre relatório, Release, workflow e run. Registrar URLs, IDs e hashes exatos do pacote da Etapa 3B; não reaproveitar o Artifact da Etapa 3 como se fosse a prova nova.
4. Adicionar `glyphid_var.c` à árvore versionada da Etapa 3B ou documentar e fixar uma origem externa verificável; depois executar novamente o teste de clone limpo a partir do commit público.
5. Demonstrar um procedimento de clone limpo para a prova fotográfica, incluindo a localização/importação do pipeline-base da Etapa 3, assets e dependências.
6. Após publicação, baixar e inspecionar o MP4 e os PNGs reais. A inspeção deve cobrir bordas do recorte, vãos, halos, oclusão atrás/na frente, legibilidade, movimento entre frames e atribuição/licença.

## 5. Decisão e próximo limite

Aprovo o valor técnico das investigações e o uso da Etapa 3B como avanço. **Não declaro a Etapa 3B encerrada** enquanto os binários fotográficos não estiverem disponíveis e a discrepância do Artifact não for resolvida.

Não autorizo, com base neste parecer, iniciar uma implementação ampla ou declarar o motor pronto. A próxima ação é completar a transferência e a inspeção da prova fotográfica e fechar a reprodutibilidade. Em paralelo, o planejamento de uma etapa distinta de pesquisa visual/criativa pode ser preparado, mas não deve ser confundido com esta validação técnica.

---
**Natureza da auditoria:** inspeção do repositório, relatórios, código, metadados, Release e Artifact baixado; verificação criptográfica do Artifact e de seus arquivos; ffprobe do MP4 da Etapa 3; inspeção visual de um frame real da Etapa 3. Não houve execução independente dos renders da Muse nem inspeção do MP4/frames da prova fotográfica, pois esses binários não estavam presentes no Artifact ou na árvore Git examinada.
