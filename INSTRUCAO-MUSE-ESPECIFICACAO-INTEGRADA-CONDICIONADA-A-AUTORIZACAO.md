# Instrução à Muse — Especificação Integrada condicionada à autorização de Angelo

**Status: PUBLICADA COMO INSTRUÇÃO CONDICIONAL. A ESPECIFICAÇÃO NÃO ESTÁ AUTORIZADA NESTE MOMENTO.**

## 1. Estado de partida confirmado

- Corpus M001–M250: fechado com ressalvas.
- Corpus visual V001–V050: parecer independente emitido, aprovado com ressalvas somente como corpus de referências visuais amostradas; não equivale à validação integral dos vídeos-fonte, áudio, sincronismo, autoria, licenças, métricas ou mecanismos internos.
- Resposta da Muse ao parecer: publicada no commit `b82564b8f82291b93c6d6e5cac3e5268ca31cfb3`; 50/50 achados aceitos, 0 contestados, com dependências e ações novas registradas.
- Parecer independente: commit `08a3be8`.
- G1/G2/G3: não declarados aprovados.
- Arquitetura definitiva, protótipo, E3/E4/E5 e implementação: não autorizados por esta instrução.

## 2. Regra de ativação — obrigatória

**Não iniciar a Especificação Integrada até Angelo escrever uma autorização explícita e inequívoca.**

A autorização deve dizer que a Muse pode iniciar a Especificação Integrada. Silêncio, cobrança por andamento, aprovação do parecer visual, aceitação desta instrução ou preparação de material auxiliar não contam como autorização.

Até a autorização, a Muse pode:
- manter organizado o inventário preparatório já existente;
- preparar apenas notas auxiliares/rastreáveis que não constituam a Especificação Integrada;
- apontar conflitos documentais objetivos e propor correções sem aplicá-las;
- não abrir novas pesquisas de referências nem novas frentes de execução.

A Muse deve aguardar a decisão de Angelo sem transformar esta instrução em autorização implícita.

## 3. Quando Angelo autorizar: escopo da entrega

Produzir uma **Especificação Integrada v1**, documental, rastreável e independente de arquitetura. A especificação deve consolidar o que o motor precisa ser capaz de fazer, não decidir prematuramente como será implementado.

### 3.1 Estrutura obrigatória

1. **Objetivo e limites do produto**
   - motor próprio de criação/renderização audiovisual;
   - liberdade criativa máxima, sem dependência estrutural de templates;
   - foco inicial em edits de MPB para TikTok, sem limitar o motor a esse gênero;
   - saída inicial documentada: 1080×1920, 30 fps.

2. **Modelo de evidência**
   - rotular cada afirmação como: observado, medido, inferido, hipótese, decisão, não testado ou não demonstrado;
   - distinguir requisito de produto, capacidade desejada, mecanismo possível e evidência de viabilidade;
   - nunca promover uma hipótese a requisito comprovado por repetição documental.

3. **Capacidades e requisitos funcionais**
   - projeto, cenas, timeline, camadas e composição;
   - tipografia e shaping: run, glifo, cluster, grafema, palavra e sílaba como unidades distintas;
   - animação/motion design e repouso determinístico;
   - análise musical, áudio, voz, eventos e sincronização editável/corrigível;
   - imagem, vídeo, máscaras, tracking, oclusão e profundidade;
   - materiais, efeitos combináveis, transições, câmera e elementos 2D/2.5D/3D;
   - prévia e render final com semântica compartilhada;
   - render determinístico, cache, pré-renderização, exportação, diagnóstico e recuperação de falhas;
   - usabilidade criativa sem exigir alteração de código para cada decisão artística.

4. **Requisitos não funcionais e critérios de qualidade**
   - integridade técnica, qualidade visual e direção de arte avaliadas separadamente;
   - tipografia e sincronismo tratados como critérios eliminatórios onde aplicável;
   - desempenho, escalabilidade, reprodutibilidade, estabilidade, observabilidade e manutenção;
   - avaliação humana complementando métricas, nunca substituída por elas.

5. **Rastreabilidade**
   - cada requisito deve ter ID estável;
   - origem (decisão, risco, referência, experimento ou necessidade de produto);
   - evidência disponível e seu limite;
   - estado: comprovado no escopo, parcialmente demonstrado, hipótese, não testado ou pendente;
   - teste/experimento que poderá validá-lo;
   - critério mensurável de aprovação/reprovação, quando definível;
   - dependências e riscos.

6. **Plano de validação e gates**
   - mapear requisitos para E3/E4/E5 e demais testes pertinentes;
   - definir o que cada experimento prova e o que não prova;
   - mapear critérios para G1/G2/G3 sem declarar gate aprovado;
   - separar critérios eliminatórios, critérios graduais e decisões do proprietário;
   - registrar condições de parada, reprovação e alternativa em caso de falha.

7. **Decisões em aberto para Angelo**
   - apresentar somente decisões reais que dependam do proprietário;
   - para cada uma, explicar impacto, alternativas, recomendação técnica fundamentada e custo/risco de adiar;
   - não esconder decisões de produto dentro de escolhas técnicas.

### 3.2 Restrições derivadas dos pareceres

- **Flash/fotossensibilidade:** V022 exige requisito explícito de segurança para efeitos equivalentes. Não inventar limiar numérico; pesquisar e citar a referência normativa aplicável na especificação, distinguir recomendação de requisito legal e propor teste verificável.
- **Área ativa:** tratar apenas como sinal auxiliar, nunca como nota autônoma de composição; exigir leitura perceptual contextual.
- **Tracking:** não afirmar que o corpus M/V comprovou tracking fotográfico. Tratar como capacidade a demonstrar por experimento específico.
- **Áudio/sincronismo:** não afirmar alinhamento de letra, sílaba, beat ou stems com base em imagens, RMS ou onsets isolados. Exigir validação auditiva e métrica adequada.
- **Verticalidade:** arquivo 9:16 ou área ativa não prova concepção nativa vertical; manter as cinco proveniências verticais indeterminadas (V020, V024, V028, V043, V044).
- **Tipografia:** manter shaping do run completo, clusters, rasterização, animação e repouso determinístico como dimensões separadas; legibilidade L3 em tamanho real continua pendente de limiar e teste.
- **Direitos e proveniência:** nenhum asset dos corpora M/V está liberado para reutilização apenas por estar publicado, creditado ou disponível para download. Preservar separação entre publicação, autoria da edição e licença.

### 3.3 Experimentos E3/E4/E5

Não inventar o conteúdo ou o resultado dos experimentos. Recuperar seus objetivos, hipóteses, procedimentos, assets, métricas, critérios de aprovação/reprovação e alternativas dos documentos existentes. Consolidar lacunas e conflitos; propor correções como adendos rastreáveis, sem sobrescrever relatórios históricos. A Especificação Integrada deve indicar o que precisa ser provado em E3/E4/E5, mas **não executar os experimentos**.

## 4. O que continua proibido mesmo após a autorização da especificação

A autorização para redigir a Especificação Integrada **não** autoriza:
- escolher arquitetura definitiva ou framework;
- iniciar protótipo ou implementação;
- executar E3/E4/E5;
- iniciar compras, serviços, contratação, instalação de dependências ou aquisição de hardware;
- ampliar os corpora M/V ou abrir M251+, V051+ ou C001–C150;
- declarar G1/G2/G3 aprovados;
- alterar análises originais, evidências, manifestos, classificações FORTE/FRACO ou dossiês históricos sem autorização específica.

Essas ações exigem decisões/gates próprios e explícitos.

## 5. Entregáveis após a autorização

1. `ESPECIFICACAO-INTEGRADA-V1.md` — documento principal, com requisitos e decisões abertas.
2. `MATRIZ-REQUISITOS-RASTREABILIDADE.md` — requisito → origem → evidência → teste → critério → estado.
3. `MATRIZ-VALIDACAO-E-GATES.md` — E3/E4/E5 e G1/G2/G3, com limites e dependências.
4. `REGISTRO-DECISOES-EM-ABERTO-ANGELO.md` — decisões que realmente exigem o proprietário.
5. Atualizações mínimas e consistentes de `ESTADO-ATUAL-DO-PROJETO.md`, `README.md` e registros normativos aplicáveis.

Não criar documentos redundantes se já houver artefato equivalente: nesse caso, atualizar por adendo/versionamento e explicar a escolha.

## 6. Critérios de aceite da Especificação Integrada

A entrega só pode ser apresentada para revisão quando:
- requisitos funcionais e não funcionais estiverem organizados sem escolher arquitetura;
- toda afirmação relevante estiver rotulada e rastreável;
- limitações dos corpora M/V e dos experimentos existentes estiverem preservadas;
- E3/E4/E5 tiverem critérios e evidências mapeados, sem serem declarados executados;
- G1/G2/G3 estiverem descritos como gates pendentes, não aprovados;
- decisões do proprietário estiverem explícitas, com consequências;
- riscos, dependências, critérios eliminatórios e alternativas estiverem registrados;
- não houver contradição entre especificação, estado, README e plano-mestre.

Ao terminar, publicar commit, informar arquivos e limitações, e parar para revisão independente do ChatGPT e decisão de Angelo. Não avançar automaticamente para arquitetura ou execução.

---

**Estado desta instrução:** pronta e publicada; aguardando autorização explícita de Angelo.