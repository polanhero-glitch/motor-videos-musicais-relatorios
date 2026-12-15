# Checklist de manifesto, sincronismo, QA e escala — R8-B0 (15/12/2026)

Preparação documental para o candidato recomendado
([ficha](FICHA-CANDIDATO-RECOMENDADO-R8-B0.md)). Nada aqui foi executado sobre
áudio: nenhum campo de arquivo, tempo ou hash foi preenchido por suposição.

## 1. Manifesto M — campos obrigatórios antes de processar

- [ ] Identificação da obra, autoria e base de domínio público (com fonte).
- [ ] Gravação/edição exatas: arranjo, intérprete, data/local de gravação,
      responsáveis por cada camada.
- [ ] Consentimento de voz e escopo privado/local registrados, com limites
      (sem publicação/distribuição/monetização/compartilhamento).
- [ ] Arquivos-fonte e derivados: nome, formato, taxa de amostragem, canais,
      duração, tamanho e SHA-256 de cada stem e da mixagem.
- [ ] Recorte/offset exatos do piloto e relação com a versão completa.
- [ ] Letra cantada conferida por ocorrência, incluindo todas as repetições
      e palavras-guarda do canto posterior dentro do recorte.
- [ ] Parâmetros de normalização/mixagem e versões das ferramentas locais.
- [ ] Hash do manifesto M congelado antes do evento de aprovação A; evento A
      separado, append-only, com decisão literal, autor, instante com fuso,
      escopo, tipo/propósito e `manifest_hash`.
- [ ] Regra de invalidação: qualquer mudança de gravação, trecho, letra,
      tempos ou parâmetros gera manifesto novo e exige nova aprovação.

## 2. Sincronismo — plano (método já aprovado por Angelo)

- [ ] Alinhamento forçado CTC com letra conhecida na mixagem e no stem vocal
      limpo (aqui o stem nasce separado, sem separação automática).
- [ ] Divergências mixagem × stem preservadas; trava pré-render: divergência
      de início > 0,30 s ou score médio < −5 nas duas fontes (palavra com mais
      de uma letra) ⇒ revisão/inconclusivo, nunca renderizar calado.
- [ ] Ataque fricativo/consonantal refinado só dentro da janela do alinhador.
- [ ] Fim de vogal prolongada por continuidade vozeada, limitado pela próxima
      articulação; fronteira terminal tratada sem inventar `next_start`.
- [ ] Invariante rígida `display_end <= next_start`, zero sobreposições,
      conferida antes de entregar.
- [ ] Preflight classificado (`PREFLIGHT_PASS`/`INCONCLUSIVE`/`BLOCKED`);
      preflight aprovado não é `SYNC_APPROVED`.
- [ ] Teste de sincronismo com áudio da gravação/trecho exatos enviado a
      Angelo; edit só depois da aprovação explícita dele naquele manifesto.
- [ ] Sílabas fonéticas não alegadas sem medição; agrupamento ortográfico,
      se usado, declarado.

## 3. QA visual e técnico do piloto curto (12–18 s)

- [ ] 1080×1920, 30 fps, safe area do TikTok, legibilidade no celular.
- [ ] Tipografia protagonista com shaping/cluster preservados; fonte temática,
      nunca básica pura; palavra protagonista com efeito próprio.
- [ ] Composição com nexo, recortes limpos conferidos ampliados, nada sobre
      rosto/olhos quando houver pessoa, sem glitch em palavra da letra.
- [ ] Câmera viva e texto acompanhando o movimento do cenário; transições
      motivadas; gancho nos primeiros 3 s.
- [ ] Inspeção integral quadro a quadro dos trechos críticos e folha de
      contato das cenas antes de entregar a prévia.
- [ ] Áudio/vídeo: sincronia A/V, loudness consistente, sem clipping, encode
      conferido por ffprobe e reprodução completa.
- [ ] Determinismo: mesmo manifesto ⇒ mesmos tempos e quadros; hashes de
      saída registrados; cache e recuperação de render interrompido testados.
- [ ] Recursos medidos (tempo, RAM, disco) sem teto artificial de espera;
      travamento/corrupção continuam sendo falha.
- [ ] Segurança contra fotossensibilidade: sem flashes agressivos.
- [ ] Métrica medida separada de critério planejado em todo o relatório.

## 4. Escala — 30–60 s e faixa completa

- [ ] Piloto curto aprovado por Angelo antes de escalar; 15 s não prova
      qualidade, sincronismo nem desempenho em durações maiores.
- [ ] Cada duração com manifesto próprio, letra integral conferida por
      ocorrência e novo teste de sincronismo aprovado.
- [ ] QA proporcional: inspeção integral, métricas de recursos por minuto,
      cache, retomada após interrupção e determinismo em render longo.
- [ ] Direção de arte por cena sem repetir composição; @tchelo.mp4 como parte
      do cenário, fora da letra, quando a edit for do MPB.
- [ ] Vídeo mais longo é objetivo válido do produto; nenhum teto de duração
      foi fixado. A progressão é estratégia de validação, não limite.

## 5. Gates que continuam valendo

- Sem contratação, gasto, download/instalação, serviço externo ou
  compartilhamento de mídia.
- `DIAGNOSTIC_PREVIEW` privada pode anteceder a aprovação; `FINAL_EDIT_RENDER`
  só após `SYNC_APPROVED` verificável no manifesto exato e gates independentes
  de direitos e visuais.
- Aprovação de sincronismo não concede licença, publicação ou distribuição.
- REQ-SIN-06/G1/G2/G3 pendentes; E4 humano REV2 intacto; precisão
  independente não demonstrada; Muse não é anotadora humana.
- Não iniciar R8-B, piloto estendido ou R9 automaticamente.
