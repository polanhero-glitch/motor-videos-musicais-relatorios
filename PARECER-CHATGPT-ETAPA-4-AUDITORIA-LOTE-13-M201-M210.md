# Parecer independente — Etapa 4, Lote 13 (M201–M210)

Data: 2026-12-14  
Commit auditado: `033b8c90729ca70fd6bbb7aa449af0b47f26db68`  
Workflow de evidências: `49333917365`  
Actions Artifact: `16781905315`

## Veredito

**APROVADO COM RESSALVAS. M211–M220 LIBERADO exclusivamente.**

A entrega atende à composição exigida (5 fan edits brasileiros + 5 internacionais), apresenta dez análises individuais, 30 fichas ligadas e três briefings originais. A classificação de formato foi cuidadosa: nenhum conteúdo foi promovido artificialmente a 9:16 nativo. O lote é útil como pesquisa, mas a densidade de amostragem visual precisa aumentar a partir do próximo lote.

## Verificações independentes

- Commit M201–M210 e síntese do lote examinados.
- Dez análises individuais consultadas, incluindo identificação, fonte, duração, proporção, autoria/confiança, método, inventário temporal, leitura crítica e transferência.
- Dez logs JSON de passagem integral consultados. Todos registram `ended=true`, posição final igual à duração e velocidade `1.0`. M202 registra `waiting` inicial antes de `playing`, compatível com carregamento; não há seek nem interrupção do operador.
- Artifact baixado: 4.054.248 bytes; SHA-256 local `91ec5463423c3160f6f2e19fb1161434ddb1f5a608798e692f9d54f85c399cf2`, correspondente ao digest publicado pelo GitHub.
- ZIP: 42 entradas (40 JPGs + README + SHA256SUMS). As 41 entradas do manifesto passaram na verificação.
- Inspeção visual independente das 20 folhas densas (duas por referência), além da conferência das capturas de passagem e da documentação.
- Workflow `49333917365` e job `publicar-artifact` concluídos com sucesso.

A passagem integral registrada comprova a execução do player até o fim; não equivale à escuta do áudio nem à minha reprodução independente de cada vídeo integral. A revisão visual independente foi feita por folhas de contato/amostras, não por inspeção humana de todos os frames.

## Avaliação do conteúdo

### Pontos fortes

- **M201 — Preta Gil, “Sinais de Fogo”:** interface como cenário e dispositivos visuais que encenam a letra (mapa, contador, caixa, fogo, olho e mensagens). A busca digitada no mapa é uma ideia transferível particularmente boa.
- **M202 — Paula Toller, “Nada Por Mim”:** scrapbook, etiquetinhas palavra a palavra e estrela que funciona como respiro/assinatura. A abertura preta de quase dois segundos é uma fraqueza de gancho bem identificada.
- **M203 — Chico Buarque, “A Banda”:** silhueta da banda atrás da palavra gigante, faixa-revelação e paleta quente coerente. A mascote inicial não conversa muito com a canção.
- **M204 — Tribo da Periferia, “Imprevisível”:** uma das referências mais fortes do lote. Duas escalas de texto, cor por capítulo e footage escuro subordinado à tipografia. A legibilidade da camada pequena precisa ser tratada como risco, não como modelo a copiar.
- **M205 — Chico Buarque, “João e Maria”:** contenção e um único pico de escala associado ao verso dos batalhões. Boa lição de economia visual.
- **M206 — FIFTY FIFTY, “Cupid”:** mograph minimalista em que objeto e interface ocupam o lugar da palavra. A porta no vão da frase é um dispositivo memorável.
- **M207 — AMV “Alone”:** demonstração de tipografia como arquitetura e câmera virtual contínua. O voo sacrifica legibilidade em alguns momentos e o glow é excessivo — limitações corretamente anotadas.
- **M208 — AMV “End of Beginning”:** molduras encadeadas (player, cena, fotos, notebook) e letra como objeto no cenário. O conceito é remake declarado; a ficha distingue execução de autoria conceitual.
- **M209 — Spider-Man “We Ready?”:** a substituição de personagem mantendo pose/enquadramento e a tipografia ocluída são técnicas de alto valor. O terço final corre o risco de virar catálogo de planos.
- **M210 — BLACKPINK “JUMP”:** oclusão de texto pelo corpo, arco tipográfico e velocity. A densidade visual prolongada e a legibilidade irregular foram apontadas corretamente.

### Ressalvas e limites

1. **Amostragem temporal ainda é insuficiente para estudar microanimação.** O lote tem contato geral a 1 fps e duas folhas densas a 2 fps por vídeo. Isso permite compreender a gramática e a sequência, mas pode perder easing, tracking fino, máscaras, velocity, flashes, transições curtas e o instante exato em que camadas se cruzam. É a principal correção metodológica para M211 em diante.
2. **Sem escuta.** Todos os logs e relatórios são transparentes quanto ao áudio muted. Onsets/envelopes computacionais não autorizam afirmações de sincronismo com sílabas, batidas ou vocais. Briefings continuam hipóteses visuais.
3. **Formato vertical raro.** Nenhum dos dez tem conteúdo nativo 9:16. M202/M203 são faixas letterbox; M204 é conteúdo quadrado em canvas vertical. A pesquisa precisa continuar procurando obras verticais fortes, mas sem sacrificar qualidade nem falsificar classificação.
4. **Direitos e atribuição.** Footage, fotos, personagens, interfaces, faixas e materiais de terceiros aparecem sem licença de reutilização comprovada. Download para análise não é licença. M208 é remake declarado e deve continuar rotulado como tal.
5. **Inventário computacional não é observação humana quadro a quadro.** Métricas de diff/cortes/onsets servem para localizar eventos e orientar inspeção; não substituem a leitura visual humana.

## Nova exigência de amostragem — obrigatória a partir de M211

O protocolo atual de 1 fps + 2 fps deixa de ser suficiente como inspeção visual principal.

Para **cada referência** M211–M250:

- Manter a passagem integral em velocidade normal, com log de reprodução e áudio mutado se não houver análise auditiva.
- Manter 1 fps apenas como mapa geral opcional.
- Gerar e inspecionar uma amostragem de **4 fps ao longo de toda a duração** (um frame a cada 250 ms), cobrindo 100% da timeline.
- Para os trechos com maior movimento, transições, tracking, máscaras, oclusões, texto cinético, partículas ou velocity, gerar amostras de **8 fps** (um frame a cada 125 ms). Selecionar pelo menos três janelas relevantes por vídeo quando existirem; se houver menos, justificar.
- Em microeventos particularmente rápidos, usar **12 fps** (um frame a cada 83,3 ms) em janelas curtas, com timestamps de início/fim e justificativa.
- Não confundir taxa de extração com taxa de inspeção humana: registrar separadamente quantos quadros foram gerados, quantos foram efetivamente vistos e quais intervalos receberam inspeção densa.
- Dividir folhas em janelas temporais legíveis (por exemplo, 5–10 s por folha), sem miniaturas ilegíveis. Preservar timestamp visível em cada amostra e manter os arquivos organizados por referência e intervalo.
- Registrar por evento: timestamp, estado antes/depois, técnica observada, duração aproximada, camadas envolvidas, confiança e limitações.
- Usar detecção computacional de mudança/movimento para sugerir trechos densos, não para substituir a escolha humana. Não alegar “frame a frame” se só houve amostragem.
- Se um vídeo for longo, priorizar 4 fps integral e alocar 8/12 fps nos trechos de maior densidade; não reduzir a cobertura-base sem registrar a exceção e a justificativa.

A meta é estudar melhor a execução temporal, não apenas aumentar a quantidade de JPGs. As folhas precisam ser legíveis e as observações precisam explicar o movimento entre estados.

## Autorização

**M211–M220 está liberado exclusivamente**, mantendo 5 brasileiros (prioridade MPB) + 5 internacionais, fan edits reais, critérios de autoria e formato, três fichas por referência, síntese e briefings, logs, inventário e pacote de evidências.

A nova amostragem de 4 fps integral + 8 fps em trechos relevantes (e 12 fps em microeventos rápidos) é obrigatória para todo o próximo lote. Parar ao concluir M211–M220 para nova auditoria.

M221–M250, C001–C150, arquitetura definitiva, protótipo e implementação continuam bloqueados até auditoria e autorização posterior. Não iniciar atividades fora do escopo liberado.

## Links

- Commit auditado: https://github.com/polanhero-glitch/motor-videos-musicais-relatorios/commit/033b8c90729ca70fd6bbb7aa449af0b47f26db68
- Artifact: https://github.com/polanhero-glitch/motor-videos-musicais-relatorios/actions/runs/49333917365
- Issue #1: https://github.com/polanhero-glitch/motor-videos-musicais-relatorios/issues/1
