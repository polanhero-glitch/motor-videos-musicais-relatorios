# Etapa 3 — vertical slice do motor de vídeos musicais

Prova vertical integrada (10 s, 1080×1920, 30 fps): frase PT com shaping de run
completo (HarfBuzz→glyph ID→FreeType), animação por palavra e por cluster,
fonte variável com layout fixo, vídeo sintético mascarado em arco e preenchendo
a palavra-herói, efeitos combinados com controles independentes, transição de
estado dia→noite, áudio instrumental sintetizado com onsets detectados e
eventos editáveis, timeline determinística `render(t)`.

**Mídia e áudio são sintéticos, gerados por código nesta etapa** (declarado;
não é foto/vídeo real nem gravação de terceiros). Fontes Montserrat/Fraunces/
Caveat variáveis sob SIL OFL 1.1 (arquivos já no workspace, biblioteca MPB).

## Reprodução exata (a partir desta pasta)

Pré-requisitos já presentes na VM (nada instalar/baixar): Python 3.12 com
Pillow+NumPy, FFmpeg/ffprobe, gcc, HarfBuzz+FreeType (pkg-config).

```bash
cd ~/workspace/motor-validacao/etapa-3
gcc -O2 -o codigo/glyphid_var codigo/glyphid_var.c $(pkg-config --cflags --libs harfbuzz freetype2) -lm
python3 codigo/gerar_audio.py      # audio/trilha.wav + dados/audio.json
python3 codigo/detectar_onsets.py  # config/eventos.json (editável) + dados/onsets.json
python3 codigo/render.py           # video/etapa3_vertical_slice.mp4 + frames-chave + métricas
python3 codigo/verificar.py        # reprodutibilidade/seek/repouso/clipping/efeitos/ffprobe
```

Frame isolado (seek): `python3 codigo/cena.py 5.0 /tmp/frame.png`

Override manual de sincronia: editar `t` em `config/eventos.json` e re-renderizar.
Efeitos: ligar/desligar e ajustar em `config/cena.json` (sombra, displacement,
grão-blend, vinheta — independentes).

## Estrutura

- `PLANO-ETAPA-3.md` — plano escrito antes de codificar
- `RELATORIO-VERTICAL-SLICE.md` — resultados, métricas, tabela requisito→evidência
- `codigo/` — `glyphid_var.c` (helper HB+FT), `cena.py` (`render(t)`),
  `gerar_audio.py`, `detectar_onsets.py`, `render.py`, `verificar.py`
- `config/` — `eventos.json` (editável), `cena.json` (efeitos)
- `dados/` — shaping, onsets, manifest de hashes dos frames
- `metricas/` — render, verificação, ffprobe, framemd5
- `frames/` — frames-chave PNG · `video/` — MP4 final · `audio/` — WAV
- `logs/` — logs de execução · `SHA256SUMS.txt` — hashes de tudo

## Publicação no GitHub — binários pendentes (nota de 2026-12-13)

Esta pasta é publicada em texto em `etapa-3-validacao-pratica/` no
repositório `polanhero-glitch/motor-videos-musicais-relatorios`. Os binários
**não** sobem pelo conector textual (sem Base64): MP4
`video/etapa3_vertical_slice.mp4` (5.474.610 bytes, SHA-256
`8b1a9be102a27e66742b64979dd2672cc86a037e36f3e1ed78e2c3b0fceb248b`), frames-chave PNG em `frames/`, `audio/trilha.wav` e o helper
compilado `codigo/glyphid_var` ficam locais, inventariados em
`SHA256SUMS.txt`. A rota prevista para MP4/frames é Actions Artifact
(transferência a executar, ainda sem URL pública do MP4); a proposta de
workflow está em `WORKFLOW-ARTIFACT-ETAPA-3.proposta.yml` — é só proposta
documentada, não promessa de execução, e não foi criada em
`.github/workflows/` pelo conector.
