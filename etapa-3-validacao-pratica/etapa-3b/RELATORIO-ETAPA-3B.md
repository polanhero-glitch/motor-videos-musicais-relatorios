# Relatório — Etapa 3B

Data: 2026-12-13. Escopo: as três entregas do parecer da Etapa 3
(`PARECER-CHATGPT-ETAPA-3-REVISAO-INDEPENDENTE.md`). Não é motor pronto,
não congela arquitetura, não é produção longa.

## 1. Publicação verificável e reprodutibilidade

- Pacote binário da Etapa 3 montado byte a byte: MP4 + 5 PNGs-chave + WAV
  (19.932.228 bytes de binários; MP4 5.474.610 bytes,
  SHA-256 `8b1a9be1…ceb248b`), com `SHA256SUMS.txt` e LEIA-ME que distingue
  manifest local, publicado e do pacote. ZIP stored (sem recomprimir
  internos): 19.937.624 bytes,
  SHA-256 `92933bba0a96993bcb2ca2e896f592c7d67ee085ff9858266ca96793febd4cf5`,
  conferido por CRC, extração limpa e `sha256sum -c`.
- Caminhos absolutos resolvidos: fontes como assets externos declarados em
  `config/fontes.json` (arquivo relativo, bytes, SHA-256, OFL 1.1, origem),
  raiz via `MOTOR_FONTES_RAIZ` ou `fontes/` relativo ao projeto, gate de
  hash antes de qualquer shaping/render com falha explícita. Nenhum
  `/home/hatch` em código+config. Diff exato em
  `PATCH-REPRODUTIBILIDADE.diff`; README de clone limpo na raiz desta pasta.
- Teste de reprodutibilidade: 8/8 OK (positivo por env, positivo por default
  relativo em clone limpo, negativos de hash/ausente/tamanho, helper
  compilado no clone, frame t=5,0 pixel-idêntico ao publicado).
- Workflow de Artifact pronto em `workflow/` (baixa o ZIP de origem pública,
  confere tamanho/SHA-256 exatos, exige os 9 arquivos, publica com
  `compression-level: 0`), faltando só a URL real do asset e a criação do
  arquivo em `.github/workflows/` pela interface web — o conector não tem
  permissão de workflows (403 provado no Experimento 2). **Artifact ainda
  não publicado; nenhum run inventado.** Detalhes em
  `RELATORIO-ETAPA-3B-FRENTE1.md`.

## 2. Prova de mídia fotográfica real

- Foto: violão clássico Di Giorgio “Amazonia” sobre fundo branco, sem
  pessoa/rosto. Autor PJ, 2007, Wikimedia Commons
  (https://commons.wikimedia.org/wiki/File:Guitar_1.jpg), licença
  **CC BY-SA 3.0**, crédito no rodapé do vídeo; derivado sob a mesma
  licença. Registro completo em `foto-real/ORIGEM-E-LICENCA.md`.
- Recorte real com OpenCV GrabCut + sementes de cor do fundo conhecido,
  maior componente, remoção localizada da sombra, erosão 1 px e feather.
  Cobertura α>128: 28,74%. Limites: resíduo pálido mínimo sob a base; não
  prova fundo complexo, pessoa, cabelo ou matting fino.
- Cena de 5,0 s, 1080×1920, 30 fps: “VIOLÃO” gigante em segundo plano
  ocluído pelo recorte, foto animada com sombra do alpha, herói “meu
  violão” em Fraunces variável por cluster e frase por palavra em primeiro
  plano, reutilizando o pipeline glyph-ID sem reshaping. Determinismo
  verificado; AAC silencioso declarado. Frames antes/máscara/depois em
  `foto-real/frames/` (binários no pacote de transferência, hashes em
  `foto-real/SHA256SUMS.txt`). Relatório em
  `foto-real/RELATORIO-FOTO-REAL.md`.

## 3. Perfil de desempenho e layout de fonte variável

- Perfil completo: 300 frames, 3 repetições por modo. Gargalo: textura
  sintética procedural, 186,4 ms/frame (44,7%); blend 79,9; blur 33,6;
  máscaras 16,9; raster glyph 4,0; displacement 3,2; shaping 0,06
  amortizado; encode não é gargalo neste regime.
- Otimização de cache (máscara estática do arco, máscaras de texto em
  repouso, sombra+blur): −30,5 ms/frame (−7,3%), 2,40 → 2,59 fps, com
  **diff visual zero** — SHA-256 dos 300 frames idênticos à base e ao
  manifest da Etapa 3, MP4 bit a bit igual.
- Layout congelado × relayout controlado (wght 100/500/900): overlap de
  tinta no congelado só no extremo 900 (herói 10,31 px eq., frase1 4,18,
  frase2 4,68); relayout zera o overlap ao custo de largura variável e
  origens móveis. Na faixa animada da cena o congelado é quase limpo.
  Mede colisão/espaçamento, não legibilidade humana.
- Onset sintético da Etapa 3 permanece teste controlado, não validação
  musical geral nem de sílaba vocal. Detalhes e dados brutos em
  `desempenho/`.

## Limitações e parada

Binários (MP4/PNG/WAV da Etapa 3 e da prova fotográfica) não sobem pelo
canal textual; aguardam a rota Actions Artifact pela interface web para
inspeção independente. Fontes seguem asset externo com bytes exatos.
Desempenho medido nesta VM compartilhada, nesta cena. Parado para revisão
independente; nenhuma próxima etapa iniciada.
