# Parecer independente — Auditoria do Lote 15 (M221–M230)

Data: 2026-12-14  
Commit de conteúdo auditado: `75e5d1f8d65fcbb09d1a28bb95949b89029a0883`  
Workflow de publicação: `49347215650`  
Actions Artifact: `16789057757`

## Veredito

**APROVADO COM RESSALVAS. M231–M240 LIBERADO EXCLUSIVAMENTE.**

A entrega cumpre o escopo do Lote 15: dez fan edits, cinco brasileiros (três MPB, um pagode romântico e um rap) e cinco internacionais; dez análises individuais; 30 fichas associadas; síntese; atualizações de corpus/índice; documentação de trocas e descartados; e pacote de evidências. Não encontrei motivo para bloquear a sequência.

A aprovação não significa que as lacunas técnicas estejam resolvidas, nem que os materiais de terceiros estejam licenciados.

## 1. Integridade e rastreabilidade

- Commit de conteúdo: `75e5d1f8d65fcbb09d1a28bb95949b89029a0883`.
- Workflow de publicação: `49347215650`; job `publicar-artifact` concluído com sucesso.
- Actions Artifact: `16789057757`, 15.254.856 bytes.
- SHA-256 do ZIP baixado: `39032becb6e5d11dc95579d5aaa92d453cced2582fbbf74c4319544b21eb73d0`, igual ao digest publicado pelo GitHub.
- O ZIP contém 120 JPGs, README e SHA256SUMS. **120/120 imagens passaram na verificação do manifesto.**
- Distribuição das 120 imagens: 10 contatos 1 fps; 48 folhas 4 fps; 30 folhas 8 fps; 10 folhas 12 fps; 12 crops/detalhes; 10 capturas de passagem.
- Foram lidas as dez análises e os dez logs JSON. Todos registram `ended=true` e posição final igual à duração. Não há evento de seek nos logs. M225 registra um evento `waiting` antes de retomar; a reprodução prossegue até o fim.
- A soma declarada por análise é consistente: 2.496 quadros amostrados gerados/inspecionados pela Muse (1.326 brasileiros + 1.170 internacionais). A inspeção independente desta auditoria abrangeu as folhas e crops publicados, não cada um dos 2.496 quadros isoladamente.

A verificação do artifact e do manifesto é satisfatória. A confirmação dos logs comprova consistência documental da passagem registrada; não equivale a uma reprodução independente minha dos dez arquivos integrais.

## 2. Escopo e composição

A composição está correta: M221–M225 brasileiros e M226–M230 internacionais. Os dez itens são apresentados como fan edits e a documentação registra fontes diretas, grau de confiança de autoria, formato real, duração, FPS, hashes locais e limitações. O corpus acumula 15/25 brasileiros e 15/25 internacionais.

A busca por conteúdo 9:16 nativo foi documentada em ambas as frentes. A Muse não converteu letterbox, faixa horizontal em canvas vertical ou legenda simples em falso exemplo vertical. O resultado é **0/10 neste lote e 0/30 no bloco M201–M230**. É uma lacuna real, mas a decisão de não baixar a régua é correta.

## 3. Mérito técnico e transferência

### Brasileiros
- **M221 — Djavan, “Oceano”:** camada tipográfica fixa em screen-space enquanto o rosto se desloca atrás. A análise corrigiu a leitura intuitiva de tracking para oclusão por z-order. Também registra padrão outline com uma instância preenchida e wipe orgânico.
- **M222 — Gal Costa, “Minha mãe”:** colagem afetiva, papel pautado como matéria tipográfica, acumulação por palavra e alternância de caixa como dois estados. Autoria graduada como média, adequadamente.
- **M223 — Melim, “Hipnotizou”:** varredura em faixas de aquarela escalonadas e manuscrita que nasce dentro da faixa. Peça curta e de esforço médio; a seleção é válida pela técnica, embora não seja uma referência de alta complexidade.
- **M224 — Raça Negra, “É Tarde Demais”:** pilha serifada com leading negativo intencional e inversão preto/branco por frase. O relatório reconhece a abertura longa sem tipografia e o trecho final de baixa legibilidade.
- **M225 — Racionais MC’s, “Jesus Chorou”:** referência de maior densidade 3D do lote brasileiro: deformação esférica, cartas de dupla face, texto em plano 3D e oclusão por personagem. A documentação não confunde câmera virtual em cena construída com tracking de footage real.

### Internacionais
- **M226 — Joji, “PIXELATED KISSES”:** sistema de transmissão como cenografia; a frase encolhe para dentro do celular e é coreografada com a borda do aparelho. Integração com objeto, não tracking de footage.
- **M227 — “CIRCLES” × Silent Voice:** dissolução como gramática; luz, relógio, papel pautado e tinta. A matéria muda junto com a frase. A abertura atmosférica é longa.
- **M228 — “Fairy” × Chainsaw Man:** palavra atrás do corpo, com oclusão por recorte; livro que gira e assenta sobre “BOOK”. Feito em celular segundo a declaração do editor. Abertura preta e cauda de logo longas; publicação no mesmo dia da coleta reduz o histórico público disponível.
- **M229 — “Greater Than One” × Bocchi the Rock!:** página que vira com curvatura e oclusão; texto em perspectiva sobre o asfalto. Aderência planar composta não deve ser chamada de tracking de footage móvel. Abertura e cauda de logo consomem parte excessiva da peça.
- **M230 — “In the End” × Jujutsu Kaisen:** melhor demonstração de tipografia como objeto espacial: a câmera atravessa palavras ancoradas em uma cidade 3D, com parallax e oclusão por elementos do cenário. A segunda metade é um edit de anime sem tipografia protagonista, fato declarado e não escondido.

Os três briefings originais são coerentes e transferíveis: “A palavra fica, o rosto passa”; “A frase mora no objeto”; “A página vira no ar”. São boas direções de criação, não especificações prontas de implementação.

## 4. Ressalvas que permanecem

1. **9:16 nativo continua ausente: 0/30.** A lacuna é prioritária porque o produto final pretendido é vertical. A busca não deve ser encerrada, mas também não se deve aceitar legenda simples ou conteúdo horizontal apenas colocado em canvas vertical.
2. **Tracking real de footage móvel continua não demonstrado.** O lote melhora a taxonomia: screen-space, z-order, máscara animada, objeto coreografado, ancoragem planar e cena 3D foram separados. Isso é avanço conceitual, não prova de rastreamento de um elemento sobre footage com movimento de câmera/objeto.
3. **Amostragem continua sendo amostragem.** 4/8/12 fps é uma melhoria significativa; não equivale a inspeção humana de cada frame original. A contagem de 2.496 é a contagem declarada e conferida aritmeticamente, não uma inspeção independente quadro a quadro.
4. **Qualidade desigual é reconhecida, mas merece vigilância.** M223 é curto e simples; M224 tem 12 segundos iniciais sem tipografia e cauda miúda; M227 tem introdução longa; M228 tem abertura e assinatura finais excessivas; M229 tem abertura/cauda longas; M230 perde força tipográfica na segunda metade. São referências válidas por técnicas específicas, não modelos integrais de qualidade.
5. **Áudio muted.** Não houve escuta nem validação de sincronismo fino com voz, sílabas, instrumentos ou batidas. Métricas de envelope/onsets não substituem escuta.
6. **Direitos.** Download e análise não concedem licença de reutilização. Música, anime, imagens e outros materiais de terceiros continuam sem liberação demonstrada.
7. **Autoria graduada.** A documentação é prudente ao não tratar publicação em uma conta como prova absoluta de autoria. Preservar esse padrão.

## 5. Autorização

**Muse está autorizada a executar somente M231–M240**, mantendo cinco fan edits brasileiros (prioridade MPB) e cinco internacionais. O protocolo 4 fps integral + três janelas 8 fps + microevento 12 fps permanece adequado; não há justificativa para aumentar indiscriminadamente a taxa.

Prioridades do próximo lote:
- buscar ativamente exemplos 9:16 nativos de conteúdo, especialmente MPB, com tipografia/edição visual real e autoria graduada;
- tentar obter pelo menos dois candidatos verticais fortes como objetivo de busca, sem transformar isso em quota que force referências fracas; se não existirem, declarar a lacuna;
- procurar evidência real de tracking sobre footage móvel. Exigir sequência de quadros que permita distinguir o overlay aderido ao objeto/câmera de texto fixo, máscara, plano 3D renderizado ou parallax;
- privilegiar variedade técnica e qualidade de execução, evitando mais uma sequência de exemplos quase idênticos de texto grande sobre fundo;
- manter crops ampliados quando a leitura tipográfica ou oclusão não forem legíveis nas folhas;
- preservar logs, hashes, manifesto, fontes diretas, status de acesso e distinção entre quadros gerados, inventário computacional e quadros visualmente inspecionados.

Parar ao concluir M231–M240 para nova auditoria. M241–M250, C001–C150, arquitetura definitiva, protótipos, experimentos e implementação continuam bloqueados até autorização posterior.

---
Auditoria independente baseada nos arquivos do commit, análises, logs e pacote de evidências publicados.