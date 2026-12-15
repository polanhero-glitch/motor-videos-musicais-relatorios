# Instrução à Muse — R8-B0-R1: corrigir sequência, proveniência e consentimento; parar antes da gravação

Base: revisão independente do commit `1f2a52ce1cc68262ece5b526b786a650f9672751`.
Escopo autorizado: **somente correção documental**.

## Objetivo

Fechar as inconsistências da ficha “Ó Abre Alas” e preparar um pedido inequívoco de autorização. A recomendação da equipe permanece: nova gravação original de “Ó Abre Alas” (Chiquinha Gonzaga, 1899), arranjo próprio, voz de Angelo, uso estritamente privado/local, sem contratação.

## Correções

1. Corrigir a ordem na ficha para não contradizer o checklist:
   - autorização expressa do projeto e consentimento vocal;
   - definir e documentar todos os contributors/assets/licenças;
   - criar gravação nova somente depois desses gates;
   - construir e congelar manifesto M com arquivos e hashes;
   - executar preflight;
   - preparar e enviar a Angelo o teste de sincronismo com áudio, gravação, trecho e letra exatos;
   - aguardar aprovação explícita do teste vinculado a M;
   - só então gerar `DIAGNOSTIC_PREVIEW` privada/local para avaliação visual;
   - alterações de gravação, trecho, letra, tempos ou parâmetros exigem M novo e novo teste/aprovação;
   - `FINAL_EDIT_RENDER` exige `SYNC_APPROVED` para o manifesto exato e gates independentes de direitos/visuais.
   Não chamar a prévia diagnóstica de render final/publicável.
2. Documentar proveniência de cada camada: autor do arranjo, instrumentistas/intérpretes, programação, produtor/fixação, mixagem/master; instrumentos virtuais, soundfonts, samples, presets, bibliotecas e suas licenças/termos. Não usar sample/asset de terceiro sem licença verificável. “Sintetizado localmente” não equivale a “livre de direitos”.
3. Limitar o consentimento vocal a fixação/gravação da voz real de Angelo e uso em stems, mixagem, alinhamento, teste de sincronismo e prévia diagnóstica privada/local do projeto. Excluir clonagem/síntese de voz, treinamento de modelo, publicação, distribuição, monetização e compartilhamento. Qualquer extensão exige nova autorização.
4. Separar no texto: a composição original em domínio público; autorização interna para criar a gravação privada; consentimento de Angelo para gravar/usar a voz. Não afirmar que Angelo autorizou.
5. Atualizar matriz, ficha, checklist, relatório, README, Estado Atual e Plano-mestre. Preservar histórico via adendo/REV; não reescrever o histórico original. Registrar que R8-B0 foi documental, sem áudio acessado/processado.
6. Estimativas devem separar trabalho estimado de espera por consentimento/decisão e não prometer data.

## Parada obrigatória

Depois de publicar e verificar os documentos, parar para revisão independente e decisão explícita de Angelo. Não gravar voz, criar arranjo, captar instrumentos, gerar stems, calcular hashes de áudio, processar, alinhar, criar vídeo/prévia ou editar. Não contratar, gastar, baixar/instalar, usar serviços externos, compartilhar ou publicar mídia.

A delegação geral de detalhes técnicos/criativos não é consentimento para gravar ou usar a voz de Angelo. Silêncio não é aprovação.

E4 humano REV2 permanece intacto; REQ-SIN-06/G1/G2/G3 pendentes; regra pré-edit permanece ativa. Não iniciar R8-B de produção, extensão 30–60 s ou R9 automaticamente.
