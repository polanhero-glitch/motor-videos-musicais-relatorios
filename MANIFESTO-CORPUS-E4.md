# Manifesto do corpus E4 — modelo vazio

**Estado:** modelo documental vazio, para revisão independente. **Nenhum áudio foi inserido, baixado, adquirido ou autorizado nesta etapa.** Um item só entra neste manifesto com origem e licença/autorização de uso no experimento verificadas e documentadas; download disponível não é licença, e material do acervo do projeto não entra sem verificação de direito de uso registrada.

Uso futuro conforme [protocolo E4](PROTOCOLO-E4-SINCRONIZACAO-MUSICAL.md) e [plano do piloto](PLANO-PILOTO-E4-SILABA-CANTADA.md). Piloto/calibração e avaliação reservada são conjuntos separados desde a seleção.

## 1. Campos obrigatórios por item

| Campo | Regra |
|---|---|
| ID do item | Estável e único; citado pela anotação e pelas métricas |
| Conjunto | Piloto/calibração ou avaliação reservada |
| Obra / artista / edição | Identificação da gravação e da edição exata do arquivo |
| Fonte | De onde o arquivo veio, com data de obtenção futura registrada |
| Titular e autorização | Quem autoriza, documento/licença, escopo permitido (anotação, processamento, publicação de evidências) e limites |
| SHA-256 | Do arquivo exato usado; troca de arquivo gera novo registro |
| Codec / sample rate / canais / duração | Medidos do arquivo, não presumidos |
| Recorte | Início/fim na fonte e duração do trecho |
| Offset / timebase | Origem de tempo única do recorte; mix e stems derivados compartilham a origem |
| Casos cobertos | Quais casos difíceis o trecho contém (voz MPB, melisma, elisão, síncope, rubato, pausa, prolongamento, mixagem densa, backing, frase densa, repetição, instrumental claro etc.), confirmados por escuta na seleção |
| Letra cantada | Estado da conferência por escuta e divergências da letra publicada |
| Anotadores | Papéis A/B e adjudicador definidos para o item |
| Referência congelada | Versão e hash da anotação, preenchidos só após adjudicação e antes de revelar automação |
| Pendências | O que falta para o item poder ser usado; item com pendência de direito não é usado |

## 2. Cobertura pretendida (sem itens ainda)

| Caso | Piloto | Avaliação reservada | Situação |
|---|---|---|---|
| Instrumental claro (controle onset/beat) | a selecionar | a selecionar | pendente de corpus autorizado |
| Voz MPB, fraseado claro | a selecionar | a selecionar | pendente |
| Ataque suave / arranjo esparso | a selecionar | a selecionar | pendente |
| Frase densa / refrão rápido | a selecionar | a selecionar | pendente |
| Melisma / prolongamento | a selecionar | a selecionar | pendente |
| Elisão (na palavra e entre palavras) | a selecionar | a selecionar | pendente |
| Síncope / rubato | a selecionar | a selecionar | pendente |
| Pausa / respiro interno / repetição improvisada | a selecionar | a selecionar | pendente |
| Mixagem densa | a selecionar | a selecionar | pendente |
| Backing vocal / sobreposição | a selecionar | a selecionar | pendente |
| Repetição de palavra/frase | a selecionar | a selecionar | pendente |
| Ditongo×hiato / nome próprio / palavra estrangeira | a selecionar | a selecionar | pendente |
| Trecho longo contínuo (ordem de edit real) | a selecionar | a selecionar | pendente |

Caso que o material autorizado não cobrir permanece como lacuna declarada do experimento; não é preenchido com material sem autorização.

## 3. Tabela de itens (vazia)

| ID | Conjunto | Obra/artista/edição | Fonte | Autorização | SHA-256 | Codec/SR/canais/duração | Recorte/offset | Casos | Pendências |
|---|---|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — | — | — | nenhum item inserido |

## 4. O que falta para o corpus existir

1. Decisão sobre quais gravações podem ser usadas e verificação documental de direitos por item.
2. Seleção de trechos por caso, confirmada por escuta, já separando piloto e avaliação reservada.
3. Registro completo dos campos acima, com hashes, antes de qualquer anotação.
4. Anotadores A/B e adjudicador definidos.

Até lá, este manifesto permanece vazio por desenho: ele prova o critério de entrada, não a existência de corpus.
