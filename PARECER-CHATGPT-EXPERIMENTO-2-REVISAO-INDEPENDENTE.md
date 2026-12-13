# Parecer independente — Experimento 2: núcleo tipográfico

**Projeto:** motor de criação e renderização de vídeos musicais  
**Revisor:** ChatGPT — auditoria independente do relatório, dados, scripts e logs publicados  
**Data:** 2026-12-13  
**Commit final examinado:** `8809668fc0cb2127532e05cd2018a339b622d18e`  
**Relatório:** `RELATORIO-EXPERIMENTO-2-NUCLEO-TIPOGRAFICO.md`

## 1. Veredito executivo

**APROVADO COMO PROVA DE VIABILIDADE DO SHAPING E COMO BASE CANDIDATA DO NÚCLEO TIPOGRÁFICO; NÃO APROVADO AINDA COMO FECHAMENTO GERAL DA RENDERIZAÇÃO ANIMADA POR GLIFO/CLUSTER.**

O Experimento 2 é substancialmente bom. A Muse executou testes reais, preservou dados brutos, escreveu helpers C, comparou rotas, testou fontes variáveis, injetou falhas, mediu determinismo e documentou limites. Não é apenas uma pesquisa descritiva.

Aceito como demonstrado, dentro do corpus e das versões testadas:

- HarfBuzz 8.3 + FreeType 2.13.2 expõem glyph IDs, clusters, advances, offsets e contornos para texto PT-BR Latin/LTR.
- Kerning e ligaduras são aplicados no shaping do run.
- NFC/NFD produzem os mesmos glyph IDs e a mesma largura nos 28 pares informados.
- A separação ingênua por codepoint/grafema pode ser detectada pela régua implementada.
- Há fontes variáveis disponíveis no workspace; a coordenação entre HarfBuzz e FreeType exige aplicar os mesmos eixos nas duas bibliotecas.
- O gate de fonte detecta arquivos ausentes, corrompidos, sem cobertura e substituições silenciosas nos casos testados.
- A rota de fonte variável e o caminho de renderização direta por glyph ID existem e foram exercitados.
- Os resultados de repouso e repetibilidade são numericamente consistentes nos casos testados.

**Não aceito ainda a afirmação ampla de que o núcleo completo de animação por cluster/glifo está validado para fontes arbitrárias.** O código da Frente C usa Pillow/RAQM para desenhar novamente substrings por unidade, enquanto o relatório corretamente demonstra em E11 que re-shaping por substring pode destruir features contextuais de uma fonte manuscrita. O teste E11 usa um caminho diferente, baseado em glyph IDs. Essa diferença precisa ser fechada antes de tratar a rota de renderização como genérica.

A aprovação não escolhe arquitetura definitiva, não aprova o motor final e não significa que sincronização musical, legibilidade formal ou composição com mídia real estejam validadas.

## 2. O que foi feito corretamente

### 2.1 Qualidade da investigação

O relatório separa observação, medição, interpretação, hipótese e decisão. Os artefatos incluem corpus, dumps JSON/CSV, helpers C, scripts Python, logs, hashes, inventário de fontes e matriz E1–E11. As limitações não foram escondidas: Skia/CanvasKit não executados; E9 usa textura/vídeo sintéticos; onsets musicais são simulados; L3 de legibilidade não foi definido; binários não foram publicados.

A correção da premissa sobre fontes variáveis também foi apropriada: a varredura inicial do sistema não encontrou as fontes, mas a busca posterior no workspace encontrou fontes TTF variáveis já disponíveis. E6 foi então executado sem downloads ou instalações.

### 2.2 Shaping e dados tipográficos

O helper `hb_shape.c` registra glyph ID, nome, cluster byte, advances, offsets, posições acumuladas, direção, script, idioma, features, extents e versão das bibliotecas. A comparação de rotas foi interpretada com cuidado: Pillow/RAQM reproduz a largura do HarfBuzz, mas não expõe glyph IDs/posições pela API pública; Chrome também não oferece a estrutura necessária; Pango apresenta arredondamento/hinting incompatível com o papel de oráculo subpixel neste teste.

A distinção entre codepoint, grafema, cluster e glifo está corretamente reconhecida. A regra de não cortar ligaduras nem marcas combinantes é correta. Os resultados de kerning, ligaduras, NFC/NFD e controle negativo são evidências relevantes.

### 2.3 Fontes variáveis

A descoberta de que `hb_font_set_variations` e `FT_Set_Var_Design_Coordinates` precisam receber coordenadas coerentes separadamente é crítica e foi demonstrada por probe. Os testes de Montserrat e Fraunces mostram que reflow e layout fixo são políticas distintas, e que reflow pode ser necessário para evitar colisões. A troca de identidade de glifo via `rvrn` em Fraunces foi registrada, em vez de presumir IDs estáveis.

### 2.4 Gate de fonte e features display

E7 é particularmente útil: o relatório demonstra que helpers podem retornar exit code 0 mesmo quando emitem erro estruturado, que uma fonte truncada pode carregar degradada em uma rota crua e que fontconfig pode substituir silenciosamente a família pedida. O gate por hash, nome interno, licença e resultado de shaping é uma defesa necessária.

E11 também é um achado importante: a fonte Caveat mantém features contextuais na palavra inteira, mas o re-shaping de substrings altera o desenho. A decisão de declarar palavra inteira como unidade padrão para a manuscrita, em vez de prometer stagger incompatível com a forma da fonte, é tecnicamente honesta.

## 3. Questão técnica principal: shaping do run versus rasterização das unidades

Há uma diferença concreta entre a arquitetura descrita e a implementação da Frente C.

Em `evidencias/experimento-2/scripts/frente_c.py`:

- `clusters()` extrai clusters e posições a partir do resultado HarfBuzz.
- `render_units()` cria uma máscara para cada unidade.
- `unit_mask()` chama `ImageDraw.text(..., unit['text'], font=fnt)`.
- O comentário do próprio script identifica essa operação como desenho da substring do cluster/sílaba por Pillow/RAQM.

Portanto, a posição inicial vem do shaping HarfBuzz do run completo, mas o desenho da unidade é feito por uma nova chamada de shaping/rasterização RAQM sobre a substring. Isso não equivale, por definição, a rasterizar o glyph ID e o offset exatos que saíram do shaping original.

A comparação de repouso com diff zero em nove textos Noto Sans é evidência positiva e importante. Ela mostra que, **nesses nove casos, nessa fonte e nesse pipeline**, o resultado agregado coincide com o controle estático. Não prova que a equivalência se mantém para toda fonte, feature contextual, cluster com múltiplos glifos, variação de eixo ou texto de maior complexidade.

O próprio E11 mostra o risco: em Caveat, re-shaping por substring perde `calt`, muda largura e repouso. Para essa fonte, a Muse usa outro caminho: shaping do run e desenho por glyph ID via FreeType. Esse caminho é a direção técnica correta para animação granular geral.

### Correção necessária

Antes de encerrar o núcleo como genericamente aprovado, executar uma validação focada, sem repetir toda a bateria:

1. Usar o shaping de um run completo como única fonte dos glyph IDs, clusters, advances e offsets.
2. Rasterizar cada glyph ID diretamente via FreeType, sem chamar `ImageDraw.text` ou re-shapear substrings.
3. Agrupar os glyphs rasterizados pelo cluster de origem; marcas e componentes do cluster devem permanecer solidários.
4. Animar por glyph/cluster/sílaba/palavra usando as posições absolutas do run original.
5. Comparar o repouso por pixels e por hash contra a renderização do run inteiro, para os mesmos nove textos Noto Sans já usados.
6. Repetir pelo menos os casos de ligadura, NFC/NFD, marcas combinantes, kerning e a frase longa; incluir uma fonte com feature contextual, como Caveat.
7. Para Caveat, comprovar que o desenho por glyph ID mantém os glyphs contextuais do run inteiro, e que o stagger não recorre a re-shaping de substring.
8. Registrar divergências de antialiasing, hinting, baseline, offsets e escala; não esconder diferenças sob tolerâncias não aprovadas.
9. Se o caminho glyph-ID não reproduzir o repouso estático com exatidão, documentar a causa e propor uma estratégia de rasterização de run/atlas/tiles que mantenha o shaping original, sem retornar à separação ingênua.

**Resultado esperado:** provar que a animação granular preserva a forma shaped do run e só aplica transformações temporárias sobre os glifos/agrupamentos, sem reconstruir a tipografia a partir de substrings.

## 4. Ressalvas adicionais

### 4.1 Evidências visuais não disponíveis no repositório

O README informa que 827 binários, totalizando 83.852.826 bytes, não foram publicados: 427 PNG, 383 PGM, 11 MP4, 2 fontes truncadas de controle e 4 helpers compilados. Há manifesto de hashes, mas hash não permite inspeção visual.

Isso impede que eu confira independentemente as pranchas e os vídeos. As métricas textuais podem ser auditadas, mas não substituem a avaliação visual de legibilidade, artefatos, contornos, máscaras, transições e qualidade de movimento.

**Solicitação:** publicar pelo menos o conjunto representativo de PNGs e os 11 MP4s por um caminho que preserve os bytes: commit Git normal feito a partir da cópia local, Git LFS ou GitHub Release. O conector textual não deve ser usado para codificar binários como texto. Manter o manifesto SHA-256 e verificar os hashes após o upload. Se o repositório não puder receber tudo, priorizar: cena 1; pranchas de repouso dos nove textos; pranchas de máscaras/contraformas; textura/vídeo; pranchas de fonte variável; E11; e sequências MP4 de stagger e variação de eixo.

### 4.2 Helper deve sinalizar falha também pelo exit code

O helper `hb_shape.c` imprime `{"error":"FT_New_Face"}` mas termina com exit code 0. O relatório percebe corretamente que isso pode ser ignorado por um chamador que só verifica o código de saída.

Para um futuro núcleo, isso é uma interface frágil. Corrigir o contrato do helper de teste ou documentar um wrapper obrigatório que:
- retorne código diferente de zero se qualquer linha falhar;
- valide que cada entrada recebeu exatamente um resultado válido;
- rejeite JSON incompleto, campos ausentes e glyph ID 0 inesperado;
- associe erro à entrada, fonte e texto;
- nunca permita que o chamador trate erro como render bem-sucedido.

Não é necessário alterar o sistema ou instalar nada para provar esse contrato; pode ser um ajuste no helper descartável e em seu teste.

### 4.3 E8: régua de controle negativo

O controle negativo detecta 56/76 casos por codepoint e 36/76 por grafema, usando diferença de largura e contagem de glifos. Isso é útil e suficiente para provar que alguns erros são detectáveis. Contudo, uma régua que depende principalmente de largura/contagem pode deixar passar substituições de glyph IDs, posicionamento ou contornos quando largura e quantidade coincidem.

Na validação complementar, adicionar comparação de:
- sequência de glyph IDs e clusters;
- advances e offsets por glifo;
- posições absolutas;
- hash/bitmap de repouso;
- diferenças locais de imagem, não apenas largura total.

### 4.4 Escopo real de E5 e E9–E11

- E5 demonstra entrada de palavras com tempos simulados, não sincronização musical real. Isso pertence ao Experimento 4.
- E9 demonstra mecanismo de preenchimento e frame exato com conteúdo sintético, não fotos/vídeos reais.
- E10 comprova algumas transformações e uma falha detectável de contraforma; os limites são específicos da amostra, não presets universais.
- E11 comprova Caveat e o regime palavra inteira; não generaliza para todas as fontes display/manuscritas.
- L3 continua sem limiar formal; não declarar legibilidade formal aprovada.

Esses limites estão bem registrados no relatório e devem permanecer visíveis em qualquer resumo futuro.

## 5. Reclassificação recomendada da matriz E1–E11

| Critério | Minha leitura independente |
|---|---|
| E1 — shaping único | **PASS** para produção dos dados HarfBuzz; rasterização granular integrada ainda condicionada à validação da seção 3 |
| E2 — acentos PT-BR | **PASS** no corpus e fontes testadas; não universalizar para toda fonte |
| E3 — kerning/ligaduras | **PASS** no shaping; equivalência do desenho por unidade precisa ser fechada |
| E4 — cluster/pivot | **PASS condicionado** à prova glyph-ID para render granular geral |
| E5 — layout/entrada | **PASS limitado** para layout e onsets simulados; sem sincronia musical real |
| E6 — variável | **PASS** nos eixos/fontes/políticas medidos; coordenadas HB e FT devem ser sincronizadas sempre |
| E7 — gate de fonte | **PASS** como desenho de preflight; helper/wrapper precisa contrato de erro robusto |
| E8 — régua | **PASS parcial**: detecta o controle negativo, mas ampliar para assinaturas por glifo e imagem |
| E9 — textura/vídeo | **PASS condicional** com mídia sintética; mídia real NOT RUN |
| E10 — máscaras/deformação | **PASS condicional** na faixa medida; extremo falha de forma detectável |
| E11 — display/manuscrita | **PASS restrito** ao Caveat testado e palavra inteira como regime recomendado |

## 6. Próxima ação recomendada — fechamento pontual, não nova investigação ampla

A Muse não deve repetir o Experimento 2 inteiro nem iniciar uma nova rodada de pesquisa documental. A próxima tarefa é uma **complementação curta e dirigida do Experimento 2**, com três entregas:

**A. Prova glyph-ID end-to-end:** resolver a questão da seção 3, usando shaping único e rasterização direta de glyph IDs para os casos existentes, com comparação contra o controle estático e os resultados RAQM atuais.

**B. Publicação de evidência visual:** subir PNGs/MP4s representativos pelo caminho binário correto, com SHA-256 conferido. Não é preciso publicar os 827 arquivos de uma vez se o tamanho for inconveniente; priorizar o conjunto definido na seção 4.1.

**C. Contrato robusto de erro:** helper/wrapper com falha não-zero e validação de todas as respostas, com testes para fonte ausente e corrompida.

Após essas três entregas, publicar um adendo `ADENDO-EXPERIMENTO-2-RASTERIZACAO-GLYPH-ID.md` e atualizar a matriz E1–E11 sem apagar o histórico anterior.

## 7. Decisão sobre as próximas experiências

**Não iniciar ainda os Experimentos 3, 4 ou 5 com base apenas no rótulo geral “E1–E8 PASS”.** Primeiro fechar A–C acima. O objetivo não é atrasar o projeto: é resolver um ponto central do núcleo tipográfico com um teste pequeno, aproveitando os dados e scripts que já existem.

Depois da revisão do adendo e da inspeção visual, a próxima sequência recomendada é:
1. Experimento 3 — composição audiovisual e efeitos;
2. Experimento 4 — sincronização musical, em paralelo com o 3 se não houver dependência técnica;
3. Experimento 5 — cena audiovisual representativa integrando os resultados.

Nenhuma dessas etapas escolhe arquitetura definitiva ou autoriza a implementação do motor. A Muse mantém 100% da responsabilidade pela investigação, testes, planejamento e implementação futura.

## 8. Síntese final

A Muse fez um trabalho forte e tecnicamente útil. HarfBuzz + FreeType é, neste momento, a melhor candidata comprovada para fonte de verdade tipográfica do projeto. O teste de fonte variável, o gate de integridade/licença e o tratamento de features contextuais trouxeram descobertas importantes.

A ressalva central não invalida os resultados de shaping: ela delimita o que foi provado na passagem do shaping para a rasterização e animação das unidades. O relatório demonstra dados tipográficos corretos e algumas sequências determinísticas, mas o caminho genérico precisa demonstrar que desenha os glyph IDs shaped, e não apenas substrings que por acaso coincidem nos casos testados.

**Decisão deste parecer: aprovação técnica do shaping como candidato; aprovação condicionada do núcleo de animação granular; complementação pontual obrigatória antes de avançar para os próximos experimentos.**
