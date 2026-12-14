# V001 — "Até que durou" (Menos é Mais / Péricles) — @raposokunamv (tipografia-código de pagode)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: MÉDIO** — lyric/kinetic typography em editor de código (15,04 s). Sem duplicar obra/editor do corpus M001–M250 nem dos 19 extras (grep em 2026-12-14 por obra, artista e editor, sem ocorrências).

## Identificação e acesso
- Obra: "Até que durou" — Menos é Mais / Péricles (pagode), declarada na legenda. **Editor/uploader: Raposo AMV (@raposokunamv)** — assinatura `@Raposokunamv` visível nos quadros (crop 3,0 s) e hashtags `#edit #tipografia #pagode`. **Confiança de autoria: ALTA para a edição** (conta, assinatura no quadro e conceito executado de forma consistente); a gravação musical é de terceiros.
- Fonte direta: https://www.instagram.com/reel/De-RycTzCad/ — cópia local de análise interna baixada sem login (yt-dlp público) em 2026-12-14; publicado em 2026-10-26 (`upload_date 20261026`, ano conferido). **Status: LOCAL_COMPLETO**. Vídeo protegido **não redistribuído**.
- Licença: nenhuma de reutilização demonstrada. Download não é licença.
- Arquivo: 1076×1914 (razão 0,5622 ≈ **9:16**), 24 fps, VP9, 361 frames, SHA-256 `9e29f65789cbf5ef1291a6d85ad3c2ce1bf02689dfa90e7cf0342430ab9d7d48`.
- **Vertical (medição):** área ativa (area_ativa.py, 15 amostras a 1 fps) altura min 62%, mediana 98%, max 99%; cropdetect `1068:1902:4:6` em 13 amostras. Ex.: 0,5 s y 0,18–0,80 (62,5%, ativo 45,8%); 1,5 s y 0,00–0,99 (98,4%, ativo 90,8%). **FRACO, sem inflar**: a medição por luma captura o fundo/UI escuro do editor quase inteiro, mas a tipografia relevante vive na metade superior/central e a metade inferior fica vazia na maior parte. Não é letterbox nem crop de horizontal (sem barras; a cena é o editor em coluna), porém a altura é subusada. Inclusão justificada pela originalidade rara de tipografia-código aplicada a pagode e pela escassez documentada na frente — não como exemplo forte.
- Popularidade observada em 2026-12-14: 28.338 curtidas, 226 comentários (metadados públicos baixados; visualizações não expostas). Popularidade separada de qualidade.

## Método — amostragem ampliada
Passagem integral muted em velocidade normal (log JSON, ended=true) + folhas com timestamp: contato 1 fps (15), **4 fps 100%** (60), **8 fps em 3 janelas** (0–2 s; 5–7 s; 12–14 s — 48) e **12 fps** (9–10 s, 12). **Total gerado e inspecionado: 137 thumbs** (+ capturas da passagem e 2 crops). Inventário computacional integral é medição separada; amostragem não é frame a frame. Sem escuta de áudio; envelope/onsets são medição computacional e sincronismo fino não é alegado.

## Inventário temporal (observado/medido)
- Diff mediano 3,43, p90 5,79, nenhum corte candidato e nenhum grupo diff ≥ 10: é um plano contínuo de câmera sobre o editor, sem cortes secos. Luma médio 36,2. Áudio (medição, sem escuta): RMS mediano 0,143, silêncio 0,0%, 5 onsets pelo limiar.
1. **0–0,9 s — editor distante.** Código pequeno no terço superior; a câmera aproxima e o zoom revela sintaxe colorida sobre fundo escuro.
2. **0,9–3,5 s — `def ate_que(durou):`.** A função é digitada caractere a caractere com cursor laranja; entra `me.diz(o_porquê)`. Código antigo de formatação de tempo (`if horas`, `if minutos`) desfoca ao fundo, como memória de outro programa.
3. **3,5–6,8 s — `perdeu(tanto_tempo, aqui)`.** A câmera desliza/rotaciona levemente seguindo a linha ativa; números de linha (4827–4830) aparecem à esquerda.
4. **6,8–11,8 s — `return te.faço(um_favor)` / `if melhor: eu.sumir()`.** O bloco se completa e segura com cursor piscando (9,5–11,8 s), pausa visual antes da virada.
5. **11,8–15,0 s — nova função.** Blur de transição interna (~12,0 s) e digitação de `def fui_mais_um(nas_suas_mãos):`, encerrando com o início de `não` aos 14,75 s — corte no meio da frase, loop de sofrência.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Zoom de entrada | 0,50 s editor pequeno | 0,75–0,88 s aproximação rápida | 1,00 s `def ate` legível |
| Pausa do cursor | 9,33 s `eu.sumir` digitado | 9,50–11,75 s cursor pisca sem texto novo | 12,00 s blur e nova linha |
| Virada de função | 11,75 s bloco completo | 12,12 s desfoque/varredura | 12,38 s `def f` na linha 4834 |

## Refinamento 8/12 fps + crops
8 fps em 0–2 / 5–7 / 12–14 s confirma digitação progressiva (não troca de cartões), câmera com deriva e rotações leves e blur nas transições internas. **12 fps 9–10 s** mostra `eu.sumir()` completando entre 9,33–9,50 s e o cursor como único movimento depois. Crops 3,0 s (assinatura, sintaxe colorida, cursor laranja) e 13,0 s (linha 4834, `def fui`, metade inferior vazia — prova visual do fraco).

## Tracking / composição
Sem tracking de objeto demonstrado: o texto nasce em screen-space do editor e a câmera simulada desliza sobre esse plano (parenting câmera–plano, método exato indeterminado). Z-order: código de fundo desfocado atrás, linha ativa nítida à frente — profundidade por desfoque, não máscara demonstrada. Sem 3D construído afirmável.

## Leitura humanizada
Sensação de término de namoro depurado como erro de lógica: o humor nasce de `return` antes do `if`, e a dor vira função que não executa. Gancho forte para quem programa já no primeiro segundo de zoom; para quem não programa, a sintaxe colorida ainda lê como "letra virando código". Momento memorável: `if melhor: eu.sumir()` com o cursor piscando no vazio. Defeitos: metade inferior morta, texto cortado nas bordas em vários instantes e fim abrupto no meio da palavra.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V001-letra-como-funcao-que-retorna-a-dor](../../principios/PRINCIPIO-V001-letra-como-funcao-que-retorna-a-dor.md). Style: [STYLE-V001-tipografia-codigo-pagode](../../estilos/STYLE-V001-tipografia-codigo-pagode.md). Técnica: [TECH-V001-digitacao-codigo-camera-editor](../../tecnicas/TECH-V001-digitacao-codigo-camera-editor.md). Ideia original: lyric vertical em que o verso é reescrito numa linguagem formal qualquer (código, receita, ata, laudo) com digitação e câmera sobre o documento — usando a altura inteira com linhas futuras fantasmas embaixo, corrigindo o vazio desta referência, sem copiar obra, texto ou conta. O motor precisa de: typewriter com cursor, sintaxe colorida por papel semântico, câmera 2,5D sobre plano tipográfico e pausa dramática programável.

## Veredito
**ANALISADA_COMPLETA** (lyric/kinetic typography, vertical FRACO justificado). Limitações: sem escuta; autoria/licença conforme graduação acima.

## Registro da passagem integral
Chrome sobre Xvfb (display :91, porta 8911), velocidade normal, muted, sem seek — `log-reproducao-integral-V001.json` (ended=true, posição final = duração); player `player-passagem-integral-V001.html`; capturas em `~/workspace/motor-validacao/etapa-vertical-v1/evidencias/V001/capturas-passagem-integral-V001.jpg`. Inspeção: contato 15 + 4 fps 60 + 8 fps 48 + 12 fps 12 + crops 2 = 137 thumbs em `~/workspace/motor-validacao/etapa-vertical-v1/evidencias/V001/`.
