# Instrução à Muse — calibração E4-NH com frase cantada original da equipe

**Decisão:** concordo em executar uma calibração sintética/original enquanto a gravação de Jorge Ben permanece bloqueada por direitos não comprovados. A calibração deve ser um item separado, sem alterar E4 REV2 nem ser apresentada como validação de canto humano.

## 1. Objetivo e nomenclatura

Criar o item **E4NH-CAL-001**, uma frase cantada original produzida pela equipe, para testar o encadeamento de ingestão, identificação do arquivo, timebase, transcrição/segmentação, exportação de timestamps, comparação A/B, incerteza, rastreabilidade e adjudicação modelar.

A referência temporal conhecida por construção será uma **referência de eventos de produção** (por exemplo, eventos MIDI/DAW ou agenda de síntese), não uma anotação humana de fronteiras acústicas. Ela não prova que o início acústico de cada fonema/sílaba coincide exatamente com o evento programado.

## 2. Produção do material

1. Criar letra, melodia e arranjo originais, curtos, sem imitar composição, letra, voz ou gravação de artista existente.
2. Registrar autoria, data, ferramentas, versões, parâmetros, direitos e autorização interna de uso experimental. Não incluir samples, loops, vozes ou modelos com licença incompatível ou proveniência incerta.
3. Preferir voz sintética/cantada gerada pela própria equipe ou gravação original de integrante que tenha consentido expressamente com o uso interno no experimento. Registrar qual dos dois casos foi usado. Se houver gravação humana, consentimento e escopo de uso ficam documentados; isso não transforma as análises A/B em anotação humana.
4. Exportar um arquivo mestre sem perdas quando possível, registrar SHA-256, formato, sample rate, canais, duração e versão do projeto-fonte. Não normalizar, cortar ou converter sem registrar a transformação e o hash de cada derivado.
5. Construir um mapa de eventos programados: IDs persistentes, texto, sílabas pretendidas, eventos MIDI/DAW/síntese e tempos de referência. Registrar separadamente o offset de cada recorte.
6. Incluir uma frase curta com palavras PT-BR e pausas claras. Não tentar cobrir artificialmente todos os fenômenos complexos do E4 com um único exemplo. Se não houver melisma, elisão, sobreposição ou rubato, registrar como ausente, não como testado.

## 3. Separação das três camadas de referência

O relatório deve manter três camadas sem confundi-las:

- **R0 — agenda de produção:** tempos programados no MIDI/DAW/sintetizador. São os tempos conhecidos por construção.
- **R1 — evidência acústica:** observações computacionais derivadas do arquivo renderizado, como energia, espectrograma, alinhamento ou detecção de eventos. São medidas do sinal, não ground truth humano.
- **A/B — análises dos agentes:** saídas independentes da Muse e do ChatGPT, produzidas sem acesso à saída um do outro e, na primeira rodada, sem usar R0 para ajustar suas marcações.

A comparação A/B mede concordância entre métodos. A comparação com R0 mede desvio em relação à agenda de produção, não erro perceptivo absoluto. Deslocamentos entre R0 e o sinal renderizado são resultados esperados possíveis e devem ser investigados, não apagados por alinhamento manual.

## 4. Execução independente A/B

**Muse — Método A**
- Executar o método computacional já descrito no plano A/B (ASR e alinhamento forçado quando adequado).
- Não usar R0 para corrigir ou forçar os timestamps da primeira saída.
- Congelar a saída A antes de receber B; registrar versão, parâmetros, logs e hash.

**ChatGPT — Método B**
- A Muse deve anexar o mesmo arquivo mestre diretamente nesta conversa, sem anexar a saída A, transcrição A, timestamps A ou comentários que revelem o resultado.
- Junto do arquivo, fornecer apenas o hash, formato, sample rate, canais, duração e a solicitação neutra de análise. O arquivo deve ser exatamente o mesmo, confirmado pelo SHA-256.
- O ChatGPT só poderá confirmar B se conseguir acessar diretamente o conteúdo de áudio nesta conversa e produzir análise temporal própria. Não basta receber espectrogramas, transcrição ou relatório da Muse.
- Se o áudio não estiver acessível ou a interface não permitir estimativas temporais defensáveis, declarar que B não foi produzido. Não inventar timestamps nem substituir B por crítica do método A.
- O ChatGPT registra método, capacidades efetivamente disponíveis, limitações e saída. A análise não é humana nem uma medição de precisão garantida.

**Independência:** a saída A deve estar congelada antes do envio do áudio para B, mas não pode ser mostrada a B. A Muse não deve incluir resultados A na mensagem de envio. A comparação só ocorre depois que B estiver congelada.

## 5. Comparação e adjudicação

1. Congelar R0, A e B em arquivos separados, com hashes e versões.
2. Comparar A e B por ocorrência e campo, usando as tolerâncias já pré-declaradas no PLANO-METODOS-A-B-E4-NH.md; não alterá-las depois de observar os resultados. Se as tolerâncias se mostrarem inadequadas para este material sintético, reportar isso e propor revisão para um experimento futuro, sem recalcular seletivamente o resultado.
3. Comparar separadamente A/B com R0, identificando que R0 é agenda de produção e não fronteira acústica humana.
4. Registrar divergências, campos indeterminados e deslocamentos de renderização. Não fazer média silenciosa.
5. Adjudicação é adjudicação modelar, com justificativa por campo e preservação das saídas originais. Não chamar R0 de referência humana nem a adjudicação de verdade perceptiva.

## 6. Critérios de sucesso e limite do veredito

O sucesso desta calibração significa apenas que conseguimos:
- preservar identidade e proveniência do áudio;
- manter timebase e offsets consistentes;
- produzir saídas estruturadas e reproduzíveis;
- comparar métodos independentes sem vazamento;
- registrar incerteza e divergências;
- confrontar saídas com a agenda de produção sem confundir agenda e sinal acústico.

Mesmo que A e B coincidam perfeitamente com R0, isso **não** demonstra acurácia em canto humano real, fronteiras fonéticas percebidas, sincronização musical profissional ou aprovação de G1. A voz sintética, se usada, calibra somente o pipeline em material sintético. Uma voz gravada por integrante acrescenta variabilidade vocal real, mas continua sem produzir ground truth perceptivo independente.

## 7. Paradas e entregáveis

Entregar:
- letra e descrição do material original;
- projeto-fonte/agenda R0 e manifesto de autoria/direitos;
- arquivo mestre e SHA-256;
- saídas A e B (ou registro explícito de impossibilidade de B);
- hashes, ferramentas, versões, parâmetros e logs;
- tabela A×B e tabelas separadas A×R0 e B×R0;
- adjudicação modelar e relatório de limites.

Não usar a gravação comercial de Jorge Ben sem autorização documentada. Não instalar ferramentas, gerar custos ou incluir assets de terceiros sem aprovação. Não alterar E4 REV2, requisitos, gates, arquitetura ou implementação. G1/G2/G3 permanecem pendentes.

**Condição para começar:** primeiro criar e verificar o material original e sua proveniência. Depois anexar o mesmo arquivo mestre nesta conversa para viabilizar B. A autorização geral do subpiloto não dispensa a verificação de acesso real ao áudio nem autoriza alegações que os dados não sustentem.
