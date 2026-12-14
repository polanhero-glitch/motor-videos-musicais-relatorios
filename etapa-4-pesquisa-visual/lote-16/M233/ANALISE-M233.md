# M233 — “Recado a Minha Amada (Lua Vai)” — Katinguelê · fan edit de @venus00h (Venus Songs)

Status: ANALISADA_COMPLETA · Nível de esforço: MÉDIA (peça curta) · Frente brasileira do Lote 16 (M231–M235).

## Identificação e acesso
- Obra: “Recado a Minha Amada (Lua Vai)” — Katinguelê. Editor/conta: @venus00h (Venus Songs).
- Fonte direta pública: https://www.tiktok.com/@venus00h/video/7445807110069275909 (publicado em 2024-12-07; 5.900.000 visualizações e 646.500 curtidas nos metadados públicos baixados).
- Autoria graduada: MÉDIA — publicação direta na conta com #lyrics/#edit/#tipografia e construção tipográfica integral coerente; título não nomeia a obra (identificada pela letra exibida) nem declara autoria, por isso não acima de MÉDIA.
- Acesso local completo por download público sem login; download não é licença — nenhuma licença de reutilização foi localizada, e o material é tratado só como referência de estudo.
- Arquivo analisado: 1920x1080, 29.933 fps originais, codec hevc, 15.034 s, 450 frames decodificados, 1065607 bytes, SHA-256 `719c8ac6c0a08573fc566b0ecf07708e996cd04c29ce14c3eaf8fd78e0331717`.
- Formato real do conteúdo: 16:9 cheio de conteúdo (1920×1080; cropdetect integral nas amostras com conteúdo). Não é 9:16.

## Método e amostragem
Passagem integral muted em velocidade normal com log JSON (player HTML + Chrome/Xvfb); contato 1 fps; 4 fps cobrindo 100% em folhas de 8 s com timestamp visível; três janelas 8 fps antes/durante/depois; uma janela 12 fps de microevento; crops ampliados de detalhe tipográfico; inventário computacional frame a frame separado da inspeção visual. Áudio muted declarado: envelope é medição sem escuta e nenhum sincronismo fino com voz/letra é alegado.

- Contato 1 fps: 15 quadros gerados e inspecionados.
- 4 fps (100%): 60 quadros gerados e inspecionados.
- 8 fps: 3,0–7,0 s, 7,0–11,0 s, 11,0–15,0 s (32 quadros cada); 12 fps: 7,0–9,0 s (24 quadros); crops de detalhe em 8,5 s e 13,0 s.
- Total visual gerado e inspecionado: 197 quadros (contato + 4 + 8 + 12 fps + crops), além do inventário computacional de todos os 450 frames.
- Medição: diff mediano 0.4, p90 1.41; cortes candidatos 3; grupos diff≥10: 7; áudio RMS mediano 0.1455, silêncio 4.0% (medição, sem escuta).

## Inventário temporal (inspeção visual)
0–2,5 s preto com estrela azul pequena; 2,5–4,0 s “lua vai” serifado azul/branco piscando em opacidade; 4,0–6,4 s fundo branco, “iluminar os pensamentos dela” serifado preto com “dela” azul, palavras entrando e deslizando; 6,4–10,7 s preto, pilha “fala pra ela / eu não vivo” com “ela” azul; 10,7–15,0 s branco/preto alternado, “viver sem ela é meu pior castigo!” com escala crescente.

## Eventos de movimento
| Evento | Antes | Durante | Depois | Duração | Direção/easing | Camadas | Técnica provável | Legibilidade | Confiança |
|---|---|---|---|---|---|---|---|---|---|
| Piscada “lua vai” 2,5–4,0 s | preto com estrela | opacidade oscila entre azul e branco | frase estável | ~1,5 s | fade pulsante | fundo + texto | animação de opacidade (screen-space) | alta | alta |
| Deslizamento “os pensamentos” 4,7–6,4 s | “iluminar” sozinho | segunda linha entra deslizando e “dela” pousa em azul | frase completa | ~1,7 s | deslocamento horizontal curto | fundo + 2 linhas | translação de camada de texto | alta | alta |
| Inversão preto/branco 6,4 s e 10,7 s | fundo branco | corte para preto com pilha centrada | novo cartão | corte | — | fundo + pilha | troca de sistema por verso | alta | alta |

## Refinamento interpretativo (8/12 fps e detalhe)
A janela 12 fps 7,0–9,0 s confirma entrada por opacidade e empilhamento em posição fixa; nenhum elemento acompanha objeto algum. O crop em 8,5 s mostra a estrela azul como único ornamento, fixa em tela.

## Tracking, máscara, parallax — distinção explícita
Sem tracking real: peça tipográfica sobre fundo chapado, sem footage móvel. Em síntese: máscara, camada fixa em tela, parallax e plano 3D são distinguidos caso a caso acima; tracking real de footage só é afirmado com aderência demonstrada em múltiplos quadros a objeto/região de filmagem que se move — e, nesta referência, isso não ocorre.

## Leitura humanizada
Minimalismo eficaz: uma estrela, uma cor de acento e inversões de fundo marcam os versos. Curta e legível; o repertório de movimento é pequeno (fade, slide curto, corte).

## Transferência para o motor
Motor: cartão tipográfico com inversão de fundo por verso, cor de acento numa palavra e ornamento fixo mínimo.

## Fichas ligadas
Análise: [ANALISE-M233](../../lote-16/M233/ANALISE-M233.md) · Estilo: [STYLE-M233-preto-branco-estrela-azul](../../BIBLIOTECA-DE-ESTILOS/STYLE-M233-preto-branco-estrela-azul.md) · Técnica: [TECH-M233-inversao-de-fundo-por-verso](../../BIBLIOTECA-DE-TECNICAS/TECH-M233-inversao-de-fundo-por-verso.md) · Princípio: [PRINCIPIO-M233-uma-cor-para-a-amada](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M233-uma-cor-para-a-amada.md)

## Veredito e limitações
Referência válida para o bloco de fan edits brasileiros: obra e editor conferidos contra o corpus M001–M230 e os 19 extras (conferência registrada em `../trocas-M231-M235.md`). Limitações: áudio não ouvido (sincronismo fino não validado); autoria graduada conforme evidência pública; formato real declarado sem inflar canvas/faixa; licença de reutilização não localizada.
