# Relatório retrospectivo — erros contra a referência humana parcial (N=4, desenvolvimento)

Data: 15/12/2026. Fonte única: números já publicados, sem áudio e sem novo processamento. Referência: 4 tempos ditados por Angelo em “Chove Chuva” (clipe 26,2–51,2 s), com margem declarada de ±0,15 s — ele avisou que pode ter errado por milissegundos. **Dados conhecidos e usados para corrigir o método: não é teste cego, não extrapolar.**

Erro assinado = método − referência. Positivo = método atrasado.

## Método A (faster-whisper) × Angelo

| Palavra | Angelo | Método A | Erro início | Erro fim |
|---|---|---|---|---|
| Chove | 2,2–3,3 | 3,940–4,840 | +1,740 s | +1,540 s |
| Chuva | 3,5–5,6 | 4,840–5,740 | +1,340 s | +0,140 s |
| Chove | 6,0–6,5 | 6,100–6,480 | +0,100 s | −0,020 s |
| Sem | 6,5–6,9 | 6,480–6,920 | −0,020 s | +0,020 s |

Descritivo N=4: erro absoluto médio de início 0,800 s e de fim 0,430 s, dominados pelas duas primeiras palavras. Sem percentis inferenciais, sem intervalo de confiança, sem generalização.

## CTC com letra conhecida × Angelo (Fase 2, antes do refino v2)

| Palavra | Erro início | Erro fim |
|---|---|---|
| Chove | +0,22 s | +0,08 s |
| Chuva | +0,16 s | −1,26 s (fim prolongado encerrado cedo) |
| Chove | −0,04 s | −0,22 s |
| Sem | +0,02 s | −0,12 s |

Leitura: início melhorou de ordem de grandeza; fim de vogal prolongada falhava no CTC sozinho e passou a ser tratado por continuidade vozeada na v2, julgada “MUITO bom” por Angelo — julgamento perceptivo, não novo erro medido contra referência independente.

## O que não foi calculado, de propósito

- Erro do segundo “chove chuva” inferido por padrão + waveform: inferência não é ground truth.
- Erro em Chico Buarque e Gal Costa: sem timestamps humanos independentes documentados.
- Erro de sílaba: divisões proporcionais e agrupamentos ortográficos não são anotação acústica.
- Precisão geral do método: N=4, um recorte, uma voz, referência contaminada por desenvolvimento.

Conclusão: os números provam o tamanho do erro original e a melhora de ordem de grandeza no início, neste recorte. Não provam precisão geral. Ver [auditoria de viabilidade](AUDITORIA-VIABILIDADE-REFERENCIAS-EXISTENTES-VALIDACAO-PRECISAO.md).
