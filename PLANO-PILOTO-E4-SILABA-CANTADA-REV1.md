# Plano do piloto E4 — sílaba cantada (revisão 1, sem execução)

**Estado:** plano revisado para nova revisão independente. **O piloto não foi executado** e não está autorizado: faltam os três bloqueios do [checklist de prontidão](CHECKLIST-PRONTIDAO-PILOTO-E4.md). Substitui para uso futuro o [plano original](PLANO-PILOTO-E4-SILABA-CANTADA.md), preservado como evidência. Regras de fronteira, incerteza, adjudicação, IDs e fases: [protocolo REV1](PROTOCOLO-E4-SINCRONIZACAO-MUSICAL-REV1.md).

## 1. Para que serve / não serve

Serve para: testar operabilidade do protocolo por anotadores reais (Fase A); medir dispersão da referência; expor ambiguidade; dar material ouvido para propor e congelar limiares; revelar custo de anotação/correção. Não serve para declarar desempenho final, aprovar G1, escolher arquitetura ou fixar limiar por conveniência. Piloto é calibração, não avaliação.

## 2. Fases e ordem obrigatória (correção R6)

1. **Pré-condições:** checklist completo (pessoas confirmadas, corpus autorizado no [manifesto REV1](MANIFESTO-CORPUS-E4-REV1.md), autorização explícita de Angelo).
2. Letra cantada conferida por escuta, ocorrência a ocorrência, divergências registradas.
3. **Fase A:** dupla anotação independente (A/B sem ver um ao outro nem automação), adjudicação pelo procedimento pré-registrado do protocolo REV1 §5, relatório de concordância/dispersão/ambiguidade/tempo. **Se o esquema se mostrar instável, parar aqui**, corrigir o protocolo em nova versão e só então retomar; não avaliar automação sobre referência instável.
4. Congelamento da referência (versão + hash) antes de revelar automação.
5. **Fase B:** rotas automáticas inventariadas sobre o mesmo material; comparação pareada por ID persistente.
6. **Fase C:** correção cronometrada; sobrevivência de override em reanálise e troca de recorte.
7. **Fase D:** mapeamento sílaba→clusters sem re-shaping, repouso diff 0.
8. Escuta por Angelo/revisor; proposta de limiares com evidência, congelados antes da rodada completa.

Conclusões reportadas por fase; resultado de uma fase não compensa falha de outra.

## 3. Amostragem mínima e suficiência (correção R4)

Proposta para aprovação de Angelo/revisor **antes** de selecionar corpus. Não é número mágico nem alegação de poder estatístico: é piso operacional para que cada caso gere distribuição descritiva (mediana, dispersão, falhas nomeadas) em vez de anedota única, e para que nenhum caso seja sinônimo de uma única gravação.

| Caso primário | Mínimo de ocorrências válidas no piloto | Diversidade mínima |
|---|---|---|
| Voz MPB, fraseado claro | 20 | ≥3 gravações/trechos distintos |
| Frase densa / refrão rápido | 20 | ≥3 |
| Melisma / prolongamento | 20 | ≥3 |
| Síncope / rubato | 20 | ≥3 |
| Pausa / respiro / repetição improvisada | 20 | ≥3 |
| Mixagem densa | 20 | ≥3 |
| Ataque suave / arranjo esparso | 20 | ≥3 |
| Elisão (na palavra e entre palavras) | 10 | ≥2 |
| Backing vocal / sobreposição | 10 | ≥2 |
| Repetição de palavra/frase | 10 | ≥2 |
| Ditongo×hiato / nome próprio / palavra estrangeira | 10 | ≥2 |
| Instrumental claro (controle onset/beat) | 10 eventos | ≥2 |

Racional: 20 ocorrências permitem mediana e quartis legíveis e expõem falhas recorrentes sem transformar o piloto em rodada completa; casos estruturalmente mais raros no material autorizado têm piso de 10 para não bloquear o piloto inteiro, com conclusão explicitamente mais fraca. Uma mesma ocorrência pode contar para um único caso primário (o que motivou sua seleção) e aparecer como caso secundário nos demais, sem inflar mínimos. Nenhum trecho único pode fornecer mais de 50% das ocorrências de um caso.

**Categoria insuficiente** (conclusão limitada ou suspensa para ela) quando: abaixo do mínimo; vinda de uma só gravação; mais de 1/3 das ocorrências ambíguas após adjudicação; ou direitos/autorização incompletos. Insuficiência é registrada como lacuna — nunca preenchida com material sem autorização nem com caso vizinho rebatizado. Avaliação reservada segue os mesmos pisos por caso, em trechos distintos, definidos antes da rodada completa com o aprendizado do piloto; limiares de aceitação só após escuta do piloto.

## 4. Medições

Por fase, conforme protocolo REV1 §§7–8: concordância/dispersão/ambiguidade e tempo de anotação (A); erro com sinal em ms e frames por unidade e caso, com sensibilidade ao intervalo de incerteza, falsos/perdidos, letra × tempo, custo de máquina (B); taxa/tempo de correção e overrides (C); integridade do mapeamento tipográfico e repouso diff 0 (D). Sem limiar prévio inventado.

## 5. Riscos

Os do plano original §4 permanecem, com respostas reforçadas: fronteira subjetiva → convenção e submarcas do protocolo REV1 §3; incerteza incomparável → intervalo obrigatório §4; adjudicação improvisada → procedimento pré-registrado §5; caso anedótico → pisos e suficiência §3 acima; papéis inexistentes → bloqueio no checklist; fases misturadas → parada após Fase A instável; ID frágil → identidade persistente e tabela de correspondência, protocolo REV1 §6; direitos → manifesto vazio até autorização documentada; contenção → medições pesadas sequenciais.

## 6. Entregáveis futuros e parada

Quando autorizado: referência congelada versionada; relatório por fase (A–D); concordância e adjudicação; saídas automáticas inventariadas; métricas por caso com falhas nomeadas; correção cronometrada; proposta de limiares; lacunas. Nada disso existe ainda. **Parada aqui**, para revisão independente; execução exige os três bloqueios resolvidos e autorização explícita separada de Angelo, mesmo após aprovação documental.
