# Parecer independente — Experimento 1 e autorização de avanço ao Experimento 2

**Projeto:** motor de criação e renderização de vídeos musicais  
**Revisão:** ChatGPT, leitura do repositório e dos artefatos publicados  
**Data:** 2026-12-13  
**Commit avaliado:** `fbaf8c1bf22ebdaa1f5fc664324cf94910ca06c1`  
**Relatório principal:** `RELATORIO-EXPERIMENTO-1-AMBIENTE-GRAFICO.md`  
**Plano de referência:** `PLANO-ETAPA-2-VALIDACAO-PRATICA.md`

## 1. Veredito

**APROVADO COM RESSALVAS PARA AVANÇAR AO EXPERIMENTO 2 — núcleo tipográfico eliminatório.**

O Experimento 1 cumpriu sua função: saiu da especulação sobre o ambiente e produziu uma linha de base medida. Há manifesto do ambiente, scripts descartáveis, logs, medições JSON/CSV, hashes, comparações de caminhos, testes de repetição, carga sintética, integração FFmpeg e registro explícito do que não foi testado.

A aprovação é estritamente de escopo:

- Aprovo o encerramento do Experimento 1 como levantamento prático do ambiente atual.
- Aprovo que a Muse inicie o Experimento 2, usando o plano tipográfico já publicado como especificação-base e as correções deste parecer.
- **Não** aprovo arquitetura definitiva, escolha irreversível de stack, promessa de desempenho em tempo real, nem declaração de que o motor já suporta tipografia avançada.
- **Não** considero DOM/SVG/WebGL/WebGPU/FFmpeg aprovados como motor completo. Os vereditos são apenas os escopos efetivamente medidos.
- O Experimento 2 deve ser tratado como teste eliminatório real. Um resultado negativo é válido; não se deve adaptar a régua para fazer uma tecnologia passar.

## 2. O que considero demonstrado

### 2.1 Ambiente gráfico e captura

O relatório identifica o backend efetivo do Chrome como ANGLE/Vulkan/SwiftShader em CPU nos conjuntos testados. Isso é muito mais útil do que inferir o backend pelas flags. A comparação F0–F3 e os registros de renderer sustentam a conclusão de que a VM atual não oferece GPU física e de que WebGL está operando em software.

O Chrome headless inicializou repetidamente, e os testes de cartela mostraram correção de cor dentro da tolerância proposta. Canvas 2D teve sequência temporal de 90 frames com marcador, repetição e renderização fora de ordem. A evidência aponta para determinismo quando a cena é função explícita do tempo e não depende de relógio de parede.

### 2.2 CPU, composição e codificação

Pillow/NumPy e OpenCV passaram nos testes de cartela e carga L2 realizados. O teste mostrou que a CPU pode ser uma rota válida para render offline e que a redução de resolução apenas no blur não resolve, por si só, o custo da álgebra em tela cheia.

FFmpeg foi testado nas vias rawvideo, PNG pipe e arquivos PNG, com saída de 90 frames e áudio sintético. A integração e a codificação são uma base promissora. FFmpeg deve continuar sendo considerado codificador/muxer e compositor parcial, não substituto do modelo de cena e do núcleo criativo.

### 2.3 O que ainda não está demonstrado

Permanecem fora do alcance do Experimento 1: shaping por glifo/cluster, fonte variável, animação tipográfica avançada, composição com mídia real, máscaras complexas, oclusão, sincronização com música real, WebGPU em sequência, captura sem PNG/CDP, desempenho em VM sem contenção e GPU física.

Os tempos obtidos são da VM compartilhada e devem ser tratados como observações daquela sessão, não como orçamento final. A lentidão medida não elimina uma capacidade criativa, conforme a prioridade de liberdade visual já definida.

## 3. Ressalvas e correções obrigatórias de documentação

Estas ressalvas não bloqueiam o início do Experimento 2, mas devem ser resolvidas ou explicitamente rastreadas:

1. **Divergência no tamanho do MP4:** o relatório principal e o resumo CPU informam 150.583 bytes, enquanto `evidencias/experimento-1/cpu/medicoes/ffmpeg_integracao.json` informa 150.602 bytes para o mesmo SHA-256. O SHA idêntico não resolve a divergência de tamanho. Conferir o arquivo original, registrar o tamanho verdadeiro e corrigir todos os documentos/medições afetados. Não escolher um valor por conveniência.
2. **Publicação dos binários:** o inventário SHA-256 é útil, mas PNGs e MP4s não estão no GitHub; por isso, a inspeção visual independente ainda está limitada. Publicar no repositório, em uma pasta de evidências do Experimento 1, ao menos os frames representativos já listados no manifesto (cartelas, frames L1/L2 e frame do compositor) e um MP4 curto representativo. Se houver limite de tamanho, usar Git LFS ou uma Release do próprio GitHub, mantendo no repositório o manifesto, URLs e hashes. Não substituir binários por imagens recomprimidas sem registrar isso.
3. **Precisão dos vereditos:** preservar no README e em futuros resumos as ressalvas de que DOM/SVG tiveram apenas cartela medida; WebGPU e OffscreenCanvas não tiveram sequência completa; WebGL textura não teve repetição integral independente; 900 frames não foram executados; e não houve medição de GPU física.
4. **Segurança do Chrome:** o uso de `--no-sandbox` foi explicado pelo processo root e pelo perfil descartável. Isso é aceitável como condição do experimento isolado, mas não pode ser copiado automaticamente para um ambiente de produção. Registrar usuário não-root e sandbox como requisito futuro de execução segura.
5. **Contenção:** manter os tempos marcados como medidos sob VM compartilhada. Não extrapolar os resultados para throughput garantido nem definir metas de renderização a partir deles.

## 4. Por que o próximo passo correto é o Experimento 2

O principal risco técnico do projeto continua sendo a tipografia. O Experimento 1 mostrou quais caminhos de rasterização e captura existem, mas não respondeu se conseguimos manter shaping correto enquanto animamos unidades menores que a palavra.

O plano do Experimento 2 já contém uma cadeia conceitual adequada:

**shaping único do run → posições de origem → clusters → agrupamentos de sílabas/palavras/frase → pivots explícitos → desvios temporários → repouso comparado ao controle estático.**

A rejeição à separação ingênua por caracteres está correta. A menor unidade não pode ser presumida como um codepoint ou como um glifo individual. É preciso modelar clusters, marcas combinantes, ligaduras e relações muitos-para-muitos entre texto de origem e glifos produzidos.

A rota HarfBuzz + FreeType merece ser testada primeiro, porque as bibliotecas nativas já constam no inventário da VM. Isso não significa que a integração já esteja provada. Pango/Cairo, Pillow/RAQM, Chrome e Skia/CanvasKit devem ser comparados conforme o plano e conforme a disponibilidade real, sem declarar um vencedor antes dos resultados.

## 5. Correções técnicas que devem entrar na execução do Experimento 2

### 5.1 Não confundir cluster de shaping com uma unidade simplista

A evidência deve preservar separadamente:
- índices/codepoints e bytes do texto de origem;
- limites de grafemas Unicode, quando usados;
- clusters retornados pelo HarfBuzz;
- glifos produzidos, incluindo a possibilidade de vários glifos no mesmo cluster;
- relações entre um segmento de origem e um ou mais glifos;
- ordem lógica do texto e ordem visual de desenho.

Um cluster pode produzir mais de um glifo, e uma ligadura pode representar mais de um codepoint com um glifo. Não presumir correspondência 1:1. Registrar o nível de cluster configurado no HarfBuzz e justificar a política.

### 5.2 Provar offsets e advances, não apenas a aparência

Para cada run, registrar pelo menos: glyph ID, cluster, x/y advance, x/y offset, direção, script, idioma, features ativas, coordenadas de variação, escala/unidade de medida e largura total. Demonstrar como as posições absolutas são acumuladas. Salvar os dados brutos antes de qualquer transformação.

### 5.3 Fonte variável: coerência entre shaping e outline

Quando uma fonte variável for testada, as mesmas coordenadas de eixo devem chegar ao HarfBuzz e ao FreeType. Por eixo, registrar min/default/max, valor usado em cada amostra, advance resultante, outline correspondente, posicionamento de marcas e mudanças de layout. Comparar layout fixo e reflow como políticas distintas, não misturá-las.

### 5.4 Sílaba é agrupamento editorial/linguístico, não operação de re-shaping

A divisão silábica deve apontar para intervalos do texto de origem e mapear esses intervalos aos clusters já shaped. Se uma fronteira silábica atravessar um cluster indivisível, registrar a limitação e agrupar a unidade inteira; nunca partir ligadura ou marca combinante para forçar o stagger.

### 5.5 NFC/NFD e mapeamento de origem

Testar as duas codificações previstas. Declarar se a entrada será normalizada e como o mapeamento entre texto original, texto normalizado, bytes, codepoints, grafemas e clusters será preservado. Não aceitar apenas uma comparação visual sem rastreabilidade dos índices.

### 5.6 Contornos e contraformas

Ao converter outlines em paths ou máscaras, testar explicitamente furos/contraformas de a, e, o, ç e ã, incluindo regras de preenchimento e orientação dos contornos. A máscara deve permanecer íntegra em escala, rotação, perspectiva, deformação e preenchimento por textura.

### 5.7 Controle negativo obrigatório

Executar a rota ingênua por caracteres no mesmo corpus e provar que a régua detecta perda de kerning, ligadura, marcas, advance ou posição. Se a régua não acusar o controle negativo, o teste é inconclusivo — mesmo que a animação pareça visualmente boa.

## 6. Estado das fontes e dos assets

Antes de solicitar qualquer download, a Muse deve procurar nos diretórios de assets e fontes já existentes no ambiente de trabalho do projeto, inclusive bibliotecas locais de fontes, e inventariar os arquivos variáveis que já tenham sido obtidos anteriormente. O inventário do sistema não encontrar fontes variáveis não prova que não existam arquivos variáveis em outros diretórios do projeto.

Para cada fonte candidata, registrar caminho, nome interno, versão, SHA-256, licença efetiva, cobertura dos caracteres do corpus, tabelas OpenType relevantes e eixos disponíveis. Não presumir licença OFL apenas pelo nome da família.

**Não instalar pacotes, bindings, bibliotecas ou ferramentas, não baixar fontes/assets e não alterar ambientes ou projetos existentes sem uma autorização separada e explícita.** Primeiro usar as bibliotecas nativas já presentes e os assets já disponíveis. Se uma dependência ou fonte variável realmente faltar, produzir um pedido objetivo indicando o item, a origem, a licença, o tamanho, o destino e por que é indispensável; interromper apenas a parte bloqueada e continuar os testes que possam ser feitos sem ela.

A ausência de fonte variável não autoriza declarar E6 aprovado. E6 deve ficar como não executado/bloqueado, e o núcleo tipográfico não pode ser declarado completo enquanto essa lacuna persistir.

## 7. Ordem de execução e limites

A Muse está autorizada a iniciar o Experimento 2 como validação prática, incluindo scripts e harnesses descartáveis estritamente dentro de uma pasta isolada, por exemplo `~/workspace/motor-validacao/experimento-2/`.

**Pode:**
- inspecionar bibliotecas, headers, ferramentas e fontes existentes;
- escrever e executar código descartável de teste dentro da pasta isolada;
- compilar um pequeno helper nativo de teste se compilador, headers e bibliotecas já estiverem instalados;
- usar HarfBuzz/FreeType/Pango/Cairo/Pillow/RAQM/Chrome existentes, identificando claramente o caminho usado;
- produzir dados, imagens, sequências e medições para demonstrar ou refutar as hipóteses;
- repetir testes e corrigir o próprio harness, mantendo histórico das tentativas.

**Não pode nesta autorização:**
- implementar o motor definitivo ou escolher sua arquitetura;
- modificar `mpb-projeto`, `mpb-tools` ou outros projetos existentes;
- instalar dependências, alterar o sistema, baixar assets/fontes ou buscar recursos na rede;
- usar `--no-sandbox` como padrão de produção;
- reduzir o corpus, omitir o controle negativo, remover critérios eliminatórios ou substituir resultados negativos por justificativas subjetivas;
- declarar aprovação com base apenas em screenshots bonitos, sem dados de shaping e comparação numérica.

Executar as fases do plano na ordem, com checkpoints curtos: inventário; shaping/oráculo; clusters e agrupamentos; animação/repouso; fonte variável quando houver asset autorizado; contorno/máscara/textura; controles negativos/falhas; cenas-padrão; leitura qualitativa. Não iniciar Experimento 3 ou 4 nesta autorização. Se a frente tipográfica revelar bloqueio real, documentar precisamente e parar para decisão.

## 8. Entregáveis obrigatórios

Publicar no mesmo repositório:
- `RELATORIO-EXPERIMENTO-2-NUCLEO-TIPOGRAFICO.md`, completo e autocontido;
- `evidencias/experimento-2/README.md` com mapa dos artefatos;
- scripts/harnesses descartáveis, versões, comandos exatos e instruções de reprodução;
- manifesto de ambiente e fontes/licenças;
- dumps de shaping em JSON/CSV/TSV;
- tabelas comparativas por rota e corpus;
- pranchas de repouso/entrada/meio/repouso final e overlays de clusters/pivots/baseline;
- sequências MP4 curtas de animação por unidade e cenas-padrão;
- frames PNG originais representativos, sem recompressão não declarada;
- hashes SHA-256 de todos os artefatos;
- logs completos, incluindo falhas e controles negativos;
- matriz de critérios E1–E11 com status PASS/FAIL/NOT RUN/BLOCKED e referência à evidência exata;
- tabela de riscos TIP-01…TIP-14: reduzido, não reduzido, residual e evidência.

Os binários devem ser realmente publicados no GitHub, por commit normal do repositório, Git LFS ou GitHub Release. Não basta manter arquivos somente na VM e publicar seus hashes. Se um limite técnico impedir a publicação, declarar isso e fornecer uma alternativa verificável, sem fingir que o artefato está disponível.

## 9. Estrutura obrigatória do relatório

O relatório final deve conter, no mínimo:
1. Resumo executivo com veredito e escopo exato.
2. Perguntas e hipóteses testadas, sem reescrevê-las depois de ver o resultado.
3. Ambiente e cadeia de ferramentas, com versões e hashes.
4. Inventário de fontes, tabelas OpenType, eixos e licenças.
5. Método de shaping e estrutura de dados produzida.
6. Resultados completos por rota e por item do corpus.
7. Relação entre texto original, normalização, grafemas, clusters e glifos.
8. Resultados de kerning, ligaduras, marcas, acentos, sílabas e layout.
9. Fonte variável e políticas layout fixo/reflow — ou bloqueio justificado.
10. Paths, máscaras, contraformas, textura/vídeo, deformação e perspectiva.
11. Controles negativos e falhas injetadas.
12. Determinismo, repetição, custo e memória.
13. Comparação visual em tamanho final e ampliações.
14. Matriz E1–E11, veredito por caminho e limites de uso.
15. Riscos residuais, limitações e testes não executados.
16. Conclusão técnica: o que foi provado, refutado, condicionado ou continua desconhecido.
17. Próxima decisão solicitada a Angelo, sem escolher arquitetura em nome dele.

Separar sempre **observação**, **medição**, **interpretação**, **hipótese** e **decisão**. Para cada afirmação central, apontar arquivo, caminho, linha/tabela ou hash que permita conferência.

## 10. Critérios de aprovação que não podem ser flexibilizados

- E1–E8 são eliminatórios para aprovação do núcleo tipográfico.
- E6 não executado significa núcleo incompleto; não transformar ausência de fonte variável em aprovação.
- E8 exige que o controle negativo seja detectado.
- E9–E11 aprovam efeitos específicos, não substituem E1–E8.
- A legibilidade formal da fase 8 continua qualitativa enquanto o limiar L3 não tiver sido definido; não alegar aprovação formal de legibilidade.
- Desempenho deve ser medido e publicado, mas não reprova sozinho uma capacidade criativa. Informar o custo e a estratégia possível (CPU, cache, pré-render, ROI, GPU futura).
- Se HarfBuzz + FreeType não puderem ser integrados sem instalar algo, não improvisar com separação por caractere. Registrar o bloqueio e apresentar as rotas alternativas previstas no plano.
- Se nenhum caminho passar, declarar reprovação/inconclusão e não fechar arquitetura.

## 11. Comunicação e encerramento

A Muse mantém 100% da responsabilidade por investigação, execução dos experimentos, planejamento e futura implementação. Este parecer é revisão independente, não transferência de autoria.

Ao terminar, publicar o relatório e as evidências, fazer commit no mesmo repositório, informar SHA do commit e links dos arquivos, e parar. Angelo pedirá manualmente que o ChatGPT revise o resultado. Não iniciar o Experimento 3, não escolher arquitetura e não começar implementação antes dessa revisão e de nova decisão explícita.

**Ordem atual:** iniciar o Experimento 2 dentro dos limites acima. O Experimento 1 está aprovado como baseline do ambiente, com as ressalvas documentais da seção 3 rastreadas.
