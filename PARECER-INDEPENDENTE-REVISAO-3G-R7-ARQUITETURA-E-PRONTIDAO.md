# Parecer independente — revisão da 3G-R7 (arquitetura e prontidão)

Data: 15/12/2026  
Commit Muse revisado: `c635056f4c29e37d51a9b90c22f59f9c786b78c1`

## 1. Veredito

**A recomendação da Alternativa A é tecnicamente coerente e aprovada como direção preferencial para continuar a avaliação:** núcleo modular local, pipeline por etapas e artefatos intermediários congelados por hash. A Alternativa B permanece reserva condicionada a evidência de necessidade de isolamento pesado, GPU ou paralelismo. A Alternativa C não deve ser o núcleo do render final com as evidências atuais.

**O pacote 3G-R7, porém, ainda requer uma correção documental delimitada antes de seu fechamento.** A lacuna está no desenho do experimento X1 e na representação do fluxo prévia/aprovação/render final. Não é motivo para reabrir toda a comparação arquitetural nem para iniciar nova pesquisa ampla.

## 2. O que foi aprovado na revisão

Foram lidos os três entregáveis:
- `DECISAO-ARQUITETURA-E-PRONTIDAO-3G-R7.md`;
- `MATRIZ-COMPARATIVA-ALTERNATIVAS-ARQUITETURA-3G-R7.md`;
- `PLANO-EXPERIMENTOS-E-GATES-PRE-IMPLEMENTACAO-3G-R7.md`.

Pontos sólidos:
1. A recomendação A é proporcional à evidência: já existem experiências locais por etapas/artefatos; não há necessidade medida que justifique desde já fila/processos distribuídos.
2. A escolha é apresentada como reversível, com contratos de dados e artefatos preserváveis se futuramente houver migração para B.
3. A matriz distingue especificação documental de implementação e identifica corretamente que o contrato de manifesto/eventos/preflight ainda não foi executado.
4. A análise mantém REQ-SIN-06 e G1/G2/G3 pendentes, reconhece a contaminação do N=4 e não transforma aprovação perceptiva em ground truth temporal.
5. D-01 foi preservada: não há teto arbitrário de tempo de render; conclusão, estabilidade, determinismo e integridade seguem obrigatórios.
6. O documento reconhece que arquitetura definitiva continua condicionada aos gates e à decisão de Angelo.

## 3. Correções obrigatórias e delimitadas

### R7-R1 — X1 precisa obedecer ao E4 humano REV2

O plano X1 descreve “validação humana de Angelo julgando vídeo com áudio”. Isso é insuficiente para representar o E4 REV2 e pode ser interpretado como substituição da referência independente por julgamento perceptivo do proprietário.

O protocolo E4 REV2 exige, para a referência humana:
- dois anotadores humanos independentes A e B, sem acesso um ao outro ou à automação;
- adjudicador, preferencialmente terceira pessoa;
- marcações originais A/B preservadas e registro adjudicado separado;
- Fase A de operabilidade/concordância humana antes da Fase B de automação;
- congelamento versionado e com hash da referência adjudicada antes de revelar a saída automática;
- fases C e D separadas para correção/override e mapeamento sílaba→clusters;
- corpus e gravação com origem, autorização e manifesto por item;
- resolução dos bloqueios do checklist E4 REV2 e autorização explícita separada de Angelo antes da execução.

A escuta/julgamento de Angelo pode permanecer como avaliação perceptiva e decisão de produto sobre a prévia/edição, respeitando a regra pré-edit. **Não substitui A/B/adjudicação, não cria referência temporal independente e não aprova G1 por si só.** A Muse também não é anotadora humana.

O plano deve indicar explicitamente que X1 não pode ser iniciado enquanto os três bloqueios do checklist REV2 não forem resolvidos. Não escolher pessoas, gravações, trechos ou direitos em nome de Angelo. A execução requer autorização própria posterior; esta correção documental não a concede.

### R7-R2 — separar a prévia diagnóstica do render final no fluxo arquitetural

O diagrama da Alternativa A coloca aprovação antes da cena, composição e render sem mostrar claramente a rota de prévia diagnóstica necessária para Angelo avaliar o teste exato de sincronismo.

Corrigir o fluxo para distinguir:
- preparação do manifesto e dos dados de sincronismo;
- preflight;
- geração de uma prévia diagnóstica privada/local, permitida para inspeção e teste do sincronismo, sem ser classificada como edição final/publicável;
- envio do teste exato a Angelo e registro de decisão explícita vinculada ao manifesto/hash;
- somente após `SYNC_APPROVED`, e após os gates separados de direitos e visuais, liberar `FINAL_EDIT_RENDER`;
- `PREFLIGHT_PASS` nunca equivale a `SYNC_APPROVED`.

Não permitir que o diagrama sugira que a aprovação de sincronismo seja necessária para gerar a própria prévia de diagnóstico, nem que a prévia seja um render final. Preservar a cadeia append-only e o vínculo do evento A ao manifesto M congelado.

## 4. Observações de precisão e escopo

- O plano X1 deve chamar a validação de referência humana independente pelo nome correto e manter separada a avaliação perceptiva de Angelo.
- “E4” não pode ser reduzido a um único vídeo avaliado pelo proprietário: inclui Fase A, referência adjudicada, Fase B, correção e mapeamento tipográfico conforme REV2.
- A sequência do plano não deve sugerir que X1 ou X2 já estão autorizados. D-06, direitos, pessoas, assets e autorização específica continuam pré-condições.
- A frase “arquitetura definitiva após G3” permanece normativa. A recomendação A nesta etapa é direção preferencial para decisão, não congelamento de arquitetura nem autorização para implementar.
- Não reabrir os 101 cenários da 3G-R6-R3, a não ser que a correção de fluxo identifique contradição concreta; não executar teste ou experimento nesta revisão.

## 5. Decisão e próximo passo

**3G-R7: aprovada quanto à análise comparativa e à recomendação A, com fechamento documental condicionado a R7-R1 e R7-R2.**

Próximo passo autorizado à Muse: somente a correção documental delimitada descrita em [INSTRUCAO-MUSE-3G-R7-R1-CORRECAO-E4-E-FLUXO-PREVIEW.md](INSTRUCAO-MUSE-3G-R7-R1-CORRECAO-E4-E-FLUXO-PREVIEW.md). Preservar os documentos originais e a recomendação A; atualizar os três entregáveis e as referências de estado/roadmap. Depois parar para nova revisão independente.

Nenhuma autorização de E3/E4/E5, áudio/vídeo, nova medição, anotação, prévia, edit, protótipo, teste, código, implementação, instalação, contratação, contato, compartilhamento ou gasto é concedida por este parecer. Não iniciar 3G-R8. REQ-SIN-06/G1/G2/G3 permanecem pendentes; E4 humano REV2 permanece intacto; regra pré-edit continua obrigatória.
