# M223 — “Hipnotizou” — Melim · fan edit de @xcaualucas (Cauã Lucas)

Status: ANALISADA_COMPLETA · Nível de esforço: MÉDIA (peça curta, 10,6 s) · Frente brasileira do Lote 15 (M221–M225).

## Identificação e acesso
- Obra: “Hipnotizou” — Melim. Editor/conta: @xcaualucas (Cauã Lucas).
- Fonte direta pública: https://www.instagram.com/reel/DOraC4qkcHu/ (publicado em 2025-09-16; 3 curtidas nos metadados públicos baixados; visualizações não expostas).
- Autoria graduada: MÉDIA — publicação direta na conta pessoal com #tipografia/#lyrics/#mpb e hashtags da obra; sem declaração de processo nem assinatura no quadro.
- Acesso local completo por download público sem login; download não é licença — nenhuma licença de reutilização foi localizada, e o material é tratado só como referência de estudo.
- Arquivo analisado: 1916x1080, 30 fps originais, codec vp9, 10.6 s, 318 frames decodificados, 1344743 bytes, SHA-256 `635dfb12c91107e8ea19172eb2d30b397481f9f3536cdfd313fcc781ab2e7fa0`.
- Formato real do conteúdo: 16:9 cheio de conteúdo (1916×1080; cropdetect ~1914×1080). Não é 9:16.

## Método e amostragem
Passagem integral muted em velocidade normal com log JSON (player HTML + Chrome/Xvfb); contato 1 fps; 4 fps cobrindo 100% em folhas de 8 s com timestamp visível; três janelas 8 fps antes/durante/depois; uma janela 12 fps de microevento; crops ampliados de detalhe tipográfico; inventário computacional frame a frame separado da inspeção visual. Áudio muted declarado: envelope é medição sem escuta e nenhum sincronismo fino com voz/letra é alegado.

- Contato 1 fps: 11 quadros gerados e inspecionados.
- 4 fps (100%): 42 quadros gerados e inspecionados.
- 8 fps: 0,0–4,0 s, 2,5–6,5 s, 6,5–10,5 s (32 quadros cada); 12 fps: 2,5–4,5 s (24 quadros); crop de detalhe em 7,25 s.
- Total visual gerado e inspecionado: 174 quadros (contato + 4 + 8 + 12 fps + crops), além do inventário computacional de todos os 318 frames.
- Medição: diff mediano 0.7, p90 13.61; cortes candidatos 1; grupos diff≥10: 14; áudio RMS mediano 0.1389, silêncio 6.6% (medição, sem escuta).

## Inventário temporal (inspeção visual)
0–1,4 s preto estrelado, “é” serifado gigante com glitch e blur; 1,5–2,6 s “eu / vou” miúdos; 2,7–3,9 s “eu vou” grande sendo varrido por faixas de aquarela azul; 4,0–6,6 s aquarela azul integral, manuscrita “surfando as ondas do seu cabelo” acumulando e migrando; 6,7–8,4 s papel rasgado, “sua beleza” em recorte preto com fundo clareando; 8,5–10,6 s “É UM EXAGERO” condensada entrando com rotação/blur e deslizando para fora com fade.

## Eventos de movimento
| Evento | Antes | Durante | Depois | Duração | Direção/easing | Camadas | Técnica provável | Legibilidade | Confiança |
|---|---|---|---|---|---|---|---|---|---|
| Glitch do “é” 0,4–1,4 s | preto com partículas | glifo gigante com deslocamento e blur | some, restam “eu/vou” | ~1,0 s | seco, com blur de saída | fundo + glifo | glitch/displacement sobre texto | média | alta |
| Varredura aquarela 2,7–3,9 s | “eu vou” sobre preto | faixas azuis varrem e cobrem o texto | aquarela integral | ~1,2 s | esquerda→direita em faixas | texto atrás, faixas na frente | máscara animada retangular (wipe) | média durante a varredura | alta |
| Manuscrita acumulando 4,0–6,6 s | só “surfando” | palavras entram por fade e a frase migra | “seu cabelo” isolado | ~2,6 s | fade suave | aquarela + manuscrita | reveal por palavra com fade | alta | alta |
| “É UM EXAGERO” 8,5–10,6 s | papel rasgado | condensada entra girando com blur, estabiliza e desliza | fade para cinza | ~2,1 s | rotação→reto→deslize lateral | fundo claro + texto | transform com motion blur | alta | alta |

## Refinamento interpretativo (8/12 fps e detalhe)
A janela 12 fps 2,5–4,5 s refina a transição central: não é fade nem corte — são faixas retangulares de aquarela em alturas distintas varrendo em tempos diferentes (máscara animada escalonada), e a manuscrita “surfando” já nasce dentro da faixa ciano antes de a aquarela cobrir tudo. A janela 8 fps 6,5–10,5 s mostra “sua beleza” fixa enquanto o fundo clareia atrás do papel rasgado: mudança de fundo, não do texto.

## Tracking, máscara, parallax — distinção explícita
A janela 12 fps 2,5–4,5 s refina a transição central: não é fade nem corte — são faixas retangulares de aquarela em alturas distintas varrendo em tempos diferentes (máscara animada escalonada), e a manuscrita “surfando” já nasce dentro da faixa ciano antes de a aquarela cobrir tudo. Em síntese: máscara estática/animada, camada fixa em tela, parallax e plano 3D são distinguidos caso a caso acima; tracking real de footage só é afirmado com aderência demonstrada em múltiplos quadros — e, nesta referência, o que há é o que está descrito no refinamento, sem inflar o termo.

## Leitura humanizada
Peça curta e simples, mas com três matérias bem resolvidas e uma transição de varredura que vale como técnica. Nível médio declarado; entra pela MPB pop e pela varredura.

## Transferência para o motor
Motor: wipe escalonado em faixas com textura; manuscrita com reveal por palavra; moldura de papel rasgado com fundo animado atrás.

## Fichas ligadas
Análise: [ANALISE-M223](../../lote-15/M223/ANALISE-M223.md) · Estilo: [STYLE-M223-preto-estrelado-agua-azul-papel-rasgado](../../BIBLIOTECA-DE-ESTILOS/STYLE-M223-preto-estrelado-agua-azul-papel-rasgado.md) · Técnica: [TECH-M223-faixa-varredura-revela-manuscrita](../../BIBLIOTECA-DE-TECNICAS/TECH-M223-faixa-varredura-revela-manuscrita.md) · Princípio: [PRINCIPIO-M223-a-materia-muda-com-a-frase](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M223-a-materia-muda-com-a-frase.md)

## Veredito e limitações
Referência válida para o bloco de fan edits brasileiros: obra e editor não duplicam o corpus M001–M220 nem os 19 extras (conferência registrada em `../trocas-M221-M225.md`). Limitações: áudio não ouvido (sincronismo fino não validado); autoria graduada conforme evidência pública; formato real declarado sem inflar canvas/faixa; licença de reutilização não localizada.
