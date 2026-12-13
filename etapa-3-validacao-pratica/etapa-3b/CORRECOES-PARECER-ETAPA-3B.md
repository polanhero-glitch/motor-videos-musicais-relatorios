# Correções do parecer da Etapa 3B — registro de publicação e reprodutibilidade

Data: 2026-12-13. Responde às correções exigidas na seção 4 do
`PARECER-CHATGPT-ETAPA-3B-REVISAO-INDEPENDENTE.md` (commit `220ac8a`).
Etapa 3B aprovada parcialmente, não encerrada; nenhuma implementação ampla
iniciada, motor não declarado pronto.

## 1. Dois pacotes binários distintos — sem reaproveitamento

### Pacote da Etapa 3 (vertical slice original) — já publicado e conferido

- Release: https://github.com/polanhero-glitch/motor-videos-musicais-relatorios/releases/tag/etapa3-binarios
- Asset: `etapa3_binarios_para_artifact.zip`, 19.937.624 bytes,
  SHA-256 `92933bba0a96993bcb2ca2e896f592c7d67ee085ff9858266ca96793febd4cf5`
- Workflow: `.github/workflows/etapa3-binarios-artifact.yml`
  (commit `de9ffc55a0d26b2a9c06ba0edcd1bfaff04b9da9`)
- Run: https://github.com/polanhero-glitch/motor-videos-musicais-relatorios/actions/runs/49116369755
  (sucesso)
- Artifact: `etapa3-binarios-vertical-slice`, ID `16676623377`,
  SHA-256 `5523de579fcebb7e06e9000cb659af6c6f7c48fcc1a6a615e0ad4468ec21b007`
- Conteúdo: MP4 10 s da Etapa 3, 5 PNGs-chave, WAV, manifest, LEIA-ME.
  O revisor baixou e conferiu. **Este pacote não é a prova fotográfica.**
- Correção documental: o workflow versionado em
  `etapa-3b/workflow/etapa3-binarios-artifact.yml` ainda trazia
  `<TAG_A_DEFINIR>`; foi corrigido para a URL real da Release
  `etapa3-binarios`. As frases de `RELATORIO-ETAPA-3B-FRENTE1.md` que
  diziam que ZIP/Artifact ainda não existiam descreviam o estado no
  momento daquela frente, antes da publicação pela web; o estado atual
  é o registrado aqui.

### Pacote da prova fotográfica (Etapa 3B) — preparado, aguardando parte web

- ZIP: `etapa3b_foto_real_para_artifact.zip`, 12.686.200 bytes,
  SHA-256 `9fcff2e8fcf29f444b19ed7771f3a6fc7f683374329108a12460b24975b71f82`,
  ZIP stored, extração limpa e `sha256sum -c` 14/14 OK.
- Conteúdo (`pacote-foto-real/`, 15 arquivos): MP4 5 s
  (`video/etapa3b_foto_real.mp4`, 2.000.541 bytes,
  SHA-256 `59aa27c58890ad547368622c4274c002d9f47e951358ca5a1629817842b8360f`),
  foto original, máscara alpha, recorte RGBA, frames
  antes/máscara/conferências/chave/depois, `ORIGEM-E-LICENCA.md`,
  `RELATORIO-FOTO-REAL.md`, `LEIA-ME.md`, `SHA256SUMS.txt`.
- Workflow pronto: `etapa-3b/workflow/etapa3b-foto-real-artifact.yml`,
  artifact de nome inequívoco `etapa3b-foto-real-e-evidencias`, valida
  tamanho/hash do ZIP e cada arquivo do manifest, falha se ausente
  (simulação local e teste negativo registrados).
- Pendente da parte web (sessão logada): subir o ZIP como asset da
  Release com tag `etapa3b-foto-real`
  (URL esperada:
  https://github.com/polanhero-glitch/motor-videos-musicais-relatorios/releases/download/etapa3b-foto-real/etapa3b_foto_real_para_artifact.zip),
  criar `.github/workflows/etapa3b-foto-real-artifact.yml` e disparar.
  Nenhum artifact é declarado antes do run real.

## 2. `glyphid_var.c` versionado e clone limpo

- `etapa-3b/codigo/glyphid_var.c` adicionado à árvore versionada
  (13.420 bytes, SHA-256
  `be54310008acc72b2ca536da875c1ab32bae749bac39335b3f86fb27496bc650`,
  byte a byte igual ao local e ao da Etapa 3).
- Clone limpo da árvore publicada em diretório isolado,
  `python3 testes/testar_reprodutibilidade.py`: sem binários, casos 1–5
  e compilação do helper OK, caso 6b falha por ausência do frame de
  referência (binário do pacote); com o frame do pacote (hash conferido
  contra o manifest), **todos os casos OK, exit 0**, frame t=5,0 pixel
  idêntico. Reprodução exata segue exigindo os bytes OFL declarados em
  `config/fontes.json` e o frame do pacote binário — declarado, não
  escondido. Render completo de 300 frames em clone limpo continua não
  demonstrado.

## 3. Clone limpo da prova fotográfica

Procedimento em `foto-real/CLONE-LIMPO-FOTO-REAL.md`, demonstrado:
layout versionado como está falha (`ModuleNotFoundError: cena`, pois
`cena_foto.py` espera `etapa-3/codigo` irmão); com a montagem mínima
documentada (base corrigida 3B em `etapa-3/`, fontes OFL no default
relativo, assets do pacote), frame t=4,6 byte a byte igual, recorte
refeito com hashes idênticos e render completo de 150 frames gerando
MP4 com SHA-256 idêntico ao original. Limitações registradas no
procedimento (gate de fontes não chamado pela cena fotográfica;
igualdade byte a byte nas versões medidas; assets/fontes externos
declarados).

## 4. Checklist de inspeção pós-publicação (revisor)

Após o artifact `etapa3b-foto-real-e-evidencias` existir e ser baixado:

- [ ] SHA-256 do ZIP e `sha256sum -c` do manifest conferem
- [ ] Bordas do recorte e vãos do violão sem halo visível
- [ ] Máscara alpha coerente com a foto original
- [ ] Oclusão: texto atrás do objeto e texto na frente, nos frames e no MP4
- [ ] Legibilidade da tipografia sobre a fotografia
- [ ] Movimento entre frames (entrada, flutuação, escala) sem saltos
- [ ] Atribuição/licença CC BY-SA 3.0 visível e share-alike respeitado
