# Etapa 3B — prova de mídia fotográfica real (relatório curto)

Cena de 5,0 s, 1080×1920, 30 fps (`video/etapa3b_foto_real.mp4`, H.264,
2.000.541 bytes, SHA-256 em `metricas/render.json`), preparada localmente
para o coordenador publicar. Áudio AAC silencioso declarado.

## Foto e licença

Violão clássico Di Giorgio "Amazonia" (feito no Brasil), foto de PJ,
2007, Wikimedia Commons, **CC BY-SA 3.0** — origem, URL, autor, hash e
condições em `ORIGEM-E-LICENCA.md`; crédito legível no rodapé do vídeo.
Sem rosto/pessoa. Escolhida por: objeto inteiro vertical (cabe no 9:16),
fundo branco limpo, bordas duras e tema direto do motor (música/MPB).
Resolução original 870×1708; recorte 613×1569 exibido a ~461×1180
(redução, sem upscale — sem borrão de ampliação).

## Técnica de recorte e limites

`codigo/recorte.py` (OpenCV 5.1.0 do venv MPB, sem baixar modelo):
GrabCut iterativo (retângulo inicial + 6 iterações) e 2ª passada com
sementes — fundo certo onde quase-branco dessaturado (S<30, V>230:
fundo, vãos da mão do violão) e núcleo erodido como sujeito certo;
maior componente conectado; remoção localizada da sombra do piso só na
faixa inferior (y>1480); fechamento 3×3, erosão de 1 px e feather
gaussiano σ=0,9 contra halo branco. Cobertura α>128: 28,74% da foto.

Conferência visual feita (antes/máscara/magenta/xadrez/depois):
silhueta limpa, tarraxas e fita azul preservadas, vãos da mão
transparentes, sem halo grosseiro. Limites honestos:

- O GrabCut puro incluía a sombra da base como sujeito; as sementes de
  cor só funcionam porque o fundo é branco conhecido. Regra de cor na
  foto inteira (V>205) foi testada e **rejeitada**: comia trechos claros
  do braço e as tarraxas. Resta um resíduo pálido mínimo sob a base
  (lê como sombra de contato no fundo creme).
- Não prova recorte em fundo complexo, pessoa, cabelo/pelo, transparência
  ou movimento — isso pediria segmentação semântica (ex.: rembg, presente
  no venv mas com modelo a baixar; não baixado nesta prova) e outra foto.
- Máscara é binária com feather leve, não alpha matting fino (cordas
  sobre o fundo branco somem onde são quase brancas).

## Cena: o que prova / não prova

Prova, com mídia real integrada ao pipeline da Etapa 3 (importa
`Run`/`mascara_run` de `../../etapa-3/codigo/cena.py`; shaping de run
completo HarfBuzz→glyph ID→FreeType, 6 chamadas de shaping, sem
reshaping de substring):

- **Texto em segundo plano:** "VIOLÃO" gigante (Montserrat 800) desliza
  atrás e é ocluído pelo recorte (o "L" some atrás do braço/corpo).
- **Fotografia recortada animada:** subida com fade (0,4–1,4 s), sombra
  a partir do alpha, flutuação ±6 px e respiração de escala ±1,2%.
- **Texto em primeiro plano sobre a foto:** herói "meu violão" (Fraunces
  variável, wght 420→880→650 layout fixo, entrada por cluster sobre o
  corpo), frase por palavra, eyebrow e crédito da licença legíveis.
- **Determinismo/seek:** `render(t)`; frame t=4,6 renderizado 2× com
  hash RGB idêntico (`metricas/render.json`).

Não prova: vídeo real (a foto é estática; o movimento é da composição),
sincronia com música real, desempenho em tempo real (render offline:
65,9 s para 150 frames nesta VM) nem qualidade de recorte fora do
cenário fundo-branco/objeto rígido.

## Arquivos

`video/` MP4 · `frames/` antes, máscara, depois (t=4,6), chaves t=0,9/2,0
e conferências magenta/xadrez · `assets/` foto original, máscara alpha,
recorte RGBA · `codigo/` `recorte.py`, `cena_foto.py`, `render.py` ·
`config/cena.json` (tempos/cores editáveis) · `metricas/` recorte,
render, ffprobe · `SHA256SUMS.txt`.
