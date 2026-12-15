# Relatório de execução — R8-B1-R1: teste de sincronia privado de “Chove Chuva”

Data: 15/12/2026
Instrução: `INSTRUCAO-MUSE-R8-B1-R1-AVANCAR-PILOTO-PRIVADO-CHOVE-CHUVA.md` (commit `81bec77`)

## O que foi feito

- Mesma gravação já estudada de “Chove Chuva” (Jorge Ben, *Samba Esquema Novo*, 1963), arquivo local privado já existente no projeto; nenhum download novo, nenhum contorno de DRM/paywall, nenhuma contratação ou gasto.
- Trecho do piloto congelado: 28,0–42,2 s da faixa (14,2 s), dentro do histórico 26,2–51,2 s já estudado. Piloto curto é validação, não teto de duração.
- Manifesto local `R8-B1-R1-M1` congelado no ambiente privado (gravação, recorte, ocorrências, tempos, método, escopo e hashes ficam locais; este repositório recebe só documentação sanitizada, sem áudio, sem letra integral e sem hashes de mídia).
- Tempos por ocorrência do método aprovado perceptivamente por Angelo (CTC com letra conhecida em mixagem e stem, refino de ataque e continuidade vozeada para fins prolongados), restritos às 10 ocorrências do recorte, com palavra-guarda seguinte fora do recorte conferida.
- Teste de sincronia privado gerado com áudio do trecho exato, 1080×1920, 30 fps, 14,2 s, e entregue a Angelo para aprovação explícita. Quadros conferidos em folha de contato antes da entrega.

## Preflight

`PREFLIGHT_PASS` (checklist manual; trava automática fail-closed ainda não implementada):

- Divergência de início mixagem × stem nas 10 ocorrências: máxima de 0,02 s (limite de revisão: 0,30 s).
- Zero sobreposições de exibição: `display_end <= next_start` em todas as ocorrências; última ocorrência termina antes da fronteira terminal do recorte, sem esticar fim fonético.
- Repetições cantadas incluídas por ocorrência; nenhuma palavra cantada dentro do recorte ficou fora.
- Preflight não é aprovação: `SYNC_APPROVED` só existe após aprovação explícita de Angelo neste manifesto exato.

## Escopo e direitos

- `USER_AUTHORIZED_PRIVATE_USE`: Angelo autorizou baixar/usar música de Jorge Ben para uso privado, sem a voz dele.
- `RIGHTS_LICENSE_NOT_ESTABLISHED`: nenhuma licença específica dos titulares da composição/fonograma foi localizada; não se declara gravação licenciada ou isenta.
- `NO_PUBLICATION`: vedadas publicação, distribuição, monetização e compartilhamento. Sem voz de Angelo, sem clonagem/síntese/imitação vocal, sem treinamento de modelo.

## Parada

Parado aguardando aprovação explícita de Angelo no teste/manifesto exatos. Silêncio não é aprovação. Sem prévia visual, sem edit e sem render final antes disso. Qualquer mudança de gravação, trecho, letra, tempos ou parâmetros exige novo manifesto e novo teste.

REQ-SIN-06/G1/G2/G3 continuam pendentes; precisão independente não demonstrada; E4 humano REV2 intacto.
