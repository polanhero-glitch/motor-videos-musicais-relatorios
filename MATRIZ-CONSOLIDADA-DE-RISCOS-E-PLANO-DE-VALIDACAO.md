# Matriz consolidada de riscos e plano de validação

**Motor de criação e renderização de vídeos musicais — foco em edits de MPB para TikTok**
**Etapa exclusivamente investigativa e documental · 2026-12-13**

> Identidade: este projeto é o **motor de edição audiovisual / motor de vídeos musicais /
> motor de criação e renderização**. Nenhum outro nome de projeto se aplica aqui.
> Escopo criativo não reduzido: composições sofisticadas, liberdade criativa, tipografia
> avançada, animação, efeitos combináveis, manipulação de fotografias e vídeos e
> sincronização musical precisa.

> **Restrições cumpridas nesta etapa:** nenhum código de implementação foi escrito,
> nenhum protótipo foi construído, nenhuma dependência foi instalada, nenhum projeto
> existente foi modificado, nenhuma arquitetura foi escolhida definitivamente e nenhum
> teste foi executado. Os testes abaixo estão apenas **especificados**. Estimativas não
> são apresentadas como medições. A única inspeção do ambiente foi somente-leitura
> (presença e versões), com comando/origem registrados na seção de dependências.

## Resumo executivo

Esta matriz consolida e cruza os sete documentos da Etapa 1
(`PESQUISA_50_REFERENCIAS.md`, `CATALOGO_TECNICAS_TIPOGRAFICAS.md`,
`CATALOGO_EFEITOS_VISUAIS.md`, `ESTUDO_TECNOLOGIAS.md`,
`ANALISE_DESEMPENHO_E_RENDERIZACAO.md`, `PROPOSTAS_ARQUITETURAIS.md`,
`PENDENCIAS_E_RISCOS.md`), todos em `motor_grafico_novo/investigacao/`.
Cada afirmação importante indica origem documental (documento + seção) ou está marcada
como hipótese. Documentação de biblioteca não é tratada como comprovação de desempenho
neste ambiente.

**Resultado quantitativo da consolidação:** 85 riscos estruturados em seis grupos
(14 TIP + 12 SIN + 15 REN + 12 COM + 18 MID + 14 OPE), cada um com ID, categoria,
descrição, probabilidade e impacto justificados, gravidade, dependências, prevenção,
detecção, validação e situação; 85 testes futuros especificados (um por risco), nenhum
executado; 7 cenas-padrão de regressão visual definidas; estratégia de efeitos pesados
comparando três vias; critérios de desempenho sem orçamento inventado; inventário do
ambiente classificado item a item; decisões pendentes do usuário separadas.

**Conclusões que o cruzamento confirma (aparecem em vários documentos):**

1. Tipografia é o critério eliminatório: shaping, fonte variável, animação por
   glifo/palavra/sílaba, máscara, preenchimento e deformação precisam coexistir sem
   perder legibilidade nem sincronia.
2. Sem GPU na VM, WebGL/WebGPU headless tendem a software (SwiftShader), não a
   aceleração; tempo real full-res 1080×1920 com passes caros não pode ser prometido.
3. Pré-renderização, cache, processamento por região e efeitos de luz/blur em resolução
   reduzida são estratégias centrais — sem eliminar recurso criativo por ser pesado.
4. Efeitos combináveis exigem modelo de composição (árvore de cena + grafo de efeitos +
   grafo de valores/sinais) com propriedades animáveis independentes; preset fechado
   não atende.
5. Sílaba cantada em PT-BR é diferencial e risco ao mesmo tempo: nenhuma ferramenta
   estudada a oferece nativamente e a silabificação automática pode divergir da
   performance; override manual é requisito.
6. Texto atrás de pessoa/objeto depende de alpha/rotoscopia de qualidade, não só de
   tipografia.
7. Determinismo (mesmo tempo = mesmo quadro), licenças de fontes/bibliotecas e
   regressão visual precisam de disciplina desde o núcleo.

**Contradições mais importantes encontradas e seu estado após a inspeção:**

- **Chrome “disponível” × “não localizado”:** resolvida parcialmente pela inspeção
  somente-leitura — não há Chrome/Chromium no PATH/`/usr/bin`, mas existe Chrome for
  Testing 158.0.8127.107 no diretório de ferramentas do projeto MPB, com
  `libvk_swiftshader.so` empacotado. Backend gráfico efetivo e criação de contexto
  WebGL/WebGPU headless com captura íntegra continuam **desconhecidos** sem executar
  browser/render, o que esta etapa não faz.
- **Bibliotecas “ausentes”:** verdade só no Python do sistema. Venvs do projeto têm
  OpenCV, rembg, ONNX Runtime, PyTorch, Numba e scikit-image; MediaPipe está ausente
  em tudo que foi checado. Os documentos da Etapa 1 não distinguiam sistema × venv.
- **Rótulos de viabilidade sem medição** (ex.: “[TEMPO REAL CPU] com folga”) coexistem
  com a regra, em outros documentos, de não prometer sem medir. Nesta matriz, todo
  rótulo assim é tratado como hipótese a validar.
- **Integridade documental:** parte dos documentos são recortes de um documento maior,
  com referências a seções ausentes dos arquivos entregues; por isso toda citação aqui
  traz documento + seção, e referências quebradas estão registradas como lacuna.

**Maior lacuna:** nenhum documento especifica quem produz onsets, batidas, envelope,
alinhamento palavra/sílaba e eventos musicais — método, erro esperado e custo de
override estão em aberto. A sincronização foi modelada como consumo de dado, não como
produção do dado.

**Como ler este documento:** §1 cruza os sete documentos; §2 é a matriz de riscos por
grupo; §3 especifica os testes futuros; §4 define as cenas-padrão; §5 compara
estratégias para efeitos pesados; §6 fixa critérios de desempenho; §7 inventaria
dependências e ambiente; §8 separa decisões do usuário; §9 registra lacunas; §10 reúne
referências e natureza das evidências; o encerramento declara o que foi investigado,
comprovado documentalmente, o que segue hipótese, o que exige teste e o que não foi
realizado.

---

# 1. Cruzamento dos documentos anteriores
## 1. Cruzamento geral dos 7 documentos

### 1.1 Conclusões repetidas (consenso documental)

1. **Sem GPU, o custo é passes × área × custo por pixel.** 1080×1920 =
   2.073.600 px/frame, ~8,3 MB RGBA8, ~33 MB float (DES §7.1; EFE §1; TEC §2).
   WebGL/WebGPU headless = emulação CPU (SwiftShader) ou indisponível, não
   aceleração (TEC §1.2/§5.3/§5.4; DES §7.2; EFE §22; PEN "Riscos centrais").
2. **Render offline determinístico é o critério, não tempo real.** Tempo como
   entrada `render(t)`, seed fixa, ordem livre/paralelizável, assets resolvidos
   antes do frame, versões fixadas (DES §7.4; TEC §3 critério 6; ARQ §9
   premissas comuns; TIP §21.6; EFE §1/§23.6).
3. **Prévia e final são o mesmo modelo com dois orçamentos** (resolução/qualidade
   parametrizadas), senão a aprovação da prévia não vale (DES §7.5; TIP §21.6;
   EFE §1; ARQ §9).
4. **Cache/pré-render por asset e ROI/downscale para luz/blur** são necessidade,
   não otimização opcional (EFE §23.1/§23.6; TIP §21.4/§21.7; DES §7.3;
   PEN "Riscos centrais").
5. **Tipografia é o critério eliminatório** e shaping correto (OpenType,
   HarfBuzz como referência) separa profissional de amador (TEC §1.3; ARQ §8.5;
   TIP §1.1; PEN "Riscos centrais"). Sílaba cantada exige override manual —
   silabificação automática diverge de ditongo/hiato/elisão (TIP §3; PEN
   "Riscos centrais"; ARQ §8.3 identidade estável).
6. **FFmpeg é sempre presente (mídia/codec/mux) e fraco como autor de cena**
   (TEC §5.8; ARQ §9; TIP §16/§21.5; EFE §23.3 — com tensão sobre *quanto* da
   composição mora nele, ver contradição C8).
7. **Híbrido camadas + grafo de efeitos + grafo de sinais**, não grafo puro nem
   camadas puras (TEC §1.4; ARQ §8.1; EFE §23.2–23.4 na prática; TIP §21
   layout + compositor de camadas).
8. **Texto atrás de objeto/artista depende de máscara/recorte, não de
   tipografia** (TIP §18; ARQ §8.4; PEN "Riscos centrais"; EFE §15/§17).
9. **Fluido/3D PBR/reflexo real ficam fora; fakes (goo, displacement, SDF,
   sprite, extrusão falsa) cobrem o visual** (TIP tese central/§11/§17/§20;
   EFE §10/§21; TEC §6.1).
10. **Legibilidade sincronizada é o efeito principal; efeito sem regra vira
    empilhamento** (REF "Principais padrões" 1/4; EFE §24; PEN "Qualidade
    percebida"; TIP §11/§12 dosagem).
11. **Licenças (fontes, Remotion, GSAP/plugins, modelos de IA) precisam ser
    verificadas antes da adoção** (PEN §10/§11; TEC §5.7/§5.14; TIP §2.7/§21
    riscos; EFE §14/§17/§24).
12. **Nenhuma medição foi feita; estimativas são ordem de grandeza** (DES
    cabeçalho/§2; PEN §10; EFE cabeçalho/§1; TIP §22 observação). Qualquer
    número de tempo/frame futuro exige a cena representativa de PEN §11.1.

### 1.2 Conclusões complementares (cada documento cobre o que os outros não)

- **REF** fornece o vocabulário e a direção: regra visual-mestra, texto como
  matéria/objeto, hierarquia por função vocal, repouso legível, eventos de
  seção (REF "Principais padrões" 1–10). Nenhum outro documento fundamenta
  *o que* o motor deve expressar; os demais tratam de *como*.
- **TIP** fornece o modelo de representação do texto (vivo/path/máscara-SDF/
  malha, §1), o seletor estilo AE/Rive (§2.1/§2.3), sílaba PT-BR (§3) e a
  classificação núcleo/fase 2/fora por técnica (§20).
- **EFE** fornece receitas concretas sobre peças reais (FFmpeg/NumPy) e a ordem
  de construção base→assinatura→profundidade→IA com cache (§23/§25), além de
  ser o único que tentou verificar o ambiente local (§1) — com escopo
  incompleto, ver C1/C2.
- **TEC** fornece o mapa tecnologia→camada (modelo/raster/mídia/codec, §1.1/§4)
  e o papel provável de 16 tecnologias + 6 motores alternativos (§5/§6).
- **ARQ** fornece o contrato: propriedades animáveis (§8.2), timeline por
  eventos/onsets (§8.3), materiais com metadados (§8.4), teste de eliminação
  tipográfico (§8.5) e as 4 propostas sem escolha (§9).
- **DES** fornece a conta de custo (§7.1), as regras de determinismo (§7.4) e
  prévia×final (§7.5).
- **PEN** fornece a lista do que medir antes de decidir (§11) e as perguntas
  que só o usuário responde (§11 final) — é o documento-ponte para a matriz.

### 1.3 Contradições e tensões entre documentos

Cada item traz a origem documental dos dois lados. "Contradição" = afirmações
incompatíveis; "tensão" = ênfases que, combinadas sem decisão, geram risco.

- **C1 — Chrome headless: disponível × não localizado (contradição factual).**
  TEC §2 e DES §2 afirmam "Chrome headless disponível" como premissa; TIP
  (cabeçalho, §3, §21) constrói sobre Chrome/CSS/SVG/Canvas. EFE §1 afirma o
  oposto: "Não localizado no PATH nem em `/usr/bin/*chrom*`" e condiciona a
  arquitetura a confirmar o caminho (§23.2). PEN §10/§11.2 não afirma suporte
  e pede verificação. **Resolução pela inspeção desta frente (seção 2):**
  não há Chrome no PATH/`/usr/bin`, mas existe Chrome for Testing
  158.0.8127.107 em `~/workspace/tools/mpb-tools/browsers/`. EFE checou o
  lugar certo com escopo curto demais; TEC/DES/TIP acertaram a existência
  sem ter verificado caminho/versão/flags.
- **C2 — OpenCV/rembg/ONNX/PyTorch/Numba: ausentes × peças utilizáveis
  (contradição factual).** EFE §1/§17/§18/§24 afirma que OpenCV,
  scikit-image, ONNX Runtime, rembg, MediaPipe, PyTorch e Numba "NÃO estão
  instalados". TEC §5.10, ARQ Proposta D e TIP §18 tratam OpenCV/segmentação
  em CPU como peças do desenho sem ressalva de presença. **Inspeção:** no
  Python do sistema EFE está certo; mas os venvs do projeto
  (`~/workspace/tools/mpb-tools/venv` e
  `~/workspace/mpb-projeto/.tools/rembgvenv`) contêm OpenCV, rembg, ONNX
  Runtime, PyTorch, Numba e scikit-image (seção 2). Só MediaPipe está
  ausente em tudo que foi checado. Os documentos não distinguem "sistema"
  de "venv do projeto" — a matriz precisa tratar ambiente como múltiplo.
- **C3 — "Tempo real CPU" × "não prometer sem medir" (contradição de método).**
  TIP classifica dezenas de técnicas como [TEMPO REAL CPU] a "30/60 fps em
  1080×1920 só com CPU, com folga" (§0, §3, §20) e usa o Rive como prova
  (§2.3). DES §2/§7.2, TEC §1.2 e EFE §1 dizem o contrário: nenhum número de
  fora é transferível, tempo real só importa para prévia e nada foi medido.
  As classificações de TIP são estimativas de engenharia apresentadas com
  rótulo de fato; na matriz devem entrar como hipótese a medir.
- **C4 — Canvas/DOM como rota tipográfica × Canvas como elo fraco (tensão).**
  TIP §1.1 recomenda "Rota Chrome (p/ 90%)" com spans/`tspan`/Canvas por
  caractere medindo prefixos, aceitando perda de kerning. TEC §5.2 chama
  Canvas 2D cru de "elo fraco" tipográfico (sem shaping controlável, sem
  glifo, sem eixo variável com medição confiável) e ARQ §8.5 exige shaping +
  variável + glifo + textura coexistindo. As duas posições só são
  compatíveis se o escopo de "90%" for explicitado e o teste de eliminação
  de ARQ §8.5 decidir onde a rota Chrome quebra.
- **C5 — Skia/CanvasKit em "superfície CPU" (premissa não demonstrada).**
  ARQ Proposta A e DES §7.2 falam de "CanvasKit/Skia em superfície CPU" como
  caminho de CPU honesta. TEC §5.11, mais preciso, diz que CanvasKit desenha
  via WebGL2 e que "pode rodar em superfície CPU (software) ou GPU" — sem
  demonstrar que a build WASM disponível expõe essa superfície com a mesma
  API/qualidade de texto. Nenhum documento comprova disponibilidade,
  versão ou empacotamento; e na VM não há CanvasKit/Skia instalado
  (seção 2). É tecnologia citada sem comprovação de compatibilidade.
- **C6 — WebGPU no Linux headless (incerteza tratada com pesos diferentes).**
  TEC §5.4 registra que, no anúncio de nov/2025, WebGPU no Chrome/Edge tinha
  Linux "ainda em progresso". ARQ Proposta C inclui "WebGL/WebGPU com
  fallback" como se o fallback resolvesse; EFE §22 só trata WebGL2/
  SwiftShader; PEN §10 não afirma suporte. A presença do Chrome 158 com
  `libvk_swiftshader.so` (seção 2) não prova WebGPU funcional headless —
  continua declarado não verificado.
- **C7 — Nota de desempenho da Proposta C/PixiJS diverge.** TEC §4 classifica
  PixiJS como ◐/○ em desempenho na VM; ARQ §9 (tabela) como ○/◐ com a nota
  "maior incerteza da tabela"; EFE §22 afirma que SwiftShader "não ganha de
  FFmpeg/NumPy bem usados". Não é contradição lógica, mas a matriz não pode
  herdar as duas notas sem registrar que ambas são pré-medição.
- **C8 — Quanto da composição mora no FFmpeg (tensão arquitetural).** TEC
  §5.8: filtergraph como autor de cena vira "string gigante, ilegível e
  frágil"; papel = mídia/codec. EFE §23.2–23.3 propõe composição em FFmpeg
  (`overlay`/`blend`/`maskedmerge`) se o Chrome não for confirmado e
  pós-processamento em grafo FFmpeg como camada permanente. ARQ §9 mantém
  FFmpeg fora da cena nas 4 propostas. A fronteira cena×pós no FFmpeg é
  decisão em aberto, não consenso.
- **C9 — Espaço de cor: sRGB pragmático × linear correto (decisão adiada nos
  dois lados).** ARQ §8.4 apresenta sRGB + alpha premultiplicado como
  pragmático e linear float como correto/caro, sem decidir. EFE §4/§16
  mostra o custo de não decidir (bloom lava brancos em 8-bit, blend
  estoura) e §15 exige premultiplicação padronizada. DES §3 lista cor como
  critério sem fechar. Nenhum documento registra a escolha nem seu impacto
  em memória (33 MB/frame float, DES §7.1).
- **C10 — Física: trajetória gravada × estado como função de `t` (tensão de
  determinismo).** TIP §13 propõe simular com passo fixo "gravando a
  trajetória". DES §7.4.3 proíbe acumular estado sem forma fechada ou
  simulação reproduzível desde o início, e §7.4.5 exige render de qualquer
  frame fora de ordem/paralelo. ARQ §8.2 prefere spring em forma fechada.
  Trajetória gravada só é compatível se virar dado versionado/cache com
  invalidação definida — nenhum documento define isso.
- **C11 — Orçamento de partículas diverge sem medição.** TIP §14: "milhares
  confortável; dezenas de milhares [PRÉ-RENDER] lento mas viável". EFE §20:
  manter "na casa dos milhares, não dezenas de milhares" em Canvas CPU.
  DES §7.3 sugere sprite pré-renderizado. Estimativas incompatíveis para o
  mesmo hardware; só a cena representativa resolve.
- **C12 — Vídeo-fonte: elemento de vídeo × frames extraídos (tensão).** TIP
  §16/§21.5: "nunca confiar em `<video>` headless quadro a quadro; extrair
  frames com ffmpeg". TEC §5.14/ARQ Proposta B tratam mídia do Remotion
  como "cidadã de primeira classe", mas admitem "vídeo buscando frame
  exato" como ponto frágil. PEN §11.4 lista como medição pendente. A
  posição forte de TIP e a condicional de TEC/ARQ precisam de um veredito
  único antes de qualquer proposta com navegador.
- **C13 — Benchmark de terceiros citado × regra de não transferir números.**
  EFE §13 cita medição externa de god rays em SwiftShader (~18 ms/frame a
  720p) para concluir inviabilidade de tempo real. DES §2 proíbe exatamente
  transferir número de fora para esta VM. A conclusão pode estar certa; o
  método contradiz a regra que os próprios documentos estabelecem.
- **C14 — Duração/fps de referência inconsistentes.** DES §7.1 assume edit de
  40 s a 30 fps (1.200 frames); EFE §1 assume 30–60 s (900–1.800 frames) e
  contas a 30/60 fps; TIP §0 fala 30/60 fps; REF registra duração como "não
  confirmado" na maioria das fichas e mistura clipes longos horizontais com
  edits verticais. Não há decisão registrada de fps/duração-alvo do produto
  — toda conta de custo herda essa premissa flutuante.
- **C15 — Fonte variável como núcleo × fontes display não variáveis.** TIP
  §5/§20 e ARQ §8.5.2 põem eixo variável animável no núcleo; o próprio TIP
  §5 admite que "fontes display de edit muitas vezes não são" variáveis.
  Nenhum documento inventaria as fontes reais do projeto (a inspeção achou
  biblioteca própria com fontes variáveis e estáticas, seção 2) nem decide
  o que acontece quando a fonte escolhida não tem o eixo.
- **C16 — Blender como escape × Blender ausente.** TIP §2.5 e TEC §6.1
  reservam Blender para pré-render pontual de palavra-herói/trecho 3D.
  Nenhum documento registra que Blender não está instalado (confirmado na
  seção 2) nem o custo de instalação/manutenção dessa dependência pontual.
  Idem Natron (TEC §6.6), resvg e libvips (TEC §5.9/§5.12): citados como
  peças sem confronto com presença real.
- **C17 — Sílaba como diferencial × evidência de valor.** TIP §3/§20 põe
  sílaba PT-BR como "núcleo/diferencial"; REF padrão 5 lista sílaba entre
  comandos possíveis de sincronia, sem evidência de que edits de referência
  a usem ou de ganho de retenção. PEN registra o risco de divergência
  cantada. O custo (silabificador + exceções + override) está documentado;
  o benefício é hipótese.
- **C18 — Transferibilidade das 50 referências ao formato-alvo.** REF mistura
  videoclipes horizontais longos, títulos de cinema e poucos edits verticais
  brasileiros (fichas 8–11), com observação direta limitada e muitos campos
  "não confirmado" (Método; Lacunas). TIP/EFE convertem o vocabulário em
  técnicas sem discutir o que muda em 9:16, tela de celular, UI do TikTok
  sobre o vídeo e duração curta. PEN registra a pendência de observação
  quadro a quadro. Preset derivado de REF hoje é hipótese, não evidência.

### 1.4 Premissas não verificadas (herdadas por vários documentos)

1. Chrome headless captura frame íntegro e determinístico (sem preto, sem
   buffer limpo) nas flags certas — PEN §11.2; DES §7.2.3.
2. WebGL/WebGPU criam contexto headless nesta VM/versão, com ou sem
   `--enable-unsafe-swiftshader` — EFE §22; PEN §10.
3. Shaping do navegador/Skia coincide com a medição usada para posicionar
   glifos separados (kerning preservado ao quebrar em unidades) — TIP §1.1/§3;
   ARQ §8.5.3.
4. Fonte variável anima eixo por glifo com remedida de layout aceitável —
   ARQ §8.5.2; TIP §5.
5. Onsets de palavra/sílaba chegam prontos e confiáveis de uma etapa de
   análise de áudio/letra que nenhum documento descreve — ARQ §8.3 ("o motor
   consome sincronia; não a inventa").
6. Recortes/máscaras de qualidade existem como asset ou são geráveis em CPU
   com borda aceitável (cabelo) — TIP §18; EFE §17; ARQ §8.4.
7. Paralelismo por frame/aba escala nos núcleos reais sem estourar RAM —
   PEN §11.5; TEC §5.14.
8. Licença gratuita do Remotion cobre o uso pretendido (indivíduo/empresa
   ≤3 pessoas) e plugins GSAP necessários são gratuitos — TEC §5.14/§5.7;
   ARQ Proposta B; PEN §10.
9. Estimativas qualitativas de custo (B/M/A/MA em EFE; baixo/médio/alto em
   TIP) ordenam corretamente as técnicas nesta CPU — nenhum documento mediu.
10. O vocabulário visual das referências (REF) é o vocabulário que o usuário
    quer para os próximos edits — decisão de direção, não fato técnico.

### 1.5 Tecnologias citadas sem comprovação de compatibilidade com o ambiente

CanvasKit/Skia (superfície CPU no WASM), WebGPU no Linux headless, PixiJS/
Three.js sob SwiftShader a 1080×1920, Remotion (custo DOM/frame + licença),
Motion Canvas headless, Manim com mídia fotográfica full-res, resvg/libvips/
Natron/Blender (ausentes), opentype.js como shaper suficiente, Matter.js/
earcut/GSAP SplitText-MorphSVG (licença + presença), uharfbuzz em Python
(TIP §1.1: "a confirmar disponibilidade"), Depth Anything V2/ONNX (modelo +
licença por variante, EFE §14), MediaPipe Image Segmenter (ausente).
Detalhe de presença real na seção 2.3.

### 1.6 Recursos aparentemente viáveis, mas não demonstrados

- Stagger por glifo com kerning de origem preservado (ARQ §8.5.3; TIP §3).
- Letra com vídeo/textura dentro + deformação + máscara simultâneos sem
  perder legibilidade nem sincronia (PEN risco 1; ARQ §8.5 teste).
- Glow/bloom, displacement e god rays em resolução reduzida com qualidade
  aprovável no final (EFE §4/§6/§13; DES §7.3).
- Rotoscopia/depth por IA em CPU com cache, borda e consistência temporal
  aceitáveis (EFE §14/§17; TIP §18).
- Tracking automático confiável o bastante para colar texto (EFE §18
  recomenda manual primeiro — ou seja, o automático está por demonstrar).
- Morph letra↔letra/forma com topologias diferentes sem artefato (TIP §6).
- Extrusão real com bevel em fonte display sem colapsar contraforma (TIP §7).
- Prévia rápida que represente fielmente o final (DES §7.5; PEN risco
  "efeito bonito em prévia, inviável no final").

### 1.7 Decisões dependentes do usuário já registradas nos documentos

PEN §11 (perguntas para a decisão) registra quatro: render final sempre nesta
VM ou pode ir a máquina com GPU; orçamento de tempo aceitável para edit de
~40 s (prévia e final); vocabulário visual fechado ou aberto; quem mantém o
núcleo e com que testes de regressão. Outras decisões implícitas estão
listadas na seção 4 desta frente. Nenhum documento registra resposta do
usuário a nenhuma delas — são pendências, não premissas aprovadas.

---


# 2. Matriz consolidada de riscos

## 2.1 Tipografia e sincronização musical
## 2. Riscos — TIPOGRAFIA (TIP) e SINCRONIZAÇÃO MUSICAL (SIN)

### 2.1 Grupo TIPOGRAFIA

#### TIP-01 — Shaping OpenType divergente entre medição, layout e desenho
- **Categoria:** shaping OpenType / núcleo de layout.
- **Descrição:** a posição medida de cada unidade não coincide com a posição desenhada, porque rotas diferentes (Chrome DOM/SVG/Canvas, CanvasKit/Skia, HarfBuzz direto, opentype.js, Python) aplicam GSUB/GPOS, kerning e posicionamento de marcas de formas não idênticas; a palavra “pula” ao entrar ou o stagger nasce deslocado. `measureText` devolve métricas agregadas, não glifos posicionados [CAT §1.1, fontes MDN]; HarfBuzz devolve `glyph_info`/`glyph_positions` com advance/offset [CAT §1.1, doc oficial HarfBuzz].
- **Probabilidade: alta** — justificada: a divergência de interfaces é documentada (agregado × por glifo) e [CAT §3] já admite mudança de advance ao separar unidades; basta compor medição de uma rota com desenho de outra, ou separar em spans.
- **Impacto: crítico** — justificado: afeta toda cena com letra, reprova o teste de eliminação [PROP §8.5] e corrigir pode exigir trocar a rota de texto (pouco reversível depois que cenas dependem dela).
- **Gravidade resultante: crítica.**
- **Dependências:** TIP-02, TIP-03, TIP-05, TIP-13; decisão X1.
- **Prevenção:** uma única fonte de verdade de shaping por cena; medir e desenhar pela mesma rota; registrar fonte/versão/tamanho junto ao layout.
- **Detecção:** comparar advance total e posição por glifo entre rotas no corpus L2; inspeção visual de “pulo” no primeiro/último frame do stagger.
- **Validação:** teste T-TIP-01 (§3) e cena-padrão 1 (§4).
- **Situação:** parcialmente comprovado (fenômeno documentado; magnitude no ambiente não medida).

#### TIP-02 — HarfBuzz indisponível ou incompatível na integração escolhida
- **Categoria:** HarfBuzz / dependência.
- **Descrição:** a rota que precisa de glifos explícitos (path/morph/3D) depende de HarfBuzz via WASM ou `uharfbuzz`, cuja disponibilidade na VM os documentos mandam confirmar sem instalar [CAT §1.1]; alternativa opentype.js não é shaper completo [CAT §1.1]. Documentação do HarfBuzz comprova capacidade de shaping, não presença/versão/integração no ambiente.
- **Probabilidade: média** — justificada: não é falha esperada da biblioteca, é condição não verificada de ambiente/empacotamento/licença; [PEND] lista dependências não confirmadas como risco central.
- **Impacto: alto** — justificado: sem shaping explícito, path/morph/extrusão e controle por glifo preservando kerning ficam comprometidos; há rotas de contorno (Chrome/Skia), logo não é crítico isolado.
- **Gravidade resultante: alta.**
- **Dependências:** TIP-01, TIP-03, TIP-10, TIP-14.
- **Prevenção:** não prometer recurso dependente de glifo explícito antes da prova de disponibilidade; manter rota Chrome/Skia como comparação.
- **Detecção:** inventário futuro de versões/licenças e prova de shaping idêntico no corpus.
- **Validação:** T-TIP-02.
- **Situação:** não investigado (no ambiente).

#### TIP-03 — Perda de ligaduras e kerning ao animar por unidade
- **Categoria:** ligaduras/kerning.
- **Descrição:** separar palavra em spans/caracteres/sílabas destrói kerning e ligadura entre unidades e pode mudar o advance total [CAT §3]; Cavalry oferece “Force Monospacing” removendo kerning para manter posição ao trocar string, sinal de que o problema é real [CAT §3, doc Cavalry]. Ligadura que vira um glifo só (ex.: “fi”, se a fonte tiver) não tem fronteira interna para stagger **(hipótese dependente da fonte)**.
- **Probabilidade: alta** — justificada: efeito descrito como consequência direta da separação nos documentos; só não ocorre se o layout preservar posições shaped de origem, o que ainda não foi demonstrado.
- **Impacto: alto** — justificado: degrada acabamento profissional em toda palavra animada por letra/sílaba e pode reprovar o teste de eliminação, que inclui ligadura [PROP §8.5]; mitigável por medição de prefixos **(hipótese P3)**.
- **Gravidade resultante: crítica.**
- **Dependências:** TIP-01, TIP-05, TIP-07, TIP-14.
- **Prevenção:** posicionar unidades nas coordenadas do layout inteiro; tratar cluster/ligadura como unidade indivisível; declarar quando kerning é concessão editorial (X1).
- **Detecção:** pares críticos (AV, To, Va, fi/fl se existirem na fonte) antes/durante/depois do stagger; diferença de largura total.
- **Validação:** T-TIP-03.
- **Situação:** parcialmente comprovado (mecanismo documentado; erro residual da mitigação não medido).

#### TIP-04 — Fonte variável ausente, sem eixo útil ou com reflow não controlado
- **Categoria:** fontes variáveis.
- **Descrição:** animar peso/largura/inclinação por seletor exige fonte variável com o eixo desejado; fontes display de edit muitas vezes não são variáveis [CAT §5]. Quando o eixo muda largura, é preciso remediar layout ou decidir layout fixo com deformação visual [PROP §8.5 item 2]; sem isso, palavras vizinhas são empurradas ou colidem. Eixos e `font-variation-settings` são recurso de CSS/OpenType [CAT §5], o que não garante a fonte concreta.
- **Probabilidade: alta** — justificada: a ausência em fontes display é afirmada nos documentos e nenhuma fonte candidata foi nomeada (L4); o reflow é consequência geométrica de mudar advance.
- **Impacto: médio** — justificado: inviabiliza um efeito específico (pulso por peso), não toda a tipografia; há substitutos (escala/tracking/cor), embora com outra leitura visual.
- **Gravidade resultante: alta.**
- **Dependências:** TIP-06, TIP-12, TIP-13; X6.
- **Prevenção:** escolher fonte pela cobertura de eixos + acentos + licença antes de prometer o efeito; declarar política de reflow por cena.
- **Detecção:** inventário de eixos da fonte candidata; largura da frase nos extremos do eixo.
- **Validação:** T-TIP-04.
- **Situação:** em investigação (documental; nenhuma fonte concreta examinada).

#### TIP-05 — Animação por glifo com pivot, cluster e âncora errados
- **Categoria:** animação por glifo.
- **Descrição:** sem anchor point grouping por caractere/palavra/linha, rotação/escala por letra “anda” [CAT §2.1]; sem respeitar cluster de shaping, acento combinante pode se separar da letra-base ao animar **(hipótese a testar)**; índice hierárquico errado faz stagger reiniciar ou não reiniciar por palavra [CAT §2.2].
- **Probabilidade: média** — justificada: o modelo correto é documentado (AE/Rive/Cavalry), mas nenhuma implementação foi demonstrada; erro de pivot/cluster é defeito típico de primeira integração **(hipótese)**.
- **Impacto: alto** — justificado: stagger por glifo é núcleo do lyric video [CAT §3, §20]; defeito aparece em toda entrada de palavra.
- **Gravidade resultante: alta.**
- **Dependências:** TIP-01, TIP-03, TIP-08.
- **Prevenção:** pivot explícito por unidade; unidade mínima = cluster shaped, não codepoint; índices global/na palavra/na linha como dado [CAT §2.2].
- **Detecção:** rotação/escala de palavra acentuada com pivot marcado; comparação de posição final com layout estático.
- **Validação:** T-TIP-05.
- **Situação:** não investigado (no motor; modelo documentado nas ferramentas de referência).

#### TIP-06 — Animação por palavra desestabiliza layout da frase
- **Categoria:** animação por palavra/frase.
- **Descrição:** palavra que entra empurra as outras, quebra de linha muda no meio da frase, palavra-chave ampliada invade margem ou cobre vizinha; [PROP §8.3] exige frase como objeto com layout calculado por estado e palavras animando dentro. Regimes “mostrar tudo” e “selecionar palavra-chave” têm pressões opostas (X9).
- **Probabilidade: média** — justificada: [PESQ ref. 19] mostra acúmulo que empurra palavras como recurso, e [CAT §3] admite “pulo” de advance; sem layout de frase estável, o defeito é esperado em frases longas/rápidas **(hipótese de frequência)**.
- **Impacto: alto** — justificado: afeta leitura da frase inteira e o repouso legível; corrigir depois exige redesenhar estados de layout, não só easing.
- **Gravidade resultante: alta.**
- **Dependências:** TIP-04, TIP-12, SIN-12.
- **Prevenção:** layout de frase por estado, posições finais fixas desde o início quando o efeito é só transform [CAT §3]; largura-alvo e escala para caber declaradas [PROP §8.5 item 6].
- **Detecção:** frase longa entrando palavra a palavra; medir deslocamento de palavras já assentadas.
- **Validação:** T-TIP-06.
- **Situação:** não investigado.

#### TIP-07 — Animação por sílaba fragmenta a palavra e quebra fronteiras tipográficas
- **Categoria:** animação por sílaba (lado tipográfico; lado linguístico em SIN-05).
- **Descrição:** agrupar glifos por sílaba cria fronteiras onde não há espaço: kerning/ligadura entre sílabas, acento sobre vogal da sílaba e leitura da palavra inteira podem sofrer; sílaba curta demais vira piscada ilegível em trecho rápido **(hipótese)**. Nenhuma ferramenta citada tem “sílaba” nativa [CAT §3].
- **Probabilidade: média** — justificada: a fronteira nova é certa por construção; o dano visual depende de fonte, velocidade e efeito (transform leve × separação física).
- **Impacto: médio** — justificado: compromete o diferencial prometido e palavras-herói, mas palavra/frase continuam disponíveis como unidade.
- **Gravidade resultante: média.**
- **Dependências:** TIP-03, TIP-05, SIN-05, SIN-12; X5.
- **Prevenção:** sílaba como agrupamento sobre posições shaped (sem reflow); efeito por sílaba preferencialmente cor/escala leve, não separação; override por palavra.
- **Detecção:** palavras com ditongo/hiato/acentos animadas por sílaba × por palavra, lado a lado.
- **Validação:** T-TIP-07.
- **Situação:** não investigado.

#### TIP-08 — Acentuação PT-BR quebrada, cortada ou deslocada
- **Categoria:** acentuação PT-BR.
- **Descrição:** til, cedilha, acentos agudo/circunflexo/grave e trema histórico podem faltar na fonte (substituição/fallback), ser cortados por caixa/máscara apertada, deslocar-se em deformação/texto em caminho, ou separar-se da base se a entrada vier decomposta (forma combinante) **(hipóteses a testar por fonte/rota)**. [PROP §8.5] exige “acentos do português sem quebra” e o teste de eliminação inclui acentos.
- **Probabilidade: média** — justificada: PT-BR latino é o caso simples para shaping [CAT §1.1], mas fonte display/de época pode ter cobertura parcial e máscara/deformação apertada corta ascendente/diacrítico por geometria.
- **Impacto: crítico** — justificado: erro em “coração/manhã/açaí” é erro de ortografia visível, reprova eliminação e destrói confiança no edit inteiro.
- **Gravidade resultante: alta** (média×crítico).
- **Dependências:** TIP-01, TIP-05, TIP-10, TIP-13.
- **Prevenção:** corpus L2 obrigatório por fonte/rota; margem de caixa para diacríticos; normalização de entrada declarada **(a especificar)**.
- **Detecção:** folha de prova com maiúsculas acentuadas, cedilha, til sobre vogal alta, palavra em máscara e em curva.
- **Validação:** T-TIP-08.
- **Situação:** em investigação (requisito documentado; nenhuma fonte provada).

#### TIP-09 — Textura/vídeo dentro do texto destrói legibilidade ou dessincroniza
- **Categoria:** textura/vídeo dentro do texto.
- **Descrição:** vídeo claro/escuro misturado quebra a forma da letra; mitigação pede overlay, dessaturação ou contorno/sombra segurando a silhueta [CAT §16]. Frame do vídeo-fonte buscado por elemento `<video>` headless pode não ser o frame exato; a rota declarada é extrair frames com ffmpeg [CAT §16, §21]. `background-clip: text` cobre fundo CSS, não resolve vídeo com tempo próprio [CAT §16; PROP §8.4].
- **Probabilidade: alta** — justificada: o conflito contraste×forma é descrito como limitação direta; a busca de frame exato é listada como medição pendente [PEND §11].
- **Impacto: alto** — justificado: preenchimento por vídeo é classificado como núcleo [CAT §20] e é assinatura visual pedida (“letra virando chuva/água” em [PROP §8.4]); ilegível, a cena perde a letra.
- **Gravidade resultante: crítica.**
- **Dependências:** TIP-10, TIP-11, TIP-12, SIN-10.
- **Prevenção:** material com contraste controlado, contorno/sombra de silhueta, frames extraídos deterministicamente, palavra grande/bold para esse efeito **(hipótese de direção)**.
- **Detecção:** mesma palavra sobre vídeo claro, escuro e misto; conferência de frame exibido × frame pedido.
- **Validação:** T-TIP-09.
- **Situação:** parcialmente comprovado (mecanismo e limite documentados; pipeline não demonstrado).

#### TIP-10 — Máscaras e deformações destroem contraforma e identidade da letra
- **Categoria:** máscaras/deformações (warp, displacement, goo, morph, fragmentação, texto em caminho).
- **Descrição:** goo destrói contraformas e detalhes finos [CAT §11]; warp de path com poucos pontos quebra curvas longas sem subdivisão [CAT §5]; morph entre letras diferentes gera auto-interseção e furos são o pior caso [CAT §6]; curva apertada esmaga o lado interno [CAT §9]; máscara sem feather denuncia o truque sobre foto [CAT §15].
- **Probabilidade: alta** — justificada: cada limite é afirmado na seção da própria técnica; são defeitos esperados sem curadoria de fonte/palavra/parâmetro.
- **Impacto: médio** — justificado: atinge cenas de efeito, não toda letra; mas palavra-herói deformada ilegível perde o gancho da cena.
- **Gravidade resultante: alta.**
- **Dependências:** TIP-08, TIP-11, TIP-12.
- **Prevenção:** fonte bold/grande para líquido, subdivisão de Béziers antes do warp, curadoria de pares de morph, correção de tracking por curvatura, feather de máscara [CAT §5, §6, §9, §11, §15].
- **Detecção:** letras com contraforma apertada (a, e, s, o) em cada deformação; leitura em tamanho final e em movimento.
- **Validação:** T-TIP-10.
- **Situação:** parcialmente comprovado (limites documentados; parâmetros seguros não estabelecidos).

#### TIP-11 — Borda/antialiasing serrilhado, borrado ou inconsistente ao animar
- **Categoria:** borda/antialiasing.
- **Descrição:** texto virado textura/atlas/SDF ampliado borra [PEND, “Texto como textura borrada”; PROP §8.5 item 7]; CSS 3D headless sem GPU pode ter aliasing e ordenação de profundidade imperfeita [CAT §8]; fragmento girando serrilha sem supersampling/margem [CAT §10]; blur/glow em área grande custa e pode lavar cor/alpha [CAT §11, §17; PROP §8.4]. Recompressão da plataforma pode agravar **(hipótese, P10/L6)**.
- **Probabilidade: média** — justificada: depende de rota (texto vivo × textura), escala final e efeito; os documentos tratam como risco a provar no tamanho final, não como certeza.
- **Impacto: alto** — justificado: borda é acabamento percebido em toda letra grande; corrigir pode exigir supersampling/pré-render, com custo de tempo.
- **Gravidade resultante: alta.**
- **Dependências:** TIP-09, TIP-10, TIP-12; orçamento L5.
- **Prevenção:** texto vivo/vetor até o último passe quando possível; supersampling opcional por cena pesada [CAT §21]; declarar espaço de cor/alpha [PROP §8.4].
- **Detecção:** palavra grande em escala/rotação/perspectiva a 1080×1920, parada e em movimento, comparando rotas.
- **Validação:** T-TIP-11.
- **Situação:** não investigado (no tamanho final).

#### TIP-12 — Legibilidade perdida em animação (movimento sem repouso)
- **Categoria:** legibilidade em animação.
- **Descrição:** entrada, câmera e efeito ao mesmo tempo impedem ler; Heather, criador de “Word Crimes”, alerta que não dá para ler tipo em movimento nem com câmera em movimento e cuidou da quantidade de animação [PESQ ref. 47]. Overshoot/mola mal amortecida rouba leitura da palavra seguinte [CAT §12]; líquido + leitura simultânea é contraditório [CAT §11].
- **Probabilidade: alta** — justificada: é o risco direto da combinabilidade independente (X7) somada a stagger, blur, deformação e câmera; as referências tratam repouso como regra, não como gosto.
- **Impacto: crítico** — justificado: letra ilegível anula a função do lyric video e reprova o critério eliminatório, mesmo com render tecnicamente correto.
- **Gravidade resultante: crítica.**
- **Dependências:** TIP-06, TIP-07, TIP-09, TIP-10, SIN-12.
- **Prevenção:** regra entra–para–sai; uma palavra destacada por seção quando couber [PESQ ref. 20]; orçamento de movimento por cena **(a especificar)**.
- **Detecção:** leitura cronometrada por pessoa que não conhece a letra **(procedimento futuro)**; tempo de repouso por palavra medido na timeline.
- **Validação:** T-TIP-12.
- **Situação:** parcialmente comprovado (regra documentada por criador/referências; limiares L3 não estabelecidos).

#### TIP-13 — Fonte indisponível, substituída ou sem licença adequada
- **Categoria:** fonte/licença/reprodutibilidade.
- **Descrição:** arquivo, versão e licença da fonte fazem parte do render reproduzível [PEND]; fonte não carregada a tempo em headless pode cair para fallback com métricas diferentes **(hipótese a testar)**; licença descoberta tarde pode impedir uso/postagem. Nenhuma fonte candidata foi nomeada com licença conferida (L4).
- **Probabilidade: média** — justificada: licenças de fontes/bibliotecas são listadas como verificação pendente [CAT §21; PEND], e headless+fonte é ponto frágil citado para propostas web [PROP §9B].
- **Impacto: alto** — justificado: troca de fonte muda layout, identidade e legalidade do edit; pode invalidar cenas aprovadas.
- **Gravidade resultante: alta.**
- **Dependências:** TIP-01, TIP-04, TIP-08, TIP-14.
- **Prevenção:** fonte versionada junto ao projeto, licença registrada antes do uso, espera explícita de carregamento **(a especificar)**, fallback declarado e detectável.
- **Detecção:** render com fonte ausente/atrasada de propósito em ambiente de teste futuro; comparação de métricas.
- **Validação:** T-TIP-13.
- **Situação:** não investigado.

#### TIP-14 — Fonte display/manuscrita sem features OpenType esperadas ou com gesto destruído
- **Categoria:** features estilísticas / lettering.
- **Descrição:** alternates contextuais, ligaduras de manuscrito, swashes e conexão entre letras podem não existir, não ser aplicados pela rota, ou ser destruídos ao animar por glifo (X10). [PROP §8.5] exige features estilísticas; [PESQ refs. 1, 11, 17] mostram identidade dependente de gesto/material. Fonte de época pode ainda não ter acento PT-BR (liga com TIP-08).
- **Probabilidade: média** — justificada: depende inteiramente da fonte concreta ainda não escolhida; o risco é estrutural para manuscrito/display, menor para sans neutra.
- **Impacto: médio** — justificado: perde identidade/assinatura visual, mas texto continua legível em fonte substituta.
- **Gravidade resultante: média.**
- **Dependências:** TIP-02, TIP-03, TIP-08, TIP-13.
- **Prevenção:** provar features na fonte/rota antes de desenhar a cena; quando o gesto mandar, usar path/raster da palavra inteira em vez de glifo vivo **(hipótese de desenho)**.
- **Detecção:** folha de prova de alternates/ligaduras/conexões; palavra manuscrita animada por glifo × inteira.
- **Validação:** T-TIP-14.
- **Situação:** não investigado.

### 2.2 Grupo SINCRONIZAÇÃO MUSICAL

#### SIN-01 — Onset vocal detectado errado (cedo, tarde, falso ou perdido)
- **Categoria:** onsets.
- **Descrição:** nenhum dos quatro documentos nomeia método/ferramenta de detecção de onset vocal; [PROP §8.3] apenas consome onset/duração como dado de entrada. Voz com ataque suave, vibrato, backing e arranjo cheio pode deslocar o onset percebido **(hipótese)**; erro aqui desloca entrada, stagger e ênfase de todas as palavras seguintes se houver propagação.
- **Probabilidade: alta** — justificada: não por defeito conhecido de uma ferramenta específica, mas porque a etapa inteira está não especificada (L1) e MPB cantada inclui ataques suaves e melisma (SIN-06); sem método, o erro é esperado em algum trecho.
- **Impacto: crítico** — justificado: sincronia palavra por palavra é a promessa central do edit; onset errado é percebido como “letra atrasada/adiantada” e reprova a cena musical.
- **Gravidade resultante: crítica.**
- **Dependências:** SIN-04, SIN-06, SIN-08, SIN-09.
- **Prevenção:** dado de onset com origem e confiança registradas; override manual por palavra; tolerância editorial declarada (X8).
- **Detecção:** comparação com marcação manual de referência em trechos representativos; distribuição de erro em ms.
- **Validação:** T-SIN-01.
- **Situação:** não investigado.

#### SIN-02 — Batida/tempo estimado com deriva, síncope ou rubato
- **Categoria:** batidas.
- **Descrição:** grade de batidas pode derivar em performance sem clique, confundir síncope com tempo forte ou falhar em introdução/ponte esparsa **(hipóteses)**; pulso tipográfico ancorado nela passa a brigar com a voz. [PESQ refs. 42, 43] mostram mapeamento objeto/palavra→camada musical como sistema, sem método de estimação.
- **Probabilidade: média** — justificada: trechos dançantes regulares são o caso fácil; MPB com rubato/síncope é o caso que os documentos não tratam.
- **Impacto: alto** — justificado: efeito de pulso/corte no beat errado compromete a cena, embora a letra por onset possa continuar certa se os sinais forem independentes [PROP §8.1].
- **Gravidade resultante: alta.**
- **Dependências:** SIN-03, SIN-07, SIN-08.
- **Prevenção:** batida como sinal corrigível, não verdade única; ancorar ênfase principal no onset vocal quando houver conflito **(regra a aprovar)**.
- **Detecção:** grade estimada × marcação manual por seção; erro acumulado ao longo de 40 s.
- **Validação:** T-SIN-02.
- **Situação:** não investigado.

#### SIN-03 — Envelope de áudio tremido, atrasado ou mal mapeado para propriedade visual
- **Categoria:** envelope.
- **Descrição:** amplitude bruta seguindo escala/tracking/displacement pode tremer a cada transiente, atrasar por suavização excessiva ou saturar no refrão **(hipóteses)**; [PROP §8.1–8.2] propõe sinal alimentando propriedade, sem curva de ataque/liberação, normalização por seção ou limite de amplitude visual.
- **Probabilidade: média** — justificada: o mapeamento é livre por desenho; sem parâmetros provados, tremor/atraso são os dois extremos esperados do ajuste.
- **Impacto: médio** — justificado: degrada efeito reativo e legibilidade (TIP-12), mas pode ser desligado/reduzido por cena sem perder a letra.
- **Gravidade resultante: média.**
- **Dependências:** SIN-01, SIN-02, TIP-12.
- **Prevenção:** suavização ataque/liberação declarada, teto de deslocamento visual, normalização por seção **(a especificar e aprovar visualmente)**.
- **Detecção:** mesma palavra com envelope cru × suavizado; medir tremor em trecho sustentado e atraso no ataque.
- **Validação:** T-SIN-03.
- **Situação:** não investigado.

#### SIN-04 — Alinhamento palavra por palavra erra fronteira, repetição ou palavra alongada
- **Categoria:** palavra por palavra.
- **Descrição:** alinhar letra conhecida ao áudio pode trocar palavras repetidas, comprimir palavra alongada (melisma) ou expandir palavra curta; [PESQ ref. 19] mostra alongamento expressivo de letras conforme duração cantada como recurso, o que pressupõe duração confiável. Método de alinhamento não é nomeado (L1).
- **Probabilidade: alta** — justificada: repetição de refrão e vogal alongada são comuns em MPB e são exatamente os casos ambíguos para alinhamento automático **(hipótese fundamentada no repertório, a medir)**.
- **Impacto: crítico** — justificado: palavra exibida fora do canto é o defeito mais visível do formato; afeta layout, stagger e saída da frase.
- **Gravidade resultante: crítica.**
- **Dependências:** SIN-01, SIN-05, SIN-06, SIN-08.
- **Prevenção:** letra de referência conferida, id estável por ocorrência [PROP §8.3], override por palavra, revisão de refrões repetidos.
- **Detecção:** erro de início/fim por palavra contra marcação manual; taxa de palavras fora da tolerância.
- **Validação:** T-SIN-04.
- **Situação:** não investigado.

#### SIN-05 — Silabificação PT-BR automática diverge da sílaba cantada
- **Categoria:** silabificação PT-BR.
- **Descrição:** ditongo × hiato depende de tonicidade/pronúncia (“história”, “rua”, “saudade”); elisão funde sílabas na fala cantada; nomes próprios/gírias/inglês quebram regras [CAT §3]. Regras-base citadas vêm de páginas de ensino, não de validação em letra cantada [CAT §3, fontes].
- **Probabilidade: alta** — justificada: os próprios documentos listam os casos de divergência e mandam override; sem corpus cantado (L2/L4), erro em palavra-herói é esperado.
- **Impacto: alto** — justificado: sílaba errada quebra ênfase e pode mudar leitura da palavra; contornável por override e por recuar para palavra.
- **Gravidade resultante: crítica.**
- **Dependências:** TIP-07, SIN-04, SIN-06, SIN-08.
- **Prevenção:** regras + dicionário de exceções editável + override por palavra no roteiro [CAT §3]; nunca automático sozinho em palavra-herói.
- **Detecção:** corpus de palavras cantadas com separação de referência ouvida; taxa de acerto por tipo (ditongo, hiato, elisão, nome próprio).
- **Validação:** T-SIN-05.
- **Situação:** em investigação (regras documentadas; acurácia cantada não medida).

#### SIN-06 — Performance cantada foge do texto escrito (elisão, melisma, respiro, improviso)
- **Categoria:** performance cantada.
- **Descrição:** cantor funde palavras, alonga vogal por várias notas, respira no meio da frase, repete sílaba ou improvisa; texto exibido ≠ cantado pode ser recurso intencional [PESQ ref. 16, trocadilho] ou erro. Backing entra sobre a voz principal (SIN-11). Nenhum documento define como representar melisma/elisão no dado de sincronia.
- **Probabilidade: alta** — justificada: é característica normal de performance, não exceção; [CAT §3] já cita elisão e [PESQ] cita alongamento e backing.
- **Impacto: alto** — justificado: força decisão editorial por ocorrência (mostrar escrito, mostrar cantado, alongar, ecoar); sem representação, o motor impõe uma escolha errada em silêncio.
- **Gravidade resultante: crítica.**
- **Dependências:** SIN-01, SIN-04, SIN-05, SIN-11.
- **Prevenção:** campos de ocorrência para alongamento/elisão/eco no dado de entrada **(a especificar)**; decisão registrada por trecho.
- **Detecção:** trechos com melisma/elisão conhecidos; conferência ouvido × tela palavra a palavra.
- **Validação:** T-SIN-06.
- **Situação:** parcialmente comprovado (fenômeno documentado; representação no motor não especificada).

#### SIN-07 — Eventos musicais mal segmentados (seção, entrada de instrumento, virada)
- **Categoria:** eventos musicais.
- **Descrição:** troca de mundo/paleta/hierarquia marca refrão e virada [PESQ, padrões item 9]; se o evento (refrão, ponte, entrada de instrumento) for marcado no compasso errado, a cena troca cedo/tarde e o gancho perde força. Segmentação é em parte julgamento editorial, não só detecção **(hipótese)**.
- **Probabilidade: média** — justificada: seções claras são fáceis; introduções, pontes e viradas graduais são ambíguas e nenhum critério foi especificado.
- **Impacto: médio** — justificado: afeta estrutura e retenção do edit, mas letra palavra a palavra pode permanecer sincronizada.
- **Gravidade resultante: média.**
- **Dependências:** SIN-02, SIN-08.
- **Prevenção:** eventos nomeados e corrigíveis [PROP §8.3]; marcação editorial aprovada antes da composição.
- **Detecção:** eventos marcados × audição de referência; diferença em compassos/segundos por tipo de evento.
- **Validação:** T-SIN-07.
- **Situação:** não investigado.

#### SIN-08 — Override manual insuficiente, trabalhoso ou inconsistente
- **Categoria:** override manual.
- **Descrição:** todos os documentos pressupõem correção humana (sílaba [CAT §3], onset/palavra por implicação em [PROP §8.3]), mas nenhum especifica interface, granularidade, tempo por edit, versionamento nem o que acontece quando o trecho da música muda e os overrides absolutos ficam órfãos. Eventos ancorados sobrevivem à troca de trecho; keyframe absoluto, não [PROP §8.3].
- **Probabilidade: alta** — justificada: se SIN-01/SIN-04/SIN-05 têm probabilidade alta, override será usado sempre; sem desenho, o custo recai em retrabalho manual por edit **(hipótese operacional)**.
- **Impacto: alto** — justificado: determina se o motor acelera ou trava a produção; override perdido/inconsistente reintroduz erro já corrigido.
- **Gravidade resultante: crítica.**
- **Dependências:** SIN-01, SIN-04, SIN-05, SIN-07, SIN-10.
- **Prevenção:** override por id estável de palavra/sílaba/evento, com origem (automático/manual) registrada e reaplicável após reanálise **(a especificar)**.
- **Detecção:** cronometrar correção de um trecho representativo; trocar o corte da música e verificar sobrevivência dos overrides.
- **Validação:** T-SIN-08.
- **Situação:** não investigado.

#### SIN-09 — Quantização de frame e divergência prévia × final deslocam a sincronia
- **Categoria:** amostragem temporal.
- **Descrição:** onset não cai em fronteira de frame; motor precisa decidir amostragem (frame mais próximo ou sub-frame) de forma consistente entre prévia e final [PROP §8.3]. Posterize temporal intencional (~12 fps [PESQ ref. 7]) e fps de saída não declarado nos documentos podem somar deslocamento percebido **(hipótese)**.
- **Probabilidade: média** — justificada: a quantização é certa por construção; o dano depende de fps, velocidade da frase e tolerância editorial (X8).
- **Impacto: médio** — justificado: deslocamento de meio frame é pequeno isolado, mas prévia aprovada diferente do final quebra confiança no processo.
- **Gravidade resultante: média.**
- **Dependências:** SIN-01, SIN-10, SIN-12.
- **Prevenção:** segundos float como verdade, regra de amostragem única e declarada, mesma origem de tempo em prévia/final [PROP §8.3].
- **Detecção:** onsets em fases diferentes do frame; comparar frame de entrada prévia × final.
- **Validação:** T-SIN-09.
- **Situação:** em investigação (regra proposta; fps/tolerância não definidos).

#### SIN-10 — Origem de tempo do áudio diverge entre análise, render e mux final
- **Categoria:** timeline/mux.
- **Descrição:** corte do trecho, silêncio inicial, taxa de amostragem, atraso de codificação ou mux pelo ffmpeg a partir de origem diferente podem deslocar toda a letra por um offset constante; [PROP §8.3] exige mesma origem de tempo e proíbe “ajustar no ouvido” depois, mas nenhum documento especifica como provar o offset zero.
- **Probabilidade: média** — justificada: offset constante é defeito clássico de pipeline com corte+mux **(hipótese)**; a exigência está documentada, a prova não.
- **Impacto: alto** — justificado: desloca o edit inteiro; se detectado só após aprovação visual, força re-render e reaprovação.
- **Gravidade resultante: alta.**
- **Dependências:** SIN-08, SIN-09, TIP-09.
- **Prevenção:** origem de tempo única registrada, trecho cortado com metadado de offset, conferência automática de offset **(a especificar)**.
- **Detecção:** sinal de referência (clique/marca) no início do trecho atravessando análise→render→mux; medir deslocamento final.
- **Validação:** T-SIN-10.
- **Situação:** não investigado.

#### SIN-11 — Vozes múltiplas (backing, coro, dueto) sem camada nem onset próprios
- **Categoria:** performance/camadas vocais.
- **Descrição:** backing aparece como eco tipográfico em referências [PESQ refs. 20, 25], mas o modelo de dados citado não separa vozes; onset único mistura principal e apoio, eco entra junto ou some, e palavra repetida pelo coro pode ser alinhada à ocorrência errada.
- **Probabilidade: média** — justificada: backing é comum, mas nem todo trecho/edit o destaca; o risco aparece quando a direção quer o eco.
- **Impacto: médio** — justificado: perde recurso expressivo e pode gerar palavra fantasma; voz principal pode seguir correta.
- **Gravidade resultante: média.**
- **Dependências:** SIN-04, SIN-06, SIN-08; lacuna L7.
- **Prevenção:** camada vocal como campo da ocorrência (principal/apoio/coro) com onset próprio ou derivado declarado **(a especificar)**.
- **Detecção:** trecho com backing audível; conferir eco visual × entrada do apoio.
- **Validação:** T-SIN-11.
- **Situação:** não investigado.

#### SIN-12 — Densidade da frase excede tempo de leitura e de assentamento
- **Categoria:** sincronização × legibilidade.
- **Descrição:** em trecho rápido, stagger + mola + saída da frase anterior competem pelo mesmo intervalo; palavra assenta quando a próxima já entrou, sem repouso [PESQ ref. 47; CAT §12]. Seleção de palavra-chave [PESQ ref. 18] e destaque único [PESQ ref. 20] são respostas editoriais que o regime palavra-por-palavra integral não prevê (X9).
- **Probabilidade: alta** — justificada: refrão rápido e fala rítmica rápida são citados nas referências [PESQ ref. 15]; sem orçamento de movimento, o estouro é esperado nesses trechos.
- **Impacto: alto** — justificado: ilegibilidade por densidade anula sincronia tecnicamente certa (liga TIP-12).
- **Gravidade resultante: crítica.**
- **Dependências:** TIP-06, TIP-07, TIP-12, SIN-09.
- **Prevenção:** duração de entrada proporcional ao intervalo até a próxima palavra com teto; regime de seleção/destaque para trecho rápido **(a aprovar)**; repouso mínimo declarado (L3).
- **Detecção:** medir repouso por palavra em trecho rápido; leitura por pessoa sem conhecer a letra.
- **Validação:** T-SIN-12.
- **Situação:** parcialmente comprovado (regra de repouso documentada; limiares não estabelecidos).


---


## 2.2 Renderização e composição audiovisual
## 2. Riscos — Renderização (REN) e Composição audiovisual (COM)

Formato por risco: **Categoria · Descrição · Probabilidade (justificada) ·
Impacto (justificado) · Gravidade · Dependências · Prevenção · Detecção ·
Validação · Situação.** Situação usa só: não investigado / em investigação /
parcialmente comprovado / comprovado. “Parcialmente comprovado” aqui significa
evidência documental/inventário parcial, nunca medição de desempenho.

### 2.1 Renderização

**REN-01 — Ausência de GPU e indisponibilidade de contexto WebGL/WebGPU.**
Categoria: compatibilidade de backend. Descrição: sem GPU e com navegador
não localizado na checagem ([EFE] §1 × [TEC] §2), o contexto pode nem ser
criado headless, ou só com opt-in explícito de software rendering
([DES] §7.2; [EFE] §22). Probabilidade: **Alta** — há contradição documental
direta sobre o próprio executável. Impacto: **Crítico** — propostas A/B/C
([ARQ] §9) e qualquer passe shader dependem disso; falha tardia invalida
escolha de rasterizador. Gravidade: **Crítica**. Dependências: inventário do
navegador, versão/flags. Prevenção: não assumir navegador/GPU; tratar backend
como variável e manter caminho CPU sem navegador como hipótese comparável.
Detecção: inventário futuro de executável/versão/contexto/backend efetivo.
Validação: T-REN-01. Situação: **em investigação** (contradição registrada,
sem resolução).

**REN-02 — WebGL/WebGPU em software (SwiftShader) mais lento que CPU direta.**
Categoria: desempenho. Descrição: shader full-res em emulação paga tradução
de API, JIT, cópias de textura e leitura de volta, competindo pela mesma CPU
([DES] §7.2; [EFE] §22); pode perder para Skia CPU/libvips/FFmpeg/NumPy no
mesmo passe. Probabilidade: **Alta** para cadeias de filtros full-res;
**Média** para passe único simples (hipótese dos documentos, sem medição).
Impacto: **Alto** — tempo/frame inviável no final mesmo com prévia bonita
([PEN] §11). Gravidade: **Alta**. Dependências: REN-01, nº de passes/área.
Prevenção: orçamento de passes, resolução reduzida para luz/blur, ROI.
Detecção: medição futura s/frame por passe e por backend. Validação:
T-REN-02. Situação: **não investigado** (sem benchmark).

**REN-03 — WebGPU imaturo no Linux headless e fallback silencioso.**
Categoria: compatibilidade/maturidade. Descrição: disponibilidade WebGPU por
SO desigual, Linux “em progresso” no anúncio citado, renderer WebGPU de
biblioteca descrito como experimental com fallback WebGL2 ([TEC] §5.4–§5.5);
fallback silencioso muda custo/qualidade sem mudar a cena. Probabilidade:
**Alta** de comportamento diferente do esperado/documentado para desktop.
Impacto: **Alto** se o núcleo apostar em compute/WebGPU; **Médio** se for
evolução atrás de abstração. Gravidade: **Alta**. Dependências: REN-01/02.
Prevenção: registrar backend efetivo por render; não depender de compute na
primeira versão (hipótese a validar). Detecção: log de adapter/backend +
comparação visual entre backends. Validação: T-REN-03. Situação:
**parcialmente comprovado** (maturidade documental), compatibilidade local
**não investigada**.

**REN-04 — Divergência entre backends de software e variantes de superfície.**
Categoria: compatibilidade/reprodutibilidade. Descrição: SwiftShader como
driver × fallback WebGL, llvmpipe, ANGLE, CanvasKit WebGL2 × Skia CPU
(X5), FFmpeg com/sem filtros de hardware — mesmo pedido pode executar em
caminhos diferentes com custo, precisão e cor diferentes ([DES] §7.2;
[TEC] §5.11; [EFE] §1, §22). Probabilidade: **Média-Alta** — variantes são
citadas sem estado local. Impacto: **Alto** — resultado não reproduzível e
comparação entre propostas inválida. Gravidade: **Alta**. Dependências:
REN-01, registro de versões/flags. Prevenção: fixar e registrar backend,
flags e versões por render ([DES] §7.4.6). Detecção: matriz futura
backend×cena com hash/diferença visual. Validação: T-REN-04. Situação:
**não investigado**.

**REN-05 — Captura headless íntegra (frame preto, buffer limpo, fonte/vídeo atrasado).**
Categoria: correção de captura. Descrição: captura WebGL/WebGPU pode vir
preta ou limpa após composição, exigir leitura explícita; frame capturado
antes de fonte/imagem/vídeo resolver é erro silencioso ([DES] §7.2, §7.4.4;
[EFE] §22). Probabilidade: **Média-Alta** — armadilha conhecida citada nos
documentos, sem prova local. Impacto: **Crítico** — frame errado sem erro
aparente contamina o vídeo inteiro. Gravidade: **Crítica**. Dependências:
REN-01, disciplina de assets resolvidos. Prevenção: captura explícita
pós-pintura, barreira de prontidão de assets, verificação de frame não-vazio.
Detecção: padrões de teste com cor/posição conhecidas e comparação pixel a
pixel futura. Validação: T-REN-05. Situação: **não investigado**.

**REN-06 — Custo de passes full-res: blur, bloom/glow e pós empilhado.**
Categoria: desempenho/memória. Descrição: cada passe a 1080×1920 relê/re­escreve
~8,3 MB (RGBA8) ou ~33 MB (float); oito passes ≈16,6 Mpx/frame antes da
fonte ([DES] §7.1; [EFE] §1, §3–§4). Blur de raio grande, `shadowBlur`,
`feGaussianBlur` e bloom full-res são os casos caros citados. Probabilidade:
**Alta** de estourar orçamento ainda indefinido se houver vários passes
full-res (aritmética de área, não medição). Impacto: **Alto** — final lento
ou qualidade reduzida às pressas. Gravidade: **Alta**. Dependências:
orçamento do usuário ([PEN] §11), REN-10. Prevenção: blur/bloom em 1/2–1/4
res, pirâmide, ROI, envelope temporal (efeito caro só no impacto)
([EFE] §23.6). Detecção: perfil futuro por passe (tempo, bytes trafegados
estimados por contagem de passes). Validação: T-REN-06. Situação:
**parcialmente comprovado** (conta de área), custo real **não investigado**.

**REN-07 — Displacement, refração e iluminação com muitas amostras.**
Categoria: desempenho/qualidade. Descrição: displacement/refração são passe
de amostragem full-res com mapa ([EFE] §6, §11); god rays radiais exigem N
amostras ao longo do raio ([EFE] §13); `feTurbulence`/`feDisplacementMap`/
lighting SVG são classificados como custo muito alto ([EFE] §22); fluido
solver multiplica iterações×células ([EFE] §21). Probabilidade: **Alta** de
custo alto em full-res/tempo real nesta CPU (hipótese consistente entre
frentes); **Média** offline em resolução reduzida/pré-render. Impacto:
**Alto** — efeito-assinatura pode inviabilizar o render ou sair com banding/
smear. Gravidade: **Alta**. Dependências: REN-02/06/08, qualidade do mapa.
Prevenção: mapa suave em meia resolução, margem de borda, pré-render de
loop, fake antes de solver. Detecção: varredura futura amostras×resolução×
qualidade. Validação: T-REN-07. Situação: **não investigado**.

**REN-08 — Processamento por região (ROI) incorreto: halo, corte e margem insuficiente.**
Categoria: correção/qualidade. Descrição: ROI/bounding box reduz custo
([DES] §7.1; [EFE] §23.6), mas efeito com suporte espacial (blur, glow,
displacement, refração, sombra) precisa de margem ≥ alcance do efeito;
margem curta corta halo, desloca amostragem para fora da região e cria
emenda visível. Probabilidade: **Média** — regra citada sem quantificação de
margem. Impacto: **Médio-Alto** — defeito local difícil de atribuir (parece
“efeito errado”). Gravidade: **Média-Alta**. Dependências: REN-06/07,
COM-05. Prevenção: margem derivada dos parâmetros do efeito, registrada por
passe. Detecção: comparar futuro ROI×quadro inteiro pixel a pixel.
Validação: T-REN-08. Situação: **não investigado**.

**REN-09 — Cache e pré-render com invalidação incorreta (resultado velho).**
Categoria: correção/reprodutibilidade. Descrição: cache de camada estática,
máscara, depth, mapa, loop e textura ([DES] §7.3; [EFE] §23.1) só é seguro
com chave que inclua asset, parâmetros, tempo, resolução/perfil e versão;
chave incompleta devolve frame de outro estado sem erro. Probabilidade:
**Média** — benefício consensual, especificação de chave ausente nos
documentos. Impacto: **Alto** — erro silencioso e intermitente, pior em
render paralelo/retomado. Gravidade: **Alta**. Dependências: REN-11/12,
COM-04. Prevenção: chave completa e versionada, invalidação explícita ao
mudar entrada. Detecção: testes futuros de mutação de parâmetro/asset com
cache quente × frio. Validação: T-REN-09. Situação: **não investigado**.

**REN-10 — Memória máxima: frames float, passes simultâneos e processos paralelos.**
Categoria: memória. Descrição: frame float ~33 MB, vários buffers/passes,
assets grandes, abas/processos de render paralelo e RAM local ~7,8 GiB com
pouca folga no inventário ([EFE] §1; [DES] §7.1; [PEN] §11.5). Probabilidade:
**Média-Alta** de pressão de memória/swap ao paralelizar ou usar float sem
orçamento. Impacto: **Alto** — lentidão não linear, falha de alocação, render
perdido. Gravidade: **Alta**. Dependências: REN-06/11, COM-08 (float×8-bit).
Prevenção: orçamento de buffers, 8-bit onde bastar, limite de paralelismo
por memória. Detecção: pico futuro de RSS por configuração. Validação:
T-REN-10. Situação: **parcialmente comprovado** (inventário instantâneo),
comportamento sob carga **não investigado**.

**REN-11 — Paralelismo com contenção, ordem e estado compartilhado.**
Categoria: desempenho/determinismo. Descrição: render por fatias de frames
promete ganho ([TEC] §5.14), mas núcleos reais, custo por processo e
disciplina de estado (seed por identidade, sem acumulação entre frames)
decidem o ganho e a igualdade do resultado ([DES] §7.4; [PEN] §11.5).
Probabilidade: **Média** de ganho sublinear ou divergência se houver estado
oculto. Impacto: **Alto** — prévia/final diferentes por ordem, ou paralelismo
que não acelera. Gravidade: **Alta**. Dependências: REN-09/10/14.
Prevenção: frame como função pura, seed por id+frame, sem estado entre
fatias. Detecção: futuro serial×paralelo×fora-de-ordem com comparação de
frames. Validação: T-REN-11. Situação: **não investigado**.

**REN-12 — Renderização seletiva e prévia divergentes do final.**
Categoria: correção de processo. Descrição: prévia em 540×960/qualidade
reduzida e render só do trecho alterado ([DES] §7.4.5, §7.5) podem aprovar
movimento/sincronia que o final não reproduz (blur, máscara, texto e
amostragem mudam com escala). Probabilidade: **Média** — regra “mesmo modelo,
dois orçamentos” é desenho, não equivalência provada. Impacto: **Alto** —
aprovação da prévia deixa de valer ([DES] §7.5). Gravidade: **Alta**.
Dependências: REN-08/09, perfil de qualidade. Prevenção: mesmo modelo/código,
perfil só com parâmetros declarados. Detecção: comparação futura prévia
ampliada×final nos mesmos `t`. Validação: T-REN-12. Situação:
**não investigado**.

**REN-13 — Preparação de assets: decodificação, escala, upload e frame exato de vídeo.**
Categoria: desempenho/correção de mídia. Descrição: vídeo-fonte decodificado/
escalado duas vezes, textura 1080×1920 subida por frame, texto dinâmico
rasterizado+upload e busca de frame exato são custos/erros citados
([DES] §7.3; [TEC] §5.3, §5.6; [ARQ] §8.4; [PEN] §11.4). Probabilidade:
**Alta** de custo relevante sem pré-escala/cache; **Média** de frame de vídeo
errado por busca imprecisa. Impacto: **Alto** — gargalo fora do “efeito” e
dessincronia silenciosa. Gravidade: **Alta**. Dependências: inventário de
assets, REN-05/09. Prevenção: variantes pré-escaladas ao tamanho de uso,
decodificação única, tempo de vídeo como propriedade. Detecção: perfil
futuro decode/escala/upload separados do passe de efeito; verificação de
frame-fonte por marcador. Validação: T-REN-13. Situação:
**não investigado**.

**REN-14 — Reprodutibilidade entre execuções, versões e máquinas.**
Categoria: determinismo. Descrição: navegador, fontes, FFmpeg e bibliotecas
mudam shaping, reamostragem e cor; aleatoriedade e simulação precisam de
seed/forma fechada ([DES] §7.4; [TEC] §5.8 ressalva de versão).
Probabilidade: **Média** dentro do mesmo ambiente registrado; **Alta** entre
versões/máquinas sem registro. Impacto: **Médio-Alto** — correção de trecho
não casa com o restante, regressão visual indetectável. Gravidade: **Alta**.
Dependências: REN-04/09/11. Prevenção: manifesto de render (versões, flags,
fontes, seeds, parâmetros). Detecção: re-render futuro idêntico e com uma
versão alterada, comparando frames. Validação: T-REN-14. Situação:
**não investigado**.

**REN-15 — Escalabilidade: resolução, fps, duração e nº de elementos.**
Categoria: desempenho. Descrição: custo cresce com pixels×frames×passes e
com elementos (nós DOM/SVG, máscaras, partículas, sprites) ([TEC] §5.1,
§5.6; [DES] §7.1; [EFE] §20); 40 s/30 fps já são 1.200 frames, e saída
“evoluível” pode subir resolução/fps ([TEC] §2). Probabilidade: **Alta** de
crescimento pelo menos linear no termo de área; ponto de quebra (memória,
batching, máscaras) desconhecido. Impacto: **Alto** — formato futuro
inviável sem redesenho. Gravidade: **Alta**. Dependências: REN-06/10/11,
decisão de formato do usuário. Prevenção: resolução/fps como parâmetros,
limites declarados por perfil. Detecção: varredura futura de escala com
curvas tempo/memória. Validação: T-REN-15. Situação: **parcialmente
comprovado** (aritmética), curvas reais **não investigadas**.

### 2.2 Composição audiovisual

**COM-01 — Árvore de cena: ordem de desenho e transform herdado ambíguos.**
Categoria: modelo de cena. Descrição: camadas/árvore dão ordem óbvia e
transform herdado grupo→elemento→palavra→glifo ([ARQ] §8.1–§8.2), mas
aninhamento profundo, ponto de ancoragem, escala x/y e ordem entre irmãos
podem produzir deslocamento/escala inesperados e “pré-composições ilegíveis”
([ARQ] §8.1). Probabilidade: **Média** — modelo proposto, sem semântica
formal nos documentos. Impacto: **Alto** — todo elemento herda o erro.
Gravidade: **Alta**. Dependências: COM-06/09. Prevenção: semântica declarada
de ordem, âncora e herança; inspeção por elemento. Detecção: cena futura com
transforms conhecidos e posições esperadas calculadas à mão. Validação:
T-COM-01. Situação: **não investigado**.

**COM-02 — Grafo de efeitos: ordem, ramificação, ciclos e custo de avaliação.**
Categoria: modelo de efeitos. Descrição: grafo por elemento/grupo permite
cadeia ordenada e ramificável ([ARQ] §8.1), mas ordem de merge precisa ser
derivada, ciclos/realimentação (ex.: refração lendo o fundo composto) e
reavaliação de subgrafo compartilhado podem gerar resultado errado ou custo
multiplicado. Probabilidade: **Média** — poder do grafo é consensual, regras
de avaliação não estão especificadas. Impacto: **Alto** — efeito combinável
vira espaguete ou passe duplicado ([ARQ] §8.1; [EFE] §11). Gravidade:
**Alta**. Dependências: COM-04/05, REN-06/09. Prevenção: grafo acíclico por
regra declarada, ordem explícita, memoização de subgrafo. Detecção: grafos
futuros com ramificação/reuso e contagem de avaliações. Validação: T-COM-02.
Situação: **não investigado**.

**COM-03 — Grafo de valores/sinais: amostragem, latência e ciclo de controle.**
Categoria: modelo de tempo/sinal. Descrição: onsets, envelope, batida e
ligação valor→valor alimentam propriedades ([ARQ] §8.1–§8.3); onset fora da
fronteira de frame, atraso de um frame, suavização e ligação circular podem
dessincronizar letra/efeito da música. Probabilidade: **Média-Alta** —
sincronia palavra por palavra é requisito central e amostragem sub-frame é
decisão ainda aberta ([ARQ] §8.3). Impacto: **Crítico** — defeito percebido
como “fora da batida” mesmo com imagem bonita. Gravidade: **Crítica**.
Dependências: dados de onset, REN-12. Prevenção: tempo em segundos como
verdade, regra de amostragem explícita e igual prévia/final, eventos nomeados.
Detecção: sinal futuro com impulsos em tempos conhecidos e leitura do valor
por frame. Validação: T-COM-03. Situação: **não investigado**.

**COM-04 — Compartilhamento de texturas/máscaras: aliasing, mutação e vida útil.**
Categoria: reuso de recurso. Descrição: mesma textura/máscara alimentando
vários lugares é a vantagem do grafo ([ARQ] §8.1; [EFE] §15, §23.1), mas
mutação por um consumidor, resolução/escala compartilhada inadequada e
liberação prematura contaminam todos os usos. Probabilidade: **Média** —
reuso recomendado sem contrato de imutabilidade/vida útil. Impacto: **Alto**
— defeito aparece longe da causa. Gravidade: **Alta**. Dependências:
REN-09, COM-02. Prevenção: recurso compartilhado imutável/versionado,
variantes por escala declaradas. Detecção: futuro dois consumidores com
parâmetros distintos sobre o mesmo recurso. Validação: T-COM-04. Situação:
**não investigado**.

**COM-05 — Combinação independente de efeitos que interagem (não comutam).**
Categoria: semântica de efeitos. Descrição: material, textura, deformação,
máscara, iluminação, sombra, profundidade, perspectiva, movimento e
sincronia “independentes” ([ARQ] preâmbulo, §8.2) interagem na prática:
blur antes/depois da máscara, displacement antes/depois do glow, blend em
ordens distintas produzem imagens e custos diferentes; independência de
parâmetro não garante independência de resultado. Probabilidade: **Alta** —
interação é propriedade matemática dessas operações, não defeito raro.
Impacto: **Alto** — vocabulário combinável imprevisível e empilhamento sem
direção ([PEN] “Qualidade percebida”). Gravidade: **Alta**. Dependências:
COM-02/07/08, REN-06/07. Prevenção: ordem canônica declarada por família de
efeito e receitas nomeadas, não pilha livre sem regra. Detecção: matriz
futura de pares de efeitos nas duas ordens. Validação: T-COM-05. Situação:
**parcialmente comprovado** (não-comutatividade é conhecida; magnitude visual
neste vocabulário **não investigada**).

**COM-06 — Transformações e perspectiva/2.5D: amostragem, legibilidade e plano único.**
Categoria: geometria. Descrição: homografia mapeia plano em plano, não curva
superfície; ampliar região pequena borra; perspectiva forte destrói leitura
do texto; CSS 3D, FFmpeg `perspective` e warp próprio podem amostrar
diferente ([EFE] §19; [ARQ] §8.2, §8.5.5). Probabilidade: **Média** de
borrão/ilegibilidade ou divergência entre caminhos. Impacto: **Médio-Alto**.
Gravidade: **Média-Alta**. Dependências: REN-04, COM-01/09. Prevenção:
asset com resolução sobrando, limite de perspectiva para letra, caminho
único declarado por uso. Detecção: grade/texto futuro em perspectiva
crescente nos caminhos candidatos. Validação: T-COM-06. Situação:
**não investigado**.

**COM-07 — Alpha: premultiplicação, franjas e máscara com borda suave.**
Categoria: cor/alpha. Descrição: blur/redimensionamento de RGBA não
premultiplicado cria franja clara/escura em recorte; feather de máscara e
morfologia alteram borda ([EFE] §3, §15; [ARQ] §8.4). Probabilidade: **Alta**
se convenções misturarem foto, vídeo, recorte e letra sem padrão — erro
clássico citado nas frentes. Impacto: **Alto** — recorte “sujo” denuncia
colagem. Gravidade: **Alta**. Dependências: COM-04/08, qualidade da
rotoscopia. Prevenção: alpha premultiplicado padronizado e declarado em
toda fronteira. Detecção: recorte futuro sobre fundos claro/escuro/saturado
com inspeção de borda. Validação: T-COM-07. Situação: **parcialmente
comprovado** (mecanismo conhecido), conformidade do pipeline **não
investigada**.

**COM-08 — Espaços de cor: sRGB 8-bit × linear float, banding e blend lavado.**
Categoria: cor. Descrição: soma de luz/bloom em sRGB 8-bit estoura/lava,
gradiente banding sem grain/dither, conversão foto/vídeo/textura/letra sem
declaração gera inconsistência; linear float custa memória/CPU (X7)
([ARQ] §8.4; [EFE] §4, §8, §16, §22). Probabilidade: **Alta** de algum
artefato se espaço não for decidido; **Média** mesmo decidido, por fontes
heterogêneas. Impacto: **Alto** visual, **Médio** de custo. Gravidade:
**Alta**. Dependências: REN-10, COM-07/11. Prevenção: espaço de trabalho
declarado, joelho suave em threshold, grain/dither controlado. Detecção:
gradientes e somas de luz futuros em 8-bit×float. Validação: T-COM-08.
Situação: **não investigado** (decisão aberta).

**COM-09 — Profundidade e oclusão: parallax, depth e texto atrás de objeto.**
Categoria: profundidade. Descrição: parallax por camadas é barato e
controlável; 2.5D com depth revela buracos onde fundo estava ocluído e pede
preenchimento; depth de IA erra borda fina/transparência/ilustração e treme
por frame; texto atrás de artista depende de alpha de qualidade
([EFE] §14, §19; [PEN] “Texto atrás de objeto/artista”). Probabilidade:
**Alta** de buraco/erro de borda em 2.5D sem tratamento; **Média** em
parallax por camadas. Impacto: **Alto** — quebra ilusão de profundidade.
Gravidade: **Alta**. Dependências: COM-01/06/10, licença/presença de modelo
se IA. Prevenção: depth manual por camada como hipótese comparável, margem/
inpainting declarados, cache por asset. Detecção: cena futura com oclusão
conhecida e movimento de câmera crescente. Validação: T-COM-09. Situação:
**não investigado**.

**COM-10 — Máscara temporal: flicker, suavização e consistência entre frames.**
Categoria: máscara/tempo. Descrição: máscara de vídeo/segmentação sem
suavização temporal cintila na borda; suavizar demais atrasa a máscara em
relação ao sujeito ([EFE] §15, §17). Probabilidade: **Média-Alta** em vídeo
com movimento; **Baixa** em foto parada (inferência única). Impacto:
**Alto** — borda tremendo é defeito muito visível em tela cheia. Gravidade:
**Alta**. Dependências: COM-07/09, REN-13. Prevenção: máscara como asset
cacheado com tratamento temporal declarado. Detecção: sequência futura com
borda em movimento e métrica de variação de alpha entre frames. Validação:
T-COM-10. Situação: **não investigado**.

**COM-11 — Blend modes divergentes entre backends (FFmpeg × Canvas × shader).**
Categoria: equivalência visual. Descrição: nem todo modo FFmpeg tem
equivalente idêntico no Canvas; compor em dois lugares pode sair diferente
na mesma cena ([EFE] §16). Probabilidade: **Média** — divergência é alerta
documental, magnitude por modo desconhecida. Impacto: **Médio-Alto** —
prévia em um backend não aprova final em outro. Gravidade: **Média-Alta**.
Dependências: REN-04/12, COM-08. Prevenção: declarar onde cada blend
acontece; tabela de equivalência medida. Detecção: matriz futura modo×
backend com diferença máxima/média. Validação: T-COM-11. Situação:
**não investigado**.

**COM-12 — Preenchimento e refração dependentes de ordem de composição.**
Categoria: ordem/material. Descrição: textura/vídeo dentro de letra/forma
exige máscara+material no mesmo mecanismo ([ARQ] §8.4); refração só refrata
o que já foi composto atrás e exige fundo pronto antes do elemento refrator
([EFE] §11); sombra/brilho/glow da letra interagem com preenchimento
([ARQ] §8.5.4). Ordem errada produz preenchimento vazando, refração de fundo
incompleto ou brilho sobre a letra. Probabilidade: **Média** — mecanismos
descritos sem ordem canônica. Impacto: **Alto** — atinge a letra
protagonista. Gravidade: **Alta**. Dependências: COM-02/05/07. Prevenção:
receita ordenada fundo→máscara→material→efeito→brilho como hipótese a
validar. Detecção: cena futura variando só a ordem. Validação: T-COM-12.
Situação: **não investigado**.

---


## 2.3 Mídia real e operação/manutenção
## 2. Riscos — grupo MÍDIA REAL (MID-)

### MID-01 — Fotografia insuficiente para o quadro vertical
- **Categoria:** Mídia real / fotografia.
- **Descrição:** Foto de arquivo com resolução, nitidez ou enquadramento
  insuficientes para 1080×1920 (ou para zoom/parallax/perspectiva), orientação
  EXIF ignorada, ou recorte vertical que amputa o sujeito; upscale disfarçado
  de detalhe.
- **Probabilidade:** Alta — nenhum documento inventaria o acervo (resolução,
  orientação, alpha); REF pressupõe material existente reutilizável (REF 11, 18,
  21) e CAT §19 alerta que ampliar região pequena em perspectiva borra.
- **Impacto:** Alto — foto é protagonista em colagem MPB; borrão/moire/amputação
  aparecem em todo frame e não se corrigem com efeito.
- **Gravidade:** Alta.
- **Dependências:** Inventário do acervo; regra de reenquadramento; MID-12.
- **Prevenção:** Ficha por asset (dimensões reais, orientação, uso máximo
  permitido: fundo, recorte, tela cheia, zoom) antes de compor; nunca prometer
  zoom além do fator validado.
- **Detecção:** Inspeção em 100% no tamanho final de uso; comparação antes/depois
  do reenquadramento.
- **Validação:** Teste T-MID-01.
- **Situação:** Aberto; acervo não inventariado nos documentos.

### MID-02 — Vídeo-fonte: frame exato, VFR e timebase
- **Categoria:** Mídia real / vídeo.
- **Descrição:** Busca de frame exato falha ou é cara (codecs com GOP longo,
  frame rate variável, timebase irregular, frames duplicados/descartados na
  conversão de fps); o frame capturado não é o frame do tempo pedido.
- **Probabilidade:** Alta — PEN §11(4) lista busca de frame exato e custo de
  decodificação/escala como medição pendente; TEC §5.14 admite o risco no vídeo
  do navegador; DES §7.4(4) chama frame antes do asset resolvido de "frame
  errado silencioso".
- **Impacto:** Crítico — dessincronia com a letra, frame repetido no impacto da
  batida e irreprodutibilidade entre renders.
- **Gravidade:** Crítica.
- **Dependências:** Caminho de decodificação (FFmpeg × elemento de vídeo);
  MID-03; OPE-02.
- **Prevenção:** Tratar vídeo-fonte como sequência endereçável por índice de
  frame com timebase registrada; normalizar VFR na preparação quando necessário,
  registrando a transformação.
- **Detecção:** Hash/assinatura de frames conhecidos em tempos conhecidos;
  contagem de duplicados.
- **Validação:** Teste T-MID-02.
- **Situação:** Aberto e não demonstrado em nenhum caminho.

### MID-03 — Sincronização de mídia com onset e com o relógio do edit
- **Categoria:** Mídia real / sincronização.
- **Descrição:** Vídeo, loop, textura animada ou máscara pré-renderizada fora de
  fase com palavra/sílaba/batida: quantização para frame (a 30 fps, 33,3 ms por
  frame — conta, não medição), drift acumulado em trecho longo, loop com emenda
  fora do compasso, offset inicial não registrado.
- **Probabilidade:** Alta — TEC §2 assume onset como dado preciso sem discutir
  precisão; REF 40/43 exigem sincronia fina sustentada; nenhum documento define
  tolerância de sincronia aceitável.
- **Impacto:** Alto — sincronia palavra por palavra é a assinatura do produto
  (TEC §2; REF padrões 5); erro de 1–2 frames no impacto é perceptível **[hipótese
  perceptiva a validar com Angelo]**.
- **Gravidade:** Alta.
- **Dependências:** MID-02; qualidade dos onsets (frente de áudio/letra);
  definição de tolerância por Angelo.
- **Prevenção:** Um único relógio (tempo do edit) do qual derivam letra, mídia e
  efeito; offset de cada mídia registrado como dado, não ajustado "no olho" sem
  registro.
- **Detecção:** Marcadores visuais em onsets conhecidos; medição de offset em
  frames no início, meio e fim do trecho.
- **Validação:** Teste T-MID-03.
- **Situação:** Aberto; tolerância não definida documentalmente.

### MID-04 — Textura: emenda, repetição e moiré
- **Categoria:** Mídia real / textura.
- **Descrição:** Textura (papel, grão, halftone, tecido) com emenda visível ao
  ladrilhar, repetição reconhecível, escala errada em relação ao grão do resto
  da colagem, ou moiré/aliasing ao reduzir padrão fino.
- **Probabilidade:** Média — REF 1, 7, 11, 44 dependem de textura tátil; CAT §8
  recomenda grain para colar colagem, mas nenhum documento trata ladrilhamento
  nem escala de textura.
- **Impacto:** Médio — denuncia montagem e briga com a letra; raramente inviabiliza.
- **Gravidade:** Média.
- **Dependências:** MID-13; MID-12.
- **Prevenção:** Textura maior que o quadro ou ladrilhável validada; escala de
  grão registrada por preset.
- **Detecção:** Inspeção em movimento (repetição aparece no pan) e em 100%.
- **Validação:** Teste T-MID-04.
- **Situação:** Aberto; sem regra documental.

### MID-05 — Recorte: franja de alfa, halo e premultiplicação
- **Categoria:** Mídia real / recortes.
- **Descrição:** Borda de recorte com franja clara/escura, halo da cor do fundo
  original, serrilhado ou borda mole demais após blur/escala/rotação, por alfa
  não premultiplicado ou máscara sem feather controlado.
- **Probabilidade:** Alta — CAT §3 e §15 e PEN ("bordas, blends lavados")
  apontam como erro clássico; recorte é operação central (REF 11, 18, 21).
- **Impacto:** Alto — borda suja destrói a ilusão de colagem limpa e aparece
  justamente no artista, centro de atenção.
- **Gravidade:** Alta.
- **Dependências:** MID-06/MID-07 (origem da máscara); padronização de alfa;
  MID-11 (cor).
- **Prevenção:** Alfa premultiplicado em todo o pipeline; contração/expansão de
  máscara e descontaminação de cor de borda como etapa nomeada da preparação.
- **Detecção:** Recorte sobre fundos extremos (preto, branco, saturado) em 100%.
- **Validação:** Teste T-MID-05.
- **Situação:** Aberto; nenhuma borda real foi julgada nos documentos.

### MID-06 — Segmentação de fotografia (pessoa/objeto)
- **Categoria:** Mídia real / segmentação.
- **Descrição:** Segmentação automática erra em cabelo, transparência, véu,
  instrumento, fundo parecido com o sujeito e ilustração fora da distribuição
  de treino; máscara de baixa resolução ampliada fica mole.
- **Probabilidade:** Alta — CAT §17 registra degradação nesses casos e máscara
  MediaPipe de baixa resolução; ferramentas não instaladas (CAT §1).
- **Impacto:** Alto — alimenta recorte (MID-05), oclusão (MID-17) e retrato-janela
  (REF 48); erro aqui contamina vários presets.
- **Gravidade:** Alta.
- **Dependências:** Decisão de instalar modelo (OPE-03, OPE-05); correção manual
  como caminho de reserva.
- **Prevenção:** Segmentação como preparação com revisão humana por asset, nunca
  como verdade automática; guardar máscara corrigida como asset versionado.
- **Detecção:** Revisão de borda em 100% sobre fundo contrastante; lista de casos
  difíceis do acervo real.
- **Validação:** Teste T-MID-06.
- **Situação:** Não demonstrado; dependência ausente.

### MID-07 — Rotoscopia de vídeo: instabilidade temporal
- **Categoria:** Mídia real / rotoscopia.
- **Descrição:** Máscara por frame treme (flicker de borda), perde membro em
  oclusão/motion blur, ou muda de critério entre frames; custo de inferência por
  clipe inviabiliza refazer a cada ajuste.
- **Probabilidade:** Alta — CAT §17: IA por frame em CPU só viável pré-renderizando
  e cacheando, consistência temporal exige suavização; REF 1 e 18 usam
  rotoscopia como linguagem central.
- **Impacto:** Alto — borda tremendo atrás da letra chama mais atenção que a
  letra; refazer máscara a cada mudança de enquadramento custa o clipe inteiro.
- **Gravidade:** Alta.
- **Dependências:** MID-06; MID-02; cache de máscara (OPE-11); envelope de uso
  (só onde o efeito pede).
- **Prevenção:** Máscara como asset de preparação com suavização temporal e
  revisão em trechos-chave; enquadramento travado antes de rotoscopiar.
- **Detecção:** Reprodução em loop do trecho mascarado sobre fundo contrastante;
  diferença máscara(t) × máscara(t+1) fora de movimento real **[métrica a definir]**.
- **Validação:** Teste T-MID-07.
- **Situação:** Não demonstrado; dependência ausente.

### MID-08 — Tracking: perda de alvo, jitter e warp de superfície
- **Categoria:** Mídia real / tracking.
- **Descrição:** Tracking automático perde o alvo em oclusão, blur, mudança de
  escala/rotação e fundo repetitivo; trajetória bruta treme; mesh warp sobre
  superfície (camiseta, parede, capa) descola da textura/luz do suporte.
- **Probabilidade:** Alta para automático — CAT §18 lista os modos de perda e
  recomenda manual interpolado primeiro; OpenCV ausente (CAT §1). REF 17 exige
  exatamente o caso difícil (tecido em movimento).
- **Impacto:** Alto — elemento colado que desliza denuncia o truque e pode
  cobrir a letra.
- **Gravidade:** Alta.
- **Dependências:** Decisão manual × automático; MID-02; OPE-05.
- **Prevenção:** Manual interpolado como caminho padrão de direção; automático
  só como assistente com revisão; suavização de trajetória registrada.
- **Detecção:** Marcador de teste colado ao alvo; erro de posição em px ao longo
  do trecho.
- **Validação:** Teste T-MID-08.
- **Situação:** Não demonstrado; recomendação documental é manual primeiro.

### MID-09 — Estimativa de profundidade: erro, flicker e desoclusão
- **Categoria:** Mídia real / profundidade.
- **Descrição:** Depth monocular erra em bordas finas, transparência, espelho e
  ilustração; depth por frame de vídeo treme; parallax 2.5D revela buracos onde
  o fundo estava ocluído, exigindo preenchimento/inpainting não especificado.
- **Probabilidade:** Alta — CAT §14 registra todos esses modos e a ausência do
  modelo/ONNX Runtime; muito asset do projeto é desenho/colagem (CAT §14).
- **Impacto:** Alto — depth errado gera DOF falso com halo, névoa no lugar
  errado e buraco visível no movimento de câmera (REF 27, 39).
- **Gravidade:** Alta.
- **Dependências:** OPE-03/OPE-05 (modelo/licença); alternativa depth manual por
  camada (CAT §14, §19); MID-12.
- **Prevenção:** Depth manual por camada como padrão em colagem; depth de IA só
  por asset parado, com cache e revisão; amplitude de parallax limitada ao
  validado.
- **Detecção:** Mapa de depth inspecionado; movimento de câmera de teste
  revelando buracos/halos.
- **Validação:** Teste T-MID-09.
- **Situação:** Não demonstrado; dependência ausente.

### MID-10 — Vídeo dentro de texto ou forma
- **Categoria:** Mídia real / vídeo em máscara tipográfica.
- **Descrição:** Vídeo/textura animada dentro da letra perde legibilidade
  (contraste, movimento interno competindo com a leitura), a máscara de texto
  tem resolução insuficiente para a escala final, o enquadramento do vídeo
  dentro do glifo corta o assunto, ou a sincronia vídeo×palavra dessincroniza.
- **Probabilidade:** Média-alta — recurso é requisito de primeira classe
  (TEC §2; DES §7.3) mas nenhum documento especifica receita nem critério de
  legibilidade; CAT §10 alerta que texto com efeito perde leitura rápido.
- **Impacto:** Alto — é efeito-assinatura potencial (letra como janela); falhar
  aqui é falhar no centro do produto.
- **Gravidade:** Alta.
- **Dependências:** Subsistema tipográfico (frente própria); MID-02, MID-03,
  MID-05; contraste fundo×letra.
- **Prevenção:** Máscara de palavra reutilizada enquanto a palavra vive
  (DES §7.3); vídeo interno em resolução menor que a tela; regra de repouso
  legível (REF padrões 4; REF 47).
- **Detecção:** Leitura da palavra em tamanho de celular, em movimento, por quem
  não conhece a letra **[procedimento a aprovar]**.
- **Validação:** Teste T-MID-10.
- **Situação:** Viável em tese, não demonstrado.

### MID-11 — Cor: espaço, gama, faixa e blend lavado
- **Categoria:** Mídia real / cor.
- **Descrição:** Foto (sRGB/ICC), vídeo (YUV, matriz e faixa limitada/cheia),
  recorte e letra compostos sem gestão de cor consistente: pele lavada ou
  saturada, preto levantado, blend de luz estourando em 8-bit sRGB, banding em
  gradiente, diferença entre prévia e final.
- **Probabilidade:** Alta — TEC §3(1) lista cor como critério sem registrar o
  estado do acervo; CAT §4 e §16 alertam threshold/bloom e blend em sRGB 8-bit;
  PEN cita "blends lavados".
- **Impacto:** Alto — cor é identidade do edit (REF 28: grade protegendo pele);
  erro sistemático afeta todos os presets.
- **Gravidade:** Alta.
- **Dependências:** Decisão de espaço de trabalho (sRGB × linear float em
  camadas de luz — CAT §16); MID-13; OPE-09 (versão muda cor).
- **Prevenção:** Registrar espaço/faixa de cada mídia na preparação; converter
  uma única vez, num lugar só; intensidade de luz contida ou linear onde o
  efeito pede.
- **Detecção:** Cartela de referência (pele, preto, branco, saturado) atravessando
  todo o pipeline; comparação prévia × final.
- **Validação:** Teste T-MID-11.
- **Situação:** Aberto; nenhuma decisão de cor registrada.

### MID-12 — Reamostragem, escala, perspectiva e margem de displacement
- **Categoria:** Mídia real / geometria de imagem.
- **Descrição:** Escala/rotação/perspectiva com aliasing, moiré ou borrão;
  displacement sem margem estica pixel da borda (smear) ou revela vazio;
  homografia de plano aplicada a superfície não plana descola.
- **Probabilidade:** Média — CAT §6 (margem e smear), §19 (plano só, asset
  precisa de resolução sobrando); qualidade de reamostragem varia por caminho
  (TEC §3(1), §5.10).
- **Impacto:** Médio-alto — defeito visível em movimento (cintilação de borda),
  sobretudo em textura fina e letra.
- **Gravidade:** Média-alta.
- **Dependências:** MID-01 (resolução de origem); escolha de filtro de escala;
  MID-04.
- **Prevenção:** Renderizar camada maior que o quadro onde há displacement
  (CAT §6); pré-escalar asset ao tamanho de uso (DES §7.3); margem registrada
  por efeito.
- **Detecção:** Padrão de teste (linhas finas, grade) sob escala/perspectiva/
  displacement animados.
- **Validação:** Teste T-MID-12.
- **Situação:** Aberto; filtro de escala não decidido.

### MID-13 — Heterogeneidade da colagem (luz, grão, resolução, sombra)
- **Categoria:** Mídia real / integração.
- **Descrição:** Recortes de origens distintas não pertencem ao mesmo mundo:
  luz/sombra incompatíveis, grão e nitidez diferentes, sombra de contato
  ausente ou incoerente, escala errada sem intenção.
- **Probabilidade:** Alta — REF padrões 7 exige unificação por paleta, grão, luz,
  borda e sombra; nenhum documento especifica como (lacuna C5/C13 da seção 1).
- **Impacto:** Alto — é a diferença entre colagem intencional (REF 21) e
  montagem denunciada; Angelo já rejeitou colagem sem nexo em trabalho anterior
  **[contexto do projeto, não dos cinco documentos]**.
- **Gravidade:** Alta.
- **Dependências:** MID-04, MID-05, MID-11; iluminação falsa (seção 5.7).
- **Prevenção:** Grade/grão/sombra comuns como etapa nomeada; regra visual-mestra
  por vídeo (REF padrões 1) antes de empilhar elementos.
- **Detecção:** Julgamento visual de prancha de cenas antes do render final
  (processo já usado no projeto).
- **Validação:** Teste T-MID-13.
- **Situação:** Aberto; sem receita documental de unificação.

### MID-14 — Direitos e proveniência de foto, vídeo, textura e stock
- **Categoria:** Mídia real / direitos.
- **Descrição:** Material de arquivo, stock, textura ou foto de terceiro usado
  sem direito confirmado para publicação comercial em TikTok/Reels/Shorts;
  proveniência não registrada impede auditar depois.
- **Probabilidade:** Média — REF 21 (stock) e REF 49 (arquivo de domínio público
  via Prelinger) mostram os dois extremos; nenhum documento registra política
  de direitos do acervo de Angelo.
- **Impacto:** Crítico potencial — remoção de vídeo, strike ou impossibilidade
  de monetizar; não é risco visual, é risco de publicação.
- **Gravidade:** Alta (impacto crítico × probabilidade média).
- **Dependências:** Decisão/política de Angelo; registro de proveniência por asset.
- **Prevenção:** Campo obrigatório de origem/licença por asset na preparação;
  material sem proveniência não entra em preset reutilizável.
- **Detecção:** Auditoria da ficha de assets de um edit antes de publicar.
- **Validação:** Teste T-MID-14 (documental, não técnico).
- **Situação:** Aberto; fora do escopo técnico, dentro do escopo de risco.

### MID-15 — Preparação externa que perde editabilidade
- **Categoria:** Mídia real / preparação.
- **Descrição:** Asset preparado fora (máscara, depth, loop de fluido, vídeo
  dentro de forma) vira caixa-preta: mudar enquadramento, tempo, cor ou palavra
  exige refazer a preparação inteira, ou o parâmetro original se perde.
- **Probabilidade:** Média — CAT §23 recomenda pré-processamento com cache sem
  tratar parâmetros/invalidação (premissa 12 da seção 1.4).
- **Impacto:** Médio-alto — custo de iteração explode justamente na fase de
  ajuste fino com Angelo; incentivo perverso a aceitar defeito para não refazer.
- **Gravidade:** Média-alta.
- **Dependências:** OPE-11 (cache/hash); registro de receita de preparação.
- **Prevenção:** Toda preparação guarda receita (entrada, parâmetros, versão da
  ferramenta) e pode ser refeita por comando único **[desenho a validar]**.
- **Detecção:** Mudar um parâmetro e medir o que precisa ser refeito.
- **Validação:** Teste T-MID-15.
- **Situação:** Aberto; desenho de cache não especificado.

### MID-16 — Memória e IO ao compor muitas camadas full-res
- **Categoria:** Mídia real / desempenho de composição.
- **Descrição:** Muitas camadas 1080×1920 (foto, vídeo, máscara, textura, letra,
  luz) em float ou com cópias intermediárias estouram RAM (~7,8 GiB registrados
  em CAT §1, com pouca folga) e viram swap; decode simultâneo de vários vídeos
  satura CPU/IO.
- **Probabilidade:** Média-alta — conta de DES §7.1 (8,3–33 MB/frame por passe)
  × camadas; PEN §11(5) alerta paralelismo sem memória vira swap.
- **Impacto:** Alto — render que não termina ou prévia inutilizável; falha pode
  ser silenciosa (frame trocado) se não houver verificação.
- **Gravidade:** Alta.
- **Dependências:** OPE-12; ROI/downscale (DES §7.1); número de camadas do preset.
- **Prevenção:** Orçamento de passes/camadas por cena; ROI e meia resolução onde
  o efeito permite; decode único por vídeo-fonte (DES §7.3).
- **Detecção:** Pico de RAM e tempo/frame medidos por cena-padrão (seção 6).
- **Validação:** Teste T-MID-16.
- **Situação:** Aberto; nenhuma medição existe.

### MID-17 — Oclusão e ordem de profundidade (texto atrás do artista)
- **Categoria:** Mídia real / oclusão.
- **Descrição:** Letra atrás do artista/objeto e elemento passando na frente
  exigem alpha confiável e ordem de profundidade coerente; sem isso, a letra
  vaza sobre o corpo, o recorte corta a palavra no lugar errado, ou a transição
  por oclusão (REF 43) revela a emenda.
- **Probabilidade:** Alta — PEN: "depende de alpha/rotoscopia de qualidade, não
  só de tipografia"; depende de MID-06/MID-07, ambos não demonstrados.
- **Impacto:** Alto — oclusão é recurso de assinatura (profundidade legível,
  REF 27/43/48); defeito é imediatamente visível.
- **Gravidade:** Alta.
- **Dependências:** MID-05, MID-06, MID-07; modelo de camadas/profundidade.
- **Prevenção:** Oclusão só com máscara revisada; profundidade por camada
  declarada, não inferida em silêncio.
- **Detecção:** Cena-padrão 6 (seção 6.3) com palavra atravessando o artista.
- **Validação:** Teste T-MID-17.
- **Situação:** Não demonstrado.

### MID-18 — Morph e transição líquida entre mídias reais
- **Categoria:** Mídia real / transição.
- **Descrição:** Morph/liquefy entre duas fotos/vídeos sem correspondência de
  pontos gera ghosting, derretimento sem direção e perda do sujeito; transição
  que chama mais atenção que a virada musical que deveria marcar.
- **Probabilidade:** Média — REF 31/36/15 demandam morph; CAT §10 cobre líquido
  fake e metaball, não morph entre mídias com correspondência (lacuna C6).
- **Impacto:** Médio — recurso pontual (virada de seção); defeito contamina
  poucos segundos, mas são os segundos de impacto.
- **Gravidade:** Média.
- **Dependências:** MID-08 (correspondência/tracking); envelope temporal curto.
- **Prevenção:** Morph com pontos de correspondência marcados na preparação;
  duração curta e motivada pela seção da música.
- **Detecção:** Julgamento quadro a quadro da transição em velocidade real e lenta.
- **Validação:** Teste T-MID-18.
- **Situação:** Viável em tese, não demonstrado.

---

## 3. Riscos — grupo OPERAÇÃO/MANUTENÇÃO (OPE-)

### OPE-01 — Determinismo quebrado por relógio, aleatoriedade ou estado acumulado
- **Categoria:** Operação / determinismo.
- **Descrição:** Animação dirigida por relógio de parede, `requestAnimationFrame`,
  CSS/SMIL com relógio próprio, vídeo tocando em tempo real durante a captura,
  aleatoriedade sem seed ou física acumulada frame a frame sem forma fechada:
  o mesmo `t` produz frames diferentes.
- **Probabilidade:** Alta se não houver regra imposta — DES §7.4 lista as
  armadilhas; TEC §5.7 (GSAP) e §5.14 (Remotion) mostram que a disciplina é do
  projeto, não da biblioteca.
- **Impacto:** Crítico — sem determinismo não há prévia confiável, correção de
  trecho, render paralelo nem regressão visual.
- **Gravidade:** Crítica.
- **Dependências:** Modelo de tempo (frente própria); seed por identidade
  (DES §7.4(2)).
- **Prevenção:** `render(t)`/`render(frame)` como contrato; proibição explícita
  de relógio de parede e de estado acumulado sem simulação reproduzível.
- **Detecção:** Renderizar o mesmo frame duas vezes, em ordens diferentes, e
  comparar hash.
- **Validação:** Teste T-OPE-01.
- **Situação:** Regra documentada (DES §7.4), cumprimento não demonstrado.

### OPE-02 — Reprodução de frame fora de ordem, em paralelo e após falha
- **Categoria:** Operação / reprodução de frames.
- **Descrição:** Frame isolado, fatia paralela ou retomada após falha produz
  resultado diferente do render sequencial (dependência de frames anteriores,
  cache aquecido, seek de vídeo, fonte ainda carregando).
- **Probabilidade:** Média-alta — DES §7.4(4–5) exige ordem livre e assets
  resolvidos antes do frame; TEC §5.14 registra custo/risco de ciclo de vida do
  navegador por frame.
- **Impacto:** Alto — correção de trecho e render paralelo são o que torna
  iterar com Angelo viável; divergência silenciosa invalida a aprovação da prévia.
- **Gravidade:** Alta.
- **Dependências:** OPE-01; MID-02; OPE-11.
- **Prevenção:** Frame como função pura de (cena, t, assets resolvidos, versões);
  verificação de prontidão de asset antes da captura.
- **Detecção:** Comparar hash de frames renderizados sequencial × isolado ×
  paralelo × retomado.
- **Validação:** Teste T-OPE-02.
- **Situação:** Aberto; não demonstrado.

### OPE-03 — Licenças de software, plugin e modelo descobertas tarde
- **Categoria:** Operação / licenças.
- **Descrição:** Adotar peça cuja licença não cobre o uso: Remotion gratuito só
  até certo porte de empresa (TEC §5.14), plugins GSAP a verificar (TEC §5.7),
  Depth Anything Base/Large/Giant CC-BY-NC (CAT §14), licença por modelo rembg
  (CAT §17), ferramentas proprietárias sem caminho Linux (TEC §6).
- **Probabilidade:** Média — PEN lista "licença descoberta tarde" como risco
  transversal; X12 mostra licença citada via espelho de terceiro.
- **Impacto:** Alto — trocar peça depois de construir preset sobre ela custa o
  preset; uso indevido de modelo NC em canal monetizável é risco jurídico.
- **Gravidade:** Alta.
- **Dependências:** Confirmação na fonte oficial no momento da adoção (PEN §10);
  decisão de Angelo sobre porte/uso comercial.
- **Prevenção:** Ficha de licença por dependência antes do primeiro preset que a
  usa; preferência registrada por licença permissiva quando houver empate técnico.
- **Detecção:** Auditoria documental da lista de dependências × licenças oficiais.
- **Validação:** Teste T-OPE-03 (documental).
- **Situação:** Aberto; só a licença do Remotion foi registrada (PEN §10).

### OPE-04 — Fontes e assets como dependência invisível
- **Categoria:** Operação / fontes e assets.
- **Descrição:** Arquivo, versão e licença da fonte (e de textura/recorte) fazem
  parte do render reproduzível: fonte ausente ou outra versão muda shaping,
  métrica e quebra de linha; glifo ausente cai em fallback silencioso; fonte sem
  licença para vídeo publicado.
- **Probabilidade:** Alta — PEN: "fonte como dependência invisível"; DES §7.4(6)
  versões fixadas; REF 25 mostra sistema tipográfico por era como ativo do motor.
- **Impacto:** Alto — letra é protagonista; troca silenciosa de fonte destrói
  sincronia visual e identidade do preset.
- **Gravidade:** Alta.
- **Dependências:** Inventário de fontes com hash/versão/licença; MID-14.
- **Prevenção:** Fonte versionada junto do projeto do edit, com hash no manifesto
  do render; falha alta (não fallback) quando a fonte exata falta.
- **Detecção:** Render com fonte removida/renomeada deve falhar, não degradar.
- **Validação:** Teste T-OPE-04.
- **Situação:** Aberto; nenhum inventário registrado.

### OPE-05 — Dependências ausentes e instalação em Linux
- **Categoria:** Operação / dependências e compatibilidade Linux.
- **Descrição:** Peças assumidas não estão na VM (OpenCV, ONNX Runtime, rembg,
  MediaPipe, PyTorch, Numba — CAT §1) ou não foram verificadas (libvips, Skia,
  resvg, Node — X2); instalar pode trazer wheel incompatível, biblioteca de
  sistema faltante, modelo de ~100 MB (CAT §14) e manutenção nova.
- **Probabilidade:** Quase certa de exigir trabalho — é fato registrado, não
  hipótese; incerto é o custo.
- **Impacto:** Alto — cada dependência nova é superfície de quebra em atualização
  da VM e tempo de manutenção; escolher preset sobre peça não instalada é
  prometer o que não existe.
- **Gravidade:** Alta.
- **Dependências:** Decisão de Angelo por dependência; OPE-03; OPE-13.
- **Prevenção:** Inventário real da VM antes de qualquer promessa; dependência
  entra com justificativa, licença, tamanho e plano de remoção.
- **Detecção:** Inventário versionado (o que existe, versão, caminho) conferido
  contra o que os documentos assumem.
- **Validação:** Teste T-OPE-05 (inventário, sem instalar nada nesta etapa).
- **Situação:** Fato parcialmente conhecido (CAT §1); inventário completo pendente.

### OPE-06 — Compatibilidade Linux headless: navegador, GPU emulada e captura
- **Categoria:** Operação / compatibilidade Linux.
- **Descrição:** Chrome/Chromium não localizado (X1); WebGL/WebGPU podem exigir
  flags explícitas de SwiftShader, contexto pode não ser criado, captura pode
  vir preta ou com buffer limpo, `preserveDrawingBuffer`/leitura explícita pode
  ser necessária.
- **Probabilidade:** Alta de haver atrito — CAT §1, §22; DES §7.2(2–3); PEN §11(2).
- **Impacto:** Crítico para qualquer caminho baseado em navegador (Propostas que
  dependem de DOM/Canvas/WebGL/Remotion/PixiJS); nulo para caminho sem navegador
  — por isso não elimina arquitetura, mas condiciona.
- **Gravidade:** Crítica (condicional ao caminho).
- **Dependências:** Inventário (OPE-05); versão e flags reais.
- **Prevenção:** Não assumir navegador; tratar captura de frame como parte do
  motor (TEC §2), com verificação de frame íntegro.
- **Detecção:** Página/cena de teste com cor conhecida capturada headless;
  frame preto ou divergente reprova.
- **Validação:** Teste T-OPE-06.
- **Situação:** Contraditório entre documentos (X1); fato a apurar.

### OPE-07 — Manutenção do núcleo próprio e acoplamento ao rasterizador
- **Categoria:** Operação / manutenção do núcleo.
- **Descrição:** Núcleo próprio vira produto interno: sem dono e testes, degrada
  a cada edit (PEN); cena escrita na API de uma biblioteca não migra CPU↔GPU
  depois (DES §7.2; PEN "acoplamento ao rasterizador"); API de biblioteca muda
  (WebGPU/Three em transição — TEC §5.4–5.5; Natron com manutenção lenta —
  TEC §6.6).
- **Probabilidade:** Alta no horizonte de meses — PEN pergunta "quem mantém o
  núcleo daqui a seis meses?" sem resposta registrada.
- **Impacto:** Alto — custo recorrente invisível; migração forçada reescreve presets.
- **Gravidade:** Alta.
- **Dependências:** Separação modelo de cena/tempo × rasterizador (DES §7.2);
  OPE-08; decisão de Angelo sobre dono/manutenção.
- **Prevenção:** Efeito como função pura de (frame, parâmetros, tempo) trocável
  de implementação (CAT §22); vocabulário de cena próprio e pequeno.
- **Detecção:** Trocar a implementação de um efeito sem mudar a cena; medir o
  que precisou mudar.
- **Validação:** Teste T-OPE-07.
- **Situação:** Aberto; pergunta de manutenção sem resposta.

### OPE-08 — Regressão visual sem rede de segurança
- **Categoria:** Operação / regressão visual.
- **Descrição:** Mudança de código, biblioteca, fonte ou FFmpeg altera cor,
  borda, shaping ou sincronia sem ninguém perceber até o edit publicado;
  "parece igual" no olho não pega diferença de 1 frame ou de franja.
- **Probabilidade:** Alta sem golden frames — DES §7.4(6) e PEN (testes visuais
  de regressão) apontam a necessidade; nenhum documento registra suíte existente.
- **Impacto:** Alto — defeito silencioso em produto cuja qualidade é julgada
  quadro a quadro por Angelo.
- **Gravidade:** Alta.
- **Dependências:** OPE-01/OPE-02 (determinismo é pré-condição); cenas-padrão
  (seção 6) como corpus.
- **Prevenção:** Corpus de frames de referência por cena-padrão com tolerância
  definida (hash exato onde determinístico; diferença perceptual onde não).
- **Detecção:** Comparação automática a cada mudança de núcleo/dependência.
- **Validação:** Teste T-OPE-08.
- **Situação:** Aberto; corpus não existe documentalmente.

### OPE-09 — Deriva de versão (navegador, FFmpeg, bibliotecas, modelo)
- **Categoria:** Operação / versões.
- **Descrição:** Atualização muda filtro, reamostragem, shaping, cor ou saída de
  modelo; o mesmo projeto rende diferente meses depois e o preset aprovado não
  se reproduz.
- **Probabilidade:** Média-alta — DES §7.4(6); CAT §1 mostra build FFmpeg com
  particularidades; TEC §5.4 API em mudança rápida.
- **Impacto:** Médio-alto — quebra reprodutibilidade (OPE-02) e regressão
  (OPE-08); pode ser confundido com erro de direção.
- **Gravidade:** Média-alta.
- **Dependências:** Manifesto de render com versões; pinagem onde possível.
- **Prevenção:** Registrar versão de tudo que toca pixel no manifesto do edit;
  atualizar dependência como mudança deliberada com regressão visual.
- **Detecção:** Re-render de cena-padrão após atualização e comparação com golden.
- **Validação:** Teste T-OPE-09.
- **Situação:** Aberto; manifesto não especificado.

### OPE-10 — Prévia que não prevê o final
- **Categoria:** Operação / prévia × final.
- **Descrição:** Perfil de qualidade da prévia (escala menor, blur mais barato,
  menos partículas, máscara mais grossa) muda o caráter do efeito; Angelo aprova
  uma coisa e o final entrega outra — ou reprova o que no final estaria certo.
- **Probabilidade:** Média — DES §7.5 exige mesmo modelo com dois orçamentos e
  alerta que dois códigos divergem; efeitos dependentes de resolução (grain,
  borda fina, bloom) são o caso sensível **[hipótese]**.
- **Impacto:** Alto — aprovação da prévia é o portão de qualidade do processo;
  se ela mente, o portão não vale.
- **Gravidade:** Alta.
- **Dependências:** DES §7.5; definição do que a prévia pode simplificar sem
  mudar julgamento (movimento/sincronia × acabamento).
- **Prevenção:** Prévia declara o que simplificou; acabamento julgado em frames
  finais representativos, não só na prévia animada.
- **Detecção:** Mesmo trecho em prévia e final lado a lado, julgamento registrado.
- **Validação:** Teste T-OPE-10.
- **Situação:** Regra documentada, fidelidade não demonstrada.

### OPE-11 — Cache: invalidação, colisão e crescimento
- **Categoria:** Operação / cache de assets derivados.
- **Descrição:** Máscara/depth/loop/mapa cacheado reutilizado após a entrada
  mudar (asset trocado, enquadramento novo, parâmetro novo) gera defeito
  silencioso; cache sem limite enche disco; nome sem hash colide entre edits.
- **Probabilidade:** Média — pré-render/cache é recomendação central (R4) sem
  desenho de invalidação em nenhum documento (premissa 12).
- **Impacto:** Alto — defeito silencioso é o pior tipo (DES §7.4(4)); disco cheio
  interrompe render.
- **Gravidade:** Alta.
- **Dependências:** MID-15; hash de (entrada + parâmetros + versão da ferramenta).
- **Prevenção:** Chave de cache por conteúdo, não por nome; manifesto do que foi
  reutilizado em cada render; política de limpeza.
- **Detecção:** Mudar entrada mantendo nome e verificar que o derivado muda.
- **Validação:** Teste T-OPE-11.
- **Situação:** Aberto; desenho ausente.

### OPE-12 — Orçamento de tempo e paralelismo sem medição
- **Categoria:** Operação / desempenho operacional.
- **Descrição:** Sem orçamento aprovado (prévia/final) e sem medição de
  segundos/frame, memória e núcleos reais, qualquer promessa de prazo é chute;
  paralelismo pode virar swap (PEN §11(5)) e CPU compartilhada varia (X11).
- **Probabilidade:** Quase certa de morder se prazo for prometido antes de medir
  — PEN §10: não houve medição; TEC §1.6: decisão depende de medição.
- **Impacto:** Alto — edit de ~40 s a 30 fps são 1.200 frames (DES §7.1); erro
  de ordem de grandeza por frame vira horas.
- **Gravidade:** Alta.
- **Dependências:** Decisão de Angelo sobre orçamento e onde o final roda
  (PEN §11); cenas-padrão (seção 6).
- **Prevenção:** Medir cena representativa antes de prometer; orçamento por
  perfil (prévia/final) registrado.
- **Detecção:** Tempo/frame e pico de RAM por cena-padrão, repetidos.
- **Validação:** Teste T-OPE-12.
- **Situação:** Aberto; perguntas de orçamento sem resposta.

### OPE-13 — Proveniência e segurança de downloads (modelo, fonte, asset, plugin)
- **Categoria:** Operação / cadeia de suprimento.
- **Descrição:** Peso de modelo, fonte, textura ou plugin baixado de espelho de
  terceiro (X12) pode ter licença diferente da anunciada, conteúdo adulterado
  ou formato que o decodificador não trata com segurança; mídia malformada pode
  travar o pipeline.
- **Probabilidade:** Baixa-média — nenhum incidente registrado; o risco nasce da
  recomendação de baixar modelo/asset sem política de proveniência.
- **Impacto:** Alto potencial — jurídico (licença) e operacional (pipeline parado).
- **Gravidade:** Média-alta.
- **Dependências:** OPE-03; fonte oficial prioritária; hash registrado.
- **Prevenção:** Baixar da fonte oficial, registrar URL, versão, licença e hash;
  mídia de origem desconhecida entra por preparação isolada **[desenho a validar]**.
- **Detecção:** Conferência de hash/licença contra a fonte oficial na adoção.
- **Validação:** Teste T-OPE-13 (documental + conferência).
- **Situação:** Aberto; sem política registrada.

### OPE-14 — Falha silenciosa e falta de observabilidade do render
- **Categoria:** Operação / observabilidade.
- **Descrição:** Frame preto, asset faltando substituído por vazio, fonte em
  fallback, máscara cacheada errada ou frame duplicado passam sem erro; sem
  manifesto/log por render, diagnosticar depois é arqueologia.
- **Probabilidade:** Média-alta — DES §7.2–7.4 e CAT §22 (canvas preto sem erro
  claro) registram o padrão; nenhum documento especifica manifesto de render.
- **Impacto:** Alto — defeito publicado ou horas de depuração; corrói confiança
  na prévia (OPE-10).
- **Gravidade:** Alta.
- **Dependências:** OPE-04, OPE-11; verificação de frame íntegro (OPE-06).
- **Prevenção:** Render falha alto quando asset/fonte/máscara falta; manifesto
  por render (entradas, hashes, versões, parâmetros, tempos).
- **Detecção:** Remover um asset e exigir falha explícita; frame preto detectado
  automaticamente quando não é intencional **[regra a definir]**.
- **Validação:** Teste T-OPE-14.
- **Situação:** Aberto; manifesto não especificado.

---


# 3. Plano de validação técnica — testes futuros especificados (nenhum executado)

## 3.1 Tipografia e sincronização
## 3. Testes futuros especificados (não executados)

### 3.0 Condições comuns a todos os testes (linha de base)

- **Natureza:** especificação futura. Nada aqui foi executado, instalado ou prototipado nesta frente.
- **Ambiente futuro:** VM Linux sem GPU descrita nos documentos, saída 1080×1920, versões de Chrome/ffmpeg/Python e de qualquer biblioteca registradas antes do teste; fonte(s) com arquivo, versão e licença registrados (TIP-13). Se o ambiente real diferir, o teste deve registrar a diferença em vez de presumir equivalência.
- **Corpus tipográfico mínimo proposto (L2, a aprovar):** frases PT-BR com acentos e cedilha (“coração”, “manhã”, “açaí”, “açúcar”, “ônibus”, “avô/avó”), ditongo/hiato (“história”, “rua”, “saudade”, “pãozinho”), pares de kerning (“AV”, “To”, “Va”, “fi/fl” apenas se a fonte tiver ligadura), maiúsculas acentuadas, palavra longa e frase longa para quebra de linha. Corpus é dado de entrada do teste, não afirmação sobre repertório.
- **Corpus musical mínimo proposto (a aprovar):** trechos curtos e representativos — verso lento com ataque suave, refrão rápido, trecho com melisma/elisão, trecho com backing, introdução/ponte esparsa — com marcação manual de referência feita por audição antes de ver a saída automática, para não contaminar a referência **(procedimento proposto)**.
- **Limiares numéricos abaixo são critérios propostos de aprovação/reprovação, a aprovar por Angelo antes da execução**; não são medições nem promessas de desempenho. Onde o limiar depende de gosto/orçamento (tempo de render, repouso de leitura), o teste só pode aprovar depois que o orçamento for definido (L3/L5).
- **Registro obrigatório de cada execução futura:** caminho comparado, versões, fonte, parâmetros, tempo por frame e memória quando aplicável, artefatos visuais lado a lado e decisão. Sem esse registro, resultado não conta como validação.

### 3.1 Testes de tipografia

#### T-TIP-01 — Equivalência medição × desenho entre rotas de shaping (TIP-01)
- **Objetivo:** verificar se posição medida e posição desenhada coincidem por glifo em cada rota candidata.
- **Hipótese:** rota única de shaping mantém erro visualmente nulo; misturar medição de uma rota com desenho de outra introduz deslocamento **(hipótese)**.
- **Tecnologias/caminhos comparados:** Chrome DOM/SVG, Canvas 2D `measureText`+`fillText`, CanvasKit/Skia CPU, HarfBuzz direto (se disponível), opentype.js para path — sem escolher arquitetura pelo resultado isolado.
- **Condições de execução:** linha de base §3.0; mesmo tamanho/peso/tracking; fundo neutro e depois foto.
- **Dados de entrada:** corpus tipográfico §3.0 em pelo menos dois tamanhos (palavra-herói e frase).
- **Procedimento futuro:** renderizar palavra inteira estática e mesma palavra em unidades posicionadas pelo layout; sobrepor e medir diferença por glifo e largura total; repetir no primeiro e último frame de um stagger.
- **Métricas:** erro máximo/médio de posição por glifo (px a 1080×1920), diferença de advance total, presença de “pulo” visível em inspeção quadro a quadro.
- **Critério de aprovação proposto:** erro máximo ≤ 2 px e nenhum pulo visível na inspeção; rota reprovada não é usada para medir outra.
- **Critério de reprovação:** erro > 2 px em palavra acentuada/de kerning, ou pulo visível, ou divergência que muda quebra de linha.
- **Limitações conhecidas:** resultado vale para fonte/tamanho/versões testados; não prova desempenho nem outras fontes.

#### T-TIP-02 — Disponibilidade e equivalência do HarfBuzz no ambiente (TIP-02)
- **Objetivo:** comprovar presença, versão, licença e shaping do HarfBuzz (WASM e/ou `uharfbuzz`) ou registrar ausência.
- **Hipótese:** se disponível, seu shaping coincide com o da rota navegador/Skia no corpus latino acentuado **(hipótese)**.
- **Tecnologias/caminhos comparados:** HarfBuzz WASM, `uharfbuzz`, shaping do Chrome, opentype.js como controle parcial.
- **Condições de execução:** somente em etapa futura autorizada; registrar origem/versão/licença antes de qualquer uso em cena.
- **Dados de entrada:** corpus §3.0 + palavras com ligadura/feature se a fonte as tiver.
- **Procedimento futuro:** inventariar disponibilidade sem presumir instalação; shapear o corpus em cada caminho; comparar glifos, advances e offsets.
- **Métricas:** disponibilidade (sim/não por caminho), divergências de glifo/advance/offset, tempo de shaping por frase **(medir na execução futura)**.
- **Critério de aprovação proposto:** caminho disponível, licenciado e sem divergência de glifo/advance além de arredondamento declarado.
- **Critério de reprovação:** indisponível, licença incompatível ou divergência que altera largura/acentos.
- **Limitações conhecidas:** equivalência no corpus latino não prova scripts complexos nem features raras da fonte.

#### T-TIP-03 — Kerning e ligaduras sob animação por unidade (TIP-03)
- **Objetivo:** medir perda de kerning/ligadura ao separar em caractere/sílaba/palavra e a eficácia da mitigação por posições shaped.
- **Hipótese:** posicionar unidades nas coordenadas do layout inteiro preserva largura e pares; spans ingênuos não preservam **(hipótese)**.
- **Tecnologias/caminhos comparados:** spans DOM, Canvas por unidade com prefixos medidos, layout shaped por glifo/cluster, palavra inteira como controle.
- **Condições de execução:** linha de base; stagger só de transform, sem reflow, e variante com reflow para contraste.
- **Dados de entrada:** pares AV/To/Va, palavra com ligadura se houver, palavra acentuada, frase curta.
- **Procedimento futuro:** comparar largura total e distância entre pares no repouso final contra o controle; inspecionar frames intermediários.
- **Métricas:** diferença de largura (px e % do corpo), erro de par crítico, quebra de ligadura (sim/não).
- **Critério de aprovação proposto:** repouso final indistinguível do controle na inspeção e largura dentro de 2 px; ligadura tratada como unidade indivisível.
- **Critério de reprovação:** palavra final mais larga/estreita de forma visível, par colidindo/afastado, ligadura partida.
- **Limitações conhecidas:** depende de a fonte ter kerning/ligadura reais; fonte sem esses recursos torna o teste inconclusivo para esse item.

#### T-TIP-04 — Fonte variável: eixos, acentos e política de reflow (TIP-04)
- **Objetivo:** verificar se fonte candidata variável tem eixos úteis, acentuação completa e comportamento de layout controlável ao animar eixo.
- **Hipótese:** animar peso com layout fixo preserva frase, mas pode colidir; remediar preserva respiro, mas empurra vizinhas **(hipóteses)**.
- **Tecnologias/caminhos comparados:** `font-variation-settings` no Chrome, rota Skia/CanvasKit se disponível, fonte estática equivalente como controle; políticas layout fixo × remedido.
- **Condições de execução:** fonte candidata nomeada com licença (L4); extremos e meio do eixo.
- **Dados de entrada:** palavra-herói acentuada e frase de duas linhas no corpus.
- **Procedimento futuro:** animar eixo por palavra e por glifo (seletor), registrar largura, colisões, quebra de linha e leitura.
- **Métricas:** variação de advance, nº de colisões/quebras novas, tempo por frame **(futuro)**, avaliação visual lado a lado.
- **Critério de aprovação proposto:** eixo existe, acentos íntegros, nenhuma colisão/quebra não intencional na política escolhida.
- **Critério de reprovação:** fonte sem eixo útil, acento falho, colisão ou empurrão visível sem controle.
- **Limitações conhecidas:** aprova aquela fonte/eixo; não transfere para fonte display de outro edit.

#### T-TIP-05 — Pivot, cluster e índice hierárquico no stagger por glifo (TIP-05)
- **Objetivo:** comprovar que rotação/escala por glifo giram em torno do pivot declarado e que acento acompanha a base.
- **Hipótese:** unidade = cluster shaped com pivot por agrupamento elimina “andamento” da letra **(hipótese)**.
- **Tecnologias/caminhos comparados:** DOM spans, Canvas por unidade, SVG `tspan`, layout próprio por cluster.
- **Condições de execução:** linha de base; pivot centro, base e linha marcados visualmente no artefato de teste.
- **Dados de entrada:** “coração”, “manhã”, palavra com cedilha, frase de três palavras para índice global × por palavra.
- **Procedimento futuro:** rotacionar/escalar cada unidade e voltar ao repouso; comparar posição final com estático; verificar ordem do stagger.
- **Métricas:** desvio da posição final (px), separação acento-base (sim/não), ordem de entrada conferida frame a frame.
- **Critério de aprovação proposto:** retorno ao repouso dentro de 2 px, acento solidário, ordem conforme índice declarado.
- **Critério de reprovação:** letra “anda”, acento fica para trás ou stagger reinicia errado.
- **Limitações conhecidas:** não prova deformação de contorno, só transform por unidade.

#### T-TIP-06 — Estabilidade do layout de frase com entrada por palavra (TIP-06)
- **Objetivo:** verificar se palavras já assentadas permanecem imóveis quando as seguintes entram, nos regimes integral e palavra-chave.
- **Hipótese:** layout de frase por estado com posições finais fixas evita empurrão **(hipótese)**.
- **Tecnologias/caminhos comparados:** fluxo DOM natural, layout de frase pré-calculado, escala para caber × quebra prévia.
- **Condições de execução:** frase longa que quase preenche a largura segura proposta; palavra-chave ampliada.
- **Dados de entrada:** frase do corpus em versão integral e versão só com palavras-chave.
- **Procedimento futuro:** entrar palavra a palavra; medir deslocamento das assentadas e mudanças de quebra; repetir com palavra-chave maior.
- **Métricas:** deslocamento máximo de palavra assentada (px), nº de quebras alteradas, invasão de margem.
- **Critério de aprovação proposto:** deslocamento zero além de arredondamento e nenhuma quebra nova não intencional.
- **Critério de reprovação:** palavra assentada se move visivelmente ou frase reflui no meio da leitura.
- **Limitações conhecidas:** frase de teste não cobre toda duração/densidade de letra real (ver T-SIN-12).

#### T-TIP-07 — Sílaba como unidade visual sem fragmentar a palavra (TIP-07)
- **Objetivo:** comparar leitura e integridade da palavra animada por sílaba × por palavra × por glifo.
- **Hipótese:** efeito leve por sílaba sobre posições shaped mantém a palavra una; separação física fragmenta **(hipótese)**.
- **Tecnologias/caminhos comparados:** agrupamento por sílaba sobre layout shaped, spans por sílaba com reflow, palavra inteira como controle.
- **Condições de execução:** mesma duração total de entrada nos três regimes; velocidade lenta e rápida.
- **Dados de entrada:** “saudade”, “história”, “pãozinho”, palavra com ditongo e com hiato.
- **Procedimento futuro:** renderizar os regimes lado a lado; inspeção de fronteiras, kerning entre sílabas e leitura.
- **Métricas:** diferença de largura final, erro de fronteira visível, tempo até palavra completa legível, avaliação de leitura.
- **Critério de aprovação proposto:** palavra final idêntica ao controle e fronteira não percebida como espaço/hífen.
- **Critério de reprovação:** sílaba lida como palavra separada ou largura final alterada.
- **Limitações conhecidas:** não valida a silabificação linguística (T-SIN-05), só o agrupamento visual.

#### T-TIP-08 — Folha de prova de acentuação PT-BR por fonte/rota/efeito (TIP-08)
- **Objetivo:** provar cobertura e integridade de diacríticos em repouso, máscara, curva e deformação leve.
- **Hipótese:** fonte com cobertura completa mantém acentos íntegros se a caixa tiver margem para diacríticos **(hipótese)**.
- **Tecnologias/caminhos comparados:** cada rota de texto candidata; entrada pré-composta × combinante **(a especificar no teste futuro)**.
- **Condições de execução:** maiúsculas e minúsculas, tamanhos herói e frase, fundo claro/escuro/foto.
- **Dados de entrada:** corpus §3.0 completo + “ÀÉÎÕÜ ÇÃÕ” como prova de cobertura.
- **Procedimento futuro:** folha de prova estática e animada; procurar falta, substituição, corte e deslocamento.
- **Métricas:** nº de glifos faltantes/substituídos, cortes de diacrítico, deslocamento acento-base.
- **Critério de aprovação proposto:** zero falta/substituição/corte no corpus.
- **Critério de reprovação:** qualquer acento ausente, trocado ou cortado em condição prevista de uso.
- **Limitações conhecidas:** prova a fonte/rota testadas; fonte nova exige nova folha.

#### T-TIP-09 — Preenchimento por textura/vídeo com silhueta legível e frame exato (TIP-09)
- **Objetivo:** verificar legibilidade da palavra preenchida e correspondência frame pedido × exibido.
- **Hipótese:** contorno/sombra e material com contraste controlado seguram a silhueta; frames extraídos por ffmpeg são exatos **(hipóteses)**.
- **Tecnologias/caminhos comparados:** `background-clip: text` (imagem/gradiente), Canvas com `destination-in`, SVG clipPath, ffmpeg `alphamerge`; vídeo via frames extraídos × elemento de vídeo.
- **Condições de execução:** palavra grande/bold e palavra de frase; vídeo claro, escuro e misto; com e sem contorno.
- **Dados de entrada:** palavra-herói acentuada, textura de água/papel e clipe curto com marca de frame identificável **(material de teste futuro)**.
- **Procedimento futuro:** compor cada variante; conferir frame exibido contra o pedido; avaliação de leitura em movimento.
- **Métricas:** acerto de frame (exato/±1/erro), leitura correta da palavra, tempo por frame **(futuro)**.
- **Critério de aprovação proposto:** frame exato na rota escolhida e palavra lida sem esforço nas variantes aprovadas de material.
- **Critério de reprovação:** frame trocado, silhueta some no fundo misto ou leitura exige adivinhar.
- **Limitações conhecidas:** material de teste não representa todo vídeo de arquivo; contraste precisa ser julgado por cena.

#### T-TIP-10 — Limites seguros de máscara/deformação por letra crítica (TIP-10)
- **Objetivo:** encontrar faixas de parâmetro em que warp/displacement/goo/morph/caminho preservam contraforma e leitura.
- **Hipótese:** existe faixa segura por efeito/fonte; fora dela, contraforma fecha antes de a palavra ficar ilegível por completo **(hipótese)**.
- **Tecnologias/caminhos comparados:** warp de path subdividido × raster por fatias, `feDisplacementMap` × displacement próprio, goo blur+limiar, morph ponto-a-ponto × truque crossfade+goo, `textPath` × layout em caminho próprio.
- **Condições de execução:** palavra-herói bold e fonte de frase; parâmetros em degraus do leve ao extremo.
- **Dados de entrada:** letras a/e/s/o e palavras “coração”, “saudade”; pares de morph curados e não curados.
- **Procedimento futuro:** varrer parâmetros, registrar onde a contraforma fecha, onde a leitura falha e custo por frame.
- **Métricas:** parâmetro máximo legível por efeito, fechamento de contraforma (sim/não), tempo por frame **(futuro)**.
- **Critério de aprovação proposto:** faixa segura documentada com margem antes da falha de leitura.
- **Critério de reprovação:** efeito só funciona em parâmetro que já fecha contraforma ou exige fonte não disponível.
- **Limitações conhecidas:** faixa segura é por fonte/palavra; não vira preset universal sem nova prova.

#### T-TIP-11 — Qualidade de borda no tamanho final sob escala/rotação/perspectiva (TIP-11)
- **Objetivo:** comparar serrilhado/borrão entre texto vivo, path, raster/SDF e supersampling a 1080×1920.
- **Hipótese:** texto vivo/vetor mantém borda melhor que textura ampliada; supersampling reduz serrilhado ao custo de tempo **(hipóteses)**.
- **Tecnologias/caminhos comparados:** DOM/SVG/Canvas texto vivo, path rasterizado, atlas/SDF em resoluções propostas, CSS 3D × homografia própria, com/sem supersampling 2×.
- **Condições de execução:** palavra grande parada, escalando, rotacionando e em perspectiva; fundo fotográfico e chapado.
- **Dados de entrada:** palavra-herói com curvas e diagonais (ex.: “saudade”, “AV” no corpus).
- **Procedimento futuro:** renderizar sequências curtas idênticas por rota; inspeção ampliada e em tamanho real; medir tempo/memória.
- **Métricas:** avaliação visual de serrilhado/borrão/“fervura” de borda, tempo por frame e memória **(futuros)**.
- **Critério de aprovação proposto:** borda aceita na inspeção em tamanho real dentro do orçamento de tempo definido (L5).
- **Critério de reprovação:** serrilhado/borrão visível em tamanho real ou custo acima do orçamento.
- **Limitações conhecidas:** sem orçamento L5 e sem prova de recompressão de plataforma (L6), aprovação é parcial.

#### T-TIP-12 — Legibilidade em animação e tempo de repouso (TIP-12)
- **Objetivo:** estabelecer se a palavra/frase é lida durante a animação proposta e qual repouso mínimo é necessário.
- **Hipótese:** entra–para–sai com repouso declarado é lido; movimento contínuo de texto+câmera não é **(hipótese apoiada em PESQ ref. 47)**.
- **Tecnologias/caminhos comparados:** não é comparação de biblioteca; compara regimes de direção (stagger+blur, mola, câmera móvel, palavra-chave) sobre a mesma rota.
- **Condições de execução:** exibição em tamanho de celular proposto **(a definir)**, pessoa leitora sem conhecer a letra, uma única exibição por variante.
- **Dados de entrada:** frase lenta e frase rápida do corpus musical; variantes com repousos diferentes.
- **Procedimento futuro:** apresentar variantes em ordem contrabalanceada **(desenho a aprovar)**; registrar leitura correta e tempo de repouso por palavra.
- **Métricas:** taxa de palavras lidas corretamente, repouso mínimo associado à leitura, queixas de esforço registradas qualitativamente.
- **Critério de aprovação proposto:** limiar de leitura definido antes do teste (L3) atingido na variante escolhida.
- **Critério de reprovação:** leitura abaixo do limiar ou dependente de rever o vídeo.
- **Limitações conhecidas:** amostra pequena de leitores não generaliza; resultado orienta direção, não certifica acessibilidade.

#### T-TIP-13 — Fonte ausente/atrasada, fallback detectável e licença registrada (TIP-13)
- **Objetivo:** garantir que falha de fonte seja detectada e nunca vire substituição silenciosa em render final.
- **Hipótese:** espera explícita de carregamento + conferência de métricas detecta fallback **(hipótese)**.
- **Tecnologias/caminhos comparados:** carregamento via CSS/`@font-face`, fonte local versionada, rota Skia/CanvasKit se aplicável.
- **Condições de execução:** ambiente de teste futuro com fonte presente, ausente e atrasada de propósito.
- **Dados de entrada:** corpus §3.0 e registro de licença/versão da fonte candidata.
- **Procedimento futuro:** renderizar nas três condições; comparar métricas/larguras e verificar se o pipeline acusa a falha.
- **Métricas:** detecção da falha (sim/não), diferença de largura no fallback, licença registrada (sim/não).
- **Critério de aprovação proposto:** falha detectada e render final bloqueado/avisado; licença compatível registrada.
- **Critério de reprovação:** substituição silenciosa ou licença incompatível/ausente.
- **Limitações conhecidas:** não resolve licença de outras fontes/bibliotecas; cada adoção exige registro próprio.

#### T-TIP-14 — Features e gesto de fonte display/manuscrita (TIP-14)
- **Objetivo:** verificar alternates/ligaduras/conexões da fonte candidata e o efeito de animar por glifo sobre o gesto.
- **Hipótese:** palavra inteira em path/raster preserva gesto melhor que glifo vivo separado **(hipótese)**.
- **Tecnologias/caminhos comparados:** texto vivo com features ligadas/desligadas, path da palavra inteira, raster da palavra, glifo separado.
- **Condições de execução:** fonte display/manuscrita candidata nomeada; palavra com conexão/ligadura esperada.
- **Dados de entrada:** palavras do corpus que exercitem a feature; se a fonte não tiver feature, registrar ausência.
- **Procedimento futuro:** folha de prova de features; animar entrada por glifo × palavra inteira; comparar gesto e acentos.
- **Métricas:** features aplicadas (lista), quebra de conexão (sim/não), integridade de acentos.
- **Critério de aprovação proposto:** features prometidas aparecem e gesto sobrevive ao regime de animação escolhido.
- **Critério de reprovação:** feature ausente/não aplicada ou conexão destruída pelo stagger.
- **Limitações conhecidas:** vale para a fonte candidata; preset manuscrito genérico continua hipótese.

### 3.2 Testes de sincronização musical

#### T-SIN-01 — Erro de onset vocal contra marcação manual (SIN-01)
- **Objetivo:** medir erro de onsets de palavra/sílaba produzidos pelo método futuro a especificar.
- **Hipótese:** método automático acerta dentro da tolerância editorial em verso claro e erra mais em ataque suave/backing **(hipótese)**.
- **Tecnologias/caminhos comparados:** método automático candidato **(a nomear em etapa futura; nenhum é presumido aqui)**, marcação manual como referência, override manual como correção.
- **Condições de execução:** corpus musical §3.0; referência marcada antes de ver a saída automática.
- **Dados de entrada:** áudio + letra conferida + onsets de referência.
- **Procedimento futuro:** gerar onsets, parear por ocorrência, calcular erro com sinal e taxa fora da tolerância.
- **Métricas:** erro mediano e percentil alto em ms, % fora da tolerância proposta, falsos/perdidos.
- **Critério de aprovação proposto:** tolerância definida antes (ex.: proposta a aprovar, não fato) atingida na maioria declarada das ocorrências, com restantes corrigíveis por override.
- **Critério de reprovação:** erro sistemático (sempre cedo/tarde) ou taxa fora da tolerância que exija remarcar o trecho inteiro.
- **Limitações conhecidas:** referência manual também tem erro de audição; resultado é por repertório/arranjo testado.

#### T-SIN-02 — Grade de batidas e deriva por seção (SIN-02)
- **Objetivo:** medir erro e deriva da grade de batidas/tempo em trechos regulares, sincopados e com rubato.
- **Hipótese:** grade é estável em trecho regular e deriva/confunde em síncope/rubato **(hipótese)**.
- **Tecnologias/caminhos comparados:** estimador candidato futuro **(a nomear)**, marcação manual de tempos, grade fixa por BPM declarado como controle.
- **Condições de execução:** trechos de ~40 s propostos por tipo; marcação por seção.
- **Dados de entrada:** áudio + tempos de referência + seções marcadas.
- **Procedimento futuro:** comparar cada batida estimada com a referência; acumular erro ao fim do trecho.
- **Métricas:** erro por batida (ms), deriva acumulada, batidas trocadas de fase (tempo forte × fraco).
- **Critério de aprovação proposto:** sem troca de fase e deriva dentro da tolerância aprovada no trecho regular; comportamento em rubato documentado, mesmo se for “não usar grade aqui”.
- **Critério de reprovação:** troca de fase ou deriva que faz pulso brigar com a voz sem aviso.
- **Limitações conhecidas:** não prova que pulso na batida é a melhor direção para toda cena (X8).

#### T-SIN-03 — Mapeamento de envelope sem tremor nem atraso percebido (SIN-03)
- **Objetivo:** encontrar suavização e teto visual em que envelope reage à voz sem tremer em sustentação.
- **Hipótese:** ataque rápido + liberação mais lenta + teto de deslocamento parecem musicais **(hipótese)**.
- **Tecnologias/caminhos comparados:** envelope cru, suavizações propostas, sinal de onset/batida como alternativa discreta.
- **Condições de execução:** mesma palavra/propriedade (escala ou tracking) em trecho sustentado e em ataque.
- **Dados de entrada:** áudio com nota sustentada e ataque claro; propriedade visual única por variante.
- **Procedimento futuro:** renderizar variantes; medir variação em sustentação e atraso do pico visual após o ataque.
- **Métricas:** amplitude de tremor em sustentação, atraso de pico (ms/frames), saturação no refrão (sim/não).
- **Critério de aprovação proposto:** tremor abaixo do limiar visual aprovado e pico sem atraso percebido na inspeção.
- **Critério de reprovação:** tremor visível em nota parada ou reação que chega depois da sílaba.
- **Limitações conhecidas:** gosto de amplitude é editorial; teste estabelece faixa, não gosto universal.

#### T-SIN-04 — Alinhamento palavra por palavra com repetições e alongamentos (SIN-04)
- **Objetivo:** medir acerto de início/fim de cada ocorrência de palavra, incluindo refrão repetido e vogal alongada.
- **Hipótese:** repetições e melisma concentram os erros **(hipótese)**.
- **Tecnologias/caminhos comparados:** alinhador candidato futuro **(a nomear)**, marcação manual, correção por override.
- **Condições de execução:** corpus musical com refrão repetido; letra conferida ocorrência a ocorrência.
- **Dados de entrada:** áudio, letra com ids por ocorrência [PROP §8.3], referência manual.
- **Procedimento futuro:** parear por id, calcular erro de início/fim e trocas entre ocorrências repetidas.
- **Métricas:** erro mediano/percentil alto, % fora da tolerância, nº de trocas de ocorrência.
- **Critério de aprovação proposto:** tolerância pré-aprovada atingida sem troca de ocorrência no refrão.
- **Critério de reprovação:** palavra exibida na ocorrência errada ou fim que invade a palavra seguinte de forma visível.
- **Limitações conhecidas:** letra divergente da performance (SIN-06) contamina o alinhamento; separar erro de letra de erro de tempo.

#### T-SIN-05 — Acurácia da silabificação cantada (SIN-05)
- **Objetivo:** medir acerto do silabificador por regras+exceções contra separação ouvida na performance.
- **Hipótese:** regras acertam o caso comum e falham em ditongo/hiato/elisão/nome próprio **(hipótese apoiada em CAT §3)**.
- **Tecnologias/caminhos comparados:** regras isoladas, regras+dicionário de exceções, override manual como teto de referência.
- **Condições de execução:** corpus de palavras cantadas com referência por audição; categorias separadas.
- **Dados de entrada:** palavras/frases cantadas e separação de referência por ocorrência.
- **Procedimento futuro:** silabificar sem ver a referência; comparar fronteiras por categoria; registrar exceções necessárias.
- **Métricas:** acerto de fronteira por categoria, nº de exceções por trecho, erros em palavra-herói.
- **Critério de aprovação proposto:** limiar por categoria definido antes; palavra-herói só com override conferido.
- **Critério de reprovação:** erro sistemático em categoria comum ou dependência de exceção para quase toda palavra.
- **Limitações conhecidas:** pronúncia varia por cantor/região; dicionário de um repertório pode não transferir.

#### T-SIN-06 — Representação de elisão, melisma, respiro e improviso (SIN-06)
- **Objetivo:** verificar se o dado de sincronia consegue representar performance que foge do texto escrito sem forçar erro visual.
- **Hipótese:** campos de ocorrência para alongamento/elisão/eco resolvem os casos do corpus **(hipótese de desenho)**.
- **Tecnologias/caminhos comparados:** dado só com onset/duração, dado enriquecido proposto, decisão editorial manual registrada.
- **Condições de execução:** trechos com melisma, elisão entre palavras, respiro interno e repetição improvisada.
- **Dados de entrada:** áudio, letra escrita, transcrição do cantado feita por audição.
- **Procedimento futuro:** representar cada caso nos dois formatos; renderizar leitura resultante e conferir ouvido × tela.
- **Métricas:** casos representáveis sem gambiarra, divergências ouvido × tela restantes.
- **Critério de aprovação proposto:** todos os casos do corpus representáveis com decisão registrada.
- **Critério de reprovação:** caso comum exige falsificar onset/palavra para caber no formato.
- **Limitações conhecidas:** corpus pequeno não enumera toda performance; formato precisa de válvula de escape editorial.

#### T-SIN-07 — Marcação de eventos musicais e viradas de seção (SIN-07)
- **Objetivo:** medir concordância de eventos (refrão, ponte, entrada de instrumento, virada) com referência editorial.
- **Hipótese:** eventos de seção clara concordam; virada gradual diverge **(hipótese)**.
- **Tecnologias/caminhos comparados:** marcação automática candidata futura **(a nomear)**, marcação editorial manual, híbrido com correção.
- **Condições de execução:** trecho com pelo menos uma virada clara e uma gradual.
- **Dados de entrada:** áudio e eventos de referência com tipo e tempo.
- **Procedimento futuro:** comparar tempo/tipo de cada evento; registrar eventos extras/perdidos.
- **Métricas:** erro de tempo por evento, extras/perdidos por tipo.
- **Critério de aprovação proposto:** evento de refrão dentro da tolerância aprovada; divergência em virada gradual documentada e corrigível.
- **Critério de reprovação:** troca de mundo no compasso errado sem correção simples.
- **Limitações conhecidas:** evento é em parte julgamento; concordância não prova melhor decisão de direção.

#### T-SIN-08 — Custo e sobrevivência do override manual (SIN-08)
- **Objetivo:** medir tempo de correção por trecho e verificar se overrides sobrevivem a reanálise e troca de corte.
- **Hipótese:** override por id estável sobrevive; override por tempo absoluto quebra ao trocar o corte **(hipótese apoiada em PROP §8.3)**.
- **Tecnologias/caminhos comparados:** override por id de ocorrência, override por tempo absoluto, remarcação completa como controle de custo.
- **Condições de execução:** trecho representativo com erros conhecidos plantados pela análise automática futura; depois, corte deslocado.
- **Dados de entrada:** onsets/palavras/sílabas com erros, lista de correções esperadas.
- **Procedimento futuro:** corrigir cronometrando; reanalisar e trocar o corte; verificar cada override.
- **Métricas:** tempo de correção por minuto de música, overrides preservados/perdidos, erros reintroduzidos.
- **Critério de aprovação proposto:** orçamento de tempo de correção aprovado antes (L5) e zero override perdido em silêncio.
- **Critério de reprovação:** correção consome o ganho do automático ou override some sem aviso.
- **Limitações conhecidas:** tempo depende de quem corrige e da interface futura; medir com a pessoa/fluxo reais previstos.

#### T-SIN-09 — Amostragem de onset em frame e igualdade prévia × final (SIN-09)
- **Objetivo:** comprovar regra única de amostragem e ausência de deslocamento entre prévia e final.
- **Hipótese:** segundos float + regra declarada mantêm o mesmo frame de entrada nas duas saídas **(hipótese)**.
- **Tecnologias/caminhos comparados:** frame mais próximo, sub-frame para efeito contínuo, posterize temporal intencional como variante separada.
- **Condições de execução:** fps de saída declarado antes; onsets distribuídos em fases diferentes do frame.
- **Dados de entrada:** onsets sintéticos de teste futuro em fases conhecidas + trecho musical real.
- **Procedimento futuro:** renderizar prévia e final; registrar frame de entrada de cada palavra nas duas.
- **Métricas:** diferença prévia × final em frames, deslocamento onset→frame em ms.
- **Critério de aprovação proposto:** diferença prévia × final igual a zero frames com a mesma regra.
- **Critério de reprovação:** palavra entra um frame antes/depois no final sem mudança de dado.
- **Limitações conhecidas:** igualdade de frame não garante percepção de sincronia (ver T-SIN-01/T-SIN-12).

#### T-SIN-10 — Offset zero entre análise, render e mux (SIN-10)
- **Objetivo:** provar que a origem de tempo é a mesma do corte ao arquivo final.
- **Hipótese:** metadado de offset do corte + mux da mesma origem mantém offset zero **(hipótese)**.
- **Tecnologias/caminhos comparados:** pipeline com origem registrada, pipeline com ajuste manual posterior como controle negativo.
- **Condições de execução:** trecho cortado com silêncio inicial conhecido e marca audível/visível de referência **(material de teste futuro)**.
- **Dados de entrada:** áudio original, corte, onsets referenciados à origem declarada.
- **Procedimento futuro:** atravessar análise→render→mux; medir posição final da marca contra o esperado.
- **Métricas:** offset final em ms/frames, variação entre repetições do mesmo render.
- **Critério de aprovação proposto:** offset dentro de meio frame e repetível entre renders idênticos.
- **Critério de reprovação:** offset constante acima de meio frame ou variação entre renders.
- **Limitações conhecidas:** prova o pipeline testado; trocar ferramenta de corte/mux exige repetir.

#### T-SIN-11 — Camada vocal de backing/coro com eco tipográfico (SIN-11)
- **Objetivo:** verificar se apoio vocal pode ter ocorrência própria e eco visual sincronizado sem contaminar a voz principal.
- **Hipótese:** campo de camada vocal + onset próprio/derivado declarado resolve o corpus **(hipótese de desenho)**.
- **Tecnologias/caminhos comparados:** onset único misturado, camadas separadas com onset próprio, eco derivado com atraso declarado.
- **Condições de execução:** trecho com backing audível e palavra repetida pelo coro.
- **Dados de entrada:** áudio, ocorrências principal/apoio marcadas por audição.
- **Procedimento futuro:** renderizar eco nas variantes; conferir entrada do eco × entrada do apoio e integridade da principal.
- **Métricas:** erro do eco em ms/frames, palavras fantasmas, erro induzido na principal.
- **Critério de aprovação proposto:** eco dentro da tolerância aprovada e principal inalterada.
- **Critério de reprovação:** eco entra com a principal quando o apoio entra depois, ou cria palavra que ninguém canta naquele momento.
- **Limitações conhecidas:** separação de vozes na mixagem não é presumida; marcação pode ser manual.

#### T-SIN-12 — Densidade rápida: repouso, assentamento e regime de seleção (SIN-12)
- **Objetivo:** determinar, em trecho rápido, se palavra-por-palavra integral é legível ou se seleção/destaque é necessária.
- **Hipótese:** integral falha por falta de repouso; seleção de palavra-chave mantém leitura e sincronia percebida **(hipótese apoiada em PESQ refs. 18, 20, 47)**.
- **Tecnologias/caminhos comparados:** regimes de direção sobre a mesma rota — integral com stagger, integral sem stagger, palavra-chave, frase com destaque único.
- **Condições de execução:** trecho rápido do corpus; leitor sem conhecer a letra; uma exibição por variante.
- **Dados de entrada:** onsets/durações conferidos, frase rápida, variantes renderizadas futuras.
- **Procedimento futuro:** medir repouso por palavra em cada regime e leitura correta; registrar onde o assentamento invade a próxima palavra.
- **Métricas:** repouso mínimo/médio por palavra, taxa de leitura, nº de assentamentos invadindo a próxima entrada.
- **Critério de aprovação proposto:** regime escolhido atinge limiar de leitura pré-definido (L3) no trecho rápido.
- **Critério de reprovação:** nenhum regime atinge o limiar sem reduzir densidade ou mudar o trecho.
- **Limitações conhecidas:** resultado é por velocidade/frase; não fixa regra para todo refrão.


---


## 3.2 Renderização e composição
## 3. Testes futuros especificados (não executados)

Um teste por risco. Legenda: **Obj** objetivo · **Hip** hipótese ·
**Tec** tecnologias/caminhos comparados · **Cond** condições ·
**Ent** dados de entrada · **Proc** procedimento · **Met** métricas ·
**Apr** aprovação · **Rep** reprovação · **Lim** limitações.
Condições comuns a todos, salvo indicação contrária: mesma máquina/ambiente
registrado (versões, flags, backend efetivo), saída 1080×1920, tempo como
entrada explícita, seeds fixas, assets resolvidos antes da captura, repetições
suficientes para reportar mediana e dispersão (nº a fixar no protocolo da
etapa de testes), e **nenhum limiar numérico de tempo herdado desta frente** —
aprovação de desempenho depende do orçamento que o usuário ainda precisa
definir ([PEN] §11; seção 4). Onde “aprovar” fala em igualdade visual, o
critério é diferença zero ou abaixo de tolerância declarada **antes** de
executar.

**T-REN-01 (REN-01).** Obj: inventariar navegador e contexto gráfico reais.
Hip: contexto WebGL/WebGPU pode não existir sem opt-in. Tec: navegador
instalado (se houver) em modos padrão e com flags de software rendering
documentadas; caminho sem navegador como controle. Cond: headless, sem GPU.
Ent: página/cena mínima de cor sólida conhecida. Proc: localizar executável/
versão; tentar criar contexto WebGL/WebGPU por modo; registrar backend
efetivo, extensões e erros. Met: sucesso/falha por modo, backend reportado,
tempo de inicialização. Apr: ao menos um caminho reproduzível documentado com
backend conhecido. Rep: nenhum contexto, ou backend desconhecido/silencioso.
Lim: prova disponibilidade, não desempenho nem qualidade.

**T-REN-02 (REN-02).** Obj: comparar passe shader em software × CPU direta.
Hip: cadeia full-res em SwiftShader perde para raster CPU; passe único pode
ser competitivo. Tec: WebGL/SwiftShader (se T-REN-01 aprovar) × FFmpeg ×
NumPy/SciPy × Canvas 2D/Skia CPU (conforme disponibilidade registrada).
Cond: mesmo efeito, mesma resolução/qualidade alvo. Ent: frame foto+letra
representativo, 1 passe e cadeia de 4–8 passes. Proc: renderizar N frames
idênticos por caminho, descartando aquecimento declarado. Met: s/frame
(mediana/dispersão), memória, diferença visual entre caminhos. Apr: caminho
escolhido para a próxima etapa cabe no orçamento do usuário com qualidade
equivalente. Rep: todos acima do orçamento ou qualidade divergente. Lim:
resultado vale para os efeitos/resolução testados; não generaliza para
qualquer shader.

**T-REN-03 (REN-03).** Obj: verificar WebGPU real e fallback. Hip: WebGPU
indisponível/experimental no Linux headless, com fallback para WebGL2.
Tec: WebGPU direto × biblioteca com renderer WebGPU/fallback × WebGL2.
Cond: headless sem GPU. Ent: cena mínima + passe de pós simples. Proc:
registrar adapter/backend efetivo em cada caminho e forçar ausência de WebGPU.
Met: backend efetivo, erros, s/frame, diferença visual. Apr: backend sempre
conhecido e registrado; fallback explícito, nunca silencioso. Rep: troca de
backend sem registro ou falha sem erro claro. Lim: maturidade muda com
versão; repetir a cada atualização do navegador.

**T-REN-04 (REN-04).** Obj: mapear divergência entre backends/variantes.
Hip: SwiftShader-driver, SwiftShader-WebGL, llvmpipe, CanvasKit-WebGL2 e
Skia-CPU (os que existirem) divergem em custo/precisão/cor. Tec: variantes
disponíveis após inventário. Cond: mesma cena, mesmos parâmetros. Ent: cena
com gradiente, alpha, blur e blend. Proc: renderizar por variante com
flags/versões registradas. Met: s/frame, diferença máxima/média por pixel,
erros. Apr: variantes aprovadas produzem resultado dentro da tolerância
pré-declarada ou são excluídas explicitamente. Rep: divergência visual sem
explicação/registro. Lim: só cobre variantes presentes no ambiente.

**T-REN-05 (REN-05).** Obj: provar captura íntegra frame a frame. Hip:
captura pode vir preta/limpa ou antes de asset resolver. Tec: captura do
navegador × leitura explícita de buffer × caminho FFmpeg/CPU como referência.
Cond: headless, sequência com cor/posição mudando por frame. Ent: padrão com
marcador único por frame, fonte e imagem com carregamento controlado.
Proc: capturar sequência completa e conferir marcador de cada frame.
Met: frames pretos/errados/atrasados (contagem), s/frame de captura.
Apr: zero frames incorretos na sequência. Rep: qualquer frame preto, repetido
ou fora de ordem sem erro reportado. Lim: padrão sintético não prova cena
complexa; repetir na cena-padrão 7.

**T-REN-06 (REN-06).** Obj: medir custo de blur/bloom por resolução de passe.
Hip: 1/2–1/4 res reduz custo aproximadamente com a área, com perda visual
pequena para glow/fundo. Tec: FFmpeg `gblur/boxblur` × Pillow/SciPy × Canvas
`filter/shadowBlur` × SVG `feGaussianBlur` (disponíveis). Cond: raios
pequeno/médio/grande declarados. Ent: foto+letra com brilho, bloom por
receita threshold→blur→screen. Proc: variar resolução do passe (1, 1/2, 1/4)
e raio. Met: s/frame, memória, diferença visual vs. full-res. Apr:
configuração dentro do orçamento e diferença abaixo da tolerância visual
pré-declarada. Rep: só full-res passa visualmente e estoura orçamento.
Lim: tolerância visual é julgamento a registrar com o usuário.

**T-REN-07 (REN-07).** Obj: medir displacement/refração/iluminação por
amostras e resolução. Hip: custo cresce com amostras×área; mapa em meia
resolução e pré-render viabilizam offline. Tec: FFmpeg `displace/remap` ×
SciPy `map_coordinates` × SVG displacement/turbulence × shader software;
god rays radial × sprite de feixe. Cond: mapas suaves declarados, margem de
borda fixa. Ent: fundo fotográfico, elemento refrator, fonte de luz com
máscara de oclusão. Proc: variar amostras (god rays), escala de displacement
e resolução do passe/mapa. Met: s/frame, memória, banding/smear avaliados em
recortes, diferença vs. referência full-res. Apr: ponto de operação dentro do
orçamento sem artefato acima da tolerância. Rep: artefato ou custo inaceitável
em todas as configurações. Lim: qualidade de mapa é variável artística; teste
não valida gosto.

**T-REN-08 (REN-08).** Obj: validar ROI com margem. Hip: ROI com margem ≥
alcance do efeito iguala quadro inteiro; margem curta cria halo/corte.
Tec: caminho de composição candidato com/sem ROI. Cond: mesmo efeito e
parâmetros. Ent: elemento local com blur/glow/displacement sobre fundo.
Proc: renderizar quadro inteiro (referência) e ROI com margens crescentes.
Met: diferença máxima/média, s/frame, área processada. Apr: menor margem com
diferença zero/tolerada e ganho de tempo registrado. Rep: nenhuma margem
testada iguala a referência. Lim: margem válida depende do efeito/parâmetro.

**T-REN-09 (REN-09).** Obj: provar invalidação de cache/pré-render. Hip:
chave incompleta devolve resultado velho. Tec: cache candidato × render sem
cache (referência). Cond: cache quente entre execuções. Ent: cena com asset,
parâmetro, tempo e perfil alteráveis um por vez. Proc: renderizar, mudar uma
entrada, re-renderizar com cache quente e comparar com referência fria.
Met: frames divergentes (contagem/diferença), tempo com/sem cache. Apr: zero
divergência em todas as mutações. Rep: qualquer resultado velho silencioso.
Lim: cobre mutações enumeradas; chave precisa ser auditada a cada novo
parâmetro.

**T-REN-10 (REN-10).** Obj: medir memória máxima por configuração. Hip:
float e paralelismo elevam pico até pressão/swap. Tec: pipeline candidato em
8-bit × float, serial × paralelo crescente. Cond: RAM do ambiente registrada,
sem outros renders simultâneos. Ent: cena-padrão 7 (seção 5). Proc: executar
configurações crescentes medindo pico. Met: RSS máximo, swap, s/frame, falhas
de alocação. Apr: configuração aprovada com pico abaixo do limite de ambiente
declarado antes do teste e sem swap. Rep: swap/falha na configuração mínima
necessária. Lim: pico depende de assets; registrar tamanhos usados.

**T-REN-11 (REN-11).** Obj: medir ganho e igualdade do paralelismo. Hip:
ganho sublinear por contenção/memória; estado oculto quebra igualdade.
Tec: serial × fatias paralelas (2, 4, … até limite de T-REN-10) × fora de
ordem. Cond: mesma cena/seed. Ent: sequência com partículas/grain semeados e
sinal musical. Proc: renderizar nos três modos e comparar frame a frame.
Met: tempo total, speedup, memória, frames divergentes. Apr: zero divergência
e speedup registrado (valor aceitável definido pelo orçamento do usuário).
Rep: divergência ou speedup ≤1 com custo de memória maior. Lim: speedup vale
para esta máquina/cena.

**T-REN-12 (REN-12).** Obj: validar prévia e render seletivo vs. final.
Hip: perfil reduzido pode aprovar o que o final não reproduz. Tec: mesmo
modelo em perfil prévia × final; trecho seletivo × sequência inteira.
Cond: mesmos `t`/onsets. Ent: cena com letra, blur, máscara e movimento.
Proc: comparar prévia ampliada com final nos mesmos tempos e trecho seletivo
com o trecho da sequência inteira. Met: diferença visual, deslocamento de
elemento, s/frame prévia/final. Apr: seletivo idêntico ao inteiro; prévia
dentro da tolerância pré-declarada para movimento/sincronia. Rep: seletivo
diverge ou prévia esconde defeito do final. Lim: tolerância de prévia é
decisão de processo com o usuário.

**T-REN-13 (REN-13).** Obj: isolar custo/erro de preparação de assets.
Hip: decode/escala/upload e busca de frame dominam ou erram fora do efeito.
Tec: FFmpeg entregando frames × elemento de vídeo no navegador × asset
pré-escalado/cacheado. Cond: mesmo vídeo-fonte e tempos pedidos. Ent: vídeo
com marcador de frame, fotos grandes e variantes pré-escaladas. Proc: pedir
frames em tempos declarados (incl. fora de fronteira) e medir etapas
separadas. Met: tempo decode/escala/upload por frame, frame entregue × pedido
(erro em frames), memória. Apr: frame exato sempre e custo de preparação
dentro do orçamento. Rep: frame errado silencioso ou preparação dominante sem
mitigação. Lim: depende de codec/resolução do material real.

**T-REN-14 (REN-14).** Obj: provar reprodutibilidade registrada. Hip: mesma
configuração registrada repete; mudança de versão/fonte altera resultado.
Tec: pipeline candidato com manifesto de render. Cond: duas execuções
idênticas e uma com uma variável alterada por vez. Ent: cena com texto,
grain semeado, blend e vídeo. Proc: re-renderizar e comparar hashes/diferença
visual. Met: frames idênticos/divergentes, variável responsável. Apr:
idêntico sob mesmo manifesto; divergência só com variável registrada. Rep:
divergência sob mesmo manifesto. Lim: não prova igualdade entre máquinas
diferentes sem incluí-las no teste.

**T-REN-15 (REN-15).** Obj: obter curvas de escalabilidade. Hip: tempo cresce
com pixels×frames×passes, com quebra por memória/elementos. Tec: caminho
candidato aprovado nos testes anteriores. Cond: variar um fator por vez.
Ent: cena parametrizável (resolução, fps/duração, nº de camadas/máscaras/
partículas). Proc: varredura declarada de cada fator. Met: s/frame, tempo
total, memória, ponto de quebra/falha. Apr: curvas entregues e formato-alvo
dentro do orçamento do usuário. Rep: formato-alvo fora do orçamento ou falha
sem erro claro. Lim: extrapolação além da varredura é hipótese, não resultado.

**T-COM-01 (COM-01).** Obj: validar semântica de árvore/transform. Hip:
herança/âncora/ordem produzem posição diferente da esperada em aninhamento.
Tec: modelo candidato × cálculo manual de referência. Cond: transforms
declarados, sem efeito. Ent: grupos aninhados com palavra/glifo, escala x/y,
rotação e âncoras distintas. Proc: renderizar e medir posição/tamanho de
marcadores. Met: erro de posição/escala em px, ordem de oclusão observada.
Apr: erro zero/tolerância de rasterização pré-declarada. Rep: desvio
sistemático ou ordem ambígua. Lim: valida geometria, não legibilidade.

**T-COM-02 (COM-02).** Obj: validar avaliação do grafo de efeitos. Hip:
ramificação/reuso reavalia subgrafo ou aceita ciclo indevido. Tec: grafo
candidato com contagem de avaliações. Cond: efeitos determinísticos simples.
Ent: grafo com um nó alimentando dois destinos, merge e tentativa de ciclo.
Proc: avaliar e registrar ordem, contagem e erro de ciclo. Met: avaliações
por nó, resultado vs. cálculo manual, erro reportado. Apr: subgrafo
compartilhado avaliado uma vez por frame (ou custo declarado) e ciclo
recusado com erro claro. Rep: reavaliação oculta ou ciclo aceito em silêncio.
Lim: grafo de teste pequeno; repetir na cena-padrão 7.

**T-COM-03 (COM-03).** Obj: validar amostragem de sinais e sincronia. Hip:
onset sub-frame e suavização deslocam o efeito em até um frame. Tec: grafo de
sinais candidato × regra de amostragem alternativa declarada. Cond: fps e
tempos em segundos registrados. Ent: impulsos/onsets em tempos conhecidos,
envelope sintético, palavra entrando no onset. Proc: amostrar valor por frame
e comparar com o esperado pela regra declarada. Met: erro temporal em ms/
frames, valor por frame, divergência prévia×final. Apr: erro conforme a regra
declarada, igual em prévia/final. Rep: atraso não declarado ou regra muda com
perfil. Lim: sinal sintético não valida qualidade de onset real da música.

**T-COM-04 (COM-04).** Obj: validar compartilhamento de textura/máscara.
Hip: mutação/escala de um consumidor contamina outro. Tec: recurso
compartilhado candidato × cópias independentes (referência). Cond: mesmo
recurso, consumidores com parâmetros distintos. Ent: textura de água em três
palavras e máscara em dois elementos, um deles animado. Proc: alterar um
consumidor e comparar os demais com referência. Met: divergência nos
consumidores não alterados, memória economizada. Apr: zero contaminação.
Rep: qualquer alteração cruzada silenciosa. Lim: cobre tipos de recurso
testados.

**T-COM-05 (COM-05).** Obj: mapear interação entre pares de efeitos. Hip:
ordem altera resultado e custo de forma relevante. Tec: vocabulário candidato
(máscara, blur, displacement, glow, blend, perspectiva). Cond: mesmos
parâmetros, só ordem muda. Ent: letra+foto com pares declarados nas duas
ordens. Proc: renderizar matriz de pares e comparar. Met: diferença visual,
s/frame por ordem, legibilidade avaliada em recorte. Apr: ordem canônica por
família registrada com justificativa visual/custo. Rep: ordem livre sem regra
produz resultado imprevisível para o mesmo pedido. Lim: pares não provam
combinações triplas — cena-padrão 5 cobre o empilhamento.

**T-COM-06 (COM-06).** Obj: comparar perspectiva/transform entre caminhos.
Hip: amostragem e borrão divergem; perspectiva forte ilegibiliza letra.
Tec: FFmpeg `perspective` × CSS 3D (se navegador aprovado) × warp próprio/
biblioteca disponível. Cond: mesmos quatro cantos e asset. Ent: grade, foto e
palavra em perspectiva crescente. Proc: renderizar série de inclinações.
Met: erro de canto em px, nitidez/legibilidade em recorte, s/frame. Apr:
caminho por uso declarado dentro da tolerância geométrica/visual. Rep:
divergência sem explicação ou letra ilegível no uso pretendido. Lim:
legibilidade final é julgamento com o usuário.

**T-COM-07 (COM-07).** Obj: detectar franja de alpha. Hip: convenção mista
gera franja em blur/escala. Tec: pipeline candidato × referência
premultiplicada declarada. Cond: mesmos recorte e fundo. Ent: recorte com
borda fina/cabelo sintético ou real autorizado, fundos claro/escuro/saturado,
blur e escala animados. Proc: compor e inspecionar borda ampliada. Met:
diferença de cor na faixa de borda vs. referência, presença de halo.
Apr: sem franja acima da tolerância pré-declarada em nenhum fundo. Rep:
franja visível/mensurável em qualquer fundo. Lim: qualidade da máscara de
origem limita o resultado; separar erro de máscara de erro de alpha.

**T-COM-08 (COM-08).** Obj: comparar sRGB 8-bit × linear float. Hip: 8-bit
lava bloom/blend e banding; float custa memória/tempo. Tec: pipeline em
8-bit × float (onde suportado), com/sem grain-dither. Cond: mesma cena e
intensidades. Ent: gradientes, soma de luz, bloom, foto+letra. Proc:
renderizar variantes e comparar recortes e custo. Met: banding (degraus
contáveis), estouro de branco, s/frame, memória. Apr: espaço de trabalho
escolhido com artefato e custo registrados e aceitos pelo usuário. Rep:
artefato inaceitável em 8-bit e float inviável no orçamento. Lim: decisão
envolve gosto e orçamento, não só métrica.

**T-COM-09 (COM-09).** Obj: validar profundidade/oclusão e parallax. Hip:
2.5D com depth abre buracos; camadas manuais controlam melhor em colagem.
Tec: parallax por camadas × depth manual × depth por modelo (só se
dependência/licença aprovadas) × câmera com planos. Cond: mesmo movimento de
câmera crescente. Ent: colagem com oclusão conhecida e texto atrás de objeto.
Proc: animar câmera e inspecionar bordas/buracos. Met: área de buraco/erro de
borda, flicker, s/frame, custo de preparação por asset. Apr: movimento-alvo
sem buraco/erro acima da tolerância. Rep: buraco ou borda errada no movimento
pretendido. Lim: resultado depende do material; repetir por tipo de asset.

**T-COM-10 (COM-10).** Obj: medir flicker de máscara temporal. Hip: máscara
por frame cintila; suavização atrasa. Tec: máscara bruta × suavizada
temporalmente × manual/keyframe (conforme origem aprovada). Cond: mesma
sequência-fonte. Ent: vídeo curto com sujeito/borda em movimento e fundo
difícil declarado. Proc: gerar máscaras, compor e medir variação entre frames
alinhados ao movimento. Met: variação média/máxima de alpha na borda, atraso
estimado, custo de preparação. Apr: flicker abaixo da tolerância visual
pré-declarada sem atraso perceptível registrado. Rep: cintilação ou atraso
visível. Lim: tolerância visual precisa de validação com o usuário no
material real.

**T-COM-11 (COM-11).** Obj: tabelar equivalência de blend entre backends.
Hip: modos de mesmo nome divergem entre FFmpeg/Canvas/shader. Tec: backends
disponíveis e aprovados. Cond: mesmas cores/alphas de entrada. Ent: cartela
de cores com alpha variado × modos declarados (screen, overlay, soft-light,
difference, addition/lighter etc.). Proc: aplicar cada modo em cada backend.
Met: diferença máxima/média por modo, s/frame. Apr: tabela de equivalência
entregue; modo usado só onde equivalente ou com diferença aceita/registrada.
Rep: mesmo nome com diferença relevante sem registro. Lim: cartela não cobre
toda cor; incluir cores do material real.

**T-COM-12 (COM-12).** Obj: validar ordem fundo→máscara→material→efeito→
brilho. Hip: ordem errada vaza preenchimento/refrata fundo incompleto. Tec:
receita candidata em ordens declaradas. Cond: mesmos assets/parâmetros.
Ent: palavra com textura/vídeo dentro, elemento refrator sobre fundo composto,
sombra/glow. Proc: variar só a ordem e comparar recortes. Met: vazamento fora
da máscara (px), fundo refratado correto/incorreto, diferença visual.
Apr: ordem canônica registrada sem vazamento e com refração do fundo final.
Rep: nenhuma ordem testada satisfaz os três ao mesmo tempo. Lim: receita
válida para este vocabulário; novo material exige revalidação.

---


## 3.3 Mídia real e operação
## 4. Testes futuros especificados (não executados)

Convenções: cada teste nomeia objetivo, hipótese, caminhos comparados,
condições, entradas, procedimento, métricas, aprovação, reprovação e
limitações. Limiares numéricos marcados **[a aprovar]** precisam de decisão de
Angelo antes da execução; nenhum limiar aqui é medição. Testes que dependem de
instalar dependência só rodam após decisão explícita (OPE-05). Ordem sugerida:
inventário (T-OPE-05, T-OPE-06) antes de qualquer teste que assuma navegador ou
modelo.

### 4.1 Testes de mídia (T-MID)

**T-MID-01 (MID-01) — Foto no tamanho real de uso.**
Objetivo: saber até onde cada tipo de foto do acervo pode ir (fundo, recorte,
tela cheia, zoom). Hipótese: parte do acervo não sustenta tela cheia vertical
sem borrão visível. Caminhos: (a) foto como está, reenquadrada; (b) upscale
simples; (c) uso restrito a recorte/fundo com textura. Condições: saída
1080×1920, julgamento em tamanho de celular e em 100%. Entradas: amostra
representativa do acervo real (retrato, grupo, paisagem, foto antiga, ilustração).
Procedimento: ficha por foto (dimensões, orientação EXIF, nitidez), composição
nos três usos, zoom progressivo até o defeito aparecer. Métricas: fator de
ampliação no ponto de defeito; orientação correta sim/não. Aprovação: regra de
uso máximo por foto registrada e julgada aceitável por Angelo. Reprovação: foto
prometida em tela cheia que só funciona como recorte. Limitações: amostra não
cobre acervo futuro; julgamento estético é de Angelo, não métrica.

**T-MID-02 (MID-02) — Frame exato de vídeo-fonte.**
Objetivo: provar que pedir o tempo `t` devolve o frame certo, sempre.
Hipótese: elemento de vídeo no navegador e/ou VFR quebram a exatidão; FFmpeg
entregando frames é exato mas custa decode/escala. Caminhos: (a) FFmpeg
decodifica e entrega frame por índice; (b) elemento de vídeo com seek (se
houver navegador — OPE-06); (c) pré-extração de frames na preparação.
Condições: vídeos reais do acervo + um vídeo sintético com número de frame
queimado na imagem. Entradas: tempos no início, meio, fim, em corte de cena e
fora de ordem. Procedimento: pedir frames em ordem aleatória e sequencial,
comparar número queimado/hash. Métricas: acerto de frame exato (%); duplicados;
tempo por seek **[medir na execução]**. Aprovação: 100% de acerto no sintético e
nos reais, ou desvio conhecido e registrado. Reprovação: qualquer frame errado
silencioso. Limitações: resultado vale para os codecs testados; codec novo exige
reteste.

**T-MID-03 (MID-03) — Sincronia mídia × onset.**
Objetivo: medir offset e drift entre evento visual da mídia e onset musical.
Hipótese: offset constante é corrigível; drift não é aceitável. Caminhos:
(a) mídia alinhada por offset registrado; (b) mídia reamostrada para o relógio
do edit na preparação. Condições: trecho de 40 s a 30 fps **[fps a aprovar]**,
onsets conhecidos. Entradas: vídeo com evento visual marcável, loop, textura
animada. Procedimento: marcar offset em frames no início/meio/fim; repetir com
loop. Métricas: offset (frames), drift (frames em 40 s), emenda de loop.
Aprovação: offset corrigido a 0 e drift 0 dentro da tolerância **[a aprovar,
sugestão inicial: ≤1 frame]**. Reprovação: drift crescente ou emenda audível/
visível fora do compasso. Limitações: depende da precisão dos onsets de entrada,
que é de outra frente.

**T-MID-04 (MID-04) — Textura sem emenda nem moiré.**
Objetivo: validar textura em pan/zoom. Hipótese: textura fina reduzida gera
moiré; ladrilho pequeno gera repetição reconhecível em movimento. Caminhos:
(a) textura maior que o quadro; (b) ladrilhável; (c) procedural (Perlin/grain
FFmpeg — CAT §8). Condições: pan lento e zoom sobre a textura em 1080×1920.
Entradas: papel, halftone, tecido, grão. Procedimento: compor e assistir em
movimento; inspecionar em 100%. Métricas: emenda visível sim/não; moiré sim/não;
escala de grão registrada. Aprovação: nenhuma emenda/moiré julgada visível.
Reprovação: repetição reconhecível em ≤5 s de pan **[a aprovar]**. Limitações:
julgamento visual; compressão da plataforma pode mudar o resultado (testar após
encode).

**T-MID-05 (MID-05) — Borda de recorte limpa.**
Objetivo: provar recorte sem franja/halo sobre qualquer fundo. Hipótese: alfa
não premultiplicado e máscara sem descontaminação geram franja após escala/
blur. Caminhos: (a) máscara como veio da segmentação; (b) máscara com
contração/feather e descontaminação de borda; (c) recorte manual de referência.
Condições: fundos preto, branco e saturado; recorte parado, escalando e com
blur de movimento leve. Entradas: recortes reais (cabelo, roupa clara, roupa
escura, instrumento). Procedimento: compor sobre os três fundos, inspecionar
borda em 100% e em movimento. Métricas: franja visível sim/não por fundo;
largura de halo em px **[medir]**. Aprovação: sem franja julgada visível nos
três fundos. Reprovação: halo que só some num fundo específico. Limitações:
"visível" é julgamento; registrar exemplos aprovados/reprovados como referência.

**T-MID-06 (MID-06) — Segmentação de foto nos casos difíceis.**
Objetivo: saber onde a segmentação automática acerta, onde erra e quanto custa
corrigir. Hipótese: cabelo/transparência/ilustração concentram o erro.
Caminhos: (a) rembg/modelo ONNX; (b) MediaPipe (só pessoa); (c) chroma/luma
quando o fundo ajuda; (d) manual. Condições: só após decisão de instalar
(OPE-05) e licença conferida (OPE-03); CPU da VM. Entradas: conjunto difícil do
acervo real + ilustração. Procedimento: segmentar, revisar borda (T-MID-05),
cronometrar correção manual. Métricas: acerto por caso; minutos de correção por
foto **[medir]**; tempo de inferência **[medir]**. Aprovação: correção total por
foto dentro do orçamento de preparação **[a aprovar]** nos casos que o preset
precisa. Reprovação: caso central do acervo exige refazer à mão sem ganho sobre
o manual direto. Limitações: resultado por modelo/versão; trocar modelo refaz o
teste.

**T-MID-07 (MID-07) — Rotoscopia de vídeo estável.**
Objetivo: máscara de vídeo sem flicker e com custo conhecido por clipe.
Hipótese: inferência frame a frame sem suavização temporal treme na borda.
Caminhos: (a) segmentação por frame crua; (b) com suavização temporal;
(c) máscara manual com keyframes interpolados; (d) chroma quando aplicável.
Condições: clipe curto real (5–10 s) com movimento e oclusão parcial; máscara
cacheada como asset. Entradas: artista se movendo, cabelo, fundo parecido.
Procedimento: gerar máscaras, compor sobre fundo contrastante, assistir em
loop, medir tempo total de preparação. Métricas: flicker julgado; diferença
entre máscaras consecutivas fora de movimento; tempo de preparação por segundo
de clipe **[medir]**. Aprovação: borda estável julgada e custo de preparação
aceito por Angelo. Reprovação: tremor visível ou custo que inviabiliza refazer
após ajuste de enquadramento. Limitações: clipe curto não prova clipe longo nem
outro tipo de movimento.

**T-MID-08 (MID-08) — Tracking manual × automático × superfície.**
Objetivo: decidir o caminho padrão de tracking. Hipótese: (CAT §18) manual
interpolado é mais confiável para edit dirigido; automático perde alvo.
Caminhos: (a) manual por keyframes; (b) automático (exige OpenCV ou equivalente
— OPE-05); (c) região fixa com warp manual (superfície). Condições: vídeo real
com alvo que gira/escala/é ocluído; superfície tipo parede/capa/camiseta.
Entradas: marcador colado ao alvo; palavra presa à superfície. Procedimento:
acompanhar trecho, medir erro de posição do marcador, julgar deslize.
Métricas: erro máximo/médio em px **[medir]**; perdas de alvo; minutos de
trabalho manual por segundo de vídeo **[medir]**. Aprovação: erro dentro da
tolerância **[a aprovar]** sem deslize julgado. Reprovação: perda silenciosa ou
jitter que exige correção maior que o manual direto. Limitações: vale para o
tipo de movimento testado.

**T-MID-09 (MID-09) — Depth útil sem buraco nem halo.**
Objetivo: saber se depth de IA, depth manual por camada ou nenhum sustenta
parallax/DOF falso. Hipótese: (CAT §14) em colagem, depth manual vence em
controle; IA erra em ilustração e borda fina. Caminhos: (a) Depth Anything V2
Small ONNX (após OPE-03/OPE-05); (b) depth manual por camada; (c) gradiente
simples. Condições: foto parada, ilustração e vídeo curto; câmera virtual com
amplitude crescente. Entradas: retrato, paisagem, colagem em camadas.
Procedimento: gerar depth, aplicar parallax e `varblur`, aumentar amplitude até
o defeito. Métricas: amplitude máxima sem buraco/halo julgado; erro visível do
mapa; tempo de inferência por asset **[medir]**. Aprovação: amplitude útil para
o preset sem defeito julgado. Reprovação: buraco/halo na amplitude mínima que o
efeito pede. Limitações: depth relativo não é métrico; vídeo pode reprovar onde
foto aprova (registrar separado).

**T-MID-10 (MID-10) — Vídeo dentro da letra legível.**
Objetivo: provar palavra-janela legível em tamanho de celular. Hipótese:
movimento interno forte e baixo contraste destroem a leitura antes de a técnica
falhar. Caminhos: (a) vídeo dentro da máscara da palavra; (b) textura animada
suave dentro; (c) vídeo dentro de forma grande com palavra sólida ao lado.
Condições: palavra em repouso legível (REF 47), fundo claro e escuro, encode
final aplicado. Entradas: palavras curtas e longas, vídeo calmo e agitado.
Procedimento: leitura por quem não conhece a letra, em movimento, sem pausa.
Métricas: leitura correta sim/não; tempo até ler **[medir, se fizer sentido]**;
contraste letra×fundo. Aprovação: leitura correta de primeira nos casos do
preset. Reprovação: palavra bonita que não se lê. Limitações: leitor de teste
não é público real; repetir com Angelo como juiz final.

**T-MID-11 (MID-11) — Cor consistente ponta a ponta.**
Objetivo: foto, vídeo, recorte e letra com a mesma cor do início ao fim.
Hipótese: conversão YUV/faixa e blend em sRGB 8-bit são as fontes de lavagem.
Caminhos: (a) trabalho em sRGB 8-bit com intensidade contida; (b) camadas de
luz em linear float; (c) conversão única na preparação com espaço registrado.
Condições: cartela de referência atravessando preparação, composição e encode.
Entradas: pele, preto, branco, cor saturada, gradiente. Procedimento: comparar
valores antes/depois de cada etapa; julgar pele e gradiente (banding).
Métricas: desvio de cor por etapa **[medir]**; banding sim/não; preto/branco
preservados sim/não. Aprovação: desvio dentro da tolerância **[a aprovar]** e
pele julgada correta. Reprovação: lavagem sistemática ou banding no gradiente
do preset. Limitações: tela de julgamento influencia; registrar condição de
visualização.

**T-MID-12 (MID-12) — Geometria sem aliasing nem smear.**
Objetivo: escala/perspectiva/displacement limpos em movimento. Hipótese:
filtro de escala e falta de margem são os culpados usuais. Caminhos: (a) escala
no compositor; (b) pré-escala na preparação (libvips/FFmpeg); (c) displacement
com e sem margem. Condições: padrão de linhas finas + foto real com textura
fina; animação lenta. Entradas: grade, texto pequeno de teste, foto.
Procedimento: animar escala/perspectiva/displacement, inspecionar cintilação e
borda. Métricas: aliasing/moiré julgado; smear de borda em px **[medir]**.
Aprovação: sem cintilação julgada no movimento do preset. Reprovação: borda que
treme ou estica visivelmente. Limitações: padrão sintético exagera; confirmar em
foto real.

**T-MID-13 (MID-13) — Colagem que pertence ao mesmo mundo.**
Objetivo: validar a receita de unificação (grade, grão, sombra, borda).
Hipótese: sem etapa de unificação, origens distintas denunciam montagem.
Caminhos: (a) colagem crua; (b) com grade+grão comuns; (c) com grade+grão+
sombra de contato+iluminação falsa. Condições: mesma cena nos três caminhos,
prancha julgada por Angelo antes de qualquer render longo. Entradas: recortes
de origens distintas sobre fundo de papel/cenário. Procedimento: montar prancha
comparativa, registrar julgamento e o que ainda denuncia. Métricas: julgamento
registrado por caminho; lista de defeitos restantes. Aprovação: caminho julgado
"mesmo mundo" por Angelo. Reprovação: nenhum caminho convence — volta para
direção de arte, não para mais efeito. Limitações: julgamento estético, não
transferível automaticamente a outro estilo.

**T-MID-14 (MID-14) — Auditoria de direitos do acervo de um edit.**
Objetivo: todo asset publicado tem origem/licença registrada. Hipótese: parte
do acervo não tem proveniência registrada hoje. Caminhos: (a) ficha de asset
obrigatória na preparação; (b) auditoria manual por edit. Condições: documental;
critério jurídico é de Angelo/assessoria, não desta frente. Entradas: lista de
assets de um edit real. Procedimento: preencher origem, licença, uso permitido
(comercial, plataforma) por asset. Métricas: % de assets com proveniência
completa; assets bloqueados. Aprovação: 100% dos assets do edit com registro ou
substituição aprovada. Reprovação: asset central sem direito confirmado.
Limitações: não é parecer jurídico.

**T-MID-15 (MID-15) — Mudar parâmetro sem refazer tudo.**
Objetivo: medir custo de iteração sobre asset preparado. Hipótese: sem receita
registrada, ajuste pequeno vira repreparação total. Caminhos: (a) preparação
com receita e cache por conteúdo; (b) preparação manual sem receita.
Condições: asset já preparado (máscara/depth/loop). Entradas: mudança de
enquadramento, de tempo e de cor, uma de cada vez. Procedimento: aplicar cada
mudança e registrar o que precisou ser refeito e quanto tempo levou **[medir]**.
Métricas: etapas refeitas; tempo de iteração. Aprovação: mudança comum refaz só
a etapa afetada. Reprovação: qualquer ajuste refaz a preparação inteira sem
aviso. Limitações: vale para os tipos de preparação testados.

**T-MID-16 (MID-16) — Memória e tempo por cena carregada.**
Objetivo: conhecer pico de RAM e segundos/frame da cena mais pesada prevista.
Hipótese: camadas full-res em float e decodes simultâneos dominam o custo.
Caminhos: (a) composição full-res direta; (b) ROI/downscale onde o efeito
permite; (c) pré-render de camadas estáticas. Condições: VM real, sem outros
processos pesados; repetir 3× **[a aprovar]**. Entradas: cena-padrão 7
(seção 6.4). Procedimento: renderizar trecho curto medindo tempo/frame e pico
de RAM por caminho. Métricas: s/frame, pico de RAM, uso de swap **[medir]**.
Aprovação: dentro do orçamento de OPE-12 sem swap. Reprovação: swap ou tempo
que inviabiliza o orçamento. Limitações: CPU compartilhada varia (X11);
registrar condição da VM na medição.

**T-MID-17 (MID-17) — Oclusão limpa com palavra atrás do artista.**
Objetivo: provar profundidade legível sem vazamento. Hipótese: a qualidade da
máscara, não a tipografia, decide (PEN). Caminhos: (a) máscara de segmentação
revisada; (b) máscara manual; (c) oclusão por forma geométrica simples
(controle). Condições: palavra grande atravessando o artista, artista parado e
em movimento (vídeo). Entradas: cena-padrão 6 (seção 6.3). Procedimento:
compor, inspecionar contato letra×corpo em 100% e em movimento. Métricas:
vazamento/franja julgados; legibilidade da palavra parcialmente ocluída.
Aprovação: contato limpo e palavra ainda legível ou oclusão intencional clara.
Reprovação: letra vazando sobre o corpo ou recorte comendo a palavra errado.
Limitações: aprovar em foto não aprova em vídeo (registrar separado).

**T-MID-18 (MID-18) — Morph entre mídias com direção.**
Objetivo: transição líquida que marca a virada sem ghosting dominante.
Hipótese: sem pontos de correspondência, o morph derrete sem direção.
Caminhos: (a) displacement animado simples; (b) morph com correspondência
marcada; (c) corte por oclusão/movimento como alternativa de direção.
Condições: transição curta na virada de seção; julgamento em velocidade real.
Entradas: duas fotos/vídeos reais do acervo. Procedimento: montar as três
transições no mesmo ponto musical e julgar. Métricas: ghosting julgado;
legibilidade do sujeito durante a transição. Aprovação: transição julgada
intencional por Angelo. Reprovação: derretimento que parece erro. Limitações:
par de imagens específico; novo par pode exigir nova correspondência.

### 4.2 Testes de operação (T-OPE)

**T-OPE-01 (OPE-01) — Mesmo `t`, mesmo frame.**
Objetivo: provar determinismo básico. Hipótese: relógio/aleatoriedade/estado
acumulado quebram a repetição. Caminhos: cada caminho de render candidato
separadamente. Condições: mesma cena, mesmos assets, mesmas versões.
Entradas: cena com partículas/grain/jitter e vídeo. Procedimento: renderizar
frames escolhidos duas vezes, em ordens diferentes, com seeds registradas.
Métricas: hash idêntico sim/não por frame; onde diferir, mapa da diferença.
Aprovação: hash idêntico em todos os frames. Reprovação: qualquer diferença sem
causa registrada. Limitações: determinismo nesta máquina/versão não garante
outra versão (OPE-09).

**T-OPE-02 (OPE-02) — Frame isolado, paralelo e retomado.**
Objetivo: ordem de render não muda o resultado. Hipótese: dependência de
frames anteriores e asset não resolvido são as causas. Caminhos: sequencial ×
isolado × fatias paralelas × retomada após interrupção. Condições: mesma cena
do T-OPE-01, trecho com vídeo e efeito temporal. Entradas: lista de frames
espalhados pelo trecho. Procedimento: renderizar pelos quatro modos e comparar
hashes. Métricas: divergências por modo; tempo total por modo **[medir]**.
Aprovação: hashes idênticos nos quatro modos. Reprovação: modo paralelo/retomado
diverge silenciosamente. Limitações: paralelismo testado no nº de processos da
medição; mais processos podem revelar contenção de memória (T-MID-16).

**T-OPE-03 (OPE-03) — Ficha de licenças conferida na fonte oficial.**
Objetivo: nenhuma dependência entra sem licença conhecida e compatível.
Hipótese: pelo menos uma peça cogitada tem restrição relevante (modelo NC,
licença por porte, plugin pago). Caminhos: documental, por dependência.
Condições: fonte oficial do projeto/modelo, não espelho (X12). Entradas: lista
de dependências cogitadas. Procedimento: registrar licença, uso comercial,
atribuição, porte e data da conferência. Métricas: % de dependências com ficha
completa; bloqueios encontrados. Aprovação: ficha completa e compatível com o
uso de Angelo. Reprovação: dependência central incompatível ou indeterminada.
Limitações: licença pode mudar; reconferir na adoção e em atualização maior.

**T-OPE-04 (OPE-04) — Fonte exata ou falha alta.**
Objetivo: render nunca troca de fonte em silêncio. Hipótese: fallback de fonte/
glifo é silencioso nos caminhos de navegador e de sistema. Caminhos: cada
caminho de texto candidato. Condições: fonte do preset presente, depois
removida/renomeada, depois glifo ausente forçado. Entradas: palavra com acento,
cedilha e glifo especial do preset. Procedimento: renderizar nos três estados
e comparar. Métricas: falha explícita sim/não; diferença visual/hash.
Aprovação: ausência da fonte exata interrompe com erro claro. Reprovação:
render "funciona" com outra fonte. Limitações: vale por caminho de texto;
trocar caminho refaz o teste.

**T-OPE-05 (OPE-05) — Inventário real da VM (sem instalar nada).**
Objetivo: substituir premissa por fato sobre o que existe. Hipótese: parte do
que os documentos assumem não está presente (X1, X2). Caminhos: inventário
somente-leitura. Condições: VM atual; registrar data e condição. Entradas:
lista de peças citadas (Chrome/Chromium, Node, FFmpeg e filtros, Python e
pacotes, libvips, Skia, resvg, OpenCV, ONNX Runtime, modelos, fontes).
Procedimento: localizar executável/biblioteca, versão e caminho de cada peça;
conferir filtros FFmpeg um a um contra CAT §1. Métricas: presente/ausente por
peça, com versão. Aprovação: inventário completo e datado publicado para as
outras frentes. Reprovação: peça assumida continua sem verificação. Limitações:
inventário envelhece; repetir após mudança da VM.

**T-OPE-06 (OPE-06) — Navegador headless e captura íntegra.**
Objetivo: apurar X1 e a viabilidade de captura. Hipótese: contexto WebGL exige
flag explícita e captura pode vir preta. Caminhos: (a) Canvas 2D; (b) SVG;
(c) WebGL/SwiftShader; (d) WebGPU, se existir. Condições: só se o inventário
(T-OPE-05) encontrar navegador; flags registradas. Entradas: cena de cor
conhecida + gradiente + texto. Procedimento: capturar frames repetidos,
comparar com a cor esperada e entre si. Métricas: contexto criado sim/não;
frame íntegro sim/não; hash repetível; tempo de captura **[medir]**. Aprovação:
captura íntegra e repetível no caminho que se pretende usar. Reprovação: frame
preto, buffer limpo ou contexto só com flag insegura não aprovada. Limitações:
versão/flags específicas; atualização do navegador refaz o teste.

**T-OPE-07 (OPE-07) — Trocar implementação sem mudar a cena.**
Objetivo: provar que cena não está acoplada ao rasterizador. Hipótese: sem
separação modelo×rasterizador, trocar implementação reescreve o preset.
Caminhos: um efeito (ex.: displacement ou bloom) em duas implementações
(ex.: FFmpeg × NumPy, ou CPU × shader). Condições: mesma cena e parâmetros.
Entradas: cena-padrão com o efeito. Procedimento: trocar só a implementação,
comparar resultado e registrar o que precisou mudar na cena. Métricas: linhas/
arquivos da cena alterados **[contar na execução]**; diferença visual julgada.
Aprovação: cena intacta e resultado equivalente julgado. Reprovação: preset
precisa ser reescrito para trocar de implementação. Limitações: um efeito não
prova todos; escolher o efeito mais acoplado como caso de teste.

**T-OPE-08 (OPE-08) — Regressão visual com golden frames.**
Objetivo: mudança que altera pixel é detectada automaticamente. Hipótese: sem
corpus, regressão passa despercebida. Caminhos: (a) hash exato; (b) diferença
perceptual com tolerância. Condições: determinismo provado (T-OPE-01); corpus =
cenas-padrão 3, 4, 6, 7 (seção 6) + frames de presets aprovados. Entradas:
mudança deliberada pequena (cor, borda, 1 frame de offset) como controle.
Procedimento: gerar golden, aplicar mudança-controle, verificar detecção;
reverter e verificar silêncio. Métricas: detecção sim/não por tipo de mudança;
falso positivo. Aprovação: detecta a mudança-controle e não acusa o idêntico.
Reprovação: mudança visível passa ou idêntico acusa. Limitações: golden
envelhece quando a direção muda de propósito; atualizar golden é decisão
registrada, não automática.

**T-OPE-09 (OPE-09) — Re-render após atualização de versão.**
Objetivo: atualização não muda o preset aprovado em silêncio. Hipótese: filtro/
shaping/cor mudam entre versões. Caminhos: antes × depois de atualizar uma peça
por vez. Condições: golden frames do T-OPE-08; manifesto de versões.
Entradas: cena-padrão afetada pela peça. Procedimento: registrar versões,
atualizar, re-renderizar, comparar. Métricas: diferença por frame; causa
identificada sim/não. Aprovação: idêntico ou diferença explicada e aceita por
Angelo. Reprovação: diferença silenciosa sem causa. Limitações: só cobre a
atualização testada; vira procedimento, não garantia futura.

**T-OPE-10 (OPE-10) — Prévia fiel ao julgamento.**
Objetivo: o que Angelo aprova na prévia é o que o final entrega, no que importa
para o julgamento. Hipótese: simplificação de resolução/qualidade muda caráter
de grain, borda e bloom. Caminhos: prévia × final do mesmo trecho, lado a lado.
Condições: mesmo modelo, perfis declarados (DES §7.5). Entradas: trecho com
grain, máscara fina, bloom e letra. Procedimento: julgar movimento/sincronia na
prévia e acabamento em frames finais; registrar divergências de julgamento.
Métricas: decisões que mudariam entre prévia e final. Aprovação: nenhuma decisão
de aprovação mudaria. Reprovação: prévia aprova o que o final reprova (ou o
inverso). Limitações: vale para os perfis testados; mudar perfil refaz.

**T-OPE-11 (OPE-11) — Cache invalida quando a entrada muda.**
Objetivo: derivado nunca fica velho em silêncio. Hipótese: cache por nome
reutiliza máscara/depth errado após troca de asset. Caminhos: (a) chave por
nome; (b) chave por hash de entrada+parâmetros+versão. Condições: asset
preparado e cacheado. Entradas: mesmo nome com conteúdo diferente; mesmo
conteúdo com parâmetro diferente. Procedimento: trocar entrada mantendo nome,
renderizar e verificar se o derivado mudou; medir crescimento do cache.
Métricas: reutilização indevida sim/não; tamanho do cache por edit **[medir]**.
Aprovação: qualquer mudança de entrada/parâmetro gera derivado novo. Reprovação:
reuso silencioso de derivado velho. Limitações: hash cobre o que foi incluído
na chave; parâmetro esquecido na chave é o defeito a procurar.

**T-OPE-12 (OPE-12) — Orçamento medido por cena-padrão.**
Objetivo: transformar prazo em número medido, não promessa. Hipótese: cena
complexa custa ordem de grandeza diferente da cena simples. Caminhos: perfis
prévia e final; sequencial × paralelo. Condições: VM real, condição registrada,
repetições **[a aprovar]**; orçamento-alvo definido por Angelo antes (PEN §11).
Entradas: cenas-padrão 3, 4, 6, 7 em trecho curto extrapolável. Procedimento:
medir s/frame, pico de RAM e tempo total estimado do trecho de 40 s por cena e
perfil. Métricas: s/frame, RAM, extrapolação registrada como extrapolação.
Aprovação: cena complexa dentro do orçamento aprovado. Reprovação: estouro sem
caminho de redução que preserve o recurso (seção 5). Limitações: extrapolação
não é medição do edit inteiro; CPU compartilhada varia.

**T-OPE-13 (OPE-13) — Proveniência de download conferida.**
Objetivo: modelo/fonte/plugin vem da fonte oficial, com licença e hash.
Hipótese: espelho de terceiro pode divergir da fonte oficial (X12). Caminhos:
documental + conferência de hash. Condições: antes de instalar/usar.
Entradas: cada item baixado ou cogitado. Procedimento: registrar URL oficial,
versão, licença, hash esperado e obtido. Métricas: itens com proveniência
completa; divergências. Aprovação: 100% com fonte oficial e hash conferido.
Reprovação: item central só existe em espelho não verificável. Limitações: hash
prova integridade, não qualidade nem licença — licença é T-OPE-03.

**T-OPE-14 (OPE-14) — Falha alta e manifesto de render.**
Objetivo: erro aparece como erro, com rastro para diagnosticar. Hipótese: hoje
falta de asset/fonte/máscara degradaria em silêncio. Caminhos: render com
falhas injetadas uma a uma. Condições: cena-padrão completa. Entradas: asset
removido, fonte removida, máscara corrompida, frame preto forçado.
Procedimento: renderizar cada falha e registrar comportamento e manifesto
gerado. Métricas: falha explícita sim/não por injeção; manifesto contém
entradas, hashes, versões, parâmetros. Aprovação: toda falha injetada para o
render com mensagem clara. Reprovação: qualquer degradação silenciosa.
Limitações: cobre falhas injetadas; falha nova exige novo caso no corpus.

---


# 4. Cenas-padrão para futura regressão visual
## 4. Contribuição às cenas-padrão 1 e 2

As duas cenas abaixo são **especificações de validação futura**, combinando o teste de eliminação tipográfico de [PROP §8.5] com a cena representativa pedida em [PEND §11]. Nenhuma foi renderizada. Cada cena deve ser renderizada a 1080×1920 em cada caminho candidato que se queira comparar, com versões/fonte/parâmetros registrados e tempo/memória medidos na execução futura — sem isso, ela vira demonstração, não validação.

### 4.1 Cena-padrão 1 — Tipografia complexa

**O que comprova (se aprovada):** que um caminho de texto sustenta, ao mesmo tempo e na mesma palavra/frase, shaping correto, acentuação PT-BR, ligadura/kerning preservados sob animação por glifo, fonte variável animando peso (se a fonte candidata tiver eixo), preenchimento por textura/vídeo com silhueta legível, máscara/deformação dentro da faixa segura e borda limpa no tamanho final — ou seja, o núcleo tipográfico eliminatório de [PROP §8.5] e [PEND].

**Defeitos que deve revelar:** palavra que “pula” ao separar em unidades (TIP-01/TIP-03); acento cortado, deslocado ou substituído (TIP-08/TIP-13); ligadura partida; colisão/empurrão ao animar peso (TIP-04); pivot que faz a letra “andar” (TIP-05); silhueta que some no vídeo interno (TIP-09); contraforma que fecha na deformação (TIP-10); serrilhado/borrão de textura ou CSS 3D (TIP-11); feature/manuscrito destruído (TIP-14).

**Elementos obrigatórios:**
1. Frase PT-BR do corpus §3.0 com acentos, cedilha, ditongo/hiato e par de kerning; ligadura apenas se a fonte a tiver, registrando ausência quando não tiver.
2. Palavra-herói grande e frase em tamanho de leitura, na mesma cena ou em duas tomadas da mesma cena.
3. Entrada com stagger por glifo e, em variante, por sílaba e por palavra, terminando em repouso idêntico ao layout estático de controle.
4. Animação de eixo de fonte variável por seletor, ou registro explícito de que a fonte candidata não é variável (reprovação daquele efeito, não da cena inteira).
5. Uma palavra preenchida por textura e uma por vídeo com frame identificável, com e sem contorno de silhueta.
6. Uma deformação/máscara em parâmetro dentro da faixa proposta e o mesmo efeito um degrau além, para expor o limite.
7. Fundo fotográfico e fundo chapado; inspeção em tamanho real e ampliada da borda.
8. Registro de tempo por frame, memória, versões e fonte/licença por caminho comparado.

**Critério de leitura do resultado (proposto):** caminho que falhar em acento, shaping ou repouso final está reprovado como núcleo tipográfico, por melhor que seja o resto — é a regra do teste de eliminação [PROP §8.5]. Falha só em efeito opcional (eixo variável, deformação extrema) reprova o efeito naquela fonte/rota, não necessariamente o núcleo.

### 4.2 Cena-padrão 2 — Tipografia musical

**O que comprova (se aprovada):** que o conjunto dado de sincronia + motor entrega letra palavra por palavra (e sílaba onde prometido) entrando no onset, assentando antes da próxima palavra, com repouso legível, pulso/envelope sem tremor, backing como eco quando houver, e igualdade prévia × final sem offset de mux — nos regimes lento e rápido.

**Defeitos que deve revelar:** onset cedo/tarde/falso (SIN-01); grade de batida derivando ou trocando fase (SIN-02); envelope tremendo/atrasado (SIN-03); palavra repetida alinhada à ocorrência errada e melisma comprimido (SIN-04/SIN-06); sílaba cantada divergente (SIN-05); virada de seção no compasso errado (SIN-07); override que some ao trocar o corte (SIN-08); palavra entrando um frame diferente no final (SIN-09) ou edit inteiro deslocado pelo mux (SIN-10); eco de backing fora do apoio (SIN-11); frase rápida sem repouso (SIN-12/TIP-12); layout de frase empurrado pela entrada das palavras (TIP-06).

**Elementos obrigatórios:**
1. Trecho lento com ataque suave e trecho rápido de refrão, com marcação manual de referência de onsets/palavras feita antes da saída automática.
2. Frase entrando palavra por palavra com stagger por glifo dentro da palavra, assentamento por mola/easing declarado e repouso medido por palavra.
3. Uma palavra alongada (melisma) e uma elisão entre palavras, representadas explicitamente no dado.
4. Uma sílaba tônica destacada e, em variante, animação por sílaba com override conferido na palavra-herói.
5. Pulso por batida e/ou envelope em propriedade única (escala ou tracking), com teto visual declarado.
6. Backing audível com eco tipográfico em camada própria, ou registro de ausência no trecho escolhido.
7. Virada de seção com troca de hierarquia/paleta ancorada em evento nomeado.
8. Prévia e final gerados da mesma origem de tempo; conferência de frame de entrada e de offset final; registro do tempo de correção manual gasto no trecho.

**Critério de leitura do resultado (proposto):** sincronia só aprova se erro de onset/palavra ficar dentro da tolerância pré-aprovada **e** a leitura em uma exibição atingir o limiar pré-definido (L3). Acerto em ms com frase ilegível reprova; leitura boa com letra sistematicamente atrasada também reprova. Tolerância e limiar precisam ser aprovados por Angelo antes da execução, porque os documentos mostram que sincronia imperfeita pode ser escolha estética [PESQ ref. 16] — o teste mede desvio do alvo declarado, não impõe alvo.

---

## 6. Contribuição às cenas-padrão 3, 4, 6 e 7

Nota de origem: a definição oficial das cenas-padrão não consta dos cinco
documentos lidos por esta frente; abaixo está a **contribuição da frente C**
(o que cada cena precisa conter, provar e revelar, do ponto de vista de mídia,
operação e efeitos pesados) para a consolidação montar as cenas. Durações,
fps e limiares são **[a aprovar]**. Cada cena deve ser renderizável em prévia e
final com o mesmo modelo (DES §7.5) e servir de corpus de regressão (T-OPE-08)
e de medição (T-OPE-12).

### 6.1 Cena-padrão 3 — Fotografia
- **Composição mínima (frente C):** foto de arquivo em tela cheia com
  reenquadramento vertical; a mesma foto como recorte sobre fundo de papel/
  textura; parallax leve entre recorte, fundo e textura; palavra sincronizada
  com repouso legível; grain/grade de unificação; uma variante com depth
  (manual por camada e, se aprovado, de IA) e DOF falso.
- **O que comprova:** MID-01 (foto sustenta o uso), MID-04 (textura), MID-05
  (borda), MID-06 (segmentação), MID-11 (cor), MID-12 (escala/parallax),
  MID-13 (unificação), MID-09 (depth/DOF, na variante).
- **Defeitos que deve revelar:** foto mole/amputada no vertical, franja/halo do
  recorte sobre fundo claro e escuro, textura com emenda/moiré, pele lavada,
  parallax com buraco ou cintilação de borda, DOF com halo, colagem que não
  pertence ao mesmo mundo.
- **Variações obrigatórias:** foto boa × foto limite do acervo; fundo claro ×
  escuro; com × sem unificação (para o julgamento ver o que a etapa faz).
- **Critério de leitura:** prancha de frames julgada por Angelo + ficha da foto
  (uso máximo) registrada; tempo/frame e RAM medidos (T-OPE-12).

### 6.2 Cena-padrão 4 — Vídeo
- **Composição mínima (frente C):** vídeo de arquivo em tela cheia; o mesmo
  vídeo dentro de forma e dentro de palavra (MID-10); recorte/rotoscopia do
  artista sobre fundo gráfico em trecho curto; loop ou trecho alinhado a onsets
  conhecidos; textura/grain sobre o vídeo; corte ou transição por oclusão na
  virada.
- **O que comprova:** MID-02 (frame exato), MID-03 (sincronia/drift), MID-07
  (rotoscopia estável), MID-10 (vídeo na letra), MID-11 (cor de vídeo × foto ×
  letra), OPE-02 (frame isolado/paralelo com vídeo).
- **Defeitos que deve revelar:** frame duplicado/descartado, seek que devolve
  frame errado, drift em relação ao onset, borda de rotoscopia tremendo, palavra
  ilegível com vídeo dentro, preto levantado/faixa errada, emenda de loop fora
  do compasso.
- **Variações obrigatórias:** vídeo CFR × VFR (se existir no acervo); trecho
  calmo × trecho com movimento rápido/oclusão; palavra curta × longa com vídeo
  dentro.
- **Critério de leitura:** acerto de frame exato e offset/drift medidos
  (T-MID-02/T-MID-03), não só julgamento visual; legibilidade testada sem
  conhecer a letra (T-MID-10).

### 6.3 Cena-padrão 6 — Oclusão
- **Composição mínima (frente C):** palavra grande atrás do artista recortado/
  rotoscopado, com parte da palavra ocluída pelo corpo; elemento em primeiro
  plano atravessando e escondendo a troca de fundo/cena (modelo REF 43);
  retrato-janela com silhueta como máscara de lugar (modelo REF 48); sombra de
  contato coerente com a ordem de profundidade.
- **O que comprova:** MID-17 (oclusão), MID-05/MID-06/MID-07 (máscara que a
  sustenta), MID-13 (sombra/unificação), legibilidade sob oclusão parcial.
- **Defeitos que deve revelar:** letra vazando sobre o corpo, recorte comendo a
  palavra no lugar errado, franja no contato letra×corpo, transição por oclusão
  revelando a emenda, sombra que contradiz a profundidade declarada, palavra
  ocluída além do legível sem intenção clara.
- **Variações obrigatórias:** artista parado (foto) × em movimento (vídeo);
  oclusão parcial leve × pesada; fundo claro × escuro atrás da palavra.
- **Critério de leitura:** contato inspecionado em 100% e em movimento
  (T-MID-17); aprovação em foto não transfere para vídeo.

### 6.4 Cena-padrão 7 — Complexa (integração e estresse)
- **Composição mínima (frente C):** tudo junto num trecho curto, no espírito do
  edit real: fundo de vídeo ou foto com parallax/depth, artista recortado com
  oclusão, colagem de objetos/texturas, palavra sincronizada com efeito dentro
  (textura/vídeo), um efeito pesado por vez em variantes (bloom, god rays com
  oclusão, partículas, displacement líquido, fumaça fake), grain final e grade
  comum. Variantes trocam **um** efeito pesado de cada vez, mantendo o resto —
  é assim que custo e defeito de cada efeito ficam atribuíveis.
- **O que comprova:** integração MID-01 a MID-18 no que a cena usa; MID-16
  (memória/IO), OPE-01/OPE-02 (determinismo sob carga), OPE-10 (prévia fiel),
  OPE-12 (orçamento), estratégia da seção 5 (cada efeito no seu lugar:
  composição × pré-render × preparação).
- **Defeitos que deve revelar:** estouro de tempo/RAM/swap, frame errado
  silencioso, prévia que aprova o que o final reprova, efeito pesado que rouba
  a legibilidade, cache velho reutilizado, cor que desanda quando tudo se soma,
  loop de pré-render reconhecível.
- **Variações obrigatórias:** cada efeito pesado isolado × todos juntos; prévia
  × final lado a lado; render sequencial × paralelo × retomado com hash
  comparado (T-OPE-02).
- **Critério de leitura:** cena só "passa" com números medidos (s/frame, RAM,
  hash) **e** julgamento visual registrado; passar no visual estourando o
  orçamento, ou no orçamento destruindo a letra, é reprovação.

---

## 5. Contribuição às cenas-padrão 5 e 7

Os documentos lidos não definem numericamente “cena-padrão 5/7”; esta frente
contribui a partir dos temas dados para a matriz — **5: efeitos combinados** e
**7: composição complexa** — sem presumir definição anterior. As cenas abaixo
são especificação futura de conteúdo e de leitura de resultado, não execução.

### 5.1 Cena-padrão 5 — Efeitos combinados

**Conteúdo mínimo proposto:** fundo foto/vídeo; palavra protagonista com
preenchimento de textura/vídeo, contorno, sombra/glow; displacement ou
refração sobre elemento (não sobre a letra, salvo impacto curto); blur/bloom
em resolução reduzida; máscara animada; blend de luz; grain final; parâmetros
de cada efeito animados independentemente e ao menos um dirigido por sinal
(onset/envelope). Variantes declaradas: ordem de efeitos (COM-05), resolução
dos passes de luz/blur (REN-06) e backend (REN-02/REN-04).

**O que comprova, se executada no futuro:**

- Se independência de parâmetro se mantém sem independência ilusória de
  resultado: mudar um efeito não quebra máscara, preenchimento nem sincronia
  (COM-03, COM-05, COM-12).
- Custo real do empilhamento vs. soma dos efeitos isolados de [EFE] §2 —
  onde o orçamento de passes estoura (REN-06, REN-07).
- Se ROI/margem, cache e perfil de prévia sobrevivem ao efeito combinado
  (REN-08, REN-09, REN-12).
- Qualidade de alpha/cor sob blur+glow+blend simultâneos (COM-07, COM-08,
  COM-11).

**Defeitos que deve revelar:** halo cortado por ROI; franja de recorte sob
glow; bloom lavado/estourado em 8-bit; displacement rasgando borda ou
smear sem margem; preenchimento vazando da letra; refração de fundo
incompleto; efeito atrasado em relação ao onset; legibilidade destruída por
empilhamento; s/frame inviável só quando tudo liga junto (o risco
“bonito em prévia, inviável no final”, [PEN] §11).

### 5.2 Cena-padrão 7 — Composição complexa

**Conteúdo mínimo proposto:** muitas camadas de colagem (foto, recorte com
alpha, textura, vídeo em forma/texto), grupos aninhados com transform herdado,
parallax/profundidade com oclusão e texto atrás de objeto, perspectiva em ao
menos um plano, máscara temporal, textura/máscara compartilhadas entre
elementos, partículas moderadas, câmera virtual e frase com palavras/glifos
em onsets distintos. É a cena representativa ampliada de [PEN] §11.1 (fundo,
colagem com máscara, palavra com textura+stagger, blur e displacement) levada
ao limite de composição.

**O que comprova, se executada no futuro:**

- Semântica completa do modelo: árvore, grafo de efeitos e grafo de sinais
  juntos, sem espaguete nem reavaliação oculta (COM-01–COM-04).
- Profundidade/oclusão e perspectiva sob movimento de câmera (COM-06,
  COM-09) e máscara temporal sem flicker (COM-10).
- Escalabilidade e memória no pior caso declarado, serial e paralelo, com
  preparação de assets e cache quente/frio (REN-09–REN-11, REN-13, REN-15).
- Reprodutibilidade e render seletivo de trecho dentro da cena complexa
  (REN-12, REN-14) e captura íntegra em sequência longa (REN-05).

**Defeitos que deve revelar:** ordem de desenho/oclusão errada; transform
herdado deslocando grupo; buraco de parallax 2.5D; borda de máscara tremendo;
textura compartilhada contaminada; frame de vídeo-fonte errado; memória/swap
no paralelismo; speedup que não compensa; trecho re-renderizado que não casa
com o restante; custo dominado por preparação/upload, não pelo efeito.

**Leitura conjunta:** a cena 5 decide se o **vocabulário de efeitos** é
combinável dentro do orçamento; a cena 7 decide se o **modelo de composição**
escala sem perder correção. Passar em uma não aprova a outra, e nenhuma das
duas, sozinha, escolhe arquitetura — apenas fornece a evidência que
[TEC] §1.6, [ARQ] §10 e [PEN] §11 exigem antes de decidir.

---

*Fim da Frente B. Nenhum código foi escrito, nenhum protótipo ou benchmark
executado, nenhuma dependência instalada, nenhum projeto existente modificado
e nenhuma arquitetura definitiva escolhida. Riscos: 15 REN + 12 COM = 27.
Testes futuros especificados: 27 (um por risco).*

# 5. Estratégia para efeitos pesados
## 5. Estratégia para efeitos pesados

Três lugares onde o efeito pesado pode ser calculado. A escolha é por efeito e
por uso, não uma arquitetura definitiva; o mesmo efeito pode morar em lugares
diferentes em presets diferentes. Nenhum recurso é eliminado: quando um caminho
é caro demais para um uso, o recurso muda de lugar, de resolução de trabalho ou
de envelope temporal — não sai do vocabulário.

- **(i) Renderização durante a composição** — o efeito é calculado frame a
  frame, junto da cena, com parâmetros animáveis e interação com as outras
  camadas. Ganha: direção fina, reação à letra/batida, nenhum asset derivado
  para invalidar. Paga: custo repetido a cada render/prévia, risco de estourar
  orçamento (OPE-12) e memória (MID-16).
- **(ii) Pré-renderização/reutilização** — o efeito é calculado uma vez (loop,
  sprite, mapa, máscara, camada) e reutilizado entre frames e edits, com cache
  por conteúdo (OPE-11). Ganha: custo amortizado, prévia rápida. Paga:
  editabilidade (MID-15), armazenamento, invalidação, risco de repetição
  reconhecível em loop.
- **(iii) Preparação externa de assets** — o trabalho pesado acontece antes da
  composição, sobre a mídia (segmentação, depth, tracking, limpeza de borda,
  normalização de vídeo/cor), gerando asset revisado que a composição só usa.
  Ganha: revisão humana onde o erro é caro, composição leve e determinística.
  Paga: etapa de produção por asset, receita a registrar, refazer quando a
  entrada muda.

Custo qualitativo abaixo usa a escala de CAT §2 (B/M/A/MA por frame full-res) e
a conta de DES §7.1 (passes × área). É estimativa documental, não medição.

### 5.1 Fluido e fumaça
- **(i) Composição:** solver Stable Fluids frame a frame é MA full-res / A em
  grade baixa, dif. 5 (CAT §21); em CPU sem GPU, só offline paciente e com
  controle artístico indireto. Fake em composição (displacement com ruído
  suave, domain warping) é M e dirigível (CAT §10, §21).
- **(ii) Pré-render:** simulação uma vez vira loop/asset reutilizável — caminho
  que CAT §21 chama de obrigatório para solver. Custo alto uma vez, B por uso;
  risco de loop reconhecível e de não reagir à batida/letra do edit específico.
- **(iii) Preparação externa:** sprite/vídeo real de fumaça com alfa preparado
  (recorte, limpeza, loop) e composto com displacement/parallax. Custo de
  preparação por asset; visual fotográfico que solver barato não entrega.
- **Leitura:** vocabulário completo preservado em três níveis — fake dirigível
  na composição para o dia a dia, solver pré-renderizado quando a cena pede
  fluido de verdade, fumaça real preparada quando pede fotografia. Decisão por
  cena, após T-MID-16/T-OPE-12 medirem o custo real.

### 5.2 Partículas
- **(i) Composição:** sistema próprio com sprite pré-renderizado é B–M para
  milhares (CAT §20); posição como função de `t` e seed por identidade mantém
  determinismo (DES §7.4). Custo cresce com tamanho/alfa do sprite (fill-rate),
  não só com contagem.
- **(ii) Pré-render:** loops de poeira/chuva/neve reutilizáveis (CAT §20);
  chuva/neve também por textura rolando com displacement, mais barato que
  partícula individual. Paga repetição e não reagir ao onset.
- **(iii) Preparação externa:** sprites em poucos tamanhos/rotações e com blur
  por profundidade falsa preparados uma vez (CAT §20); emissor e trajetória
  continuam na composição.
- **Leitura:** composição é o lugar natural (reage à batida e à letra);
  pré-render para ambiente contínuo; preparação externa só do sprite. Recurso
  não precisa de GPU para existir; GPU futura só aumentaria contagem/tamanho.

### 5.3 God rays (feixes de luz)
- **(i) Composição:** radial blur sobre máscara de oclusão é A full-res, M em
  1/4 de resolução, dif. 3 (CAT §13); sem máscara vira zoom blur brilhante.
  Amostras de menos geram banding. O número "~18 ms a 720p em SwiftShader" de
  CAT §13 é benchmark de terceiros e **não** é transferível (X9).
- **(ii) Pré-render:** feixes como asset animado (sprite de cone gradiente com
  blend `screen`, rotacionado/animado) — barato e muito usado em motion design
  (CAT §13); perde oclusão real quando o artista atravessa o feixe.
- **(iii) Preparação externa:** máscara de oclusão preparada a partir da
  segmentação do artista/cenário (MID-06/MID-17), para o radial blur em
  composição ou pré-render ocluir de verdade.
- **Leitura:** sprite para feixe decorativo; radial blur em resolução reduzida
  com máscara preparada quando a oclusão é o efeito. Os dois coexistem.

### 5.4 Bloom e glow
- **(i) Composição:** receita threshold → blur em 1/2–1/4 → blend screen/add é
  M com downscale, A full-res (CAT §4); soft knee para não lavar brancos em
  8-bit; glow de elemento usa a máscara alfa como fonte, sem threshold.
- **(ii) Pré-render:** título/elemento estático com glow fixo vira asset
  (CAT §4); glow que pulsa com a batida não pré-renderiza sem perder a reação —
  pré-renderizar a camada de luz e animar intensidade na composição é o meio-termo.
- **(iii) Preparação externa:** máscara/alpha limpo do elemento brilhante
  preparado (MID-05), para o glow não nascer de borda suja.
- **Leitura:** composição em resolução reduzida é o padrão; pré-render só do que
  é estático. Não depende de GPU offline (CAT §4).

### 5.5 Rotoscopia
- **(i) Composição:** segmentação por frame durante o render é o pior lugar:
  custo repetido a cada prévia, sem revisão humana, flicker direto no frame
  final (CAT §17). Só se justifica como prévia descartável **[hipótese]**.
- **(ii) Pré-render/reutilização:** máscara do clipe calculada uma vez e
  cacheada por conteúdo; reutilizável entre renders do mesmo enquadramento.
  Mudar enquadramento/tempo pode invalidar (MID-15/OPE-11).
- **(iii) Preparação externa:** lugar recomendado pelos documentos — segmentar,
  suavizar temporalmente, revisar trechos-chave e guardar máscara como asset
  versionado (CAT §17, §23). Foto parada é inferência única, custo trivial
  amortizado (CAT §17).
- **Leitura:** rotoscopia é preparação, não efeito de composição. O recurso
  continua existindo para qualquer clipe; o que se decide é orçamento de
  preparação por clipe (T-MID-07).

### 5.6 Displacement complexo (líquido, refração, distorção, morph)
- **(i) Composição:** um passe de amostragem full-res é M (CAT §6); mapa suave
  animado por fórmula/ruído dá líquido e refração dirigíveis e reagindo ao
  tempo da cena. Exige margem de borda (MID-12) e ordem de camadas (refração só
  refrata o que já foi composto atrás — CAT §11).
- **(ii) Pré-render:** mapas animados em loop viram asset reutilizável
  (CAT §6–§7); mapa em meia resolução ampliado, porque mapa é suave. Paga
  repetição e perda de reação fina.
- **(iii) Preparação externa:** heightmap/mapa de normais, pontos de
  correspondência de morph e depth que alimenta displacement preparados e
  revisados sobre a mídia específica.
- **Leitura:** displacement é a peça de maior retorno (CAT §6) e mora bem na
  composição; pré-render do mapa quando o padrão se repete; preparação externa
  do que depende da mídia. Complexidade sobe por passes/amostras, não por
  proibição.

### 5.7 Iluminação (sombra, especular, relighting, luz volumétrica falsa)
- **Estado documental:** nenhum dos cinco documentos tem seção de iluminação;
  há peças soltas — blend como linguagem de luz (CAT §16), especular falso na
  refração (CAT §11), relighting aproximado com depth (CAT §14), sombra real de
  papel como modelo (REF 7, 14), grade protegendo pele (REF 28). **Lacuna a
  fechar antes de prometer preset de iluminação.**
- **(i) Composição:** sombra projetada de recorte, glow, blend de luz e
  vinheta são B–M e animáveis com a cena; é onde a luz reage ao movimento.
- **(ii) Pré-render:** luz estática de cenário (feixe, janela de luz, sombra de
  fundo) como camada reutilizável; intensidade animada na composição.
- **(iii) Preparação externa:** normal/depth do asset para relighting
  aproximado, sombra de contato desenhada/revisada sobre o fundo específico,
  correção de cor da mídia para casar com a luz da cena (MID-11/MID-13).
- **Leitura:** iluminação falsa convincente é sobretudo preparação + composição
  leve; relighting de verdade sobre foto é o item menos demonstrado e ganha
  teste próprio quando virar preset (derivado de T-MID-09/T-MID-13).

### 5.8 Segmentação e profundidade (inferência)
- **(i) Composição:** inferência por frame durante o render repete o custo mais
  alto a cada prévia e impede revisão; depth por frame ainda treme (CAT §14).
  Não recomendado como lugar padrão; continua possível como modo exploratório
  descartável **[hipótese]**.
- **(ii) Pré-render/reutilização:** máscara/depth por asset calculados uma vez,
  cacheados e reutilizados em todos os frames e edits que usam o asset
  (CAT §14: "obrigatório" para depth; §23). Custo A por asset, B por uso.
- **(iii) Preparação externa:** o mesmo cálculo, mas com revisão humana,
  correção de borda/depth e ficha de proveniência/licença do modelo
  (OPE-03/OPE-13). É a diferença entre cache automático e asset confiável.
- **Leitura:** inferência é preparação com cache; a composição consome máscara e
  depth como dado. Alternativa sem IA (depth manual por camada, máscara manual,
  chroma) permanece no vocabulário e em colagem pode vencer em controle
  (CAT §14).

### 5.9 Resumo da estratégia

| Efeito | (i) Composição | (ii) Pré-render/reuso | (iii) Preparação externa | Lugar padrão sugerido* |
|---|---|---|---|---|
| Fluido/fumaça | Fake M dirigível; solver MA | Solver vira loop | Fumaça real com alfa | Fake (i); solver (ii); foto (iii) |
| Partículas | B–M, reage à batida | Loop ambiente | Sprite preparado | (i), com sprite de (iii) |
| God rays | Radial blur M em 1/4 res | Sprite de feixe | Máscara de oclusão | Sprite (ii); oclusão real (i)+(iii) |
| Bloom/glow | M com downscale | Glow estático vira asset | Alpha limpo do elemento | (i) em resolução reduzida |
| Rotoscopia | Pior lugar (custo+flicker) | Máscara cacheada do clipe | Segmentar+revisar | (iii), consumida via (ii) |
| Displacement complexo | M por passe, dirigível | Mapa em loop | Normal/correspondência | (i), mapa de (ii)/(iii) |
| Iluminação | Sombra/blend B–M animáveis | Luz de cenário estática | Normal/depth/sombra de contato | (i)+(iii); lacuna documental |
| Segmentação/profundidade | Inferência repetida, sem revisão | Por asset, cacheado | Com revisão e ficha | (iii), consumida via (ii) |

\* "Sugerido" é hipótese de trabalho para os testes da seção 4 confirmarem ou
derrubarem por cena; não é arquitetura definitiva nem eliminação de caminho.

---


# 6. Critérios de desempenho
## 4. Critérios de desempenho futuros (sem orçamento inventado)

Nenhum valor-alvo de segundos/frame, tempo total ou memória é proposto nesta
frente: os documentos não mediram ([PEN] §10) e o orçamento aceitável é
pergunta aberta ao usuário ([PEN] §11). Abaixo estão **o que medir, como
reportar e de quem é cada limite**.

### 4.1 Métricas a medir e reportar

| Métrica | Definição/reportagem futura | Origem da exigência |
|---|---|---|
| Segundos por frame (s/frame) | Mediana e dispersão por cena/perfil/backend, separando preparação, passe de efeito, captura e codificação; nunca média única escondendo frame caro | [TEC] §1.2; [PEN] §11.1 |
| Tempo total do edit | Tempo de parede para duração/fps declarados (ex.: referência documental de 40 s/30 fps = 1.200 frames, sem presumir que esse seja o formato final), incluindo preparação e codificação, com e sem cache quente | [DES] §7.1; [EFE] §1 |
| Memória máxima | Pico de RSS por processo e total, swap, nº de buffers/frames simultâneos, por perfil 8-bit/float e grau de paralelismo | [EFE] §1; [PEN] §11.5 |
| Uso de CPU | % por processo e total, núcleos efetivamente usados, contenção em paralelismo; distinguir CPU de efeito, decode e encode | [EFE] §1; [DES] §7.3 |
| Escalabilidade/paralelismo | Curvas tempo/memória × resolução, fps/duração, nº de elementos/máscaras/partículas e nº de trabalhadores; speedup e ponto de quebra | [TEC] §2, §5.14; [PEN] §11.5 |
| Preparação de assets | Tempo e memória por asset/clipe (decode, pré-escala, máscara, depth, mapa, loop), tamanho de cache e custo de invalidação; amortização por reuso | [ARQ] §8.4; [EFE] §23.1 |
| Prévia | s/frame e tempo até primeira prévia útil por perfil reduzido, mais divergência prévia×final nos mesmos `t` (T-REN-12) | [DES] §7.5 |
| Qualidade visual | Diferença vs. referência declarada (máxima/média), inspeção de borda/banding/smear/legibilidade em recortes ampliados, avaliação registrada do usuário quando for gosto | [TEC] §3.1; [EFE] §3–§4, §13 |
| Reprodutibilidade | Frames idênticos sob mesmo manifesto; divergência atribuída a variável registrada (versão, flag, fonte, seed) | [DES] §7.4 |

Reportagem mínima de qualquer medição futura: cena e assets (tamanhos),
resolução/fps/duração, perfil de qualidade, backend efetivo, versões/flags,
estado do cache, nº de repetições, mediana/dispersão, pico de memória e
diferença visual vs. referência. Sem isso, número de desempenho não é
comparável — é o erro que [TEC] §2 e [DES] §2 proíbem ao recusar fps de
biblioteca em GPU de desktop como evidência para esta VM.

### 4.2 Limites do ambiente (fatos/ressalvas documentais, não metas)

- Sem GPU na VM: todo passe é CPU, inclusive shader emulado ([TEC] §2;
  [DES] §7.2; [EFE] §1).
- Inventário instantâneo [EFE] §1: 4 `nproc`, ~7,8 GiB RAM com pouca folga
  no momento da checagem, FFmpeg 8.1.2 com filtros listados, Python/NumPy/
  Pillow/SciPy presentes, OpenCV e modelos de IA ausentes, Chrome não
  localizado na checagem. **Instantâneo não é garantia sustentada**; revalidar
  no início da etapa de testes.
- Aritmética de área: 1080×1920 = 2.073.600 px; ~8,3 MB/frame RGBA8;
  ~33 MB/frame float; passes multiplicam tráfego ([DES] §7.1; [EFE] §1).
  Isso limita o desenho (orçamento de passes), mas não fixa tempo.
- Filtros FFmpeg de hardware e libplacebo/frei0r não contáveis na build
  inventariada ([EFE] §1).

### 4.3 Metas desejáveis (qualitativas, a quantificar com o usuário)

- Prévia rápida o bastante para aprovar movimento/sincronia sem esperar o
  final, com o mesmo modelo ([DES] §7.5) — “rápida” ainda sem número.
- Final em tempo que não trave a iteração criativa do edit, com render
  seletivo/retomável por trecho ([DES] §7.4.5).
- Efeito caro concentrado em envelope de impacto e resolução reduzida,
  preservando legibilidade da letra ([EFE] §5, §23.6, §24).
- Memória com folga para paralelismo útil sem swap ([PEN] §11.5).
- Qualidade de borda/cor que não denuncie colagem (COM-07/COM-08).

### 4.4 Limites dependentes de decisão do usuário

Sem estas respostas, nenhum teste de desempenho tem aprovação fechável
([PEN] §11):

1. Orçamento aceitável de tempo para prévia e para final de um edit
   (duração/fps de referência a declarar).
2. Render final sempre nesta VM, ou pode ir para máquina com GPU quando o
   efeito pedir? Isso muda REN-01–REN-03 de bloqueio para opção.
3. Resolução/fps finais e evolução pretendida (só 1080×1920/30, ou acima?).
4. Vocabulário visual fechado (um estilo) ou aberto (efeito novo por edit)?
   Define quanto de COM-05 precisa ser genérico.
5. Tolerâncias visuais: diferença prévia×final, banding, franja, flicker e
   legibilidade mínima da letra sob efeito.
6. Instalação de dependências/modelos (OpenCV, ONNX, segmentação, depth) e
   licenças aceitáveis, se algum caminho as exigir.
7. Quem mantém o núcleo e com que testes visuais de regressão ([PEN] §11).

---


# 7. Dependências e ambiente
## 2. Dependências e ambiente (inspeção somente-leitura)

Classificação: **confirmado** (comando executado nesta frente) ·
**declarado mas não verificado** (documentação/versão sugere, sem prova local) ·
**não disponível** (procurado e não encontrado no escopo indicado) ·
**desconhecido** (não verificável sem executar render/browser, proibido aqui).
Data da inspeção: 2026-12-13. Nenhuma instalação, benchmark ou renderização.

### 2.1 Sistema, CPU, RAM, GPU

| Item | Classificação | Comando / origem | Saída resumida |
|---|---|---|---|
| Distribuição/versão Linux | confirmado | `cat /etc/os-release`; `uname -a` | Ubuntu 24.04.5 LTS (Noble), kernel 7.0.0-56-generic x86_64, imagem `hatch-image 0.1.46` |
| CPU / núcleos | confirmado | `nproc`; `lscpu` | 4 vCPUs online (0–3), AMD EPYC 9D25 (host 126 núcleos), KVM, AVX2/AVX-512 nos flags, L3 32 MiB |
| RAM | confirmado (instante) | `free -h` | 7,8 GiB total; no momento da checagem ~430 MiB disponíveis e swap de 1,0 GiB com 270 MiB usados — folga pequena e variável, não garantia de capacidade |
| Disco | confirmado | `df -h ~ /tmp` | `/home/hatch` 150 G, 117 G livres; `/tmp` tmpfs 512 M |
| GPU / dispositivo gráfico | não disponível | `ls /dev/dri`; `which nvidia-smi`; `lspci \| grep -iE 'vga\|3d\|display'` | `/dev/dri` inexistente; sem `nvidia-smi`; nenhum VGA/3D listado. Confirma a premissa "VM sem GPU" de TEC §2/DES §2/EFE §1 |
| Backend gráfico efetivo do Chrome (SwiftShader/ANGLE/llvmpipe) | desconhecido | só listagem de arquivos (abaixo) | Não verificável sem executar o browser/render — proibido nesta etapa. **Como verificar futuramente:** rodar o Chrome for Testing headless com `--dump-dom`/`--print-to-pdf` de página que leia `WEBGL_debug_renderer_info` (vendor/renderer), `navigator.gpu.requestAdapter()` e capture um frame de teste conhecido, registrando flags usadas (`--use-gl=angle --use-angle=swiftshader`, `--enable-unsafe-swiftshader` etc.) e comparando pixel esperado × obtido. Isso é exatamente a medição PEN §11.2 |

### 2.2 Chrome/Chromium e APIs web

| Item | Classificação | Comando / origem | Saída resumida |
|---|---|---|---|
| Chrome no PATH / `/usr/bin` | não disponível | `which -a google-chrome chromium …`; `ls /usr/bin/*chrom*` | Nada no PATH; `/usr/bin/*chrom*` inexistente (confirma EFE §1 neste escopo) |
| Chrome for Testing do projeto MPB | confirmado | `find ~/workspace/tools/mpb-tools/browsers`; `<chrome> --version`; `ls` do diretório | `~/workspace/tools/mpb-tools/browsers/chrome/linux-158.0.8127.107/chrome-linux64/chrome` → "Google Chrome for Testing 158.0.8127.107" (binário 295 MB). É a única instalação localizada no escopo checado |
| Bibliotecas gráficas empacotadas com esse Chrome | confirmado (presença de arquivo) | `ls …/chrome-linux64 \| grep -iE 'swift\|angle\|vulkan\|egl\|gles'` | `libEGL.so`, `libGLESv2.so`, `libvk_swiftshader.so`, `libvulkan.so.1`, `vk_swiftshader_icd.json` presentes — SwiftShader **empacotado**, o que não prova que seja o backend selecionado nem que WebGL/WebGPU criem contexto headless |
| Canvas 2D / SVG / DOM / CSS | declarado mas não verificado | versão do Chrome (158) + TEC §5.1/§5.2 | APIs padrão de qualquer Chrome moderno; nenhum teste local executado nesta etapa |
| WebGL (contexto headless, captura íntegra) | declarado mas não verificado | EFE §22; DES §7.2; presença de SwiftShader | Depende de flags/opt-in na versão real; captura sem preto/buffer limpo por provar (PEN §11.2) |
| WebGPU (Linux headless) | declarado mas não verificado | TEC §5.4 (Linux "em progresso" no anúncio de nov/2025) | Versão 158 é posterior ao anúncio, mas suporte efetivo headless nesta VM é desconhecido sem executar |
| Node / npm | confirmado | `node --version`; `npm --version`; `npm ls -g --depth=0` | Node v24.22.1, npm 10.9.4; nenhum pacote global |
| Bibliotecas JS citadas (GSAP, PixiJS, Three.js, Remotion, Motion Canvas, CanvasKit-WASM, opentype.js, Matter.js, earcut, Lottie) | não disponível no escopo checado | `cat ~/workspace/tools/mpb-tools/package.json`; `ls node_modules`; busca por nome em `node_modules` | `mpb-tools` só declara `7zip-bin` e `gdown`; nenhuma das bibliotecas citadas está em `~/workspace/tools/mpb-tools/node_modules`. Não foi feita varredura de todo o workspace — fora desse escopo, desconhecido |

### 2.3 FFmpeg

| Item | Classificação | Comando / origem | Saída resumida |
|---|---|---|---|
| FFmpeg/ffprobe | confirmado | `which ffmpeg ffprobe`; `ffmpeg -version` | 8.1.2 (`/usr/bin/ffmpeg`), gcc 13/Ubuntu 24.04; libavutil 60.26.102, libavcodec 62.28.102 |
| Encoders relevantes | confirmado (listagem) | `ffmpeg -hide_banner -encoders \| grep …` | `libx264`, `libx264rgb`, `libx265`, `libvpx`/`libvpx-vp9`, `libaom-av1`, `librav1e`, `libsvtav1`, `prores`/`prores_ks`, `aac`, `libmp3lame`. Encoders `*_nvenc/*_qsv/*_vaapi` listados, mas sem GPU/hardware são inutilizáveis (ressalva de EFE §1 confirmada) |
| Filtros relevantes | confirmado (listagem) | `ffmpeg -hide_banner -filters` (549 linhas) + grep dirigido | Presentes: `gblur`, `boxblur`, `varblur`, `displace` (VVV), `remap`, `maskedmerge`, `alphamerge`, `overlay`, `blend`, `rgbashift`, `noise`, `perlin` (fonte), `perspective`, `lenscorrection`, `despill`, `chromakey`, `tmix`, `lagfun`, `xfade`, `lut3d`, `vignette`, `geq`, `drawtext`, `ass`/`subtitles`, `frei0r` |
| libplacebo | não disponível | linha `configuration:` do `ffmpeg -version` | Build traz `--enable-libplacebo` seguido de `--disable-libplacebo` → não contar com ele (EFE §1 confirmado) |
| Plugins frei0r | não disponível | `ls /usr/lib/x86_64-linux-gnu/frei0r-1/` | Diretório inexistente; filtro `frei0r` existe sem plugins (EFE §1 confirmado) |
| Bibliotecas ligadas ao build | confirmado (flags) | `ffmpeg -version` | `--enable-libharfbuzz --enable-libfreetype --enable-libfontconfig --enable-libfribidi --enable-libass --enable-librsvg --enable-libwebp --enable-libvidstab --enable-libzimg`, entre outras. `drawtext`/`ass` têm shaping via FreeType/HarfBuzz/libass — qualidade tipográfica desse caminho não foi testada (e TEC §5.8 a considera funcional, não motion design) |

### 2.4 Python e bibliotecas de rasterização/segmentação

Ponto central: **existem pelo menos três ambientes Python distintos** e os
documentos não os distinguem. "Instalado" sem dizer onde não é afirmação útil.

Comandos: `python3 --version`, `pip3 list`, importação com versão por módulo no
sistema e nos venvs (`<venv>/bin/python -c "import m; print(m.__version__)"`,
`<venv>/bin/pip list`). Importar para ler versão não é benchmark nem render.

| Item | Sistema (`/usr/bin/python3`) | `~/workspace/tools/mpb-tools/venv` | `~/workspace/mpb-projeto/.tools/rembgvenv` |
|---|---|---|---|
| Python | 3.12.3 confirmado | 3.12.3 confirmado | 3.12.3 confirmado |
| NumPy | 1.26.4 | 2.5.5 | 2.5.5 |
| Pillow | 10.2.0 | 13.0.0 | 13.0.0 |
| SciPy | 1.11.4 | 1.18.1 | 1.18.1 |
| fontTools | 4.46.0 | ausente (import falhou) | não checado |
| OpenCV (`cv2`) | **ausente** | **5.1.0** (`opencv-python-headless 5.1.0.95`) | ausente no grep de `pip list` |
| rembg | **ausente** | **2.0.89** | **2.0.92** |
| ONNX Runtime | **ausente** | **1.32.0** | **1.32.0** |
| PyTorch | **ausente** | **2.15.0+cu132** (build CUDA; sem GPU na VM, uso seria CPU) | não listado |
| Numba | **ausente** | **0.68.1** | **0.68.1** |
| scikit-image | **ausente** | **0.26.0** | **0.26.0** |
| MediaPipe | ausente | ausente (import falhou) | não listado |
| uharfbuzz | ausente | ausente | não checado |
| skia (bindings Python) | ausente | ausente | não checado |
| pyvips / libvips | ausente | ausente | não checado |
| librosa / faster-whisper / demucs | ausentes no sistema | presentes (librosa 1.0.1; faster-whisper e demucs no `pip list`) — relevantes para a lacuna de sincronia, seção 3 | — |

Outros itens:

| Item | Classificação | Comando / origem | Saída resumida |
|---|---|---|---|
| resvg / vips / ImageMagick / Blender / Natron / Inkscape / rsvg-convert | não disponível | `command -v resvg vips convert magick blender natron inkscape rsvg-convert` | Todos ausentes no PATH |
| Skia/CanvasKit (qualquer forma) | não disponível no escopo checado | import `skia` falhou; nenhuma lib JS (2.2) | Skia só existe *dentro* do Chrome (não acessível como biblioteca) |
| Modelo do rembg em cache (`~/.u2net`) | não disponível | `ls ~/.u2net` | Inexistente — primeiro uso provavelmente exige baixar modelo (tamanho/licença/rede por confirmar; não foi baixado) |
| Modelo Depth Anything / outro ONNX de depth | desconhecido | nenhum arquivo localizado no escopo checado | EFE §14 já registrava "não instalado"; nada nesta inspeção o confirma |
| Ferramentas de tracking dedicadas | não disponível como produto; peças presentes | OpenCV no venv (fluxo/trackers), FFmpeg `mestimate`/`deshake`/`vidstab` citados por EFE §18 | Capacidade existe como biblioteca no venv, não como ferramenta pronta; qualidade por demonstrar |

### 2.5 Fontes e bibliotecas de texto do sistema

| Item | Classificação | Comando / origem | Saída resumida |
|---|---|---|---|
| Fontes do sistema | confirmado | `fc-list \| wc -l`; `fc-list : family \| sort -u \| wc -l`; `fc-match` | 1.984 entradas, 1.547 nomes de família (inflado por variantes Noto). Relevantes presentes: Noto Sans/Serif, DejaVu Sans/Serif/Mono, Liberation Sans/Serif/Mono, Nimbus, Noto Color Emoji. `fc-match sans` → Noto Sans; `serif` → Noto Serif; `monospace` → DejaVu Sans Mono. Nenhuma fonte display/de edit (Inter, Montserrat, Bebas etc.) localizada no sistema pelo grep dirigido |
| Biblioteca de fontes do projeto MPB | confirmado (presença) | `ls ~/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/`; `find … -iname '*.ttf'` | 85 diretórios de famílias, ~130 arquivos TTF/OTF no escopo (ex.: Anton, Bebas Neue, Archivo Black, Abril Fatface, Alfa Slab One); 22 arquivos com eixos variáveis no nome (ex.: `BodoniModa[opsz,wght].ttf`, `Fraunces[SOFT,WONK,opsz,wght].ttf`, `Caveat[wght].ttf`); `OFL.txt` presente nas pastas amostradas. Nenhum documento dos 7 inventaria esta biblioteca — é ativo real não registrado na investigação |
| HarfBuzz (sistema) | confirmado | `pkg-config --modversion harfbuzz`; `ldconfig -p \| grep harfbuzz` | 8.3.0; `libharfbuzz.so.0` + subset/icu/gobject/cairo presentes |
| FreeType (sistema) | confirmado | `pkg-config --modversion freetype2`; `ldconfig -p` | 26.1.20; `libfreetype.so.6` presente |
| Cairo / Pango / Fontconfig | confirmado | `pkg-config --modversion cairo pango fontconfig` | Cairo 1.18.0, Pango 1.52.1, Fontconfig 2.15.0; libs presentes via `ldconfig` |
| Binding Python de HarfBuzz (uharfbuzz) | não disponível | import falhou (sistema e venv) | Shaping acessível hoje só via Chrome, FFmpeg/libass ou biblioteca do sistema sem binding instalado |

### 2.6 Citação nos documentos × presença real

| Tecnologia citada | Onde é citada | Presença real (esta inspeção) | Veredito |
|---|---|---|---|
| Chrome headless | TEC §2, DES §2, TIP, ARQ A/B/C | Chrome for Testing 158 no projeto, fora do PATH | Existe; caminho/flags precisam ser fixados |
| Canvas 2D / SVG / DOM | TEC §5.1/§5.2, TIP, EFE | Dentro do Chrome 158 | Declarado, não verificado localmente |
| WebGL / SwiftShader | TEC §5.3, DES §7.2, EFE §22, ARQ C | `libvk_swiftshader.so` empacotado; backend efetivo desconhecido | Não demonstrado |
| WebGPU | TEC §5.4, ARQ C | Idem | Não demonstrado (Linux headless) |
| PixiJS / Three.js / GSAP | TEC §5.5–§5.7, ARQ C, TIP §2.7 | Ausentes em `mpb-tools/node_modules` | Citação sem presença |
| Remotion / Motion Canvas / Lottie | TEC §5.14–§5.16, ARQ B | Ausentes idem | Citação sem presença (+ licença Remotion) |
| opentype.js / Matter.js / earcut | TIP §1.1/§7/§13 | Ausentes idem | Citação sem presença |
| FFmpeg | Todos | 8.1.2 com filtros/encoders listados | Confirmado |
| libvips / resvg | TEC §5.9/§5.12, ARQ D | Ausentes | Citação sem presença |
| OpenCV | TEC §5.10, ARQ D, EFE §18 | Só no venv `mpb-tools` (5.1.0) | Presente com escopo; EFE §1 errou o escopo |
| Skia/CanvasKit | TEC §5.11, ARQ A/D | Ausente como biblioteca | Citação sem presença |
| Manim | TEC §5.13 | Não localizado (não importado; fora dos `pip list` lidos) | Citação sem presença confirmada |
| Blender / Natron / TouchDesigner / Cavalry / Rive / Nuke / Fusion | TEC §6, TIP §2 | Blender/Natron ausentes no PATH; demais são desktop/proprietários, referência de modelo | Referência, não ferramenta disponível |
| rembg / ONNX Runtime | EFE §17, TIP §18 | Presentes nos venvs; modelo sem cache local | Presente com escopo e pendência de modelo |
| MediaPipe | EFE §17 | Ausente em tudo que foi checado | Citação sem presença |
| Depth Anything V2 | EFE §14 | Modelo não localizado | Citação sem presença (+ licença por variante) |
| Pillow / NumPy / SciPy | EFE §1/§23, ARQ D | Presentes (versões diferentes sistema × venv) | Confirmado, com divergência de versão |
| HarfBuzz / FreeType | TIP §1.1, ARQ §8.5 | Sistema: HarfBuzz 8.3.0, FreeType 26.1.20; sem binding Python | Confirmado como biblioteca do sistema |
| Fontes variáveis/display | TIP §5, ARQ §8.5 | Biblioteca do projeto: 85 famílias, 22 arquivos variáveis, OFL amostrado | Ativo real não inventariado nos documentos |


---


## Lacunas detalhadas (frente de ambiente)
## 3. Lacunas documentais (o que os 7 documentos não cobrem)

1. **Origem da sincronia.** Nenhum documento descreve como onsets de
   palavra/sílaba são obtidos (transcrição, alinhamento forçado, correção
   manual, formato do dado, taxa de erro aceitável). ARQ §8.3 assume o dado
   pronto. O ambiente tem peças (faster-whisper, librosa, demucs no venv),
   mas nenhum documento as conecta ao motor nem avalia precisão em canto
   com acompanhamento.
2. **Formato-alvo de entrega.** Codec/perfil/bitrate, fps final, duração
   típica, zonas seguras da UI do TikTok/Reels/Shorts (legenda, botões,
   @), leitura em tela pequena e compressão da plataforma sobre grain/
   glitch/texto fino. EFE §8 menciona compressão de passagem; nenhum
   documento define o alvo nem teste de legibilidade móvel.
3. **Direitos e licenças de material.** Música, foto/vídeo de arquivo,
   recortes e fontes: REF usa obras de terceiros como referência, ARQ §8.4
   prevê metadado de licença do asset, mas não há levantamento do que pode
   ser publicado nem da licença de cada fonte da biblioteca do projeto
   (OFL amostrado nesta inspeção, não auditado).
4. **Observação direta das referências.** REF declara método por
   documentação/ficha, muitos campos "não confirmado" e recomenda observação
   autorizada antes de virar preset; PEN repete a pendência. Sem isso,
   timing/easing/densidade dos padrões são inferência.
5. **Fontes primárias fracas em pontos de decisão.** TIP apoia opentype.js
   num README espelhado e GSAP SplitText/MorphSVG em resumo secundário
   (§2.7/§22); EFE apoia receitas e custos em blogs/skillmd (§25 fontes
   4/6/7/11/23/26); TEC apoia Cavalry/Nuke-Fusion em fontes secundárias
   (§6.3/§6.5). Licença, versão e desempenho exigem fonte oficial na adoção
   — os próprios documentos admitem, mas a matriz precisa listar quais
   afirmações dependem de fonte fraca.
6. **Inventário de ativos reais do projeto.** Fontes (85 famílias), recortes,
   fotos/vídeos e o que já existe de pipeline não são inventariados em
   nenhum dos 7. Decisões como "fonte variável no núcleo" (C15) e "recorte
   como asset" (TIP §18) dependem desse inventário.
7. **Ambiente como múltiplo e versionado.** Sistema × venvs com versões
   divergentes (NumPy 1.26 × 2.5, Pillow 10 × 13), Chrome fora do PATH,
   modelos de IA sem cache: nenhum documento define qual ambiente é o
   oficial do motor, como fixar versões (DES §7.4.6 pede registro, sem
   mecanismo) nem como reproduzir o render meses depois.
8. **Cor e alpha como sistema.** Decisão sRGB × linear (C9), premultiplicação,
   perfil de foto/vídeo de entrada, banding em gradiente e dither: citados
   como critério/risco, sem especificação nem teste visual de referência.
9. **Formato de cena, versionamento e cache.** ARQ define o modelo conceitual,
   mas não o formato serializado, migração entre versões, invalidação de
   cache de máscara/depth/trajetória (C10) nem como um edit antigo é
   reaberto/re-renderizado igual.
10. **Qualidade e regressão visual.** Como aprovar movimento (prévia), comparar
    qualidade lado a lado (PEN §11.1 pede, sem critério), detectar frame
    errado silencioso (DES §7.4.4) e manter testes visuais de regressão do
    núcleo próprio (PEN §11 pergunta 4).
11. **Custo operacional total.** Tempo de render por edit nas propostas,
    tempo humano de preparação de asset/recorte/override de sílaba, espaço
    de cache e o que acontece quando a RAM (7,8 GiB, pouca folga) aperta em
    render paralelo. PEN pergunta o orçamento; nenhum documento o estima
    nem em ordem de grandeza por proposta.
12. **Acessibilidade e leitura.** Contraste mínimo da letra sobre foto/vídeo,
    tamanho mínimo em celular, velocidade máxima de troca de palavra e
    alternativa para quem não acompanha kinetic type. REF padrão 4 fala de
    repouso legível sem parâmetros.
13. **Segurança/robustez de dependências.** Download de modelos (rembg/depth),
    plugins, fontes e bibliotecas JS: origem, integridade, tamanho e
    manutenção. EFE §24 e PEN tratam licença; procedência/atualização não.
14. **Métrica de sucesso do produto.** O que o motor precisa melhorar (tempo
    por edit, qualidade percebida, retenção) e como saber se melhorou.
    REF prioriza transferibilidade, não visualizações; nenhum documento
    define critério de aceite do motor pronto.

---


## Fontes citadas pelas frentes
## 5. Fontes e natureza das afirmações

Fontes oficiais/documentais já citadas nos documentos de origem e reutilizadas aqui sem nova coleta:

- HarfBuzz — shaping e operações: https://harfbuzz.github.io/shaping-and-shape-plans.html e https://harfbuzz.github.io/shaping-operations.html [CAT §22]; “What does HarfBuzz do?”: https://harfbuzz.github.io/what-does-harfbuzz-do.html [PEND/PROP §12, fonte 28].
- MDN — TextMetrics e `measureText`: https://developer.mozilla.org/en-US/docs/Web/API/TextMetrics e https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/measureText [CAT §22].
- MDN — Canvas `letterSpacing`: https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/letterSpacing [CAT §22].
- MDN — `background-clip`: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-clip [CAT §22].
- Adobe After Effects — animators/selectors e eixos de fonte variável: https://helpx.adobe.com/content/help/be/en/after-effects/using/animating-text.html e https://helpx.adobe.com/sk/after-effects/using/working-with-variable-font-axes.html [CAT §22].
- Cavalry — Text Shape e Sub-Mesh: https://cavalry.studio/docs/nodes/shapes/text-shape/ e https://cavalry.studio/docs/nodes/behaviours/sub-mesh/ [CAT §22].
- Rive — Text Modifiers: https://rive.app/docs/editor/text/text-modifiers [CAT §22].
- Skia CanvasKit Quickstart: https://skia.org/docs/user/modules/quickstart/ [PEND/PROP §12, fonte 11].
- PixiJS — Filters e Performance Tips: https://pixijs.com/8.x/guides/components/filters e https://pixijs.com/8.x/guides/concepts/performance-tips [PEND/PROP §12, fontes 4–5].
- Remotion — licença/preço: https://www.remotion.dev/docs/license/pricing [PEND/PROP §12, fonte 15].

**Advertências de evidência:**

- opentype.js, GSAP SplitText/MorphSVG, Three.js TextGeometry e receitas SVG de goo/displacement foram citados nos documentos de origem a partir de fontes secundárias/espelhos, com ressalva explícita de confirmar licença/versão na fonte primária antes de adotar [CAT §2.7, §22]. Esta frente mantém a ressalva.
- Regras de silabificação citadas em [CAT §3] vêm de páginas de ensino de português, não de validação em performance cantada; por isso SIN-05/T-SIN-05 tratam acurácia como não medida.
- Toda afirmação marcada **(hipótese)** é inferência desta frente a partir dos documentos, não fato medido. Limiares numéricos em §3 são critérios propostos a aprovar, não resultados.
- Documentação de biblioteca comprova API/capacidade declarada; não comprova desempenho, qualidade de borda, shaping idêntico entre rotas nem compatibilidade com a VM sem GPU.

---

## 6. Síntese da frente

- **Riscos especificados:** 26 (14 TIP + 12 SIN). **Testes futuros especificados:** 26 (T-TIP-01…14 e T-SIN-01…12), nenhum executado.
- **Gravidade crítica (prioridade máxima de validação):** TIP-01, TIP-03, TIP-09, TIP-12, SIN-01, SIN-04, SIN-05, SIN-06, SIN-08, SIN-12.
- **Contradição central:** rota Chrome admitindo perda de kerning [CAT §1.1] × requisito de shaping/kerning preservados [PROP §8.5] (X1), somada a “viável em CPU” sem orçamento de tempo definido (X2/X3).
- **Lacuna central:** nenhum documento especifica quem produz onsets, batidas, envelope, alinhamento e eventos, com que erro e com que custo de override (L1) — a sincronização está modelada como consumo, não como produção.
- **Nenhuma arquitetura foi escolhida** e nenhum recurso foi declarado comprovado no ambiente; a decisão depende das cenas-padrão 1 e 2 executadas em etapa futura autorizada, com tolerâncias e orçamentos aprovados antes.

*Fim da Frente A. Etapa documental: nenhum código, protótipo, dependência, modificação de projeto, escolha de arquitetura ou teste executado.*
## 7. Fontes e rastreabilidade

Fontes primárias desta frente são os cinco documentos lidos, citados por sigla
e seção ao longo do texto (CAT, REF, PEN, TEC, DES). Fontes oficiais externas
já citadas nesses documentos e relevantes para a frente C:

- Chromium — SwiftShader (Vulkan/OpenGL ES em CPU): citado em CAT Fontes 21 e
  TEC/DES/PEN Fontes [27].
- FFmpeg — documentação de filtros: citada em TEC/DES/PEN Fontes [7] (manual via
  Debian; conferir contra a build real 8.1.2 de CAT §1 — ver X3).
- libvips — funcionamento e checklist: TEC/DES/PEN Fontes [8][9].
- OpenCV — operações e transformações: TEC/DES/PEN Fontes [10]; CAT Fontes 17–18.
- PixiJS — filtros e desempenho (oficial): TEC/DES/PEN Fontes [4][5]. A lista de
  filtros de CAT Fontes 6 é secundária e não foi usada como fato (X9).
- Remotion — modelo determinístico e licença/preços (oficial): TEC/DES/PEN
  Fontes [14][15].
- MediaPipe Image Segmenter (oficial Google): CAT Fontes 16.
- rembg (repositório oficial do projeto): CAT Fontes 15 — licença por modelo a
  conferir (OPE-03).
- NVIDIA GPU Gems 3, cap. 13 — god rays por radial blur com oclusão: CAT Fontes 12.
- Depth Anything V2: CAT Fontes 14 é espelho de terceiro; **não** tratar como
  fonte oficial de licença/proveniência (X12, T-OPE-13).

Tudo o que não tem origem documental ou fonte oficial acima está marcado
**[hipótese]** ou **[a aprovar]** no texto. Nenhum número de desempenho desta
frente é medição: custos são qualitativos (CAT §2) ou contas de ordem de
grandeza (DES §7.1).

---

*Fim da Frente C. Nenhum código foi escrito, nenhum protótipo executado,
nenhuma dependência instalada, nenhum projeto existente modificado e nenhuma
arquitetura definitiva escolhida. Testes são especificações futuras.*

---

## 8. Decisões pendentes do usuário (não tomadas nesta etapa)

Registradas para etapa posterior, sem interromper a investigação para perguntar:

1. A renderização final precisa acontecer sempre na VM, ou pode utilizar máquina com
   GPU em algum momento do fluxo?
2. Orçamento aceitável de tempo para prévia e para renderização final (sem esse número,
   nenhum teste de desempenho tem critério de aprovação fechável).
3. Grau de liberdade criativa esperado e recursos inegociáveis, mesmo pesados.
4. Prioridade entre velocidade, qualidade e flexibilidade quando houver conflito.
5. Quais recursos precisam funcionar em tempo real e quais podem ser pré-renderizados
   ou preparados externamente.
6. Restrições financeiras e de licenciamento: ferramentas comerciais, fontes pagas,
   modelos com licença restritiva, uso comercial dos edits.
7. Qual proposta arquitetural aprofundar primeiro (A/B/C/D da Etapa 1) — nenhuma foi
   escolhida aqui.
8. Sílaba cantada PT-BR entra no núcleo desde o início, com override manual?
9. Rotoscopia, depth automático e tracking podem depender de modelos/dependências
   externas em etapa futura, ou ficam fora do núcleo?
10. Alvo inicial confirmado em 1080×1920 vertical, com evolução posterior?
11. Limiares a aprovar: tolerância de sincronia, legibilidade mínima em animação,
    qualidade de borda/recorte aceitável, tempo de preparação de assets.
12. Quem mantém o núcleo e o acervo (fontes, assets, direitos de uso) ao longo do tempo.

## 9. Lacunas documentais registradas

Além das lacunas detalhadas no cruzamento (§1) e na frente de ambiente, ficam explícitas:

- Origem/produção dos dados de sincronização (onsets, batidas, envelope, alinhamento)
  não especificada em nenhum documento.
- Iluminação de texto/cena sem seção própria em nenhum documento, apesar de ser
  propriedade combinável exigida.
- Morph entre mídias com correspondência, pipeline de cor/unificação de colagem e
  invalidação de cache subespecificados.
- Inventário e direitos do acervo real (fotos, vídeos, fontes) ainda não levantados;
  a biblioteca de fontes do projeto (85 famílias) não estava inventariada nos documentos.
- Referências internas quebradas entre documentos da Etapa 1 (seções citadas ausentes
  dos arquivos) limitam auditoria de parte da fundamentação.
- Parte das 50 referências audiovisuais ainda precisa observação direta antes de virar
  comportamento reutilizável; fichas baseadas em documentação estão marcadas como tal.
- Nenhum benchmark local existe: todo custo citado é qualitativo ou de terceiros,
  tratado como hipótese.

## 10. Referências e evidências

Prioridade aplicada: documentação oficial, repositórios oficiais, artigos técnicos dos
desenvolvedores, benchmarks reproduzíveis e, por último, fontes secundárias
identificadas. Números fortes vindos de fontes secundárias (ex.: ganhos de desempenho
de filtros, custo de god rays em SwiftShader de terceiros) são tratados como hipótese,
não como fato do nosso ambiente. As fontes de cada frente estão citadas nas seções
correspondentes e nos documentos da Etapa 1; afirmação sem fonte está marcada como
hipótese. Documentação de biblioteca comprova capacidade declarada, não desempenho nem
compatibilidade aqui — isso só teste futuro especificado nesta matriz pode comprovar.

## Encerramento — estado exato da etapa

- **O que foi investigado:** os sete documentos da Etapa 1 cruzados entre si
  (repetições, complementos, contradições, premissas, tecnologias sem compatibilidade
  comprovada, recursos não demonstrados); riscos de tipografia, renderização,
  composição, mídia real, sincronização musical e operação/manutenção; estratégias
  para efeitos pesados; critérios de desempenho; dependências e ambiente por inspeção
  somente-leitura.
- **O que foi comprovado documentalmente:** a estrutura de riscos e suas dependências;
  a presença/versão dos itens de ambiente classificados como confirmados (com
  comando/origem); a resolução parcial das contradições de Chrome e bibliotecas;
  a existência das lacunas e decisões pendentes registradas.
- **O que continua sendo hipótese:** viabilidade e custo de cada recurso no ambiente
  real; backend gráfico efetivo; desempenho de qualquer caminho (CPU, navegador,
  WebGL/WebGPU em software, Python); qualidade de segmentação/rotoscopia/depth com as
  ferramentas presentes; precisão de silabificação e de alinhamento musical.
- **O que ainda exige teste:** os 85 testes especificados no §3, executados sobre as
  7 cenas-padrão do §4, com limiares aprovados pelo usuário — nenhum foi executado.
- **O que não foi realizado:** nenhuma implementação, nenhum protótipo, nenhuma
  instalação de dependência, nenhuma modificação de projeto existente, nenhuma escolha
  definitiva de arquitetura, nenhum benchmark, nenhuma renderização.

**Nenhuma implementação foi iniciada.** Este relatório é apresentado para revisão e a
próxima etapa só começa com autorização explícita de Angelo.
