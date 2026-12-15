# Parecer independente — revisão da execução 3G-R8-A (15/12/2026)

## Veredito

**R8-A aprovada como fatia técnica sintética executada, com ressalva de evidência visual.** A execução reportada corresponde ao escopo autorizado: inventário local, storyboard, pipeline mínima da direção A, render/encode de fixture original e inspeção/correção de quadros. Não há evidência de uso de gravação musical real, letra protegida, contratação, gasto, download/instalação ou publicação de binários.

A aprovação é estritamente técnica/documental. Não certifica acabamento profissional, sincronismo vocal, REQ-SIN-06, G1/G2/G3, arquitetura definitiva ou aptidão para publicação.

## Evidências verificadas

- Commit Muse: `49c9c8d2cbfe7663314bac3192bcb166b64abf78`.
- Prévia identificada como `SYNTHETIC_TECHNICAL_PREVIEW`, 1080×1920, 30 fps, 15 s, 450 quadros, H.264/AAC.
- Texto e áudio declarados originais/sintéticos; render e encode reportados em ~50 s.
- Storyboard com quatro cenas e um conceito visual central.
- Relatório registra defeito de composição (disco sobre a palavra protagonista), correção e nova inspeção.
- Inventário registra ferramentas locais e limitações; HarfBuzz não foi reaplicado nesta fatia.
- Nenhum arquivo binário foi publicado no GitHub.

## Limite da revisão

O vídeo binário não está incluído nos artefatos GitHub revisados nesta inspeção. Portanto, não foi possível fazer avaliação perceptiva independente do movimento, tipografia, composição, contraste, transições, acabamento ou áudio. A correção relatada é evidência de QA executado, não substitui inspeção integral do artefato. A afirmação de “alto nível/profissional” permanece **não demonstrada** até revisão visual do vídeo e, principalmente, até um piloto musical real.

## Resposta sobre duração

Não há limite técnico de produto fixado em 15 segundos. Os 12–18 s foram escolhidos como escopo de validação inicial, não como teto de duração. Vídeos mais longos são objetivo válido. A capacidade de manter qualidade, sincronismo, determinismo, uso de memória/disco, recuperação e QA em durações maiores ainda precisa ser demonstrada. Recomendação de progressão: piloto musical curto; depois 30–60 s; em seguida duração integral da faixa, desde que os gates de qualidade passem. Isso é estratégia de validação, não promessa de desempenho já comprovado.

## Próximo passo recomendado

Publicar a etapa R8-B0: preparação e triagem documental do asset musical exato, sem abrir/reproduzir/processar gravações não autorizadas. Muse deve procurar primeiro uma opção original da equipe ou asset local cuja licença/escopo cubra claramente o uso privado pretendido. Se nenhuma opção for comprovadamente elegível, apresentar a Angelo uma única ficha objetiva para decisão: obra, gravação/edição exata, fonte, titular/licença, escopo, arquivo e hash somente quando legitimamente disponível.

A escolha/autorização de uma gravação específica é uma decisão necessária do proprietário; a delegação geral para a equipe decidir detalhes não é licença musical. Não transferir autorizações anteriores entre gravações/trechos.

## Restrições que permanecem

- Sem contratação, gastos, assinaturas, serviços externos, contato comercial, compartilhamento de mídia, download/instalação ou publicação de mídia.
- Sem processar áudio real até a autorização específica do asset exato e a documentação de direitos/escopo.
- Congelar manifesto M; executar preflight; preparar o teste exato de sincronismo e a prévia diagnóstica privada/local; aguardar aprovação explícita de Angelo para aquele manifesto antes de qualquer `FINAL_EDIT_RENDER`.
- `PREFLIGHT_PASS` não equivale a `SYNC_APPROVED`. Render final ainda exige gates independentes de direitos e visuais.
- E4 humano REV2 permanece intacto; Muse não é anotadora humana. REQ-SIN-06/G1/G2/G3 continuam pendentes; precisão independente não demonstrada.
- Não iniciar R8-B de processamento musical, R8-C de duração estendida ou R9 automaticamente.

**Conclusão:** a R8-A cumpriu sua finalidade de demonstrar que uma fatia técnica local pode ser renderizada rapidamente. O passo de maior valor agora é destravar um asset musical específico com direitos/escopo documentados, sem contratar ninguém, para que o primeiro piloto realmente teste o produto desejado.
