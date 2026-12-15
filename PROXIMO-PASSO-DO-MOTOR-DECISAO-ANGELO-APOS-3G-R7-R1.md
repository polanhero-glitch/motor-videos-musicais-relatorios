# Próximo passo do motor — decisão de Angelo após a 3G-R7-R1

Data: 15/12/2026
Base: parecer independente de fechamento da 3G-R7-R1, commit a publicar.

## Situação

A 3G-R7-R1 foi aprovada documentalmente. A direção recomendada continua sendo a Alternativa A: núcleo modular local, pipeline por etapas e artefatos intermediários versionados por hash. A Alternativa B fica como reserva se evidência de E3/E5 demonstrar necessidade; C não é recomendada como núcleo.

Isso não congela a arquitetura definitiva e não autoriza implementação. A decisão final permanece condicionada aos gates G1/G2/G3 e à decisão de Angelo.

## Recomendação da equipe

**Não começar implementação nem abrir automaticamente uma nova fase.** O próximo passo útil é uma decisão de escopo e autorização, não mais uma etapa técnica presumida:

1. Manter A como direção preferencial para orientar o planejamento, sem congelar detalhes de backend, tracking ou render.
2. Manter D-02 (legibilidade L3), D-03 (limiares eliminatórios de sincronismo) e D-04 (política de flash) como decisões explícitas ainda não resolvidas; não inventar valores retroativamente.
3. Manter D-05 (GPU/ambiente) condicionada a medidas futuras, sem compra, instalação ou contratação.
4. Manter D-06 (autorização de E3/E4 e depois E5) como autorização separada por experimento. A ausência de anotadores humanos confirmados e de corpus com direitos documentados mantém o X1/E4 bloqueado.
5. Antes de qualquer edição, continuar aplicando o gate pré-edit: teste de sincronismo com o áudio e a edição exatos, manifesto congelado e aprovação explícita de Angelo. A prévia diagnóstica privada/local não é render final nem aprovação de direitos ou visuais.

## O que não está autorizado

Não iniciar 3G-R8; não executar X1–X6 nem E3/E4/E5; não escolher arquitetura definitiva; não escrever código, protótipo ou testes executáveis; não processar áudio/vídeo, criar prévias ou edits; não instalar/download, contatar anotadores/prestadores, contratar, compartilhar mídia ou gastar. E4 humano REV2 permanece intacto.

REQ-SIN-06 e G1/G2/G3 continuam pendentes. Precisão independente não demonstrada; N=4 conhecido/contaminado não é conjunto cego.

## Parada

A Muse deve aguardar nova instrução explícita de Angelo. Nenhuma fase seguinte começa por silêncio, pela aprovação documental desta correção ou pela recomendação de arquitetura A.