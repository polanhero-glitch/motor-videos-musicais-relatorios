# Parecer independente — revisão da R8-B0 e gate de autorização do piloto

Data: 15/12/2026
Commit Muse revisado: `1f2a52ce1cc68262ece5b526b786a650f9672751`.

## Veredito

**R8-B0 aprovada como triagem documental, com correções obrigatórias antes de avançar.** A escolha de “Ó Abre Alas” (Chiquinha Gonzaga, 1899) em nova gravação é a melhor rota sem contratar terceiros: a composição/letra original está em domínio público no Brasil e uma gravação inteiramente nova evita reutilizar fonograma comercial. A Agência Brasil informa que a canção foi composta em 1899 e que os direitos autorais expiraram em 2005; a Lei 9.610/1998, art. 41, estabelece o prazo de 70 anos a partir de 1º de janeiro do ano seguinte à morte do autor. A proteção de fonogramas é camada separada (art. 96). Fontes: [Agência Brasil](https://agenciabrasil.ebc.com.br/geral/noticia/2020-02/chiquinha-gonzaga) e [Lei 9.610/1998 — Planalto](https://www.planalto.gov.br/ccivil_03/leis/l9610.htm).

Isso é uma triagem de risco, não parecer jurídico. A nova gravação só será limpa se todos os elementos novos também tiverem proveniência adequada: arranjo/orquestração, contribuições de músicos, samples, soundfonts, presets, instrumentos virtuais e demais assets. A ficha precisa identificar autores/intérpretes/produtor e as licenças dos elementos usados. Não presumir que “sintetizado localmente” significa livre de direitos.

## Pontos corretos

- A Muse não abriu, reproduziu, baixou, extraiu nem processou áudio na triagem.
- Não calculou hashes de áudio inexistentes nem alegou manifesto congelado.
- Separou composição/letra de fonograma e descartou “Chove Chuva” como padrão sem autorização/licença nova.
- Recomendou um piloto privado/local de 12–18 s, sem contratação, publicação ou distribuição.
- Identificou corretamente que Angelo precisa autorizar a gravação/escopo e consentir com a fixação e uso da própria voz.
- A escala 30–60 s e faixa completa permanece objetivo futuro, não capacidade demonstrada.

## Correções obrigatórias

1. **Contradição no fluxo da ficha:** o checklist diz corretamente que `DIAGNOSTIC_PREVIEW` pode anteceder `SYNC_APPROVED`, mas a ficha recomenda gerar a prévia somente depois da aprovação. Corrigir a ficha para a ordem normativa: asset/voz autorizados → gravação e manifesto M congelado → preflight → teste de sincronismo da gravação/trecho/letra exatos → aprovação explícita de Angelo para M → `DIAGNOSTIC_PREVIEW` privada/local para avaliação visual → se houver alteração de áudio, letra, tempos ou parâmetros, novo M e novo teste/aprovação → `FINAL_EDIT_RENDER` apenas após `SYNC_APPROVED` do M exato e gates independentes de direitos/visuais. A prévia diagnóstica é exceção expressamente permitida para inspeção; não é render final nem publicável. Não realizar edição final antes do gate.
2. **Proveniência da gravação nova:** identificar antecipadamente quem cria arranjo, base, percussão, programação, mixagem e master; quem executa/canta; quem fixa/produz o fonograma; quais instrumentos virtuais, soundfonts, samples, presets e bibliotecas são usados; e as licenças/termos aplicáveis. Preferir instrumentos/síntese original sem samples de terceiros. Registrar contribuições e consentimentos. “Equipe” não é titularidade por si só.
3. **Escopo de consentimento vocal:** consentimento específico, informado e limitado para gravar/fixar a voz de Angelo e usá-la em stems, mixagem, alinhamento, teste de sincronismo e prévia diagnóstica privada/local do projeto. Sem clonagem, síntese de voz, treinamento de modelo, publicação, distribuição, monetização ou compartilhamento. Qualquer ampliação exige nova autorização. Não iniciar gravação antes da manifestação expressa.
4. **Texto da decisão:** separar autorização da composição em domínio público (não necessária de Angelo), autorização interna do projeto para criar a nova gravação privada e consentimento pessoal de voz. O pedido a Angelo deve ser simples e explícito, sem presumir aceitação.
5. **Gate de aprovação do sincronismo:** a aprovação do teste exato autoriza apenas a etapa de edição coberta pelo manifesto; não é licença de terceiros nem autorização de publicação. Se a composição/letra usada divergir da versão original documentada, parar e reavaliar a proveniência.

## Próximo passo

A Muse pode corrigir documentalmente a ficha, matriz, checklist e relatório, além de README/Estado/Plano. Depois deve parar. Nenhuma gravação, captação de voz, arranjo com samples, processamento, alinhamento, vídeo ou edit está autorizado por esta revisão.

A única decisão que precisa de Angelo agora é se autoriza a criação local da gravação privada exata proposta e consente expressamente com a gravação/uso limitado da própria voz conforme acima. Silêncio ou delegação geral de detalhes não equivalem a consentimento vocal.

## Limites mantidos

Sem contratação, gasto, contato, serviço externo, download/instalação, compartilhamento ou publicação. E4 humano REV2 intacto; Muse não é anotadora humana; REQ-SIN-06/G1/G2/G3 continuam pendentes; regra pré-edit ativa; não iniciar R8-B de produção nem piloto estendido/R9 automaticamente.
