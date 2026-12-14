# M186 — Pedro Iuá, *Contra-Filé* (2019, Brasil)

Status: ANALISADA_COMPLETA (fonte oficial integral, passagem integral muted, contato 1 fps + 2 densas inspecionados). Território: D (motion design/visualizers/visual music/experimental). Nível de análise: profunda — curta narrativo longo (844 s) com sistema material próprio; esforço proporcional à duração e ao valor como referência brasileira de stop-motion. Pesquisa da Etapa 4 do motor de vídeos musicais — teste/validação de capacidade e absorção de referência, não edit para postar nem produto final.

## Identificação e acesso

- Obra: Pedro Iuá, *Contra-Filé* (2019, Brasil).
- Fonte: https://www.youtube.com/watch?v=vduA_6iA7wQ — “CONTRA-FILÉ”, canal Pedro Iuá (o próprio diretor/criador), upload em 2021-06-05.
- Consulta/download: 2026-12-14. Popularidade observada na fonte nessa data: 3.133.052 visualizações (metadados do download; número daquela consulta, não promessa atual).
- Cópia local de análise: 52.501.985 bytes, H.264/AAC, 1280×546, 24 fps, duração 844,07 s (843,96 s de vídeo medidos). Status: LOCAL_COMPLETO.
- SHA-256 da cópia: `73844d0cc4db84474b29a40e6502d572776b5a95994a925d280a02ea24f6bfaa`.
- Licença: nenhuma licença livre declarada localizada nos metadados do upload (campo de licença vazio). Download para análise interna não é licença nem autorização de reuso.

## Método

Pipeline da Etapa 4 (`pipeline.py`, `contato.py`, `passagem_integral.py` em `~/workspace/motor-validacao/etapa-4-lote11-D/`): inventário computacional de todos os frames (diff, luma, saturação), folha de contato a 1 fps e duas folhas densas a 2 fps inspecionadas visualmente, envelope de áudio medido sem escuta e passagem integral muted em velocidade normal com log JSON e capturas. Inventário computacional ≠ inspeção humana de cada frame: a cobertura integral é por medição; a inspeção visual é amostral densa. Sem escuta, não se afirma sincronismo fino entre imagem e som. Observação das folhas é separada de informação de terceiros, sempre marcada. Download público com yt-dlp até 720p só para análise interna, sem redistribuição; download não é licença. Na VM foi necessário `--no-check-certificates` por falha de cadeia TLS do proxy local — sem login, cookies, DRM, paywall ou contorno de bot-check.

## Inventário temporal (observado nas folhas + medido)

- 0–29 s: preto com logos de produção; a obra ainda não começou visualmente.
- ~30–116 s: assoalho de madeira em luz quente, fio de sangue, câmera sobe pelo corpo pendurado de cabeça para baixo; olho abre em close (~116–125 s).
- ~125–165 s: quarto escuro, telefone vermelho em destaque, personagem deitado/sentado.
- ~165–191 s: rua em maquete, fachada “BOI NOS ARES — CASA DE CARNES”, personagens pequenos na calçada (densa 165–180 s: janela, letreiro pintado, pés na calçada).
- ~191–239 s: interior do açougue, azulejo branco, balcão, açougueiros de pele verde/roxa/amarela.
- ~240–288 s: retorno ao corpo pendurado, fundo vermelho escuro.
- ~288–383 s: açougue de novo, gestos e discussão atrás do balcão (sem escuta, não se transcreve diálogo).
- ~383–464 s: pendurado/faca, alternância mais tensa.
- ~464–547 s: açougue, closes dos açougueiros, quadro de preços desenhado na parede.
- ~547–683 s: escuro, faca em macro (densa 640–655 s: lâmina parada, rosto de cabeça para baixo, gota), clímax.
- ~683–791 s: corpo no chão, plano largo do galpão/açougue vazio.
- ~791–844 s: título “Contra-Filé” em vermelho e créditos sobre preto.
- Medição: diff mediano 0,28 e p90 4,1 — movimento contido, holds de stop-motion; 73 cortes pelo limiar do pipeline; luma baixa nos blocos do pendurado e alta no açougue, saturação alta (luz quente). Áudio (sem escuta): RMS mediano 0,068, silêncio 11,0%, 213 onsets medidos — envelope esparso, compatível com diálogo/pausas, sem afirmar correspondência.

## Técnica e sistema visual

Stop-motion de bonecos e maquete fotografados com luz de cinema: profundidade rasa, sombras duras, textura de material (madeira, azulejo, pele pintada). A cor da pele dos bonecos funciona como código de personagem legível em plano aberto. Frente às referências D anteriores (sistemas abstratos, desenho, CGI), aqui o sistema é material e narrativo: miniatura + dois tempos. A câmera trata a maquete como lugar real — macro na faca e no olho, plano geral da rua — e é essa escala que vende o horror e a comédia.

## Leitura

É a referência brasileira do lote e a mais “de palco”: um mundo-miniatura completo, com placa pintada, rua e balcão. Para o motor, interessa menos o stop-motion literal e mais a direção: cenário fixo reconhecível, luz quente, letra morando nas superfícies do cenário e tensão por alternância de tempos. Sinopse de terceiros (não verificada por escuta): homem em fuga depende de dois açougueiros inexperientes para conseguir contra-filé e salvar a própria vida.

## Custo de reprodução no motor

Alto se for maquete física; médio como linguagem: cenário 2D/3D fixo com parallax, placas desenhadas, paleta quente e alternância de dois espaços são reproduzíveis no motor. O caro é consistência de personagem e luz entre planos.

## Transferência sem copiar

- Style: [Maquete de açougue em luz quente (M186)](../../BIBLIOTECA-DE-ESTILOS/STYLE-M186-maquete-acougue-luz-quente.md)
- Technique: [Dois tempos: urgência × espera (M186)](../../BIBLIOTECA-DE-TECNICAS/TECH-M186-dois-tempos-urgencia-espera.md)
- Princípio: [Esperar é o horror (M186)](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M186-esperar-e-o-horror.md)

## Veredito

Manter como referência D de sistema material narrativo e de dois tempos. Não copiar personagens nem fachada; transferir palco-miniatura, código de cor e espera como tensão.

## Registro da passagem integral

Passagem integral muted em velocidade normal via player local (`player-passagem-integral-M186.html`), display :286, porta 8286. Log: `log-reproducao-integral-M186.json` (início/fim UTC, posição final, `ended`, amostras e eventos registrados pelo player). Capturas e folhas em `~/workspace/motor-validacao/etapa-4-lote11-D/evidencias/M186/` (contato 1 fps; densas 2 fps de 165–180 s e 640–655 s), copiadas também para `~/workspace/motor-validacao/etapa-4-lote11/evidencias/M186/`.

Registro medido: início 2026-12-14T14:35:20.194Z, fim 2026-12-14T14:51:32.524Z (UTC), duração do vídeo 844.07 s, posição final 844.07 s, `ended`=true, 969 amostras, eventos ['play', 'playing', 'pause', 'ended'], capturas programadas em [8, 53, 98, 143, 188, 233, 278, 323, 368, 413, 458, 503, 548, 593, 638, 683, 728, 773, 818, 863, 908, 953] s. O tempo de parede foi maior que a duração do vídeo por contenção de CPU das frentes paralelas na VM (buffering do player); a posição final e o evento `ended` confirmam a passagem integral sem salto de conteúdo.
