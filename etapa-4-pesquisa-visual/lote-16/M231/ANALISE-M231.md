# M231 — “Não Sei Dançar” — Marina Lima · fan edit de @predossousa (Pedro Henrique)

Status: ANALISADA_COMPLETA · Nível de esforço: PROFUNDA · Frente brasileira do Lote 16 (M231–M235).

## Identificação e acesso
- Obra: “Não Sei Dançar” — Marina Lima. Editor/conta: @predossousa (Pedro Henrique).
- Fonte direta pública: https://www.instagram.com/reel/DTf2H1eEUBe/ (publicado em 2026-01-14; 5.222 curtidas nos metadados públicos baixados).
- Autoria graduada: MÉDIA-ALTA — publicação direta na conta do editor, legenda “nos quer vista pro mar, eu acho” com #edits/#mpb/#lyric e construção de colagem integral coerente com a assinatura visual já conhecida do editor no corpus (M140/M161); sem declaração textual “editado por mim”, por isso não ALTA. Editor já presente no corpus: entra com obra nova, justificativa registrada em `../trocas-M231-M235.md` (objetivo A, vertical nativo forte de MPB).
- Acesso local completo por download público sem login; download não é licença — nenhuma licença de reutilização foi localizada, e o material é tratado só como referência de estudo.
- Arquivo analisado: 1080x1920, 30.0 fps originais, codec vp9, 13.567 s, 407 frames decodificados, 1475091 bytes, SHA-256 `b5d83470d886cdca5a9b0ff288639040920f22436b5bcf6d8b3dea56951dfb5e`.
- Formato real do conteúdo: 9:16 NATIVO de conteúdo (1080×1920; cropdetect 1080×1920 em 12/14 amostras a 1 fps). Área ativa medida (bbox de pixels >24): 100% da altura a 0,5 s e 2,0 s, ~75–77% a 4,0–5,5 s e só ~5–6% a 8–12 s, quando a colagem sai e resta a frase miúda centrada no preto. Não é crop, letterbox nem faixa: a composição nasce vertical e usa a altura inteira no ato principal (0–6 s); o esvaziamento final é escolha de cena, não banda.

## Método e amostragem
Passagem integral muted em velocidade normal com log JSON (player HTML + Chrome/Xvfb); contato 1 fps; 4 fps cobrindo 100% em folhas de 8 s com timestamp visível; três janelas 8 fps antes/durante/depois; uma janela 12 fps de microevento; crops ampliados de detalhe tipográfico; inventário computacional frame a frame separado da inspeção visual. Áudio muted declarado: envelope é medição sem escuta e nenhum sincronismo fino com voz/letra é alegado.

- Contato 1 fps: 14 quadros gerados e inspecionados.
- 4 fps (100%): 54 quadros gerados e inspecionados.
- 8 fps: 0,0–4,0 s, 2,5–6,5 s, 5,5–9,5 s (32 quadros cada); 12 fps: 2,5–4,5 s (24 quadros); crops de detalhe em 2,0 s e 4,5 s.
- Total visual gerado e inspecionado: 190 quadros (contato + 4 + 8 + 12 fps + crops), além do inventário computacional de todos os 407 frames.
- Medição: diff mediano 0.04, p90 5.25; cortes candidatos 2; grupos diff≥10: 2; áudio RMS mediano 0.1586, silêncio 2.2% (medição, sem escuta).

## Inventário temporal (inspeção visual)
0–3,0 s colagem P&B vertical em câmera virtual lenta (telefone antigo à esquerda, Saturno, flores, boombox, rapaz de perfil e cabeça de mulher entre flores embaixo); a letra manuscrita “E tudo que eu posso” entra por cima e “TE DAR” em recorte sobre o boombox; 3,0 s corte para retrato loiro de cima com estrela branca e grade, “SOLIDÃO?” em letras-recorte montando letra a letra com “?” grande; 4,3–5,8 s “com vista pro MAR” manuscrito + serifada; 6,0 s corte para preto integral com “ou outra coisa pra lembrar” miúdo centrado até o fim (13,6 s).

## Eventos de movimento
| Evento | Antes | Durante | Depois | Duração | Direção/easing | Camadas | Técnica provável | Legibilidade | Confiança |
|---|---|---|---|---|---|---|---|---|---|
| Montagem “E tudo que eu posso / TE DAR” 1,3–3,0 s | colagem sem texto | manuscrito entra palavra a palavra e recorte pousa sobre o boombox | frase completa sobre a colagem | ~1,7 s | reveal progressivo, câmera virtual lenta | colagem + 2 registros tipográficos | camadas 2D com parallax de câmera virtual (não tracking) | média (texto pequeno) | alta |
| “SOLIDÃO?” letra a letra 3,0–4,0 s | estrela vazia sobre o retrato | letras-recorte surgem em sequência com “?” | palavra completa sobre a testa | ~1,0 s | entrada seca por letra | retrato + estrela + recorte | reveal por caractere em posição fixa | alta | alta |
| Esvaziamento 6,0 s | colagem cheia | corte seco para preto | frase miúda sozinha por ~7,6 s | corte | — | fundo + texto | corte + permanência | alta | alta |

## Refinamento interpretativo (8/12 fps e detalhe)
A janela 12 fps 2,5–4,5 s mostra “TE DAR” já assentado sobre o boombox enquanto a câmera virtual continua deslizando: o recorte acompanha o plano da colagem (parallax 2.5D de camadas desenhadas), sem aderência a objeto de footage real — não há footage móvel, logo não é tracking. O crop em 4,5 s confirma “SOLIDÃO?” como recorte com contorno e o “?” sobreposto ao rosto por z-order fixo.

## Tracking, máscara, parallax — distinção explícita
Sem tracking real: não há footage móvel; há câmera virtual sobre colagem 2D (parallax) e z-order fixo. Parallax de colagem não é tracking de footage. Em síntese: máscara, camada fixa em tela, parallax e plano 3D são distinguidos caso a caso acima; tracking real de footage só é afirmado com aderência demonstrada em múltiplos quadros a objeto/região de filmagem que se move — e, nesta referência, isso não ocorre.

## Leitura humanizada
Vertical MPB de verdade: a altura organiza telefone/Saturno em cima, casal no meio e flores embaixo. O preço é a segunda metade quase vazia — o esvaziamento funciona como respiro, mas dura mais que o ato principal.

## Transferência para o motor
Motor: cena vertical em camadas com câmera virtual lenta e parallax; dois registros tipográficos (manuscrito + recorte) na mesma frase; esvaziamento para frase miúda como parâmetro de cena 9:16.

## Fichas ligadas
Análise: [ANALISE-M231](../../lote-16/M231/ANALISE-M231.md) · Estilo: [STYLE-M231-colagem-pb-vertical-solidao](../../BIBLIOTECA-DE-ESTILOS/STYLE-M231-colagem-pb-vertical-solidao.md) · Técnica: [TECH-M231-camera-virtual-colagem-vertical](../../BIBLIOTECA-DE-TECNICAS/TECH-M231-camera-virtual-colagem-vertical.md) · Princípio: [PRINCIPIO-M231-a-altura-como-prateleira](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M231-a-altura-como-prateleira.md)

## Veredito e limitações
Referência válida para o bloco de fan edits brasileiros: obra e editor conferidos contra o corpus M001–M230 e os 19 extras (conferência registrada em `../trocas-M231-M235.md`). Limitações: áudio não ouvido (sincronismo fino não validado); autoria graduada conforme evidência pública; formato real declarado sem inflar canvas/faixa; licença de reutilização não localizada.
