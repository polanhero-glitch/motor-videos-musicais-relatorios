# Instrução à Muse — 3G-R8: primeiro piloto curto de alto nível, sem contratação

Data: 15/12/2026
Autoridade: Angelo — “Vocês decidem o melhor, confio em vocês”, com pedido explícito para priorizar a primeira produção curta de alto nível, sem contratação.
Base técnica: fechamento 3G-R7-R1; Alternativa A como direção preferencial reversível.

## 1. Objetivo executivo

Sair do ciclo de planejamento e chegar ao **primeiro piloto privado, curto e visualmente profissional** do motor de vídeos musicais. O alvo de produto é um vídeo vertical de **12–18 segundos, 1080×1920, 30 fps**, com acabamento tipográfico e visual forte, composição intencional, ritmo musical coerente e exportação verificável. Não tentar demonstrar todos os recursos do motor no primeiro clipe. Priorizar uma sequência curta, legível, expressiva e bem finalizada.

O piloto deve provar uma fatia vertical real do produto: manifesto e proveniência → sincronismo por ocorrência → tipografia com shaping único e cluster como unidade mínima → composição/efeitos selecionados → render/exportação determinísticos → inspeção final. O escopo visual deve ser ambicioso no acabamento, mas pequeno no número de cenas e efeitos. Não usar preset genérico como substituto de direção de arte.

## 2. Autorização e limites

Angelo autorizou esta etapa de avanço rumo ao primeiro piloto e proibiu contratação. Portanto:

- **Sem contratação, anotadores pagos, prestadores, freelancers, serviços externos, assinaturas, compras, custos ou contatos comerciais.**
- Usar somente ferramentas, dependências e assets já disponíveis localmente e permitidos. Não instalar, baixar modelos, fontes, plugins ou bibliotecas; não contratar GPU/cloud; não enviar mídia a terceiros.
- A autorização geral para avançar **não é licença de música, gravação, letra, fotografia, vídeo, fonte ou outro asset**. Uso privado não elimina direitos. Não reutilizar automaticamente as autorizações pontuais dos pilotos anteriores: elas eram limitadas às gravações/edições/trechos e execuções descritos na época.
- Não selecionar nem processar nova gravação até documentar origem, titular, base de autorização/licença, escopo privado, edição exata, fonte de acesso e hash no manifesto. Link público ou possibilidade de download não bastam.
- Não publicar áudio, vídeo, letra integral, stems, assets protegidos ou arquivos privados no GitHub. GitHub recebe apenas documentação sanitizada, hashes e metadados não sensíveis.
- E4 humano REV2 permanece intacto. Sem dois anotadores humanos A/B independentes e adjudicador confirmados, não executar X1/E4 nem alegar ground truth independente. Muse não é anotadora humana.
- Não declarar REQ-SIN-06, G1, G2 ou G3 aprovados pelo piloto curto. O piloto é demonstração de produto/viabilidade, não validação independente nem certificação de todos os requisitos.

## 3. Direção de produção

Adotar Alternativa A: núcleo modular local, pipeline por etapas e artefatos intermediários versionados por hash. Não congelar arquitetura definitiva nem criar serviços separados.

Princípios do primeiro clipe:
- 12–18 s; 3–5 planos/cenas no máximo, com transições justificadas.
- Um conceito visual central, uma hierarquia tipográfica clara e uma paleta intencional; evitar colagem de efeitos sem função.
- Tipografia é protagonista: shaping único, preservação de glyph-ID/cluster, kerning e repouso idêntico ao controle estático. Animação é desvio temporário; o estado de repouso não pode degradar.
- Sincronismo deve respeitar a articulação cantada e as ocorrências/repetições reais. Não dividir sílabas proporcionalmente pela ortografia; não usar picos de waveform como verdade isolada; mix é primária e stem apenas auxiliar.
- Escolher poucas famílias de efeitos que o pipeline atual consiga sustentar com qualidade. Tracking pesado, simulações e efeitos estressados ficam fora do primeiro corte se não forem indispensáveis.
- Não reduzir qualidade para cumprir prazo. D-01 permanece: sem teto de tempo de render; medir tempo, throughput, RAM, disco, cache, falhas e retomada.
- Saída de diagnóstico e render final são estados diferentes. `DIAGNOSTIC_PREVIEW` é privada/local; `FINAL_EDIT_RENDER` requer aprovação de sincronismo e gates independentes.

## 4. Fase R8-A — preparar a fatia executável agora

Esta fase está autorizada agora. Faça trabalho concreto, não uma nova rodada de comparação arquitetural:

1. Inventariar somente ferramentas, código, fontes, assets e artefatos já existentes localmente; registrar versões, hashes e limitações. Não abrir, reproduzir, extrair, transcodificar ou processar áudio cuja autorização para esta nova produção não esteja documentada.
2. Preparar um storyboard/treatment curto com 3–5 cenas, composição, tipografia, transições, efeitos e critérios visuais. Usar placeholders claramente identificados onde o conteúdo musical/visual ainda não estiver autorizado.
3. Preparar a fatia mínima da Alternativa A para manifesto, tempos por ocorrência, cena, render, cache, exportação e logs. Reaproveitar componentes existentes; não reescrever o motor inteiro.
4. Implementar e testar apenas com fixtures sintéticas/originais não protegidas já disponíveis, sem música comercial, letras protegidas ou mídia de terceiros. Isso pode validar integração técnica e qualidade gráfica, mas deve ser rotulado `SYNTHETIC_TECHNICAL_PREVIEW`, nunca como vídeo musical aprovado.
5. Auditar a disponibilidade de uma gravação que possa ser usada legitimamente neste novo piloto. Se não houver asset já autorizado para esta finalidade, não improvisar: apresentar a Angelo a ficha exata do asset necessário (obra, gravação/versão, fonte, titular/licença, escopo e hash quando obtido licitamente) e aguardar autorização específica. Não escolher silenciosamente uma música do histórico.
6. Manter o piloto de demonstração pequeno: não executar X1–X6, não tentar resolver todos os gates, não expandir corpus e não criar dependências pagas.

Entregáveis R8-A: storyboard/treatment; ficha de prontidão de assets; inventário técnico local; implementação mínima e relatório de testes sintéticos, se a infraestrutura atual permitir; estimativa atualizada de prazo e riscos. Separar claramente o que foi realmente executado do que é apenas especificado.

## 5. Fase R8-B — primeiro vídeo musical diagnóstico privado

Esta fase só pode começar quando houver uma gravação/edição exata com autorização de uso privado documentada e Angelo tiver recebido a identificação do manifesto e aprovado o teste de sincronismo exato conforme a regra pré-edit.

Sequência obrigatória:
1. Congelar manifesto M e hash com obra, gravação/edição, fonte, escopo de autorização, arquivo, sample rate/canais, recorte/offset, letra cantada por ocorrência e normalização.
2. Executar preflight; `PREFLIGHT_PASS` não significa `SYNC_APPROVED`.
3. Preparar o teste de sincronismo e uma `DIAGNOSTIC_PREVIEW` privada/local de 12–18 s para Angelo inspecionar o áudio e o visual sincronizados. A prévia diagnóstica pode anteceder a aprovação, mas não é final/publicável e não concede direitos.
4. Enviar a Angelo o teste com a gravação/edição, trecho, letra e manifesto exatos. **Não editar/renderizar a versão final antes da aprovação explícita de Angelo para esse manifesto.** Silêncio não é aprovação. Qualquer alteração posterior exige novo teste e nova aprovação.
5. Só após `SYNC_APPROVED` verificável no manifesto exato e gates separados de direitos e visuais, gerar `FINAL_EDIT_RENDER` privado/local. Aprovação de sincronismo não substitui direitos nem aprovação visual/publicação.
6. Executar QA: 1080×1920/30 fps; duração; sincronismo palavra/sílaba apenas na extensão realmente demonstrada; shaping/cluster e repouso; legibilidade; flash; áudio/vídeo; frames perdidos; determinismo; hashes; exportação reproduzível; inspeção integral por Angelo.
7. Parar após entregar a primeira versão para avaliação. Não fazer iteração 2, outra música, outro trecho, publicação ou distribuição sem autorização específica.

## 6. Critérios de aceitação do primeiro piloto

- Visual com direção de arte deliberada e acabamento profissional, não apenas um teste técnico com texto sobre fundo.
- Composição e tipografia legíveis em tela de celular, com hierarquia e contraste; sem cortes, colisões ou texto fora de quadro.
- Shaping único preservado; cluster nunca fragmentado; repouso visual idêntico ao controle estático nos testes aplicáveis.
- Sincronismo auditável por ocorrência, com repetição/letra conferidas; ambiguidades e limites censurados declarados, nunca preenchidos por default.
- Sem erros silenciosos, frames faltantes, cache obsoleto ou divergência não explicada entre preview e render.
- Exportação vertical 1080×1920/30 fps e áudio/vídeo conferidos; hashes, versões, parâmetros e métricas registrados.
- Direitos/escopo do asset documentados; arquivo e prévia mantidos privados/localmente.
- Parecer de Angelo registrado como avaliação de produto/apresentação, separado de qualquer ground truth humano ou gate formal.

Falha ou inconclusão em um critério deve ser relatada sem maquiagem; não rebaixar o critério para declarar sucesso.

## 7. Prazo e comunicação

Estimativa de planejamento, não promessa: **R8-A em 2–4 dias úteis** para storyboard, inventário, fatia sintética e relatório, se o ambiente atual estiver funcional; após asset exato autorizado e aprovação do teste pré-edit, **mais 3–7 dias úteis** para a primeira prévia diagnóstica musical de 12–18 s e QA inicial. A versão final privada, após aprovação explícita do sincronismo e dos gates de direitos/visuais, pode exigir **mais 1–3 dias úteis**. Total indicativo: cerca de **1–2 semanas úteis depois que o asset musical estiver liberado**, podendo aumentar por bloqueios técnicos ou direitos. Não prometer data fixa antes do inventário.

Atualizar a estimativa no relatório R8-A com base em evidências do ambiente e separar tempo de trabalho de espera por autorização. Não acelerar removendo QA, sincronismo, direitos ou determinismo.

## 8. Governança e parada

Publicar no GitHub somente documentação sanitizada: esta instrução, storyboard sem letra protegida, inventário não sensível, relatório de execução sintética e status. Não publicar código/áudio/vídeo/frames/lyrics ou dados privados sem autorização específica.

Atualizar README, Estado Atual e Plano-mestre. Preservar histórico; não alterar E4 REV2, checklist E4, decisões normativas 3G-R6 ou pareceres anteriores.

**Parada obrigatória:** ao concluir R8-A, entregar links, commits, evidências, o que foi realmente executado, bloqueadores e cronograma revisado. Não iniciar R8-B com áudio real, não produzir `DIAGNOSTIC_PREVIEW` musical e não gerar `FINAL_EDIT_RENDER` sem os gates e autorizações descritos. Não iniciar 3G-R9 automaticamente. Aguardará revisão independente e, quando necessário, autorização específica de Angelo.

## 9. O que esta etapa não decide

Não escolhe definitivamente A/B/C; não encerra D-02 a D-06; não aprova REQ-SIN-06/G1/G2/G3; não altera a tolerância de sincronismo; não declara validação humana independente; não concede direitos de publicação; não autoriza contratação, custo, compartilhamento, nova música por inferência ou produção pública.