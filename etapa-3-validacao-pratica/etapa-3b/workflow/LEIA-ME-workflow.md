# Workflow do Artifact — o que está pronto e o que depende da parte web

Arquivo: `etapa3-binarios-artifact.yml` (nesta pasta). **Nada foi publicado
no GitHub nesta frente**; o coordenador publica, com aprovação de escrita
de Angelo a cada escrita.

## Já pronto e verificado localmente

- ZIP exato a subir: `etapa3_binarios_para_artifact.zip`
  (`~/workspace/your_files/`), **19.937.624 bytes**, SHA-256
  `92933bba0a96993bcb2ca2e896f592c7d67ee085ff9858266ca96793febd4cf5`,
  ZIP stored (sem compressão interna), extração + `sha256sum -c` do
  manifest do pacote conferidos localmente.
- No YAML já estão os valores reais de tamanho/SHA-256 do ZIP e do MP4
  (5.474.610 bytes,
  `8b1a9be102a27e66742b64979dd2672cc86a037e36f3e1ed78e2c3b0fceb248b`).
- O workflow: falha se a URL ainda for placeholder; baixa da origem
  pública com `curl -fL`; confere tamanho e SHA-256 exatos do ZIP; exige
  os 9 arquivos do pacote (MP4 + 5 PNGs + WAV + manifest + LEIA-ME),
  falhando se algum faltar; roda `sha256sum -c SHA256SUMS.txt`; publica
  `pacote-etapa3/` como Artifact `etapa3-binarios-vertical-slice` com
  `compression-level: 0`, `if-no-files-found: error`, retenção de 30 dias.
- Sintaxe YAML validada localmente (PyYAML) e lógica dos passos de
  conferência exercitada localmente contra o ZIP real (ver relatório da
  frente). O workflow em si **não foi executado** no GitHub.

## Depende da parte web / coordenador (nesta ordem)

1. **Subir o ZIP como asset público** (ex.: Release no repositório
   `polanhero-glitch/motor-videos-musicais-relatorios`), sem regravar o
   arquivo — se os bytes mudarem, tamanho/hash do YAML precisam mudar
   junto, senão o workflow falha (desejado). Registrar a URL pública real.
   A URL precisa baixar sem autenticação (o `curl` do runner não manda
   token); asset de Release em repositório público atende.
2. **Preencher `URL_ZIP`** no YAML com essa URL (único placeholder;
   formato esperado está comentado no arquivo).
3. **Criar `.github/workflows/etapa3-binarios-artifact.yml`** pela
   interface web do GitHub — o conector retornou 403 para criar workflow
   (registrado na proposta da Etapa 3), então esta etapa não é
   automatizável pelo canal atual.
4. **Disparar** o workflow (`workflow_dispatch`) e conferir o log:
   tamanho/hash do ZIP, os 9 arquivos com tamanhos, `sha256sum -c` OK.
5. **Revisor baixa o Artifact** antes de expirar (30 dias) e confere os
   hashes; passado o prazo, a origem durável continua sendo o asset
   público do passo 1, e o workflow pode ser redisparado para gerar um
   Artifact novo a partir dele.
