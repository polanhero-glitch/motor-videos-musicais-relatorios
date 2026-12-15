# Protocolo E4 — sincronização musical (preparação documental)

**Estado:** preparação documental concluída para revisão independente. **Nenhum piloto, áudio, benchmark, anotação de corpus real, download de modelo ou instalação foi executado nesta etapa.** Execução do piloto só após protocolo aprovado, corpus autorizado e autorização explícita de Angelo.

**Fontes:** [instrução de preparação](INSTRUCAO-MUSE-PREPARACAO-E4-PROTOCOLO-PILOTO.md); [parecer independente da Especificação Integrada v1](PARECER-INDEPENDENTE-ESPECIFICACAO-INTEGRADA-V1.md) (ressalvas R1/R2); [Especificação Integrada v1](ESPECIFICACAO-INTEGRADA-V1.md) REQ-SIN-01..05, REQ-TIP-05; [matriz de validação e gates](MATRIZ-VALIDACAO-E-GATES.md) (E4/G1); plano da Etapa 2, Experimento 4 (hipóteses H4.1–H4.6, casos C1–C12, rotas 0/A/B/C/D); plano-mestre.

**Pergunta central:** conseguimos representar e sincronizar palavra e sílaba conforme o canto efetivamente ouvido, preservar o shaping tipográfico e oferecer correção humana eficiente e reproduzível? Nenhuma ferramenta é presumida vencedora: Whisper/faster-whisper, librosa, RMS, onset, alinhamento forçado e separação de voz são hipóteses a medir, não respostas.

## 1. O que já está provado e o que não está

- Provado: onset instrumental sintetizado na Etapa 3 (erro médio 12,2 ms, override verificado); shaping único glyph-ID com repouso diff 0 no Experimento 2.
- Não provado: palavra e sílaba cantadas. Os corpora M001–M250 e V001–V050 foram analisados muted e **não** são evidência de sincronismo auditivo. Transcrição não é alinhamento; onset instrumental não é sílaba alinhada; RMS/imagem não inferem letra.

## 2. Corpus e direitos

Critérios de seleção (detalhe e modelo em [MANIFESTO-CORPUS-E4.md](MANIFESTO-CORPUS-E4.md)):

- Somente música real com origem e licença/autorização documentadas para o uso no experimento. Sem autorização aplicável: não baixar, não adquirir, não publicar, não reutilizar. Download disponível não é licença.
- Trechos curtos escolhidos por caso difícil, cobrindo quando disponível: instrumental claro, voz MPB, fraseado livre, melisma, elisão, síncope, rubato, pausas, prolongamento, mixagem densa e backing vocal; mais refrão rápido/denso, refrão repetido, respiro interno/repetição improvisada, ditongo×hiato/nome próprio/palavra estrangeira e um trecho longo contínuo da ordem de um edit real (casos C1–C12 do plano da Etapa 2).
- Cada item registra: ID, título/artista/edição, fonte, titular e documento de autorização, SHA-256 do arquivo, codec, sample rate, canais, duração, recorte (início/fim na fonte) e offset/timebase. Mix e qualquer stem derivado compartilham a mesma origem de tempo.
- Letra de referência é a **cantada**, conferida por escuta ocorrência a ocorrência; letra publicada é base, não verdade. Divergência escrito×cantado é registrada, nunca corrigida em silêncio. Dúvida de letra se confirma, não se chuta.
- Dois conjuntos separados desde a seleção: **piloto/calibração** e **avaliação reservada**. Trecho usado para ajustar método, parâmetro ou limiar não entra na avaliação final; se entrar por necessidade, isso é declarado e o resultado daquele trecho não conta como desempenho final.

## 3. Unidades e convenção temporal

Unidades distintas, nunca confundidas:

| Unidade | Definição operacional |
|---|---|
| Seção | Marco estrutural (verso, refrão, ponte, virada), com início marcado |
| Frase | Trecho cantado contínuo entre respiros/pausas estruturais |
| Palavra (ocorrência) | Cada palavra cantada é uma ocorrência com ID estável próprio; repetições são ocorrências distintas |
| Sílaba linguística | Silabificação da palavra escrita em PT-BR, com exceções registradas |
| Sílaba cantada | Unidade efetivamente articulada no canto; pode fundir em elisão, alongar em melisma e divergir da linguística |
| Camada vocal | Principal, backing/apoio ou coro; cada ocorrência pertence a uma camada |

Convenção temporal (fecha a ressalva R1 neste ponto):

- **Verdade em segundos** (float) a partir da origem única do recorte; amostra de áudio registrada quando a ferramenta a expuser; frame a 30 fps é amostragem derivada (1 frame = 33,33 ms), com regra única declarada (frame mais próximo) igual em prévia e final. Erro é reportado em ms **e** em frames.
- Início de palavra/sílaba cantada = instante em que ela começa a ser cantada na percepção de quem ouve o mix, não o primeiro resíduo num stem. Fim = quando deixa de soar ou é substituída pela próxima; em melisma inclui o alongamento inteiro.
- Toda marcação carrega **incerteza**: intervalo plausível (início mais cedo / mais tarde defensável) ou classe de confiança. Áudio ambíguo não recebe timestamp exato forçado; vira caso ambíguo reportado à parte.
- Offset do recorte é metadado obrigatório; corte, análise, render e mux compartilham a mesma origem.

## 4. Referência humana: dois anotadores, adjudicação, congelamento

Esquema completo em [MATRIZ-ANOTACAO-HUMANA-E4.md](MATRIZ-ANOTACAO-HUMANA-E4.md). Regras:

1. **Dois anotadores independentes** para todos os trechos do piloto e da avaliação reservada (não só os ambíguos): cada um ouve e marca sem ver a marcação do outro e **sem acesso a nenhuma saída automática**.
2. Marcação por escuta em loop por frase, com forma de onda apenas como apoio visual; a referência é auditiva.
3. Fenômenos registrados explicitamente por ocorrência: melisma (com notas/extensão quando discernível), elisão (dentro da palavra e entre palavras), síncope, prolongamento, rubato, pausa/respiro, pronúncia divergente da escrita, sobreposição/backing, dúvida de letra e ambiguidade.
4. **Adjudicação documentada:** divergências acima da tolerância de leitura definida no piloto são resolvidas por escuta conjunta, registrando decisão e motivo; divergência não resolvida permanece como intervalo de incerteza ou caso ambíguo, nunca média silenciosa. Concordância entre anotadores é medida e reportada (dispersão da própria referência): erro automático menor que essa dispersão não é distinguível de acerto, e o relatório declara esse piso.
5. **Congelamento antes da automação (ressalva R2):** referência concluída, adjudicada e versionada (com hash do arquivo de anotação, versão do áudio, sample rate, canal/mix, recortes, timebase e offsets) **antes** de revelar ou avaliar qualquer saída automática. Correção posterior gera nova versão e reavaliação declarada; nunca edita a referência congelada em silêncio.
6. Piloto/calibração e avaliação reservada são anotados pelo mesmo protocolo, mas só o piloto pode ser usado para ajustar método e propor limiares.

Quem anota: pessoas com escuta real do material autorizado, identificadas por papel (anotador A/B, adjudicador) no manifesto; a Muse não se declara anotadora auditiva de material que não ouviu, e nenhuma anotação é gerada por ferramenta e rebatizada de humana.

## 5. Ferramentas e automação como hipótese

- Inventário prévio obrigatório por rota: nome, versão exata, licença, custo, dependências, hardware, idioma/modelo, parâmetros e limitações conhecidas. Troca de versão/modelo invalida comparação anterior. Nada é instalado ou baixado nesta preparação; disponibilidade real é confirmada só na execução autorizada.
- Rotas candidatas herdadas do plano da Etapa 2, sem presumir disponibilidade nem vitória: rota 0 (fluxo atual do projeto como linha de base), transcrição com tempos de palavra, alinhamento forçado com letra conferida (sub-rotas a confirmar), sinais musicais (beat/onset/envelope/eventos), sílaba cantada (agrupamento de fonemas alinhados × interpolação declarada dentro da palavra). Mix completo × stem vocal é comparação obrigatória quando houver separação de voz, registrando artefatos do stem.
- Distinções obrigatórias: detecção de onset ≠ beat ≠ alinhamento de palavra ≠ alinhamento de sílaba ≠ transcrição de letra. Nenhuma saída é promovida de uma categoria a outra sem medição própria.
- Toda saída automática registra: método e versão, entrada (mix/stem), parâmetros, confiança quando existir (ausência de confiança é declarada, não inventada), tempo de processamento, e permanece **corrigível por override humano** ancorado no ID estável da ocorrência, sobrevivendo a reanálise e troca de recorte; perda silenciosa de override é falha.
- Parâmetro que muda por música é custo de operação registrado, não ajuste escondido. Medições pesadas na VM são sequenciais (ressalva R6); tempos sob contenção concorrente não são comparáveis.

## 6. Métricas e decisão

Três resultados separados, nunca fundidos numa nota só: (a) qualidade da referência humana, (b) desempenho automático, (c) eficiência do fluxo de correção editorial.

- Erro temporal com sinal (cedo × tarde) por fronteira e unidade (palavra/sílaba; também beat/evento/backing quando medidos), distribuído por tipo de caso: mediana, percentis altos, máximo e falhas nomeadas (trecho e ocorrência), não apenas média. Média boa escondendo melisma ruim é falha do relatório.
- Falsos e perdidos contados à parte: ocorrências inventadas, omitidas ou trocadas em repetição/backing. Erro de letra separado de erro de tempo.
- Concordância entre anotadores e dispersão da referência reportadas junto de qualquer erro automático.
- Correção humana: taxa de ocorrências corrigidas, tempo de correção por trecho e por unidade, overrides preservados/perdidos em reanálise e troca de recorte.
- Custo de máquina: tempo de análise por minuto de música por rota, reportado sem meta inventada.
- **Limiares:** nenhum limiar eliminatório é fixado neste protocolo. O piloto roda primeiro; Angelo/revisor ouve o piloto, propõe limiares com evidência e os **congela antes da rodada completa**. Sem limiar aprovado, o E4 relata medidas sem emitir aprovação/reprovação do gate G1. Referências de literatura (ex.: janelas de avaliação MIR) podem ser citadas como leitura, nunca como meta do motor sem decisão de Angelo.

## 7. Integração tipográfica

- A sílaba cantada seleciona **clusters do shaping único existente** (Experimento 2): proibido re-shapear substrings para simular animação por sílaba. Ligaduras indivisíveis, marcas combinantes e glyph IDs são preservados; quando uma sílaba cantada cruza uma ligadura ou funde palavras em elisão, o mapeamento declara o agrupamento de clusters em vez de quebrar a unidade tipográfica.
- Repouso idêntico ao controle estático (diff 0) continua obrigatório sob stagger por sílaba.
- Melisma: uma sílaba cantada pode se estender sobre várias notas; nota musical não é sílaba. A permanência visual alongada é decisão de direção sobre o dado medido, com offset editorial declarado por ocorrência, sem falsificar o tempo cantado.
- Tempo cantado e tempo visual são camadas separadas e inspecionáveis: antecipar/atrasar entrada visual não altera o onset registrado.
- Sem pulso automático de câmera na batida como padrão (REQ-SIN-04).

## 8. Critério de conclusão desta preparação

Um revisor independente deve conseguir responder: o que será anotado e por quem (§§3–4 e matriz); como divergências e incerteza são tratadas (§4); como a referência congela antes da automação (§4.5); como a sílaba cantada mapeia clusters sem re-shaping (§7); quais métricas serão reportadas e quais limiares dependem de Angelo (§6); quais assets estão autorizados e quais pendentes ([manifesto](MANIFESTO-CORPUS-E4.md) — hoje nenhum asset inserido).

**Parada:** preparação documental encerrada aqui. Piloto só após revisão independente deste protocolo, corpus autorizado no manifesto e autorização explícita de Angelo. G1 não declarado.
