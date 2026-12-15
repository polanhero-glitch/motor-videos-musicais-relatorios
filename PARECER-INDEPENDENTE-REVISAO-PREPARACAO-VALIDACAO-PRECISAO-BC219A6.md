# Parecer independente — preparação da validação de precisão (commit bc219a6)

Data: 15/12/2026  
Escopo: revisão documental do commit `bc219a67bf55ec0e4880ab350e83c182baf7f0c2` e dos três entregáveis, sem abrir, ouvir ou processar áudio.

## Veredito

**A preparação documental está aprovada com uma correção quantitativa obrigatória antes de reutilizar o relatório como base de decisão.** O inventário é honesto sobre contaminação, a ausência de conjunto cego elegível foi corretamente reconhecida e o protocolo prospectivo contém os elementos essenciais de pré-registro, congelamento, papéis, métricas e inconclusão.

A aprovação desta preparação não aprova a precisão do método, REQ-SIN-06, G1/G2/G3, nem autoriza execução de áudio, anotação, contratação, gastos, implementação ou edição.

## Achados aprovados

1. Os quatro tempos de Angelo em “Chove Chuva” são referência parcial de desenvolvimento já exposta, não teste cego.
2. Inferências por padrão/waveform, divisões proporcionais de sílaba e concordância mix×stem não são ground truth.
3. Chico Buarque e Gal Costa fornecem avaliação perceptiva, não timestamps humanos independentes.
4. Método B segue `NOT_PRODUCED`; não há comparação independente A×B.
5. O protocolo separa executor, custodiante e avaliador; exige congelamento prévio, referência direta da unidade avaliada, métricas por evento e declaração de inconclusão.
6. A opção sem contratação é corretamente descrita como cegamento parcial se Angelo for o anotador; não deve ser chamada de validação plenamente independente.

## Correção quantitativa obrigatória — relatório N=4

Os cálculos de erro absoluto médio do Método A estão corretos:
- início: (1,740 + 1,340 + 0,100 + 0,020) / 4 = **0,800 s**;
- fim: (1,540 + 0,140 + 0,020 + 0,020) / 4 = **0,430 s**.

Para o CTC da Fase 2, usando os quatro erros publicados:
- MAE de início: (0,22 + 0,16 + 0,04 + 0,02) / 4 = **0,110 s**;
- MAE de fim: (0,08 + 1,26 + 0,22 + 0,12) / 4 = **0,420 s**.

Portanto:
- a redução do MAE de início foi de **86,25%** (0,800 s para 0,110 s), aproximadamente **7,27 vezes menor**; não é correto chamar isso de “uma ordem de grandeza” (10 vezes);
- o MAE de fim mudou de 0,430 s para 0,420 s, praticamente sem melhora agregada. O erro de −1,26 s no fim de “chuva” evidencia a falha no melisma;
- a frase “os números provam ... a melhora de ordem de grandeza no início” deve ser corrigida para descrever apenas a redução observada neste N=4.

Além disso, a referência humana tem incerteza declarada de ±0,15 s. Os erros calculados são diferenças nominais contra pontos anotados, não erros exatos. O relatório deve explicitar essa limitação junto às tabelas e evitar classificar casos próximos de zero como acertos certos. Não é necessário inventar intervalos estatísticos; basta preservar a incerteza declarada e não extrapolar.

## Ressalvas metodológicas para o próximo desenho

- O protocolo deve exigir que a pessoa que guarda a referência não a revele ao executor até que método, letra, parâmetros, seleção, saídas e manifesto estejam congelados.
- Se Angelo anotar e depois avaliar o resultado, declarar explicitamente cegamento parcial e possível dependência perceptiva; isso pode ser um piloto de viabilidade, não validação independente plena.
- Duas anotações independentes e adjudicação só podem ser alegadas se realmente houver dois anotadores humanos distintos e independentes. Um anotador único não vira dupla anotação por revisão posterior.
- A unidade palavra e a unidade sílaba cantada permanecem braços separados. Não incluir sílabas sem marcação humana direta da realização cantada.
- Definir antes da execução o tamanho mínimo e a cobertura por estrato; se não houver amostra suficiente, reportar apenas descritivo/inconclusivo.
- Tolerâncias históricas de ±100 ms (palavra) e ±80 ms (sílaba) continuam propostas não aprovadas. Não selecionar tolerância depois de ver os erros.

## Próximo passo recomendado

Preparar um **pacote de decisão e pré-registro operacional**, ainda documental, para Angelo escolher:
1. gravação/edição exata e trecho novo, já local e com escopo de uso pessoal confirmado;
2. quem será custodiante e quem marcará os tempos humanos;
3. se aceita o piloto sem custo com cegamento parcial ou prefere aguardar independência humana completa;
4. unidade avaliada (palavra; sílaba apenas se houver anotação direta);
5. tamanho, estratos, tolerâncias e critérios de inconclusão propostos antes de qualquer execução.

A Muse não deve escolher uma nova música por conta própria, abrir arquivos de áudio, processar, gerar teste/prévia/vídeo/edit, instalar, contatar anotadores, contratar ou gastar. Se não houver gravação/edição exata com autorização já documentada, apresentar a lacuna e pedir decisão de Angelo. Depois de entregar o pacote, parar.

## Estado preservado

REQ-SIN-06 e G1/G2/G3 permanecem pendentes. E4 humano REV2 permanece inalterado. A regra permanente pré-edit continua ativa: teste de sincronismo com áudio exato, letra e trecho exatos deve ser enviado a Angelo e aprovado explicitamente antes de qualquer edit; aprovação não transfere para outra versão nem concede direitos de publicação.
