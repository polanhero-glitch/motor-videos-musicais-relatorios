# Inventário técnico local e ficha de prontidão de assets — R8-A (15/12/2026)

## Ferramentas já existentes (nada instalado ou baixado)

| Item | Versão / origem | Uso na fatia |
|---|---|---|
| Python | 3.12.3 (sistema) | pipeline de render quadro a quadro |
| Pillow | 10.2.0 | tipografia e composição raster |
| NumPy | 1.26.4 | gradientes, grão, áudio sintético |
| FFmpeg | 8.1.2 | encode H.264/AAC, inspeção |
| Noto Sans Black | fonte do sistema, SHA-256 `1d26f3b7…f054` | palavra protagonista |
| Noto Serif Italic | fonte do sistema, SHA-256 `bc25600a…e1b0` | palavras de apoio |
| Etapa 3 / Experimento 2 | código e evidências locais anteriores | referência de fatia vertical e shaping; não reexecutados aqui |

Limitações declaradas: sem OpenCV no Python do sistema; HarfBuzz validado no
Experimento 2 não foi reaplicado nesta fatia (texto latino simples, shaping
pelo Pillow); sem GPU; RAM total ~8 GB. Nenhuma limitação eliminou
funcionalidade do escopo sintético.

## Assets musicais: nenhum liberado para o piloto novo

Auditoria: as autorizações anteriores de Angelo foram pontuais (testes de
sincronia com gravações/trechos específicos, uso pessoal, sem redistribuição)
e **não cobrem** uma nova produção R8-B. Nenhuma gravação foi aberta,
reproduzida, extraída ou processada nesta fase.

## Ficha do asset necessário para a R8-B (aguarda autorização específica)

- Obra e gravação/edição exatas: a escolher por Angelo (música e trecho de
  12–18 s dentro da edit pretendida).
- Fonte de acesso lícita e arquivo local identificado, com SHA-256 registrado
  no manifesto M antes de qualquer processamento.
- Base de autorização: uso privado/local, sem publicação nem distribuição;
  aprovação de sincronismo não concede direitos.
- Letra cantada conferida por ocorrência, incluindo repetições e
  palavras-guarda do recorte.
- Sequência obrigatória: manifesto congelado → preflight → teste de
  sincronismo com áudio para Angelo aprovar → só então prévia diagnóstica e,
  após `SYNC_APPROVED` no manifesto exato e gates de direitos/visuais,
  `FINAL_EDIT_RENDER` privado.
