# Instrução à Muse — R8-B0: prontidão do asset musical e preparação do piloto real (sem processamento)

Data: 15/12/2026
Base: revisão independente da R8-A; commit Muse `49c9c8d2cbfe7663314bac3192bcb166b64abf78`.
Diretriz de trabalho: Angelo delegou à equipe os detalhes técnicos e criativos; consultar Angelo apenas para decisões realmente necessárias, especialmente autorização de uso de uma gravação exata.

## 1. Objetivo

Destravar o primeiro piloto musical real sem contratação. Esta etapa é de triagem documental e preparação: encontrar a opção mais segura e viável de asset, registrar proveniência/direitos/escopo, recomendar uma escolha padrão e preparar o pacote de decisão de Angelo. Não produzir ainda a prévia musical.

## 2. Duração e escala do produto

- Os 12–18 s da R8-A/R8-B são um recorte de validação, não um limite do produto.
- A meta de progressão é: piloto musical curto; depois piloto estendido de 30–60 s; depois faixa completa.
- Não assumir que a qualidade ou desempenho em 15 s se generalizam para 30–60 s ou para uma faixa completa. Cada aumento de duração exige QA proporcional, métricas de recursos e inspeção.
- Não alongar o primeiro piloto só para provar duração. Primeiro provar uma sequência curta muito bem acabada; em seguida ampliar.
- Manter 1080×1920/30 fps como saída inicial, sem teto temporal artificial de render (D-01).

## 3. Triagem de assets — ordem de preferência

Investigar somente informações já legitimamente disponíveis, sem abrir, reproduzir, extrair, transcodificar, calcular hash ou processar bytes de gravação cuja autorização não esteja estabelecida.

Ordem:
1. Composição e gravação inteiramente originais, criadas pela equipe e com cadeia de titularidade/consentimento documentada.
2. Composição em domínio público **e gravação específica** também comprovadamente liberada para o uso pretendido.
3. Gravação local licenciada com autorização verificável que cubra expressamente o uso privado/local proposto.

Não presumir que domínio público da composição libera uma gravação moderna. Não presumir que streaming, link público, download tecnicamente possível, compra/assinatura ou uso pessoal concedam direitos necessários. Não reutilizar automaticamente permissões de pilotos anteriores.

Para no máximo três candidatos, preencher:
- obra/composição e intérprete;
- gravação, edição e versão exatas;
- titular(es) relevantes conhecidos;
- fonte de acesso e como foi obtida legitimamente;
- evidência/licença/autorização e restrições;
- escopo solicitado (privado/local, sem distribuição/publicação);
- disponibilidade de letra correta e versão exata;
- riscos e lacunas;
- recomendação da Muse, com um candidato preferencial e justificativa.

Se nenhum candidato passar, não improvisar nem processar. Apresentar uma ficha única e concisa a Angelo explicando exatamente qual autorização/documento falta. Não pedir decisões criativas ou técnicas que a equipe pode tomar.

## 4. Preparação técnica sem áudio

Enquanto a triagem acontece:
- Revisar o storyboard e a pipeline R8-A para planejar substituição dos placeholders por conteúdo musical, sem editar a prévia sintética nem gerar novo vídeo.
- Preparar um checklist de manifesto M para a gravação exata: identificação, origem, escopo, edição, arquivo, propriedades técnicas, recorte/offset, letra por ocorrência, normalização e hashes. Não preencher campos com suposições.
- Preparar plano de QA para piloto curto e para expansão posterior a 30–60 s: tipografia/shaping/cluster, sincronismo por ocorrência, legibilidade, continuidade visual, transições, áudio/vídeo, frames, determinismo, recursos, cache, recuperação e inspeção integral.
- Distinguir métrica efetivamente medida de critério apenas planejado.
- Reaproveitar direção de arte da R8-A apenas como ponto de partida; não assumir aprovação visual profissional sem avaliação do artefato.

## 5. Gate obrigatório para a futura R8-B

Não iniciar processamento de áudio, alinhamento, edição, render musical ou prévia diagnóstica nesta etapa.

Após Angelo aprovar explicitamente o asset exato e o escopo privado:
1. Registrar a fonte/arquivo e direitos aplicáveis; identificar a gravação/edição exata.
2. Construir e congelar manifesto M e seu hash antes do evento de aprovação.
3. Executar preflight; classificar PASS/INCONCLUSIVE/BLOCKED.
4. Preparar o teste de sincronismo com a gravação, trecho e letra exatos.
5. Só então produzir `DIAGNOSTIC_PREVIEW` privada/local para Angelo inspecionar.
6. Esperar aprovação explícita de sincronismo vinculada ao hash do manifesto. Silêncio não aprova; qualquer alteração de gravação, trecho, letra ou parâmetros invalida o teste e exige nova aprovação.
7. `FINAL_EDIT_RENDER` somente após `SYNC_APPROVED` verificável no manifesto exato e gates independentes de direitos e visuais.
8. A aprovação de sincronismo não autoriza publicação/distribuição.

## 6. Limites

- Sem contratação, anotadores pagos, prestadores, freelancers, assinaturas, compras, serviços externos, contatos comerciais ou gastos.
- Sem download/instalação de ferramentas, modelos, fontes, plugins ou bibliotecas.
- Sem compartilhar mídia com terceiros, publicar áudio/vídeo/letra protegida ou binários no GitHub.
- Sem abrir/reproduzir/extrair/transcodificar/processar gravação não autorizada.
- Sem novas músicas/trechos por inferência de permissões anteriores.
- Não executar E4 humano REV2, X1–X6, E3/E4/E5 ou declarar REQ-SIN-06/G1/G2/G3 aprovados.
- Não iniciar R8-B de processamento, piloto 30–60 s ou R9 automaticamente.

## 7. Entregáveis e parada

Publicar apenas documentação sanitizada:
1. matriz de até três candidatos ou declaração fundamentada de que nenhum é elegível;
2. ficha do candidato recomendado e lacunas de autorização;
3. checklist do manifesto e plano de QA/escala;
4. estimativa atualizada separando trabalho de espera por decisão/asset;
5. atualização de README, Estado Atual e Plano-mestre.

Depois, parar para revisão independente. Só pedir decisão de Angelo se for realmente necessária para autorizar a obra/gravação/edição exata e o escopo. Não avançar para processamento musical sem esse gate.

