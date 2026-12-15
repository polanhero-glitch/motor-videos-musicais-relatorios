# Resolução do critério de proveniência V001–V050

**Data:** 2026-12-14. **Instrução:** `INSTRUCAO-MUSE-RESOLUCAO-CRITERIO-PROVENIENCIA-V001-V050.md`. **Base:** [dossiê de proveniência](DOSSIE-PROVENIENCIA-V001-V050.md), [auditoria cruzada](AUDITORIA-CRUZADA-DOSSIE-V001-V050.md), as 50 análises originais e as correções pós-auditoria. Nenhuma análise original foi alterada; nenhuma classificação vertical FORTE/FRACO foi tocada; nenhuma referência nova foi pesquisada. Este documento propõe a regra e a matriz; a aplicação ao dossiê depende de revisão independente (proposta rastreada na seção 7).

## Resumo executivo

- O problema dos cinco achados altos não era nenhum caso isolado: era **um estado único misturando três perguntas diferentes**. A resolução separa três eixos independentes — **P** (publicação/origem do post), **E** (autoria da edição/obra audiovisual publicada) e **L** (licença de reutilização) — e define comprovado/indício/indeterminado para cada eixo com evidências suficientes e apenas corroborativas.
- Aplicada uniformemente aos 50 IDs: **P comprovado 50/50**; **E comprovado 20, indício 27, indeterminado 3**; **L não localizada 50/50** (licença de reutilização localizada em 0/50).
- O número anterior "32 comprovado / 18 indício" não é comparável: ele somava publicação oficial como se fosse autoria da edição. Decomposto, a publicação está comprovada em todos, mas a autoria da edição só em 20.
- Os cinco achados altos têm resposta explícita na seção 3. Nenhuma definição foi acomodada às classificações existentes: casos sobem (V007, V008, V029), casos caem (V004, V010, V022, V024, V026, V027, V028, V031–V035, V044, V048, V049) e três viram indeterminado (V006, V009, V021) pela mesma regra.

## 1. Definição normativa — regra única P/E/L

### 1.1 Objeto classificado

Não existe "proveniência geral" como estado único. Cada referência recebe três estados independentes:

- **P — publicação/origem do post:** o artefato analisado é mesmo o post daquele ID, perfil e data?
- **E — autoria da edição/obra audiovisual publicada:** quem criou a edição/animação/montagem **da peça publicada** (não da obra maior de onde ela deriva, não da performance, não da música)?
- **L — licença de reutilização:** existem termos localizáveis do titular autorizando reutilizar?

A concepção/captação vertical nativa e a força FORTE/FRACO são um quarto campo documental, fora de P/E/L: área ativa medida não prova concepção nativa, e indeterminação vertical não rebaixa nem promove nenhum eixo.

### 1.2 P — publicação

- **Comprovado:** URL viva re-verificada com ID, perfil/canal e data correspondentes à análise. É o caso dos 50, segundo a re-verificação registrada no dossiê em 2026-12-14 (só metadados, sem login).
- **Indício/indeterminado:** divergência de ID/perfil/data, ou identidade do perfil não demonstrada.
- Limites declarados: a re-verificação não arquivou JSON/log bruto (lacuna de reprodutibilidade, achado médio da auditoria); codec/frames/SHA/bytes/área ativa são medição do arquivo local, não reconfirmação pela URL; "conta oficial" afirmada sem selo/vínculo reconfirmado é lacuna da camada canal, não divergência de P — e nunca sustenta E.

### 1.3 E — autoria da edição

**Comprovado** exige evidência direta ligando um agente nomeado à criação da edição publicada. São suficientes, qualquer uma:

1. crédito explícito de editor/animador/diretor na legenda, descrição ou tela (ex.: "Video by Trouman", V017; direção/animação creditadas, V030);
2. assinatura/marca na obra coincidente com o handle publicador (ex.: "RAGNAR.MIX" em @ragnar.mix, V012; "@motionmami", V023);
3. declaração em primeira pessoa de criação/processo da peça (ex.: "my new edit", V038; "my longest frame by frame animation", V050; declaração de animar a interface, V025).

Se o material visual principal é de terceiros (filme, série, anime, game, manhwa, footage, marca) mas a montagem/edição é do agente creditado/assinado, o estado é **"comprovado (edição); assets de terceiros"** — a comprovação cobre só a camada de edição e o qualificador é obrigatório, inclusive em tabelas-resumo.

**Indício** quando falta a evidência direta, mas há plausibilidade sem contradição:

- publicador plausivelmente criador sem crédito nem assinatura demonstrados (hashtag de ferramenta, conta temática `*_edits` e legenda própria sobre a obra são corroborativos, não suficientes — V022, V036, V039, V049);
- canal oficial do artista/performer com editor/animador/filmador não nomeado (conta oficial prova publicação legítima, nunca autoria da edição — V010, V016, V019, V020, V024, V028, V031–V035, V041–V045, V048);
- IA declarada ou aparente sem autor, método ou contribuição humana demonstrados além de autodeclaração genérica de direção/criação (V004, V005, V026, V027);
- crédito que liga o agente à obra maior, mas não à edição do artefato publicado (teaser/recorte, V044);
- animação/filmagem de terceiro sem crédito do animador/fotógrafo, quando essa camada é a obra.

**Indeterminado** quando a evidência não sustenta nem plausibilidade:

- identidade ou relação do publicador com a obra desconhecida/conflitante (V021: canal AKA Tomato × artista Leo Lotho sem elo demonstrado);
- atribuição de faixa/autor ativamente incerta ou conflitante (V006, V009: faixa só por tags/versos, sem fechamento). Distinção operacional: **faixa simplesmente não nomeada/não identificada é lacuna da camada música, não indeterminado** (V032, V033, V035, V036–V040, V046) — ausência de identificação não é atribuição conflitante;
- suspeita de repost com fonte identificável, ou evidência contraditória. Ausência de assinatura, sozinha, não é evidência de repost.

### 1.4 L — licença de reutilização

- **Comprovada** só com termos localizáveis publicados pelo titular, por camada (áudio, vídeo/footage, personagens, imagens, fontes, marca).
- Conta oficial, acesso público, download disponível, crédito de autoria, ausência de aviso de copyright e proibição de repost **não** provam licença. Convite genérico para usar áudio em reels marcando o artista (V010) também não é termo localizado de reutilização da referência.
- Resultado nos 50: **não localizada em 50/50**, em todas as camadas.

### 1.5 Camadas de autoria

Toda linha da matriz separa: edição/montagem · filmagem/animação · performer · canal/publicador · música · assets. Nenhuma camada empresta força a outra: performance identificável não prova filmagem (V048); composição creditada ao publicador não prova animação (V026); crédito da obra maior não prova o recorte (V044); assinatura de edição não prova os assets (V011–V015).

## 2. Testes da regra — casos problemáticos e controles

| Caso | Teste | Resultado |
|---|---|---|
| V004 × V005 | IA declarada, assinatura/declaração nos dois, método indeterminado nos dois | E indício nos dois — igualados para baixo; a diferença ALTA × MÉDIA-ALTA herdada não tinha base documental |
| V010 | Conta do artista, performance dele, interface central sem crédito | P comprovado, E indício |
| V024 × V028 | Publicação oficial, editor não nomeado, graduações opostas nas análises | P comprovado, E indício nos dois — "oficial" pertence a P |
| V026 | Composição creditada ao publicador, animação IA aparente | E indício; camada música creditada não eleva E |
| V044 | Créditos explícitos, mas da obra maior; teaser sem autor | E indício qualificado |
| V017 (controle comprovado) | "Video by Trouman" em legenda de conta oficial | E comprovado por crédito direto, sem depender da oficialidade; L não localizada |
| V038 (controle comprovado) | "my new edit" + marca coincidente + autor dos painéis creditado | E comprovado (edição); assets de terceiros |
| V016 (controle indício) | Conta oficial, animador não creditado | P comprovado, E indício — oficialidade não promove E |
| V036 (controle indício) | Conta `*_edits`, sem marca nem legenda | E indício, não indeterminado: ausência de prova ≠ repost |
| V047 × V049 (limítrofes) | Ambos sem primeira pessoa; V047 tem nome da criadora no texto da obra e breakdown da própria música; V049 só conta + hashtag de ferramenta | V047 E comprovado (identificação da criadora na obra); V049 E indício. Sem o nome no quadro, V047 cairia como V049 |
| V013 × V018 | V013 tem marca coincidente; V018, conta do editor sem assinatura nem legenda | V013 E comprovado (edição); V018 E indício |
| V007/V008/V029 (sobem) | Marca/assinatura coincidente com o handle, antes tratados como indício global | E comprovado (edição); assets/música de terceiros |
| V006/V009 (indeterminado) | Faixa/autor só por tags e versos, sem fechamento | E indeterminado, preservando camadas: montagem de V006 em indício, tipografia de V009 comprovada |

Nenhuma exceção foi necessária: todos os 50 casos caem num ramo da regra sem ajuste caso a caso. Os dois limítrofes declarados são V047 (comprovado por identificação na obra) e V002 (marca coincidente sustenta E; resultado de busca externa não identificado é lacuna — se a outra cópia for localizada e for anterior ou de outro autor, reavaliar).

## 3. Resposta aos cinco achados de alta gravidade

**Alto 1 — V004 × V005 (mesma ressalva de IA, estados diferentes).** Decisão: ambos **P comprovado / E indício / L não localizada**. Assinatura e declaração comprovam quem reivindica a direção e sustentam P, mas o material visual principal é IA declarada sem método, ferramentas, referências ou contribuição humana documentados. Promoção futura exige documento de processo, não nova declaração genérica. Impacto: V004 sai do comprovado; V005 mantém indício em E, agora com P separado.

**Alto 2 — V010 (conta do artista, interface sem crédito).** Decisão: **P comprovado / E indício / L não localizada**. Publicação e performance estão comprovadas; a coluna de passos é camada central da construção e não tem crédito de editor/designer nem de câmera. Impacto: V010 sai do comprovado global; o convite de uso do áudio não altera L.

**Alto 3 — V024 (comprovado incompatível com edição MÉDIA).** Decisão: **P comprovado / E indício / L não localizada**. Não se rebaixa tudo para indício (apagaria a publicação oficial bem sustentada) nem se reescreve o critério para "oficial basta" (equivalência falsa). A ressalva de captação vertical indeterminada permanece fora dos eixos. Impacto: V024 sai da autoria comprovada; P não é rebaixado.

**Alto 4 — V026 (composição comprovada ≠ animação comprovada).** Decisão: **P comprovado / E indício / L não localizada**. A legenda credita a composição ao publicador, mas a animação é só "aparência de IA generativa 3D", sem declaração técnica — o próprio veredito da análise admite "autoria da animação por aparência". A divergência de popularidade (3 curtidas nos metadados × ~4,8 mil no resumo de busca) segue lacuna declarada, sem efeito em P/E/L. Impacto: a ressalva principal de V026 passa a ser animação/IA sem autoria demonstrada.

**Alto 5 — V044 (critério do fragmento × créditos da obra maior).** Decisão em duas partes: (a) a inconsistência textual do fragmento — indício também por "origem vertical indeterminada", mas V044 comprovado — resolve-se pela separação de eixos: indeterminação vertical não entra em P/E/L e continua registrada como ressalva; (b) o ponto decisivo é outro: ilustração (Hanifa Agustinov Omega) e motion (Beatrice Cynthia) estão creditados para o lyric video completo, não para o teaser/recorte 9:16 publicado, cuja confiança declarada é MÉDIA. Logo **P comprovado / E indício qualificado / L não localizada** — não indeterminado, porque publicador e créditos da fonte são explícitos e não há contradição nem suspeita de repost. Impacto: V044 sai do E comprovado; FORTE com ressalva e indeterminação vertical intactos.

## 4. Achados médios/baixos que dependem da regra

- **Escopo do "comprovado" (V013, V031–V035, V038, V040, V046, V048, V050):** resolvido. V013/V038/V040/V046/V050 mantêm E comprovado **com qualificador de escopo obrigatório** (edição/remake/colagem/animação; assets ou música de terceiros). V031–V035 e V048 caem para E indício: o que estava provado era postagem oficial/performance.
- **Autoria não separada por camada:** resolvido pela coluna de camadas da matriz (seção 5). Oficialidade sem selo reconfirmado fica como lacuna da camada canal em V031–V035, V041, V043–V045, sem sustentar E.
- **Vertical nativo implícito fora da lista de indeterminadas:** FORTE/área ativa é medição, não prova de concepção nativa; a ausência de um ID da lista V020/V024/V028/V043/V044 não deve ser lida como natividade comprovada. Recomenda-se declarar concepção nativa como inferência compositiva onde as análises a afirmam (V021, V031–V040 e demais fortes), como campo separado de P/E/L.
- **Licença genérica:** L passa a ser declarada por camada; "nenhuma demonstrada" estava correto, mas incompleto onde a faixa nem é identificada (V036–V040 e música não nomeada de V032/V033/V035).
- **Evidência da re-verificação não arquivada / mesmo dia da coleta:** limita reprodutibilidade e alcance temporal de P, sem rebaixá-lo a partir dos documentos existentes. Redação futura: "conferência registrada em 2026-12-14", campos enumerados, sem "correspondência exata" sem delimitação.
- **Arquivo local × consulta:** P comprovado vale para ID/perfil/data/dimensões/legenda conferidos; duração/FPS/codec/frames/SHA/bytes/área ativa são do arquivo local. Convenção contêiner × stream do V025 deve valer para todos.
- **Ressalvas truncadas nas tabelas:** a matriz P/E/L com lacunas por linha substitui o estado único limpo; em especial V024/V026/V028 (editor/IA), V030 (montagem do teaser e live-action não nomeados, "entre outros" sem fonte deve sair ou ser listado), V034 (faixa só pelo balão em tela), V015 (rótulo "[4K/HD]" × 720×1280 medidos).
- **Não dependem da regra** (medição/representação, sem efeito em P/E/L): janelas de amostragem da área ativa e denominadores de cropdetect, duração contêiner × stream, contadores vivos de popularidade, bytes ausentes, escala do cropdetect, título truncado de V010, "edit de 2018" sem evidência em V040 (proveniência do conceito original segue não verificada; só o crédito a @prowerrr consta).

## 5. Matriz completa 50/50

P é **comprovado** e L é **não localizada** nos 50 IDs (seções 1.2 e 1.4); a matriz detalha o eixo que varia, E, com estado anterior, evidência, camadas e lacunas. Cada ID aparece exatamente uma vez.

| ID | Anterior | E proposto | Evidência | Camadas (edição · filmagem/animação · performer · canal · música · assets) | Lacunas / justificativa |
|---|---|---|---|---|---|
| V001 | comprovado | comprovado (edição); música de terceiros | Assinatura @Raposokunamv nos quadros | Raposo AMV assinado · composição em código do editor · Menos é Mais/Péricles na gravação · @raposokunamv · "Até que durou", terceiros · UI/código | Licença da música/UI; identidade civil do handle |
| V002 | comprovado | comprovado (edição/manuscrito); música de terceiros | Marca @RIUSTO nos quadros | RIUSTO assinado · captação do papel integrada à peça · Banda do Mar na gravação · @riusto · "Mais Ninguém", terceiros · papel/manuscrito | Busca externa com números maiores não identificada (lacuna; reavaliar se localizada); licença |
| V003 | comprovado | comprovado (animação/edição); música de terceiros | Marca da série e créditos finais | Ilustrando Músicas · animação da série · Seu Jorge na gravação · @ilustrandomusicas_ · "Mina do Condomínio", terceiros · animação da série | Animador individual não nomeado; licença |
| V004 | comprovado (IA) | **indício** | Assinatura/cartão final e direção com IA declarada; método indeterminado | Endrigo Almada declarado · IA declarada sem método · Alcione na gravação · @endrigoalmada · Edson Conceição/Aloísio Silva, voz Alcione · imagens IA | Método/contribuição humana; licenças. Alto 1 |
| V005 | indício | indício | Marca @miller.iapro e "eu criei o clipe…"; método indeterminado | Miller declarado · IA declarada sem método · Altemar Dutra na gravação · @miller.iapro · "Meu Velho", terceiros · cenas IA | Idem V004. Alto 1 |
| V006 | indício | **indeterminado** (montagem em indício) | Sem assinatura; footage de celular; faixa não identificada | th plausível · paisagens, filmador indistinto · não identificado (versos citam Djonga/Ret, tag #filiperet) · @thzin.ps · rap não identificado · footage sem crédito | Faixa/artista, filmagem, licenças |
| V007 | indício | comprovado (edição/legenda); assets de terceiros | Marca RAPBOX no quadro, página de cortes com legenda própria | Rap Box assinado · show filmado por terceiro não creditado · Matuê · @rapboxoficial · "A Morte do Autotune", terceiros · footage do show | Filmador, autorização, licenças |
| V008 | indício | comprovado (edição/filmagem/encenação); assets de terceiros | Assinatura @tvdomcqueen integrada à cena | Tv do Mcqueen assinado · encenação do objeto/TV do canal · Jão na faixa · @tvdomcqueen · "Acontece", terceiros · TV/personagem e tipografia exibida | Autor da tipografia exibida (crédito parcial não transcrito); licenças |
| V009 | indício | **indeterminado** (tipografia comprovada) | "Tipografias editadas por mim" + watermark; faixa só por tags | musical.typography declarada/assinada · plateia filmada por terceiro · não confirmado (tags Henrique & Juliano/Gusttavo Lima) · @musical.typography · sertanejo só por tags · footage de plateia | Faixa/artista/performer, filmador, licenças |
| V010 | comprovado (interface) | **indício** | Conta do artista, performance dele, interface sem crédito | Editor/interface não nomeados · câmera não mencionada · MC Livinho · @mclivinho · música do artista · coluna de passos sem crédito | Editor, interface, câmera, termos. Alto 2 |
| V011 | comprovado | comprovado (edição); assets de terceiros | Legenda declara software e áudio editado pelo publicador | @_zx_tabrej_king_ declarado · filme *Joker*, terceiros · personagem · @_zx_tabrej_king_ · áudio editado declarado, faixa-base sem autor · imagens do filme | Licenças; autor da faixa-base |
| V012 | comprovado | comprovado (edição); assets de terceiros | Marca d'água RAGNAR.MIX; legenda marca a conta | @ragnar.mix assinado · série *Vikings*, terceiros · personagem · @ragnar.mix · áudio não verificado · imagens da série | Licenças; autoria do áudio |
| V013 | comprovado | comprovado (edição); assets de terceiros | Marca EREN.44.FX nos painéis; legenda credita autores do manhwa | @eren_44.fx assinado · painéis *Solo Leveling* (Chugong; arte Jang Sung-rak/Dubu, creditados) · personagens · @eren_44.fx · áudio não graduado · painéis | Licença dos painéis; faixa |
| V014 | comprovado | comprovado (edição); assets de terceiros | Assinatura NOXUIRE na cena + legenda em primeira pessoa | @noxuire_ assinado/declarado · clipes de *Wuthering Waves* · personagens do jogo · @noxuire_ · áudio não graduado · clipes/logo do jogo | Licença dos clipes; faixa |
| V015 | comprovado | comprovado (edição); assets de terceiros | Assinatura Vyling; legenda "Edit" + ferramenta | @vyling.c assinado · anime *Spy x Family*, terceiros · Anya Forger · @vyling.c · áudio não graduado · cenas do anime | Licença; faixa; "Episode 206" e "[4K/HD]" não verificados |
| V016 | indício | indício | Conta oficial, chamada ao álbum *Pearl*; animador não creditado | Não nomeado · tipografia animada sem autor · Janis Joplin · janisjoplin oficial · "Move Over" · peça sem autor demonstrado | Animador; licença. Controle indício |
| V017 | comprovado | comprovado | Legenda da conta oficial: "Video by Trouman" | Trouman creditado · gráficos do vídeo creditado · S3RL ft. SONJA · s3rlofficial · faixa do artista da conta · sem asset de terceiro dominante | Licença; identidade além do nome. Controle comprovado |
| V018 | indício | indício | Conta pessoal do editor, legenda vazia, sem assinatura | Tri Andika presumido, sem crédito · tipografia 3D/HUD sem origem demonstrada · Dua Lipa (inferida) · andikaatry · "Training Season" inferida dos versos · objetos sem origem | Crédito/assinatura; confirmação da obra; licença |
| V019 | indício | indício | Conta oficial de IZKO; legenda sem animador | Não nomeado · kinetic type sem autor · IZKO x XOXO · iam.izko oficial · "Move Like That" · peça sem autor | Animador; licença |
| V020 | indício | indício | Conta oficial; legenda aponta lyric video oficial; autor não creditado | Não nomeado (nem lyric, nem recomposição) · cartaz/tipografia sem autor · Bon Jovi c/ Jelly Roll · bonjovi oficial · "Living Proof" · material do lyric oficial | Animador; vertical indeterminada (ressalva separada); licença |
| V021 | indício | **indeterminado** | Descrição vazia, sem créditos, relação canal–artista não confirmada | Não atribuída · filmagem não creditada · Leo Lotho nomeado · AKA Tomato · atribuída a Leo Lotho pelo título · sem origem demonstrada | Elo AKA Tomato × Leo Lotho/produção; equipe; licença |
| V022 | comprovado | **indício** | Conta de Park Seongjun, hashtags de ferramenta; música creditada a terceiros | @v2olin plausível, sem assinatura/crédito · processo generativo por hashtag · — · @v2olin · @nicomoreno_music/@sarahdewarren creditados · sem terceiro identificado | Crédito/assinatura do autor visual; método; licenças |
| V023 | comprovado | comprovado (animação/edição); áudio de terceiro | Marca d'água @motionmami; áudio creditado a @sanfrandiego | Motion Mami assinada · animação da publicadora · personagens animados · @motionmami · mix de terceiro creditado · animação assinada | Nome civil; licenças |
| V024 | comprovado c/ ressalvas | **indício** | Conta oficial; edição MÉDIA na análise, editor/captador não creditados | Não nomeada · multicâmera não creditada · Dalmi Junior · @dalmijunioroficial · faixa sem título na legenda · registro ao vivo oficial | Editor/diretor/captadores; faixa; captação indeterminada. Alto 3 |
| V025 | comprovado | comprovado (animação/edição); marca/interface de terceiro | Estúdio declara animar a interface em After Effects, peça de portfólio não oficial | Clouds Creation Studio declarado · animação do estúdio · — · @clouds_creationstudio · áudio sem autoria demonstrada · interface/marca Spotify declarados | Pessoa física; áudio; autorização da marca |
| V026 | comprovado c/ ressalva | **indício** | Composição creditada ao publicador; animação só aparência de IA | Não demonstrada · IA aparente sem declaração técnica · personagens animados · @ditisantiago · composição do publicador · imagens de método não demonstrado | Autor da animação, IA, contribuição humana, título, licença. Alto 4 |
| V027 | comprovado | **indício** | IA declarada ("multiverso da IA"), homenagem a Cláudio Camunguelo, sem autor/método | Roteiro Perfeito genérico · geração IA declarada · personagens animados · @roteiroperfeitoofc · obra homenageada · assets IA sem detalhe | Autor humano, ferramenta, contribuição, licenças |
| V028 | comprovado c/ ressalva | **indício** | Conta oficial; "ALTA (oficial)" sem nomear editor/diretor/captadores | Não nomeada · multicâmera não creditada · Sorriso Maroto, Thiaguinho, Lucas Morato · @sorrisomaroto oficial · medley nomeado na legenda · performance oficial | Equipe de captação/edição; captação indeterminada; licenças |
| V029 | indício | comprovado (edição); música de terceiro | Marca NEW LYRICS nos quadros, conta New Lyrics | New Lyrics assinada · kinetic typography da edição · Marina Sena na faixa · @newlyricsl · "Por Supuesto", terceiros · tipografia/marca da publicadora | Pessoa física; elementos gráficos; licenças. FRACO vertical não reduz E |
| V030 | comprovado | comprovado | Legenda credita direção criativa Veneno/@studioveneno e animação de Francisco Bianchi | Montagem-teaser não nomeada separadamente · animação creditada · Rachel Reis · @rachelreisc oficial · álbum da artista · visuais da equipe nomeada | Editor do teaser, live-action, "entre outros" sem fonte, licença |
| V031 | comprovado | **indício** | Publicação oficial ALTA; editor/montador não creditado | Não creditado · camarim-palco não creditada · BK' · @BKttlapa oficial afirmado · "Entregas", compositor não registrado · legenda/logo sem autor gráfico | Editor, filmagem, compositor, oficialidade sem selo |
| V032 | comprovado | **indício** | Publicação oficial; parceira de duo não creditada | Não separada/creditada · filmagem não creditada · Luan Pereira + parceira · @luanpereiracantor oficial afirmado · faixa não nomeada · quarto/figurino | Editor/filmagem, parceira, faixa, oficialidade |
| V033 | comprovado | **indício** | Publicação oficial; legenda dos dançarinos | Não creditada · câmera em recuo sem autor · Pedro Sampaio + dançarinos · @pedrosampaio oficial afirmado · faixa não nomeada · sala/linha de luz | Editor, filmagem, dançarinos, faixa, oficialidade |
| V034 | comprovado | **indício** | Publicação oficial; "Testa" só no balão em tela | Mínima, balão/legenda sem autor · filmagem não creditada · Supercombo · @supercombooficial oficial afirmado · "Testa" pelo balão · estúdio/figurino | Editor/filmagem, faixa fora de metadados, oficialidade |
| V035 | comprovado | **indício** | Publicação oficial; legenda com o verso | Cortes/legenda sem autor · ao vivo palco-plateia não creditado · TUYO · @oituyo oficial afirmado · faixa não nomeada · palco/plateia | Editor, filmagem do ao vivo, faixa, oficialidade |
| V036 | indício | indício | Sem marca de editor, descrição vazia | @gun_edits0 plausível · painéis com pan/crossfade, desenho de terceiro · personagens de *Lookism* · conta temática · faixa não identificada · painéis (Park Tae-joon/PTJ) | Assinatura, faixa, licenças. Controle indício |
| V037 | indício | indício | Sem marca; hashtags genéricas; fonte do footage indeterminada | @yureiedits9 plausível · footage de fonte exata indeterminada · 9S/2B/A2 · YureiEdits · faixa não identificada · footage *NieR: Automata* | Assinatura, fonte exata, faixa, licenças |
| V038 | comprovado | comprovado (edição); assets de terceiros | "Hope you like my new edit" + marca _windbreakerx + autor creditado | @_windbreakerx declarado/assinado · desenho de Yongseok Jo creditado · personagens · @_windbreakerx · faixa não identificada · painéis cap. 546 | Faixa; licenças (proibição de repost não é licença). Controle comprovado |
| V039 | indício | indício | Legenda própria sobre a obra, sem marca nem declaração de edição | @orewaakito plausível · desenho Kim Carnby/Hwang Young-chan · personagens de *Sweet Home* · @orewaakito (papel de @hemlo_._bro não demonstrado) · faixa não identificada · painéis | Assinatura, segundo perfil, faixa, licenças |
| V040 | comprovado | comprovado (edição/remake); assets de terceiros | Legenda declara remake de @prowerrr, cartão final creditando | @bluiru declarado em primeira pessoa · *Violet Evergarden*, estúdio não nomeado · Violet · @bluiru · faixa não identificada · footage + conceito de @prowerrr creditado | Original além do crédito, faixa, licenças |
| V041 | indício | indício | Conta da banda; descrição sem música nem animador | Não creditada · papel/estrelas/tipografia sem crédito · Chiodos · @chiodos oficialidade afirmada · "Ole Fishlips Is Dead Now" · assets sem crédito | Animador, assets, oficialidade |
| V042 | indício | indício | Conta do artista; uploader Sergiofeld; animador não creditado | Não creditada · círculos/texto giratório sem crédito · Big Boy · @callmebigboy · "Hell's Door" (coautor citado) · assets sem crédito | Animador; relação artista × produção do lyric |
| V043 | indício | indício | Conta oficial; descrição "lyric video out"; animador não creditado | Não creditada · retratos/fotos sem fotógrafo · Trey Songz · @treysongz oficialidade afirmada · "I Can't Stay Mad At You" · retrato/flare/rosas sem origem | Editor, fotógrafo, oficialidade; vertical indeterminada separada |
| V044 | comprovado | **indício** qualificado | Créditos de ilustração/motion reconfirmados, mas da obra maior; recorte MÉDIA | Teaser/recorte sem autor · ilustração Hanifa Agustinov Omega, motion Beatrice Cynthia (obra maior) · MOCCA · @moccaofficial oficialidade afirmada · "Just Say Yes" · ilustrações creditadas na obra maior | Autor do teaser/recorte, alcance dos créditos, oficialidade; vertical indeterminada. Alto 5 |
| V045 | indício | indício | Conta do artista; descrição só hashtags; animador não creditado | Não creditada · pilha tipográfica/capa sem autor · ALPHVEX · @alphvex.music · "EGO" · capa quadrada sem crédito | Animador, capa, identidade além do uploader. FRACO não altera eixos |
| V046 | comprovado | comprovado (edição/colagem) | Primeira pessoa: "My first mixed media animation", tempo de criação declarado | Yana declarada · fotos-base de origem não demonstrada · figura não identificada · @yana_collage_art · música não nomeada · fotos de origem não demonstrada + colagem de Yana | Música, origem das fotos, licenças. Não afirmar fotos de terceiros |
| V047 | comprovado | comprovado | Handle + nome "Naya Yeira" no texto da obra + breakdown da própria música + ferramenta indicada | Naya Yeira identificada na obra · animação 3D dela · a própria artista · @nayayeira · música dela, título não identificado · blocos 3D/waveforms | Sem primeira pessoa (justificativa anterior deve sair); título/método fino. Limítrofe declarado |
| V048 | comprovado | **indício** | Conta do músico; performance ALTA, filmagem/edição sem autor | Não identificado · câmera acompanhando, autor não identificado · Davizinho + outro músico não creditado · @davizinhodoacordeon · forró não nomeado, compositor não creditado · LED/cenário | Filmador/editor, título/compositor, outro músico |
| V049 | comprovado | **indício** | Conta do artista + hashtag de ferramenta; sem assinatura nem primeira pessoa | Mattia Cupelli plausível, sem crédito demonstrado · filmagem do modular sem autor demonstrado · presumivelmente o artista · @mattiacupelli_ · peça experimental sem crédito explícito · hardware/visualizer | Declaração de autoria, filmagem, autoria musical, patch |
| V050 | comprovado | comprovado (animação/edição); música de terceiro creditada | Primeira pessoa: "my longest frame by frame animation yet" | Sam Kenneally declarado · desenhos dele · Jackson Wang na faixa · @sam_kenneally · "Blue", terceiro creditado · desenhos do autor | Licenças (crédito não é licença); método exato |

## 6. Contagens recalculadas

| Eixo | Comprovado | Indício | Indeterminado / não localizada |
|---|---:|---:|---:|
| P — publicação/origem | **50** | 0 | 0 |
| E — autoria da edição | **20** | **27** | **3** (V006, V009, V021) |
| L — licença de reutilização | **0** | — | **50 não localizada** |

- E comprovado: V001, V002, V003, V007, V008, V011, V012, V013, V014, V015, V017, V023, V025, V029, V030, V038, V040, V046, V047, V050 — a maioria com qualificador de escopo na matriz (edição/animação/colagem/remake com assets, áudio ou música de terceiros).
- E indício: V004, V005, V010, V016, V018, V019, V020, V022, V024, V026, V027, V028, V031, V032, V033, V034, V035, V036, V037, V039, V041, V042, V043, V044, V045, V048, V049.
- Mudanças em relação ao estado único anterior (32/18): **sobem** para E comprovado V007, V008, V029; **caem** para E indício V004, V010, V022, V024, V026, V027, V028, V031, V032, V033, V034, V035, V044, V048, V049; **viram E indeterminado** V006, V009, V021. Os demais mantêm o sentido, agora com eixo e escopo explícitos.
- Proveniência vertical indeterminada segue V020, V024, V028, V043, V044, como campo separado. FORTE/FRACO inalterados: 32 fortes plenos, 13 fortes com ressalva, 5 fracos justificados.

## 7. Proposta de correção rastreada (sem aplicar nesta etapa)

Nenhum documento-base foi sobrescrito. Propõe-se, após revisão independente:

1. **Dossiê:** substituir os cinco critérios de fragmento pela regra P/E/L da seção 1; trocar a coluna de estado único por três colunas P/E/L com os valores da matriz; manter valores anteriores visíveis em nota de rastreabilidade por ID alterado (lista da seção 6); qualificar escopo em toda tabela-resumo; declarar campos conferidos na re-verificação e origem local de duração/FPS/codec/frames/SHA/bytes/área ativa; convenção contêiner × stream para todos; L por camada.
2. **Índice e estado:** registrar esta resolução e suas contagens sem declarar corpus aprovado; manter FORTE/FRACO e a lista de verticalidade indeterminada como estão.
3. **Análises originais:** não alterar. Correções de representação apontadas pela auditoria (janelas de amostragem, denominadores, "entre outros" de V030, título de V010/V026, "IA aparente" em V026, faixa de V034) devem ir, se aprovadas, em nota de correção separada e rastreada, nunca edição silenciosa.
4. **Evidência futura para promover E:** crédito/assinatura/declaração de processo do agente da edição (V004/V005/V026/V027: método e contribuição humana em IA; V044: autor do teaser; V031–V035/V041–V045/V048: editor/filmador nomeado; V006/V009: faixa/artista confirmados; V021: elo canal–artista). Arquivar JSON/log bruto de qualquer nova re-verificação de P.

## 8. Limitações

- A matriz usa só a evidência já documentada (análises, dossiê, auditoria, correções); nenhuma URL foi reexecutada nesta etapa e nenhum log bruto novo foi produzido. P comprovado aceita a re-verificação registrada em 2026-12-14, com as lacunas de reprodutibilidade declaradas.
- Assinatura coincidente com o handle comprova a camada de edição no nível do agente público nomeado, não identidade civil nem originalidade absoluta (ver V002).
- E comprovado não implica licença, concepção vertical nativa, qualidade FORTE nem aprovação do corpus. L segue não localizada em 50/50.
- Casos limítrofes declarados: V047 (comprovado por identificação na obra, sem primeira pessoa) e V002 (lacuna de busca externa). Se o revisor adotar leitura mais estrita para qualquer um, a matriz indica exatamente o que muda: V047 → indício; V002 → reavaliação condicionada à cópia externa.

**Parada para revisão independente.** Não iniciar a etapa seguinte por conta própria.
