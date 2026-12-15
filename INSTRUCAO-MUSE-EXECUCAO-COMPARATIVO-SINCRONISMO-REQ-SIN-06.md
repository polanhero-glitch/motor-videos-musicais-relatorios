# Instrução à Muse — execução controlada do comparativo de sincronismo REQ-SIN-06

**Decisão independente do ChatGPT — 14/12/2026**  
**Responsável pela execução:** Muse. **Proprietário e decisor final:** Angelo.  
**Estado:** instrução publicada; experimento ainda não executado; nenhuma nova versão de vídeo autorizada.

## 1. Decisão técnica

Adotar como hipótese principal a testar:

**letra conferida e normalizada + alinhamento fonético/CTC com texto conhecido + comparação entre mixagem original e stem vocal + refinamento acústico restrito + correção humana versionada.**

A formulação principal é *forced alignment*: dado o texto que realmente foi conferido, estimar onde seus fonemas se alinham ao sinal. Não usar timestamp do Whisper como relógio final. Não usar onda/RMS/onset como identificador autônomo de sílaba.

A separação vocal Demucs é uma segunda vista do mesmo áudio, não a fonte de verdade. O alinhamento deve ser comparado no áudio original e no stem; artefatos de separação podem apagar consoantes/respirações ou criar transientes.

Onset, fluxo espectral, energia, pitch e harmonicidade são evidências auxiliares para propor/refinar candidatos dentro de janelas limitadas e pré-definidas pelo alinhador. Se onset e alinhador discordarem, preservar ambos, sinalizar conflito e não escolher silenciosamente o pico mais conveniente.

A saída final de referência continua sendo a correção humana versionada, com trilha de auditoria.

## 2. Correção necessária ao estudo de 67fec12

O estudo está aprovado como levantamento e recomendação, **não como protocolo pronto para declarar vencedor**.

- Os quatro tempos ditados por Angelo (Chove 2,2–3,3; Chuva 3,5–5,6; Chove 6,0–6,5; Sem 6,5–6,9 s) são uma referência parcial já conhecida pelos responsáveis. Podem servir para depuração/calibração, mas não contam como conjunto de avaliação cego nem sustentam percentis ou conclusão de superioridade.
- As correções do segundo trecho inferidas por repetição + onda continuam inferências; não as converter em ground truth.
- Sílaba proporcionalmente repartida dentro de palavra não é anotação nem medição de fronteira silábica.
- CTC, MFA, UFPAlign e WhisperX foram treinados/desenvolvidos sobretudo para fala. Nenhum pode ser presumido apto a canto de MPB. O comparativo deve testar explicitamente esse desvio de domínio.
- Não transformar resultados de benchmark externo em garantia de desempenho no nosso áudio.

## 3. Caminho escolhido e ordem de comparação

### Fase 0 — congelamento e pré-registro (obrigatória, antes de rodar)

1. Registrar hash, duração, taxa de amostragem, canais, origem e escopo autorizado do áudio exato. Manter arquivo e derivados apenas no escopo privado autorizado; não publicar áudio, letra protegida ou stems.
2. Congelar a letra realmente cantada, com grafia/normalização e pronúncia PT-BR revisadas. Marcar repetições, elisões, melismas, prolongamentos, sílabas omitidas e backing vocals. Não completar letra por adivinhação.
3. Definir unidades e convenções: início de palavra, início de sílaba cantada, fim audível, vogal sustentada, melisma, respiração e voz sobreposta. Casos ambíguos recebem intervalo/flag de incerteza, não precisão artificial.
4. Separar trechos de desenvolvimento/calibração e avaliação. A referência de avaliação deve ser anotada independentemente, congelada e não consultada durante ajuste.
5. A referência humana de avaliação deve conter mais do que as quatro palavras existentes e cobrir casos difíceis. Usar protocolo humano aplicável e registrar anotador, sessão, versão, desacordo e adjudicação. Se não houver referência suficiente, executar apenas diagnóstico exploratório e declarar que não há base para escolher vencedor.
6. Pré-aprovar tolerâncias antes de rodar. ±100 ms para palavra e ±80 ms para sílaba podem ser propostas iniciais, mas não são automaticamente aprovadas por este parecer. Angelo deve aprová-las ou substituí-las antes da avaliação.
7. Registrar hipóteses, métodos, versões, parâmetros, seeds, janelas de refinamento, métricas e regras de exclusão antes de olhar resultados.

### Fase 1 — baseline sem instalação

Executar somente com ferramentas e modelos já presentes no ambiente inventariado, sem instalar pacotes, baixar modelos adicionais ou alterar o ambiente:

- B0: faster-whisper atual, como baseline de timestamp/transcrição, não como referência temporal.
- B1: Demucs/HTDemucs para gerar stem vocal local; comparar qualidade e artefatos com a mixagem.
- B2: descritores/onsets librosa na mixagem e no stem, apresentados como candidatos, sem atribuir automaticamente sílabas.
- B3: análise combinada exploratória de B0+B1+B2, mantendo saídas brutas separadas e mostrando conflitos.

Esta fase testa o que a VM atual consegue oferecer e identifica falhas. Ela **não substitui forced alignment fonético** e não pode ser apresentada como prova de que o método recomendado venceu.

### Fase 2 — alinhador fonético candidato (gate de instalação)

Antes de instalar ou baixar qualquer dependência/modelo, entregar a Angelo uma ficha com: pacote e versão exatos, URL/fonte, licença do código, licença do modelo/dicionário, tamanho do download, dependências, requisitos de RAM/CPU/GPU, comandos, alterações no ambiente, riscos de segurança e plano de reversão.

Prioridade de avaliação:
1. **Um único candidato CTC forced alignment com texto conhecido e suporte linguístico adequado ao português**, preferindo modelo cuja licença e procedência estejam claras. Testar primeiro em mixagem original; depois no stem vocal, sem assumir que stem é melhor.
2. Se o candidato CTC não oferecer fonemas/sílabas PT-BR defensáveis, propor MFA ou UFPAlign como concorrente alternativo, com licença, manutenção e custo verificados. Não instalar os dois automaticamente.
3. WhisperX só entra se demonstrar uma capacidade distinta que justifique o custo; não duplicar CTC apenas por conveniência de pacote.
4. stable-ts não é prioridade: continua ligado ao Whisper e não é substituto independente de alinhamento fonético.

**Parada obrigatória:** não instalar, baixar modelos, alterar ambientes ou incorrer em custos sem aprovação explícita de Angelo após receber a ficha. A Fase 1 pode avançar sem essa autorização.

### Fase 3 — braços comparativos

Com referência congelada e alinhador autorizado:

- **A — alinhador sozinho:** texto conhecido + alinhador fonético, primeiro na mixagem original; registrar também o resultado no stem como subcondição.
- **B — alinhador + evidência acústica:** mesmos alinhamentos de A, com candidatos de onset/descritores na mixagem e no stem. Refinamento só dentro de janela máxima pré-registrada. Guardar timestamp original, candidato, timestamp refinado, delta e justificativa. Conflito não resolvido vira revisão humana.
- **C — fluxo com revisão humana:** interface de revisão apresenta mixagem, stem, waveform, espectrograma, fonemas/sílabas, candidatos, incerteza e loop auditivo. Humano corrige e registra autor, data, motivo e versão. Medir erro residual e tempo de correção.

Não comparar C com A/B como se fossem modelos automáticos equivalentes: C mede qualidade operacional do fluxo assistido e custo de revisão.

## 4. Casos obrigatórios

A avaliação deve conter, quando presentes no corpus autorizado:

- entrada vocal depois de introdução instrumental longa;
- ataque com consoante fricativa ou plosiva fraca;
- palavra iniciada por vogal;
- frase repetida com timing/respiração diferente;
- vogal sustentada e melisma;
- elisão, síncope e ligação entre palavras;
- backing vocal, sobreposição e voz enterrada na mixagem;
- respiração, reverb e instrumentos com transientes próximos ao ataque vocal.

Não transferir tempos de uma repetição para outra. Não inferir ataque vocal apenas pelo maior pico de energia.

## 5. Métricas e apresentação

Medir separadamente palavra e sílaba, e separadamente início e fim:

- erro assinado e erro absoluto por evento;
- média, mediana, P90 e P95, sempre acompanhados de N e da lista de erros individuais;
- proporção dentro/fora da tolerância pré-aprovada;
- cobertura, eventos ausentes, duplicados e espúrios;
- resultados estratificados por caso difícil;
- incerteza declarada versus erro observado;
- tempo de revisão humana, quantidade de correções e proporção aceita sem alteração;
- tempo de processamento, pico de RAM, CPU, armazenamento temporário, falhas e reprodutibilidade.

Com amostra pequena, percentis são apenas descritivos. Não esconder falhas em média agregada. Reportar mixagem e stem separadamente. Não declarar vitória se o método melhora palavras mas piora sílabas, ou melhora mediana enquanto mantém cauda de erros graves.

## 6. Proveniência e integridade

Para cada evento, manter:
- áudio/trecho e hash de origem;
- texto e versão da letra;
- método, pacote/modelo/versão e parâmetros;
- timestamp bruto, refinado e corrigido;
- tipo de fronteira (palavra/fonema/sílaba), confiança/incerteza;
- origem da evidência (mixagem, stem, onset, alinhador);
- autor, motivo e data da correção humana.

Nunca sobrescrever resultados anteriores. Manter originais, alternativas, overrides e histórico.

## 7. Critérios de decisão

O relatório final deve recomendar um método somente se:
1. a referência de avaliação for suficiente, independente e congelada;
2. as tolerâncias tiverem sido aprovadas antes da execução;
3. a cobertura e os erros individuais forem apresentados;
4. o método mostrar benefício consistente em palavra **e** sílaba, inclusive nos casos difíceis;
5. o ganho do stem e do refinamento acústico for demonstrado, não presumido;
6. a revisão humana continuar capaz de detectar/corrigir falhas e tiver custo medido;
7. a execução for reproduzível e os direitos/licenças estiverem documentados.

Se nenhum candidato satisfizer os critérios, declarar inconclusivo/falha e propor próximo experimento. Não escolher o “menos ruim” como solução validada.

## 8. Entregáveis da Muse

1. Manifesto do corpus/áudio e hashes (sem publicar o áudio).
2. Letra conferida e mapa de pronúncia/silabificação cantada.
3. Protocolo pré-registrado, referência de avaliação congelada e tolerâncias aprovadas.
4. Ficha de autorização de instalação para o primeiro alinhador fonético, se necessário.
5. Scripts/configs reproduzíveis e logs, sem modificar o motor definitivo.
6. Tabela completa de eventos e métricas A/B/C, com falhas e incertezas.
7. Parecer técnico com método recomendado ou conclusão inconclusiva.
8. Atualização do README e estado do projeto.

## 9. Limites de autorização

Esta instrução autoriza **planejamento operacional e Fase 1 exploratória sem instalação**, respeitando o escopo de áudio já autorizado. Não autoriza instalação/download de novos modelos, novos custos, ampliação de corpus/uso fora do escopo autorizado, implementação definitiva, alteração de E4 humano REV2, avanço de E3/E5, aprovação de G1/G2/G3 ou geração de nova versão do vídeo.

**A próxima versão do vídeo permanece bloqueada** até conclusão do comparativo, revisão independente do relatório e aprovação explícita de Angelo.
