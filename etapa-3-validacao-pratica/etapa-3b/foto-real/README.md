# Etapa 3B — foto real (frente 2)

Cena curta (5 s, 1080×1920, 30 fps) com fotografia real licenciada
(violão Di Giorgio, PJ/Wikimedia Commons, CC BY-SA 3.0 — ver
`ORIGEM-E-LICENCA.md`), recorte real por máscara (GrabCut/OpenCV),
texto em segundo plano atrás do recorte e em primeiro plano sobre a
foto, reutilizando o pipeline tipográfico HarfBuzz+FreeType da Etapa 3.
Relatório: `RELATORIO-FOTO-REAL.md`. Nada publicado no GitHub nesta
frente — o coordenador publica (atenção ao share-alike da foto).

## Reprodução (a partir desta pasta)

```bash
cd ~/workspace/motor-validacao/etapa-3b/foto-real
# 1) recorte (venv do projeto MPB: opencv-python-headless + Pillow)
~/workspace/tools/mpb-tools/venv/bin/python codigo/recorte.py
# 2) MP4 + frames antes/mascara/depois + metricas (Python do sistema,
#    importa ../../etapa-3/codigo/cena.py e o helper glyphid_var de la)
python3 codigo/render.py
# frame isolado (seek):
python3 codigo/cena_foto.py 4.6 /tmp/frame.png
```

A foto original já está em `assets/` com hash registrado; para baixar
de novo, usar a URL de `ORIGEM-E-LICENCA.md` e conferir o SHA-256.
