# M091 — Raul Seixas, "Tente Outra Vez" (Fantástico, 1975)

**Status: ANALISADA_COMPLETA** · Território A (videoclipes/performance/narrativa) · **Nível de análise: profundo** — justificativa: direção de arte com objeto-cenário gigante, inserção de mão/rosto no objeto e sinal gráfico substituindo algarismos; é máscara/oclusão/escala transferível ao motor, não performance básica. Esforço proporcional: contato 1 fps integral, 2 densas a 2 fps, inventário de todos os frames e passagem integral.

## Identificação e acesso

- Obra: clipe de "Tente Outra Vez", Raul Seixas (composição Raul Seixas/Paulo Coelho/Marcelo Motta nas fontes consultadas), exibido no *Fantástico* (TV Globo) em 9 de novembro de 1975 segundo a descrição do item, com desenhos do artista plástico Juarez Machado; álbum *Novo Aeon* lançado em 12 de novembro de 1975 (Philips) nas fontes consultadas.
- Fonte legítima com download oferecido: https://archive.org/details/youtube-hu_XSw4e9GU — item "Raul Seixas - Tente Outra Vez (Videoclipe Oficial)", creator declarado Raul Seixas, data declarada 2021-07-23, publicado no archive.org em 2025-03-30, uploader `igargont@proton.me`, coleções mirrortube/social-media-video (item espelhado; autoria do upload tratada com cautela). Consulta e download em 2026-12-13. Status de acesso: **LOCAL_COMPLETO**.
- Cópia analisada: derivado h.264 oferecido pelo próprio item (`hu_XSw4e9GU.ia.mp4`, 15.039.102 bytes), 854×480, 59,94 fps, 150,02 s, SHA-256 `d95e6ecfc58e0b2bb1d5ecc590e455cb8fb18eb074210a33164bce824dccee53`. O original do item (32.157.450 bytes) não foi baixado; conclusões valem para o derivado. A imagem útil é 4:3 com pillarbox preto; há cartão Globo/restauro no início (0–2,0 s) e no fim (145,3–150,0 s), fora da obra.
- Licença: nenhuma licença livre declarada no item; a descrição traz "© 1975 TV Globo - Todos os direitos reservados" e crédito de restauração a João Antonio Franz. Download oferecido não é licença; uso aqui é análise interna, sem redistribuição.
- Popularidade: não verificável a partir do item consultado (nenhum número público de visualizações do item foi obtido); qualidade e popularidade avaliadas separadamente.

## Método

Pipeline do lote (decode integral com ffmpeg em escala reduzida preservando aspecto; diff/luma/saturação/nitidez via numpy; corte candidato diff ≥ max(18, p99,5) agrupado em 0,4 s; grupos de sensibilidade diff ≥ 10/18 agrupados em 0,25 s; blocos de 5 s; áudio RMS em janelas de 0,1 s, mono 8 kHz, onset = salto > 0,08 com RMS > 0,12). Folhas de contato inspecionadas visualmente: contato 1 fps integral (150 thumbs) e densas a 2 fps de 0–15 s e 82–97 s, em `~/workspace/motor-validacao/etapa-4-lote7/evidencias/M091/`. Áudio sempre `muted`: nenhuma escuta é alegada, nenhum sincronismo fino é afirmado; envelope/onsets são medição. Inventário computacional de todos os frames ≠ inspeção humana de cada frame. Observação e hipótese estão separadas abaixo; descrições de terceiros não foram usadas como observação própria.

## Inventário temporal (observado/medido)

Medição geral: 8.992 frames decodificados, diff mediano 0,10, p90 0,48, máximo 57,63; 8.426 frames quase parados e só 162 com diff > 2 — a cópia a 59,94 fps duplica frames e a obra é de planos longos. Limiar de corte 18,0 → 35 cortes candidatos, e os grupos diff ≥ 10 e ≥ 18 coincidem (35/35): não há agitação intermediária, ou o plano está parado ou troca de objeto. Luma médio 39,5, saturação média 22,0%, RGB médio [48,3; 37,5; 32,7] — palco escuro. Envelope: RMS mediano 0,1265, p95 0,172, máximo 0,2418, silêncio 5,3%, 23 onsets pelo critério do pipeline (2,6; 11,5; 15,1; 22,3; 42,1; 49,2; 65,6; 74,8–77,1; 89,7–90,4; 93,4; 103,6; 110,8; 114,4; 117,7; 119,8; 121,8; 123,5; 141,4 s), sem escuta.

Blocos observados nas folhas (timestamps da cópia):

- **0–2,0 s** — cartão branco Globo/restauração (fora da obra; luma do bloco 0–5 s = 115,4 por causa dele).
- **2,4–8,9 s** — relógio de bolso dourado gigante em close; no mostrador, "?" no lugar dos algarismos e uma mão viva se movendo como ponteiro (densa 0–15 s: mão aberta, fechando, apontando). Corte medido a 2,436 s (diff 57,63, o maior da obra).
- **8,9–27,9 s** — relógio de parede roxo derretendo sobre chão de madeira, Raul pequeno de branco à esquerda, gestos amplos, aproximando-se e tocando o objeto (22–27 s). Plano longo, nenhum corte medido entre 8,926 e 27,878 s.
- **27,9–30,6 s** — rosto de Raul inserido no centro do mostrador dourado com "?" ao redor.
- **30,6–36,9 s** — rajada de trocas de objeto (cortes a 30,581; 31,498; 32,399; 33,300; 34,234; 35,102; 36,036; 36,920 s): xícara com relógio no líquido vermelho (31 s), fragmentos/números caindo (32 s), despertador gigante com lâmina diagonal verde (33 s), close da lâmina sobre mostradores (34–36 s).
- **37–57,6 s** — despertador gigante com lâmina como plano principal, Raul dançando/gesticulando pequeno à direita (37–44 s); fileira de relógios enterrados como lápides com Raul sentado de pernas cruzadas ao centro (45–52 s); retorno ao despertador com uma chave flutuante no canto superior direito do quadro (53–57 s, visível no contato).
- **57,6–63,7 s** — segunda rajada (cortes a 57,641; 58,225; 59,176; 59,743; 60,377; 60,944; 61,478; 61,945; 63,714 s): xícara de novo (58–63 s) com Raul pequeno sobre a borda e líquido escorrendo, alternando com o despertador.
- **64–82,4 s** — fileira de relógios enterrados, Raul sentado de pernas cruzadas, braço erguido em gesto sustentado (68–82 s); nenhum corte medido entre 63,714 e 82,432 s — o plano mais longo da obra.
- **82,4–86,3 s** — rosto no mostrador de novo (densa 82–97 s).
- **86,3–98,1 s** — sentado de braços erguidos (86,5–88,5 s), despertador com lâmina (89–90,5 s), relógio roxo com Raul de braços abertos (91 s), close do rosto com as mãos nas orelhas e boca aberta (91,5–93,5 s), despertador de novo (93,5–98 s). Bloco 90–95 s tem o maior diff mediano da obra (0,86) e luma 44,5.
- **98,1–113,5 s** — relógio roxo derretido, Raul sentado/ajoelhado interagindo com a base derretida; luma cai a 21,6–23,1 (blocos 100–110 s), o trecho mais escuro.
- **113,5–137,4 s** — despertador com lâmina em plano sustentado, Raul dançando à direita; nenhum corte entre 113,530 e 137,421 s.
- **137,4–145,3 s** — fileira de relógios enterrados, Raul de pé/sentado gesticulando, fechamento da performance.
- **145,3–150,0 s** — cartão Globo final (cortes a 145,329; 146,296; 149,283 s; luma do bloco 145–150 s = 128,2, saturação 2,8%).

Hipótese (não observação): a fronteira entre desenho de Juarez Machado, cenografia física e composição de TV de 1975 não é separável nesta cópia; o efeito legível é escala + inserção, qualquer que seja a matéria. Também é hipótese — não medida — que as rajadas de troca de objeto acompanhem viradas da canção; sem escuta, isso não é afirmado.

## Técnica/visual

Sistema: um objeto-monumento por plano sobre palco preto, performer pequeno de branco lido em silhueta/gesto, sinal gráfico ("?") substituindo a informação funcional do objeto, mão e rosto inseridos no objeto por máscara simples, e ritmo por substituição do monumento em rajadas curtas entre planos longos quase parados. Não há tipografia de letra; a única "letra" é o "?" repetido como algarismo. A profundidade é cenográfica (chão de madeira com reflexo, objeto à frente/atrás do corpo), sem tracking fino alegável nesta cópia. O que ensina ao corpus: objeto-símbolo em escala errada como direção de arte completa de um clipe brasileiro, distinto de arquivo TV P&B íntimo (M002/M051/M071), projeção (M072) e roda de samba (M021).

## Leitura humanizada

O clipe recusa mostrar a hora: o relógio pergunta. Raul pequeno diante de relógios enormes, derretidos, enterrados, atravessados por uma lâmina ou servidos numa xícara, encena exatamente a letra — continuar tentando diante de um tempo que não responde. O gesto sustentado de braço erguido sentado entre relógios-lápide (68–82 s) e o close das mãos nas orelhas (91,5–93,5 s) são os dois picos expressivos; o resto é espera encenada, e a espera é o assunto. Para um espectador de 1975, desenho e TV se misturando assim era linguagem nova; para o motor, continua sendo uma lição de economia: um objeto, um sinal, um corpo.

## Transferência (sem copiar)

- Estilo: [STYLE-M091-relogio-gigante-interrogacao.md](../../BIBLIOTECA-DE-ESTILOS/STYLE-M091-relogio-gigante-interrogacao.md)
- Técnica: [TECH-M091-objeto-cenario-escala-e-insercao.md](../../BIBLIOTECA-DE-TECNICAS/TECH-M091-objeto-cenario-escala-e-insercao.md)
- Princípio: [PRINCIPIO-M091-o-tempo-com-interrogacao.md](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M091-o-tempo-com-interrogacao.md)

Aplicação original: um objeto cotidiano ligado à letra em escala monumental por seção, performer a 1/4–1/3 da altura do objeto, informação funcional do objeto apagada e substituída por um sinal gráfico repetido, mão/rosto inseridos nos refrões e rajada de trocas de estado do objeto (derreter, abrir, enterrar) só nas viradas. Não copiar relógios, desenhos de Juarez Machado, figurino, rosto/gravação de Raul nem vinheta Globo. Isto é referência de pesquisa para o motor (teste/validação de capacidade de máscara/escala/inserção), não edit para postar nem produto final.

## Veredito

**ANALISADA_COMPLETA** — obra integral na cópia (2,4–145,3 s de obra dentro de 150,02 s com cartões), sistema visual distinto no corpus, evidências proporcionais ao nível profundo (contato 1 fps + 2 densas + capturas da passagem), limitações declaradas (derivado, pillarbox, fronteira desenho×cenografia inseparável, sem escuta, popularidade não verificável).

## Registro da passagem integral

Chrome/Xvfb (display :97, porta 8917), velocidade normal, `muted`, sem saltos/seek/pausa pelo operador. Início wall 2026-12-13T21:01:32.431Z, fim wall 2026-12-13T21:05:48.840Z (UTC); duração reportada 150,024 s, posição final 150,024 s, `ended=true`; 256 amostras de posição; eventos: play/playing a t=0, pause/ended a t=150,024 s; capturas x11grab nos tempos de parede programados (8; 53; 98; 143; 188; 233 s) montadas em `capturas-passagem-integral-M091.jpg` nas evidências. Limitações: display virtual, sem escuta de áudio, contenção de CPU da VM pode alongar a parede em relação à duração do vídeo (aqui a parede foi ~256 s para 150 s de vídeo); isso não é inspeção humana contínua de todos os frames.
