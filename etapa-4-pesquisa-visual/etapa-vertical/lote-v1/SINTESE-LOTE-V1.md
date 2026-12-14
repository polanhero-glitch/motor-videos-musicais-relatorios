# Síntese — Lote vertical 1 (V001–V025)

Entrega para auditoria independente, 2026-12-14. Parada após este lote: V026–V050, C001–C150, arquitetura, protótipos e implementação bloqueados.

## Contagem honesta

- Candidatos inspecionados: centenas nas cinco frentes (só a frente A baixou 95 com metadados); descartados com motivo em `trocas-V001-V005.md` … `trocas-V021-V025.md`.
- Aceitas: **25/25**, todas com arquivo 9:16 confirmado (V001/V018 em 1076×1914, razão 0,5622 contra 0,5625 — poucos pixels, declarado nas análises) e composição vertical confirmada.
- **Verticais fortes: 22/25 (19 plenos + 3 fortes com ressalva: V013, V019, V024). Fracos justificados: 3/25** (V001 tipografia-código, V002 lyric em papel, V007 performance com zona escura de legenda) — arquivo 9:16 sem letterbox, ação concentrada; incluídos pela raridade técnica no território, sem inflar.
- Quadros de amostragem gerados e inspecionados: **6.204 thumbs** (contato 1 fps + 4 fps integral + 3 janelas 8 fps + 12 fps + crops), além de capturas das 25 passagens integrais muted (`ended=true` nas 25) e inventário computacional integral separado. Amostragem não é inspeção de cada frame; muted não valida áudio/sincronismo fino.
- Níveis: 17 profundos, 8 médios. Tracking real de footage móvel: **não demonstrado em nenhuma das 25** (screen-space, objeto físico filmado, câmera virtual e parallax distinguidos nas análises).

## Matriz de diversidade

| Frente | Território | Referências |
|---|---|---|
| A | BR MPB/samba/pagode | V001–V005 (pagode, MPB/indie, MPB, samba, MPB) |
| B | BR rap/funk/pop/sertanejo/performance | V006–V010 (rap, trap, pop, sertanejo, funk) |
| C | Intl cinema/série/manhwa/game/anime | V011–V015 |
| D | Intl lyric/kinetic/mograph | V016–V020 (rock, eletrônico, pop 3D, afro-house, rock/country) |
| E | Clipe/visualizer/animação/live/interface | V021–V025 |

Origem: 12 brasileiras (V001–V010, V021, V024) e 13 internacionais. Lacunas registradas: K-pop/R&B tipográfico vertical não entrou (candidatos falharam no vertical ou duplicavam o corpus); MPB tipográfica forte em 9:16 segue rara — os fortes brasileiros de MPB/samba são animação narrativa (V003–V005), dois com IA declarada pelos autores.

## Tabela de verificação 9:16 e área ativa

Área ativa medida a 1 fps (bbox de pixels acima do limiar, linhas/colunas com >2% de pixels ativos) + cropdetect; detalhe por instante em cada análise.

| ID | Obra | Editor | Categoria | Resolução | FPS | Duração (s) | Vertical | Nível | SHA-256 (início) |
|---|---|---|---|---|---|---|---|---|---|
| V001 | “Até que durou” — Menos é Mais/Péricles | @raposokunamv | lyric/kinetic (tipografia-código) | 1076x1914 | 24.0 | 15.042 | FRACO justificado | MÉDIO | `9e29f65789cb` |
| V002 | “Mais Ninguém” — Banda do Mar | @riusto | lyric manuscrito em papel | 720x1280 | 30.0 | 25.467 | FRACO justificado | MÉDIO | `a12b5a41a9a0` |
| V003 | “Mina do Condomínio” — Seu Jorge | @ilustrandomusicas_ | animação narrativa/fan edit | 1080x1920 | 30.0 | 73.0 | FORTE | PROFUNDO | `182909fd0e22` |
| V004 | “Não Deixe o Samba Morrer” — Alcione | @endrigoalmada | curta narrativo animado (IA declarada) | 1440x2560 | 30.0 | 61.167 | FORTE | PROFUNDO | `0f15d7ba5b99` |
| V005 | “Meu Velho” — Altemar Dutra | @miller.iapro | clipe narrativo (IA declarada) | 1080x1920 | 30.0 | 72.067 | FORTE | PROFUNDO | `7205d5bedcc0` |
| V006 | rap “louco pra sempre…” (artista não identificado) | @thzin.ps | lyric montage de paisagem | 1080x1920 | 30.0 | 17.067 | FORTE | MÉDIO | `c6e9a625596c` |
| V007 | “A Morte do Autotune” — Matuê ao vivo | Rap Box | performance + lyric | 1080x1920 | 30.0 | 38.9 | FRACO justificado | MÉDIO | `236931ba2a78` |
| V008 | “Acontece” — Jão na TV-objeto | @tvdomcqueen | tipografia dentro de objeto físico | 1080x1920 | 60.0 | 61.633 | FORTE | PROFUNDO | `f9d130485600` |
| V009 | “Última Saudade” — sertanejo (tags da legenda) | @musical.typography | lyric sobre plateia | 1080x1920 | 30.0 | 22.6 | FORTE | MÉDIO | `7c8099ce4bcf` |
| V010 | “Se Saudade Sentir” — MC Livinho | @mclivinho | tutorial de passinho/performance | 1080x1920 | 30.0 | 36.233 | FORTE | PROFUNDO | `eab935dd5a0e` |
| V011 | Joker (2019) | @_zx_tabrej_king_ | edit de cinema | 360x640 | 30.0 | 24.8 | FORTE | PROFUNDO | `bcf86efcae96` |
| V012 | Vikings (Ragnar) | @ragnar.mix | edit de série | 1080x1920 | 30.0 | 25.9 | FORTE | MÉDIO | `4ad601063c81` |
| V013 | Solo Leveling (manhwa) | @eren_44.fx | manga/manhwa animation | 1080x1920 | 30.0 | 39.733 | FORTE c/ ressalva | PROFUNDO | `fb6d41d28567` |
| V014 | Wuthering Waves | @noxuire_ | edit de game | 1080x1920 | 60.0 | 17.633 | FORTE | PROFUNDO | `270ace24b48b` |
| V015 | Spy x Family (Anya) | @vyling.c | AMV de anime | 720x1280 | 30.0 | 24.667 | FORTE | MÉDIO | `e86c563b8eb7` |
| V016 | “Move Over” — Janis Joplin | conta oficial | lyric tipográfico psicodélico | 1080x1920 | 30.0 | 25.5 | FORTE | PROFUNDO | `d7d20be6efa7` |
| V017 | “Let The Music Take Control” — S3RL ft. SONJA | Trouman | kinetic type eletrônico | 720x1280 | 30.0 | 43.967 | FORTE | PROFUNDO | `683da03bd86d` |
| V018 | “Training Season” — Dua Lipa | Tri Andika | tipografia 3D/HUD | 1076x1914 | 60.0 | 30.0 | FORTE | PROFUNDO | `bdbaf0059d4c` |
| V019 | “Move Like That” — IZKO x XOXO | conta oficial | kinetic type afro-house | 720x1280 | 30.0 | 27.767 | FORTE c/ ressalva | MÉDIO | `d516b9c184b1` |
| V020 | “Living Proof” — Bon Jovi c/ Jelly Roll | conta oficial | lyric cartaz vertical | 1080x1920 | 30.0 | 45.133 | FORTE (proveniência vertical indeterminada) | PROFUNDO | `9288c8c445b4` |
| V021 | “Ele Parecia Você” — Leo Lotho | AKA Tomato | clipe vertical independente* | 720x1280 | 23.976 | 60.102 | FORTE | PROFUNDO | `76e897ff383e` |
| V022 | “Dance In The Light” | @v2olin | visualizer generativo | 1440x2560 | 60.0 | 24.667 | FORTE | PROFUNDO | `ffbc27d29649` |
| V023 | “Midweek Mood” | @motionmami | animação 2D flat de dança | 1080x1920 | 15.0 | 34.733 | FORTE | PROFUNDO | `426bdc441099` |
| V024 | Dalmi Junior ao vivo (teaser) | @dalmijunioroficial | performance/live edit multicâmera | 1080x1920 | 30.0 | 40.0 | FORTE c/ ressalva (proveniência vertical indeterminada) | MÉDIO | `e96cea2203c5` |
| V025 | Animação de interface do Spotify (não-oficial) | @clouds_creationstudio | motion/interface | 1080x1920 | 24.0 | 17.578* | FORTE | PROFUNDO | `6ba21724e61f` |

\* V021: oficialidade não demonstrada — declarado clipe independente, autoria MÉDIA. V006: artista/faixa **não identificados** (atribuição incerta, não promover a fato). V009: atribuição **incerta**, só pelas tags da legenda, sem confirmação independente. V020 e V024: **proveniência vertical indeterminada** — formato final 9:16 não prova criação/captação vertical nativa (V020 pode ser recorte do lyric oficial; V024 pode ser recorte de multicâmera horizontal). V013/V019/V024: fortes com ressalva de trechos em faixa/vazio, declarada. *V025: 17,578 s é a duração do contêiner/áudio (ffprobe); o stream de vídeo tem 421 frames a 24 fps = 17,542 s nominais — divergência explicada na análise V025, sem erro de transcrição.

## Padrões e lacunas

1. **O vertical forte mora onde a obra nasce em pé**: animação narrativa (V003–V005, V023), footage de celular concebida em coluna (V006, V009, V010, V024), tipografia desenhada para a altura (V016–V020) e motion/interface (V022, V025). A tipografia brasileira de status/TikTok, ao contrário, mora majoritariamente em faixa horizontal dentro de canvas 9:16 ou em arquivo horizontal/quadrado — rejeitada pela régua nas frentes A e B.
2. **Armadilhas de arquivo 9:16**: horizontal girado 90° ("rotate your phone", área ativa 100% enganosa — só o contato visual revela), faixa letterbox medida, quadrado centrado em canvas, objeto central sobre preto. Arquivo é condição necessária, não suficiente; contato visual + área ativa são os dois testes.
3. **A altura como estrutura**: empilhamento de objetos/frases (V016–V020), corpo inteiro dançando (V010, V023), retrato que preenche a coluna (V011, V012, V015), interface de telefone dentro do telefone (V025), TV-objeto no quarto escuro (V008). O vazio também é ritmo quando declarado (V002, V019).
4. **Sem tracking novo**: nenhuma das 25 demonstra aderência a footage móvel; M238 segue a melhor evidência do corpus, método indeterminado. Vertical não resolveu a lacuna de tracking fotográfico.
5. **Qualidade desigual declarada**: resoluções de origem baixas (V011 360×640), durações acima do preferido (V003–V005, V008, V021 entre 60–73 s), cartelas/caudas e trechos sem tipografia registrados nas análises. Referências valem por contribuição específica, não como modelos integrais.

## Três briefings originais

1. **"A prateleira da canção"** (de V003+V016+V020): cada verso ocupa uma prateleira da coluna — objeto, palavra e ornamento empilhados na altura, com o esvaziamento final como respiro. Para MPB de frase curta e imagem doméstica.
2. **"A letra mora num objeto"** (de V008+V025+V010): a tipografia vive dentro de uma coisa filmada ou desenhada — TV, telefone, checklist de passos — e o objeto ancora a leitura sem tracking. Para edits de quarto/casa brasileira.
3. **"Quem canta é a coluna"** (de V009+V024+V023): plateia, palco ou corpo animado preenchem a altura e a letra entra como zona própria, sem competir com o rosto. Para performance e refrão coletivo em 9:16.

Evidências e pacote verificável: [EVIDENCIAS-LOTE-V1.md](EVIDENCIAS-LOTE-V1.md).
