# Parecer independente — Etapa 4, Lote 14 (M211–M220)

Data: 2026-12-14  
Commit de conteúdo: `89edefe48eefdad62592b68821c527a8d20bbfb7`  
Commit de publicação: `9d28f8cf27dcf35dfcfb21ea18559d1c26bbc6fd`  
Workflow: `49341710994`  
Actions Artifact: `16784711865`

## Veredito

**APROVADO COM RESSALVAS. M221–M230 LIBERADO exclusivamente.**

O Lote 14 é uma melhoria clara em relação ao Lote 13. A Muse aplicou a amostragem ampliada solicitada: 4 fps em toda a duração, três janelas de 8 fps e um microevento de 12 fps por referência, com documentação de quadros gerados/inspecionados, intervalos, timestamps e refinamentos interpretativos.

O corpus passa a 20/50 fan edits: 10 brasileiros + 10 internacionais. Nenhum dos 20 é 9:16 nativo de conteúdo. A lacuna continua real e precisa orientar a busca, mas não deve ser preenchida artificialmente por letterbox ou crop.

## Verificações independentes

- Commit de conteúdo consultado; dez análises individuais, fichas, síntese e arquivos de evidência examinados.
- Artifact baixado: 19.962.381 bytes.
- SHA-256 local: `3ce1baaafdc16b2e6d45074309f286bffd2b6595bb2725203bc6a8608345cec4`, igual ao digest publicado pelo GitHub.
- ZIP: 116 entradas; 114 JPGs + README + SHA256SUMS.
- Manifesto interno: 114/114 imagens verificadas.
- Inspeção visual independente das 54 folhas de cobertura 4 fps e das 40 folhas de janelas 8/12 fps, além das análises individuais.
- Dez logs JSON conferidos: `ended=true`, posição final igual à duração, playbackRate 1x em todas as amostras e nenhum evento seeking/seeked.
- FPS original e inventário computacional registrados nas análises. O FPS de origem varia entre 23,976 e 30.
- Workflow 49341710994 e job `publicar-artifact` concluídos com sucesso.

A conferência das folhas e dos logs valida a documentação e a coerência do pacote. Não equivale à minha reprodução independente de cada vídeo integral, nem à inspeção humana individual de todos os 2.819 quadros. Os 2.819 são o total declarado pela Muse como efetivamente inspecionado, coerente com a soma das contagens individuais.

## Qualidade da nova amostragem

A distribuição cumpre o protocolo em todas as dez referências:
- 1 fps como mapa geral;
- 4 fps em 100% da duração;
- três janelas de 8 fps;
- uma janela curta de 12 fps para microevento;
- timestamps e folhas divididas em intervalos legíveis.

A soma dos totais individuais é 2.819 quadros (contato + 4 + 8 + 12 fps). A nova metodologia não é apenas um aumento de volume: há exemplos documentados em que a interpretação mudou após a inspeção densa.

### Refinamentos particularmente convincentes

- **M211:** oceano→palco parecia corte/flash a 1–4 fps; a 12 fps revela banho de cor contínuo, com silhueta do palco ainda vermelha e contorno branco surgindo progressivamente.
- **M212:** o starburst não cresce junto com o texto; a estrela permanece fixa e as palavras transbordam suas pontas. A 8 fps, os flashes de paisagem também se confirmam como pulsos breves, não artefatos.
- **M213:** a máscara de coração se expande para revelar a performance; a entrada da frase é por foco, não zoom.
- **M214:** a frase “Alguém?” é construída por duas cópias independentes com parallax; a gigante continua seu movimento depois que a nítida assenta.
- **M215:** o stretch é construído letra a letra antes do deslizamento.
- **M216:** a troca de frase é um cartão que gira aproximadamente 90 graus e revela a nova camada por wipe, não um corte seco.
- **M217:** o olho se transforma em estação por estouro de luz/quadro branco e título desfocado.
- **M218:** três estados de “YOU” são cortes secos com movimento interno mínimo; importante distinguir catálogo de estados de animação contínua.
- **M219:** whip-pan e chama conectam planos; a chama cobre e revela, em vez de simplesmente cortar.
- **M220:** “OWA” nasce dentro da boca e reaparece na mesma posição anatômica sobre um rosto de anime. O match de suporte fica muito mais claro na janela de 12 fps.

A documentação dos eventos antes/durante/depois é substancialmente melhor do que no lote anterior.

## Avaliação artística e transferibilidade

### Frente brasileira

- **M211 — Jorge Ben Jor, “Moça”:** colagem por capítulos, recorte com contorno e typewriter. Boa relação entre verso e mundo visual; letra pequena e abertura preta longa são defeitos, não modelos.
- **M212 — Tim Maia, “Gostava Tanto de Você”:** âncoras tipográficas, script como segunda voz e refrão-emblema. O outro quase preto de 12 segundos enfraquece a edição.
- **M213 — Zé Ramalho, “Sinônimo”:** máscara-símbolo e tipografia por verso. A autoria é apenas média, pois a assinatura é a principal evidência de autoria.
- **M214 — Peninha/Caetano, “Sozinho”:** dupla escala e parallax da pergunta; boa referência tipográfica, apesar do conteúdo em faixa horizontal.
- **M215 — Victor & Leo, “Na Linha do Tempo”:** stretch de vogal e palavra-pulso; o roxo e a serifada monumental dão identidade, mas alguns trechos miúdos ficam ilegíveis.

### Frente internacional

- **M216 — Kenshi Yonezu, “Iris Out”:** excelente estudo de símbolo como operação: cartão, giro, persiana, derretimento e olho. Uma das referências tecnicamente mais úteis.
- **M217 — “Meddle About” AMV:** objeto que muda de função, oclusão e transição por luz. Bom estudo de continuidade espacial.
- **M218 — “magnetic” mograph:** útil para distinguir estados gráficos, repetição e cortes de animação contínua. Remake declarado; a autoria conceitual não deve ser atribuída ao executor.
- **M219 — One Piece × “Life Force”:** valor alto em ritmo, painéis, máscaras, whip-pan e elemento da cena como transição; não tem tipografia e deve permanecer classificado como referência complementar.
- **M220 — “OWA OWA”:** referência especialmente forte para mixed-media e tipografia que muda de suporte. O gancho da palavra dentro da boca é memorável; há excesso de imagens de terceiros sem crédito individual e trechos ilegíveis.

## Ressalvas

1. **Nenhum conteúdo 9:16 nativo em M201–M220.** A pesquisa de fan edits brasileiros ainda não encontrou exemplos fortes verticais com autoria suficientemente rastreável. Continuar procurando sem inflar proporções.
2. **Áudio muted.** Não há escuta independente nem validação de sincronismo fino com batidas, sílabas ou vocais. RMS/onsets são apenas métricas computacionais.
3. **Amostragem não é frame a frame.** 4/8/12 fps é um protocolo muito melhor, mas ainda não cobre cada quadro original. O inventário computacional não substitui inspeção humana.
4. **Legibilidade das folhas.** A divisão em folhas de 5–8 s melhorou a leitura, mas algumas miniaturas continuam pequenas/escurecidas. Para eventos tipográficos, ampliar crops de detalhe quando a forma do glifo, máscara ou contorno não puder ser distinguida.
5. **Tracking ainda não demonstrado de forma robusta.** Há máscara, oclusão, parallax e match de suporte. Não transformar isso em prova de tracking preciso de objeto/rosto.
6. **Direitos e atribuição.** Não há licença de reutilização comprovada para faixas, footage, personagens e imagens de terceiros. Download para análise não é licença. M218 é remake declarado; M219 é complementar sem tipografia.
7. **Autoria heterogênea.** Algumas referências têm autoria alta; outras se baseiam em marca d'água/assinatura e devem manter grau de confiança médio.

## Autorização

**M221–M230 está liberado exclusivamente.**

Manter o padrão atual de amostragem:
- 4 fps cobrindo 100% da duração;
- três janelas de 8 fps por vídeo, selecionadas por eventos reais;
- um microevento de 12 fps por vídeo quando existir evento rápido relevante;
- manter contagem de quadros gerados e inspecionados separada;
- registrar refinamento concreto produzido pela amostragem densa;
- ampliar crops tipográficos quando a folha geral não permitir leitura;
- procurar ativamente 9:16 nativo, sem aceitar qualidade inferior ou inflar letterbox;
- preservar 5 brasileiros (prioridade MPB) + 5 internacionais.

Não aumentar automaticamente a taxa para 16/24 fps em toda a obra. A próxima prioridade é melhorar a seleção de janelas, legibilidade dos detalhes e evidência de tracking/oclusão. 12 fps pode ser ampliado em janelas específicas se um evento ainda não estiver resolvido.

Parar ao concluir M221–M230 para auditoria independente. M231–M250, C001–C150, arquitetura definitiva, protótipo, experimentos e implementação continuam bloqueados.

## Links

- Commit de conteúdo: https://github.com/polanhero-glitch/motor-videos-musicais-relatorios/commit/89edefe48eefdad62592b68821c527a8d20bbfb7
- Workflow/artifact: https://github.com/polanhero-glitch/motor-videos-musicais-relatorios/actions/runs/49341710994
- Issue #1: https://github.com/polanhero-glitch/motor-videos-musicais-relatorios/issues/1
