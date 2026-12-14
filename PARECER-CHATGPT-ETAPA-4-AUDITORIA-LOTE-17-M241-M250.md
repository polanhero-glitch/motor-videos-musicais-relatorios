# Parecer independente — auditoria final do Lote 17 (M241–M250)

Data: 2026-12-14

## Veredito

**APROVADO COM RESSALVAS. CORPUS PRINCIPAL M001–M250 ENCERRADO.**

A entrega M241–M250 fecha a composição declarada de M201–M250 em 25 referências brasileiras e 25 internacionais. O lote final contém cinco brasileiras (quatro MPB e um rap) e cinco internacionais. A etapa extra de 50 referências exclusivamente verticais será registrada separadamente, com IDs próprios V001–V050; ela não altera nem reabre o corpus M001–M250.

## Integridade e rastreabilidade

- Commit de conteúdo: [e4b5c7d2503d69501d4adcafcc68edef578fd6e9](https://github.com/polanhero-glitch/motor-videos-musicais-relatorios/commit/e4b5c7d2503d69501d4adcafcc68edef578fd6e9).
- Workflow de evidências: run [49364325716](https://github.com/polanhero-glitch/motor-videos-musicais-relatorios/actions/runs/49364325716), job `publicar-artifact` concluído com sucesso.
- Artifact: `16796545646`, `etapa4-lote-17-evidencias`, 24.534.754 bytes. SHA-256 local `cb4e68678ab06a01cce6949289f7d8fc2e4402de5594273eed95965f1b3c7c27`, igual ao digest publicado pelo GitHub.
- O ZIP contém 127 JPGs, README e SHA256SUMS. Os 128 registros do manifesto foram verificados; todos os hashes passaram.
- O workflow valida o ZIP de origem publicado na Release antes de montar o artifact. O ZIP baixado do Actions é o pacote extraído/reempacotado, portanto seu tamanho e digest são diferentes dos declarados para o ZIP de origem; isso é esperado e não é divergência de integridade.
- Os dez logs M241–M250 registram `ended=true`, posição final igual à duração e nenhum seek. M241 e M245 registram `waiting` seguido de retomada; ambas as reproduções chegaram ao fim.
- As análises declaram 2.677 quadros visuais amostrados gerados e inspecionados, além do inventário computacional integral. A inspeção independente deste parecer cobriu as dez folhas de contato, folhas densas e crops publicados, além da documentação e logs; não equivale a assistir novamente cada vídeo integral nem a inspecionar individualmente cada frame original.

## Conteúdo e composição

- Frente brasileira M241–M245: cinco referências novas, quatro MPB fortes (Chico Buarque, Evinha, Gal Costa e Djavan) e um rap (Baco Exu do Blues). A meta de pelo menos três MPB fortes foi superada sem preencher quota com referência fraca.
- Frente internacional M246–M250: PinkPantheress, Henry Moodie, Scene, Alan Walker/Sabrina Carpenter/Farruko e Vagabond × Vacations.
- A documentação registra buscas, candidatos descartados, motivos, duplicação contra o corpus anterior e os 19 extras, autoria graduada e formatos reais.
- A síntese final M201–M250 registra corretamente as lacunas do bloco: 3/50 verticais nativos fortes (M231, M236 e M246); M242 é canvas 9:16, mas com área ativa de aproximadamente metade da altura, portanto não entra na contagem de vertical forte.
- Os briefings finais extraem gramáticas transferíveis sem recomendar cópia de personagens, marcas, composições ou assets específicos.

## Leitura visual e técnica

- **M241 — Chico Buarque:** colagem por mundos/versos, registros tipográficos distintos e faixa tipográfica gigante atravessando a composição com oclusão por recortes. Referência forte de direção visual, mas horizontal 1,76:1 e com cartão de abertura longo.
- **M242 — Evinha:** tipografia minimalista por linha e palavra única, com estrelas fixas e vazio como ritmo. É um canvas vertical 9:16, mas a área ativa não ocupa a altura inteira; a classificação conservadora está correta.
- **M243 — Gal Costa:** desktop/UI como cenário, máscara tipográfica, page-curl e oclusão sobre anime. Não é tracking; tem cauda preta longa.
- **M244 — Djavan:** palavra-refrão e vinheta CRT sobre anime; texto em screen-space, não aderente ao movimento do footage.
- **M245 — Baco Exu do Blues:** zoom como pontuação, cartaz e transição de escala; sem tracking.
- **M246 — PinkPantheress:** 540×960, 9:16 nativo, área ativa ocupando a altura do quadro nas amostras, sem barras. É o novo vertical forte do lote. A gramática de xadrez, silhueta, setas, moldura e câmera giratória é distinta e potencialmente útil para loops verticais.
- **M247 — Henry Moodie:** palavra 3D, oclusão por personagens e partículas; horizontal 16:9.
- **M248 — Scene:** mograph de cartaz, tipografia-objeto, mão como âncora composicional e interface 3D; 4:3.
- **M249 — Alan Walker etc.:** câmera virtual sobre interfaces, jornal e mapa. O pin é parenting/keyframe em cena composta, não tracking de footage fotográfico.
- **M250 — Vagabond × Vacations:** parallax 2.5D e partículas sobre painéis de mangá; tipografia mínima e cauda de logo longa.

## Limitações que permanecem abertas

1. **Vertical nativo ainda é raro:** 3/50 no bloco M201–M250. Essa amostra não define, por si só, uma linguagem vertical universal.
2. **Tracking em footage fotográfico móvel não demonstrado.** M238 continua sendo a melhor evidência de aderência espacial a footage de jogo; o método (tracker versus keyframes) permanece indeterminado. M249 é composição de mapa e pin, não tracking.
3. **Áudio muted em todo o bloco:** nenhum sincronismo fino com voz, sílaba ou batida foi validado por escuta.
4. **Direitos:** não foi demonstrada licença de reutilização para música, footage, anime, gameplay ou imagens de terceiros. Download para estudo não é autorização de uso.
5. **Qualidade desigual:** aberturas/caudas longas, textos pequenos e trechos sem tipografia foram identificados e não devem ser tratados como modelos de qualidade.

## Decisão e próximo passo

O corpus principal M001–M250 está fechado e aprovado com ressalvas. Não autoriza, por si só, arquitetura definitiva, protótipos, provas executáveis ou implementação.

Foi registrada uma etapa complementar e separada: **V001–V050, 50 referências exclusivamente verticais 9:16**, em dois lotes de 25, cobrindo fan edits, lyrical/kinetic typography, videoclipes, visualizers, motion graphics, animação e outras linguagens. A exigência de vertical é eliminatória: vídeo horizontal em canvas vertical, letterbox, crop de horizontal e quadrado/retrato fora de 9:16 não contam. Somente o Lote V001–V025 está autorizado inicialmente; V026–V050 aguarda auditoria independente do primeiro lote.

Instrução: [INSTRUCAO-MUSE-ETAPA-EXTRA-VERTICAL-V001-V050.md](INSTRUCAO-MUSE-ETAPA-EXTRA-VERTICAL-V001-V050.md).

A pesquisa complementar C001–C150, investigação tecnológica, arquitetura, experimentos e implementação continuam bloqueados até nova decisão do usuário após a etapa vertical e a discussão do próximo plano.
