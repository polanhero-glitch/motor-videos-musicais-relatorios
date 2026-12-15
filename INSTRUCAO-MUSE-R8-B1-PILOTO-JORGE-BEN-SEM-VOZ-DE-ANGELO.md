# Instrução à Muse — R8-B1: piloto com música de Jorge Ben, sem voz de Angelo

Data: 15/12/2026  
Base: R8-B0 e parecer independente R8-B0 (commits `1f2a52c`, `7942e38`, `47806dc`).  
Escopo desta instrução: **replanejamento documental e seleção de candidato**. Não autoriza por si só baixar, copiar, extrair, transcodificar, processar ou editar qualquer gravação.

## 1. Decisão comunicada por Angelo

Angelo decidiu:
- não gravar nem usar a própria voz neste piloto;
- usar uma música de Jorge Ben;
- autoriza, no âmbito do projeto, o download e uso para avaliação **estritamente privada/local**;
- não publicar, distribuir, monetizar ou compartilhar áudio, vídeo, stems ou derivados.

Registrar a decisão literalmente, sem ampliar o escopo. Ela não inclui clonagem/síntese da voz de Angelo, uso da voz de Angelo, treinamento de modelos com sua voz, publicação ou compartilhamento. Não usar a voz de Jorge Ben separadamente, isolá-la para outros fins ou criar imitação/clonagem vocal. O piloto pode usar a gravação musical completa, inclusive a voz que já integra o fonograma, somente se os direitos e permissões aplicáveis permitirem esse uso.

## 2. Candidato e seleção da gravação

Começar pela faixa **“Chove Chuva”, de Jorge Ben**, já conhecida no histórico técnico do projeto, como candidata preferencial para manter comparabilidade com os testes anteriores. Isso não significa que qualquer cópia ou edição esteja autorizada.

Muse deve identificar documentalmente:
- obra/faixa exata;
- fonograma e edição exatos (álbum, selo, ano, intérprete(s), produtor/fixador quando identificável);
- fonte oficial/legítima e URL de acesso;
- titular(es) relevantes da composição e do fonograma, quando identificáveis;
- termos/licença/autorização que cubram download ou obtenção local, reprodução, processamento técnico, sincronização, edição e geração de prévia/render privado;
- limitações de território, prazo, número de cópias, armazenamento, ferramentas, uso de stems e exclusão/retensão.

Se “Chove Chuva” não for viável, selecionar outra faixa de Jorge Ben com a mesma diligência e justificar a escolha. Não trocar silenciosamente de faixa, gravação, remaster, versão ao vivo ou edição depois de congelar o manifesto.

## 3. Limite jurídico e de autorização — bloqueio obrigatório

A autorização de Angelo é consentimento do proprietário do projeto para o uso interno pretendido; **não é licença concedida pelos titulares da composição ou do fonograma**. Uso privado não deve ser tratado como dispensa automática de direitos autorais ou conexos.

Antes de qualquer download, cópia, extração ou processamento, apresentar evidência verificável de que a fonte e os direitos/termos permitem o escopo pretendido. Uma assinatura/streaming, link público, compra de faixa, autorização de Angelo ou disponibilidade técnica do arquivo, isoladamente, não comprovam permissão para baixar, editar ou sincronizar.

Se não houver permissão suficientemente clara:
- marcar o candidato como `BLOCKED_RIGHTS`;
- não baixar, abrir, reproduzir, gravar, extrair, transcodificar, calcular hash, separar stems, alinhar, processar ou editar;
- apresentar a lacuna e uma alternativa lícita que não dependa de usar o fonograma protegido (por exemplo, composição/gravação original autorizada, se disponível);
- não solicitar contratação, compra, contato com titulares ou gasto sem autorização específica.

Não interpretar a autorização de Angelo como permissão para contornar DRM, termos de serviço ou controles de acesso.

## 4. Escopo do piloto, se e somente se o gate de direitos passar

- Uso exclusivamente privado/local para avaliação do motor por Angelo e equipe.
- Nenhuma publicação, distribuição, monetização, postagem, compartilhamento com terceiros ou entrega pública.
- Nenhuma voz gravada de Angelo.
- Não fazer clonagem, síntese, imitação ou extração isolada da voz de Jorge Ben; usar somente o fonograma no escopo permitido.
- Saída-alvo: 1080×1920, 30 fps.
- Recorte inicial: aproximadamente 12–18 s, escolhido pela Muse e congelado no manifesto; não é limite de duração do produto.
- Progressão futura 30–60 s e faixa completa somente após aprovação do piloto e gates próprios; não iniciar automaticamente.

## 5. Fluxo normativo — não pular etapas

1. **Triagem documental de direitos e gravação exata.** Não acessar/baixar mídia enquanto o gate estiver inconclusivo ou bloqueado.
2. **Gate de direitos aprovado:** registrar evidência, fonte, termos, titularidade conhecida, escopo e limitações. Se a permissão não cobrir alguma operação, essa operação permanece proibida.
3. **Aquisição permitida** somente pela fonte e método cobertos pela autorização/licença. Preservar recibos/termos e registrar proveniência.
4. **Manifesto M:** identificar arquivo exato, edição, duração, formato, taxa, canais, tamanho, SHA-256, recorte/offset, letra exata por ocorrência, ferramentas/versões e escopo privado. Registrar que não há voz de Angelo. Não inserir valores presumidos.
5. **Preflight:** `PREFLIGHT_PASS`, `INCONCLUSIVE` ou `BLOCKED`. `PREFLIGHT_PASS` não é aprovação de sincronismo.
6. **Teste de sincronismo exato:** preparar e enviar a Angelo teste com a gravação, recorte e letra exatos vinculados ao manifesto M.
7. **Aguardar aprovação explícita de Angelo** para aquele manifesto. Silêncio não é aprovação. Qualquer alteração de faixa, fonograma, edição, trecho, letra, offset ou parâmetros exige novo manifesto e novo teste/aprovação.
8. **DIAGNOSTIC_PREVIEW** privada/local somente após `SYNC_APPROVED` no manifesto exato, conforme regra pré-edit permanente.
9. **FINAL_EDIT_RENDER** somente após `SYNC_APPROVED` verificável e gates independentes de direitos e QA visual/técnico. A aprovação de sincronismo não amplia a licença nem autoriza publicação.
10. Guardar mídia e derivados somente no ambiente privado/local autorizado; não inserir áudio, stems, vídeo ou links privados no GitHub. No repositório, publicar apenas documentação sanitizada, sem credenciais, tokens ou arquivos protegidos.

## 6. Proveniência e segurança

Documentar a cadeia de origem do arquivo, URL, data/hora de aquisição, método permitido, versão/edição, hash e responsáveis. Não assumir que um arquivo disponibilizado por terceiro está autorizado. Não usar serviços externos, conversores online, separadores de stem em nuvem ou ferramentas não aprovadas. Não baixar/instalar dependências, modelos, fontes ou bibliotecas sem autorização específica. Não contornar DRM.

## 7. Entregáveis desta etapa

Criar uma revisão/adendo documental R8-B1 contendo:
- matriz de faixas candidatas de Jorge Ben e justificativa da seleção;
- ficha completa da faixa/fonograma candidato;
- análise do gate de direitos e evidências/limitações;
- manifesto-modelo e checklist revisados, sem hashes inventados;
- relatório de execução informando explicitamente se houve ou não acesso à mídia.

Atualizar README, Estado Atual e Plano Mestre preservando o histórico R8-B0; não reescrever documentos históricos. A revisão deve deixar claro que o consentimento de Angelo para uso privado foi dado, mas não equivale a licença dos titulares.

## 8. Parada

Concluir a etapa documental e parar para revisão independente. **Não iniciar download, aquisição, processamento ou edição** enquanto o gate de direitos não estiver documentado como aprovado. Mesmo após esse gate, seguir o fluxo de manifesto → preflight → teste de sincronismo exato → aprovação explícita → prévia diagnóstica → gates → render final.

E4 humano REV2 permanece intacto; REQ-SIN-06/G1/G2/G3 continuam pendentes; precisão independente não demonstrada. Não iniciar extensão 30–60 s, faixa completa ou R9 automaticamente.
