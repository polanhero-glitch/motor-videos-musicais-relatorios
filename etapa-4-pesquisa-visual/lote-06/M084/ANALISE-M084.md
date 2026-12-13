# M084 — Michmash, “The Sopranos” (mashup 2013; vídeo BorisB 2018) — dois mundos, um refrão

**Status: ANALISADA_COMPLETA**.

## Identificação e acesso
- Obra: mashup autoral francês que cruza Janelle Monáe com o cover do tema de *The Sopranos* por The Brothas & Sistas (descrição do item). A cópia declara as camadas no próprio quadro: “A Michmash Bootleg” e “A BorisB Video Mashup” na abertura (7–15 s), créditos finais “Music by Michmash 2013” e “Video by BorisB 2018” (259–268 s). Ou seja: música-mashup de 2013, vídeo-mashup de 2018 sobre ela, e o item ainda declara um “2022 AI Remaster” — três camadas de autoria/reatualização, todas declaradas, nenhuma escondida.
- Fonte direta: https://archive.org/details/michmash-the-sopranos-2021-hd — derivada H.264 oferecida pelo archive.org (“Michmash - (Janelle Monae & The Brothas & Sistas) - 1080p.ia.mp4”, 27.120.414 bytes, confere com os metadados) baixada em 2026-12-13. O original do item tem 1.030.387.091 bytes; analisou-se a derivada oferecida e as conclusões valem para esta cópia (854×480 na derivada, apesar do “1080p” no nome).
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 274,57 s). Data de consulta: 2026-12-13.
- Licença/origem: metadados sem licença declarada; série de TV, clipe e gravações são materiais de terceiros protegidos — análise interna apenas, não redistribuída; evidências só folhas reduzidas. Download oferecido não é licença de reutilização.
- Arquivo: 854×480, 30 fps, H.264, 8.237 frames, SHA-256 `f99b34c6d234c68301cc8592819b9fa4c2761168bf0f8fafe94cde5556de4d7c`.

## Método
Mesmo pipeline dos Lotes 1–5 (adaptação do piloto M001): todos os **8.237 frames** decodificados e medidos (decode integral em escala reduzida, aspecto preservado), contato 1 fps + 2 densas inspecionadas visualmente com timestamps, envelope/onsets de áudio medidos sem escuta, passagem integral em velocidade normal no Chrome/Xvfb com áudio `muted` e log. Observação separada de medição e de hipótese; sincronismo fino corte×batida não é alegado (sem escuta) — apenas co-ocorrência medida entre onsets e grupos de mudança. Inventário integral no workspace de validação; aqui vão CSV resumido, métricas, envelope e nota. Inventário computacional de todos os frames ≠ inspeção visual humana de cada frame.

## Registro da passagem integral
Passagem integral muted no Chrome sobre Xvfb (display virtual, sem escuta): início 2026-12-13T20:22:09.263Z, fim 2026-12-13T20:26:44.878Z, duração 274.58 s, posição final 274.58 s, `ended`=true, 275 amostras a ~1/s com rate 1,0, eventos: play@0.0s, waiting@0.0s, playing@0.0s, pause@274.6s, ended@274.6s. Sem seek, sem pausa intermediária. Capturas da janela em `evidencias/M084/capturas-passagem-integral-M084.jpg`; log completo em `log-reproducao-integral-M084.json`.

## Inventário temporal (observado/medido)
- Diff mediano 4,16/255, p90 14,3, máximo 148,6; 36 cortes candidatos (limiar 63,47) e 310 grupos de mudança a diff ≥ 10 (203 a ≥ 18). Luma médio 53,5 (obra escura), saturação média 29,1%. Os blocos de 5 s mais agitados são 215–230 s (diff mediano 11–13,5: montagem rápida de interiores/loja) e 170–180 s (7,8–11,6: clímax de dança e rostos); os mais calmos são 245–250 s (0,38) e 270–274 s (0,76: créditos e cartaz final).
- Áudio medido: RMS mediano 0,1873, p95 0,318, silêncio 3,9%, 250 onsets. Os dois primeiros onsets (12,0 e 19,4 s) são isolados — abertura ainda esparsa — e a partir de 32,9 s os onsets entram em grade regular de ~0,65–0,7 s, compatível com o groove entrando depois do título (hipótese por co-ocorrência, sem escuta).

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–31 s — gancho por empréstimo de abertura.** A obra abre como a abertura da série: interior escuro do carro (0–3,5 s), estrada, túneis, skyline, placa “N.J. Turnpike” (9,5 s), torres vistas do carro (10,5–12,5 s), créditos pequenos embaixo (“A Michmash Bootleg”, “A BorisB Video Mashup”, “featuring…”, nomes surgindo 15–28 s) e o título “The Sopranos” sobre o rosto do protagonista (29–31 s). Quem conhece a série reconhece o ritual em 3 s; quem não conhece vê uma viagem de carro com créditos — o gancho é reconhecimento, não promessa verbal. Flashes brancos curtos pontuam a estrada (5,5 e 7,0 s nas densas).
2. **32–62 s — o outro mundo entra dançando.** Corte para Janelle de smoking em corredor/escada (32–38 s), intercalada com cenas da série (carro, rua, rostos). A alternância já nasce em blocos curtos: nenhum dos mundos fica mais que alguns segundos sem o outro responder.
3. **62–110 s — dança de corredor como refrão visual.** Janelle e o grupo de smoking dançam no corredor em formação (62–90 s, densa 60–76 s), com inserções da série (clube, rostos, 85–104 s). O corredor simétrico com portas dos dois lados funciona como palco repetível: cada retorno a ele é um refrão que o olho reconhece antes de entender.
4. **110–180 s — escalada de montagem.** Barco, armas apontadas, rua, roupão no jardim, corredor de novo, pizza, perseguição em corredor escuro (155–162 s), banda tocando (171–173 s) e closes de rosto cantando (174–178 s). Os grupos de mudança adensam (diff mediano dos blocos sobe para 6–11,6): a edição acelera sem trocar de gramática.
5. **180–259 s — o mundo da série toma a frente.** Noite, carro, loja de ferragens/maquete de trem (193–205 s, 215–232 s), estrada, queda no chão da loja (248–250 s), rostos de luto (253–258 s). Janelle quase some: o mashup deixa a ficção cobrar o preço emocional que a dança adiava.
6. **259–274,6 s — créditos como fecho de episódio.** Estrada de outono com “Music by Michmash 2013 / Video by BorisB 2018”, jantar em família, rosto final e cartaz da série (272–274 s). O fecho devolve a obra ao ritual televisivo que a abriu.

## Técnica/visual
- **Gancho 1–3 s (observado)**: a abertura emprestada inteira — carro, estrada, créditos pequenos. Não há título nos primeiros 28 s; a confiança é de que o reconhecimento segura.
- **Sistema reproduzível**: alternância de dois mundos em blocos, com um palco-refrão (corredor) que retorna e um ritual de abertura/fecho (estrada + créditos). Custo qualitativo: **baixo** para o motor — é montagem de material existente com regra de alternância e retornos marcados; o custo real é curadoria de trechos, não efeito.
- **Tipografia integrada**: créditos pequenos no rodapé, no espírito da abertura original, declarando as camadas de autoria sem cartela separada.
- **Arco**: ritual → dança → escalada → consequência → ritual. A proporção muda (a dança domina o meio, a ficção domina o fim), e é essa mudança de proporção que conta a história.

## Leitura humanizada
Sensação: entrar num episódio que de repente aprende a dançar — e depois lembra que é uma tragédia. Momento memorável: o título da série surgindo sobre o rosto aos 29 s, quando o espectador percebe que a abertura inteira era a introdução do mashup. O que a música ganha: um corpo duplo — o groove ganha a dança de Janelle e o peso da série ao mesmo tempo. Autoral: sim, em duas camadas declaradas (música 2013, vídeo 2018); a honestidade dos créditos é parte da estética bootleg. Por que merece espaço entre 300: é o mashup como forma completa (não truque de 15 s) — abertura, refrão visual, escalada e fecho de episódio sustentados por 4,5 min só com alternância de mundos.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M084](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M084-dois-mundos-um-refrao.md). Style: [STYLE-M084](../../BIBLIOTECA-DE-ESTILOS/STYLE-M084-abertura-emprestada-danca-emprestada.md). Técnica: [TECH-M084](../../BIBLIOTECA-DE-TECNICAS/TECH-M084-alternancia-de-mundos-em-blocos.md). Ideia original derivada: edit de MPB em que o motor alterna dois arquivos próprios/licenciados (ex.: performance de rua e interior doméstico) em blocos cuja proporção muda ao longo da música — dança no meio, consequência no fim — com um palco-refrão que retorna e créditos pequenos declarando as camadas. Sem usar série, clipe, gravações ou título da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: obra integral da fonte que oferece download, camadas de autoria declaradas no quadro e nos metadados, inventário completo medido, contato 1 fps + 2 densas inspecionadas, cards e princípio produzidos. Limitações: cópia é a derivada oferecida (854×480) de um item com remasterização por IA declarada — conclusões valem para esta cópia; sem escuta (muted), sincronismo fino é hipótese por co-ocorrência; licença não declarada — materiais de terceiros protegidos, uso interno.
