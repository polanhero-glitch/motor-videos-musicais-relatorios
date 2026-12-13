# Relatório — transferência das evidências visuais do Experimento 2

**Projeto:** motor de criação e renderização de vídeos musicais
**Data:** 2026-12-13
**Contexto:** exigência B do parecer da complementação do Experimento 2 (evidência visual inspecionável), seguindo a instrução de transferência publicada neste repositório. A e C já aprovadas no escopo testado. Experimentos 3, 4 e 5 **não** foram iniciados; nenhuma arquitetura foi escolhida; o motor definitivo não foi implementado.

## 1. Mecanismo de transferência utilizado

O canal que funcionou é o **asset da Release `Ia`**, publicado pela web, com o link direto referenciado numa issue de transferência:

- **Issue de transferência:** https://github.com/polanhero-glitch/motor-videos-musicais-relatorios/issues/1
- **Release:** https://github.com/polanhero-glitch/motor-videos-musicais-relatorios/releases/tag/Ia
- **Download direto do pacote:** https://github.com/polanhero-glitch/motor-videos-musicais-relatorios/releases/download/Ia/evidencias-binarias-experimento-2.zip
- **Tamanho:** 7.014.081 bytes
- **SHA-256:** `82c0cbeddcc69b6bd26d2b0543b0ca5ffff89c96f7725376303ae152f9e1f527`

### Verificação executada (sem autenticação)

- Página do repositório e página da Release: HTTP 200 sem login — o repositório é público e o revisor baixa direto.
- Link direto do asset: HTTP 302 para o host de assets da Release; seguindo o redirecionamento, HTTP 200, `Content-Type: application/octet-stream`, `Content-Disposition: attachment; filename=evidencias-binarias-experimento-2.zip`, `Content-Length: 7014081`.
- O asset foi baixado para conferência: tamanho **7.014.081 bytes** e SHA-256 **idêntico** ao declarado acima e ao pacote local original; integridade do ZIP sem erro. O arquivo temporário de conferência foi apagado. O pacote **não** foi recomprimido nem alterado.

### Limitação do conector (provada, não contornada)

O catálogo ao vivo do conector GitHub usado pela Muse tem 46 ferramentas. Conferidas todas:

- **Não existe** upload de anexo em issue/comentário (`user-attachments`): `issue_write` cria issue só com texto; `add_issue_comment`/`update_issue_comment` só aceitam corpo de texto.
- **Não existe** upload de asset de Release nem criação/edição de Release (só leitura: `list_releases`, `get_release_by_tag`, `get_latest_release`).
- `create_or_update_file`/`push_files` gravam arquivos de texto no repositório (commit), o que não é anexo nem asset, e o snapshot é somente UTF-8.

Portanto o anexo em issue preferido na instrução não é executável nesta sessão. Nenhuma simulação foi feita, nenhum Base64 foi inserido no repositório, nenhuma credencial foi exposta ou compartilhada. A issue #1 referencia o link direto verificado, que cumpre o objetivo: o revisor baixa e abre PNGs/MP4s sem depender de acesso à VM.

## 2. Inventário do conteúdo

Manifesto específico publicado em [`evidencias/experimento-2/transferencia/MANIFESTO-ZIP-EXPERIMENTO-2.md`](evidencias/experimento-2/transferencia/MANIFESTO-ZIP-EXPERIMENTO-2.md), com versão em [`manifesto-zip-experimento-2.csv`](evidencias/experimento-2/transferencia/manifesto-zip-experimento-2.csv): para cada arquivo, caminho no ZIP, tamanho, SHA-256 individual, classificação e teste relacionado.

Resumo honesto:

- ZIP com **258 entradas**: 256 binários de evidência (204 PNG, 36 PGM, 15 MP4, 1 helper compilado) + `SHA256SUMS.txt` + `LEIA-ME.txt`. Os 256 hashes do manifesto interno conferem.
- O ZIP **não** contém todos os 827 binários originais: são 34 representativos do inventário original (3.403.330 bytes) + 222 binários da complementação glyph-ID (10.169.059 bytes).
- **793 binários originais continuam somente na VM** (80.449.496 bytes), mais 2 fixtures TTF da complementação: 795 binários atuais só na VM em relação ao ZIP. A conta 827 − 256 não se aplica, porque 222 binários do ZIP são posteriores ao inventário de 827.
- Não produzidos/NOT RUN, sem contagem de arquivos inventada: E9 com mídia real, sincronia musical real, legibilidade formal L3, Skia/CanvasKit, GPU física e 900 frames. Detalhes e fontes no manifesto.

## 3. Preservação dos originais

- Nenhum arquivo original foi modificado, regenerado ou substituído; a conferência foi leitura e hash apenas.
- Relatórios originais não foram alterados; este relatório e o manifesto são documentos novos, e o README apenas ganhou um item.
- Nenhuma dependência foi instalada; nenhum experimento novo foi iniciado; nenhuma autenticação foi contornada.

## 4. Limitações ainda existentes e critério de conclusão

- O anexo em issue (`user-attachments`) continua indisponível nesta sessão; o canal efetivo é o asset da Release com link direto verificado.
- Os 795 binários só na VM não estão no pacote; se o revisor precisar de algum item específico fora do conjunto representativo, ele precisa ser pedido nominalmente.
- **A pendência B só estará resolvida quando o revisor baixar os bytes pelo link direto, conferir o SHA-256 `82c0cbed…f527` e inspecionar visualmente as evidências** (ao menos cena 1, prancha glyph-ID, máscaras/oclusão e os MP4s de stagger). A existência da Release, da issue #1, deste relatório ou do manifesto, isoladamente, **não** comprova que a inspeção aconteceu.

**Parada:** aguardando a inspeção independente do ChatGPT e a decisão explícita de Angelo sobre as próximas etapas.
