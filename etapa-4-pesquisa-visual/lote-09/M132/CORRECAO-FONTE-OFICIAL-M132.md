# Correção de fonte oficial — M132 (2026-12-14)

Correção executada conforme `CORRECAO-MUSE-M132-FONTE-OFICIAL-ANTES-LOTE-10.md`, após o parecer do Lote 9 aprovar a entrega com ressalva bloqueante de rastreabilidade/protocolo em M132. Nenhum lote novo foi iniciado; nenhuma outra referência foi alterada.

## Problema original

O upload oficial do OK Go recusou o download público com bot-check e a análise foi baseada numa cópia baixada de upload de terceiro (`MusickCenter`, https://www.youtube.com/watch?v=-dJv7arn2lY, 854×480), classificada como `LOCAL_COMPLETO`. Pelo protocolo, a cópia de terceiro não substitui a transmissão oficial.

## Fonte oficial conferida

- ID exato: `qybUFnY7Y8w`, como citado na análise original. A variante `qybUFnY7Yw8` mencionada na instrução de correção não é o ID do upload.
- URL: https://www.youtube.com/watch?v=qybUFnY7Y8w
- Título apresentado pelo player oficial: "OK Go - This Too Shall Pass - Rube Goldberg Machine - Official Video"; canal OK Go; duração apresentada: 234 s (3:54).

## Tentativas de transmissão oficial (2026-12-14)

Ambiente: Chrome for Testing sobre Xvfb, perfil novo, sem login, sem cookies, sem download, sem contornar qualquer restrição, áudio muted em todas as tentativas (nenhuma escuta alegada), velocidade normal.

1. Player incorporado oficial (IFrame API), início 06:29:29Z: reproduziu desde 0 s e falhou com erro HTML5 código 5 aos 47,5 s de posição.
2. Página oficial de exibição: reproduziu o início (capturas mostram a máquina em reprodução, canal e título oficiais, botão "Sign in" visível, sem login) e exibiu "Something went wrong. Refresh or try again later." por volta dos 50 s, sem retomar.
3. Player incorporado com qualidade baixa solicitada, início 06:55:04Z: mesmo erro código 5 aos 47,5 s.
4. Player incorporado com recarregamento no ponto do erro, início 07:06:05Z: erro código 5 aos 47,81 s; recarregado nesse ponto, avançou até 59,95 s e repetiu o erro código 5 três vezes no mesmo ponto (59,95 s), sem avançar. Log completo desta tentativa em `log-stream-oficial-M132.json` (133 amostras de posição a cada 1 s, eventos de estado, erros com posição e horário; SHA-256 `bad747e5a6242fdf809dee55bcfa179efd5e7da9a72945074082c9a1bfcf4413`).

Capturas distribuídas das tentativas: folha `capturas-stream-oficial-M132.jpg` (SHA-256 `9ce9c1a44ff7e11af5482a46a9ac18f87abc9cd745285c846e09570881fae9f7`), mantida no workspace de validação por ser binário fora do canal textual de publicação; mostra reprodução oficial do trecho inicial e o estado de erro.

Nenhuma tentativa alcançou o fim da obra. Não houve passagem integral da fonte oficial nesta VM, e nenhum contorno foi tentado além do recarregamento no ponto do erro sugerido pela própria mensagem do player.

## Classificação corrigida

- Fonte oficial: **PARCIAL**. Não é `STREAM_COMPLETO`, porque a reprodução integral falhou repetidamente neste ambiente; não é `NAO_ACESSIVEL`, porque título, canal, duração e o trecho inicial (até cerca de 60 s) foram efetivamente apresentados e reproduzidos sem login.
- Cópia de terceiro: permanece apenas como comparação auxiliar, com resolução (854×480), uploader (`MusickCenter`), hash, inventário e passagem integral próprios já registrados na análise. Nenhum hash ou medida dela foi transferido para a fonte oficial, e os dois arquivos não foram misturados.
- Inventário visual e folhas densas da fonte oficial: não produzidos. A transmissão não permitiu inventário local nem reprodução completa; não se alega decodificação integral de frames da fonte oficial.
- Status da referência: **PARCIAL**. M132 não mantém `ANALISADA_COMPLETA` sustentada apenas pelo upload de terceiro.

## Arquivos alterados nesta correção

- `ANALISE-M132.md`: status rebaixado para PARCIAL, trilha original preservada, seção de correção acrescentada.
- `NOTA-INVENTARIO-M132.md`: nota de que inventário/folhas/passagem são só da cópia de terceiro e fonte oficial é PARCIAL.
- `log-stream-oficial-M132.json`: log da tentativa 4 (amostras, eventos, erros).
- Este registro.

## Parada

Substituição legítima da referência só será proposta após autorização do revisor, conforme a instrução. Correção publicada e parada para nova auditoria. M151–M170 não iniciado.
