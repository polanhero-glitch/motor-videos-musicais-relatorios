# Auditoria de viabilidade — referências existentes para validação de precisão

Data: 15/12/2026. Autorização: Angelo, “Vocês fazem, depois eu avalio se está ok” — preparação documental, sem contratar/gastar/processar novos áudios. Instrução: [INSTRUCAO-MUSE-VALIDACAO-PRECISAO-REFERENCIAS-EXISTENTES-CEGA-FASE-PREPARATORIA.md](INSTRUCAO-MUSE-VALIDACAO-PRECISAO-REFERENCIAS-EXISTENTES-CEGA-FASE-PREPARATORIA.md) (commit `fc924d9`).

## Veredito honesto

**Não existe hoje nenhum conjunto cego elegível.** Todas as referências temporais humanas existentes já foram vistas por Muse/ChatGPT e usadas para corrigir, escolher ou aprovar o método. Esconder a tabela agora não cria cegamento retroativo. O que existe é evidência de desenvolvimento e aprovação perceptiva em três vozes — útil e real, mas não é medição independente de precisão.

## Inventário e exposição

| ID | Item | Tipo de evidência | Eventos | Exposição / uso | Independência |
|---|---|---|---|---|---|
| REF-01 | “Chove Chuva” 26,2–51,2 s, 4 tempos ditados por Angelo | Referência humana parcial (palavra, início/fim) | 4 de 23 palavras | Vistos, publicados, usados para corrigir Método A, calibrar CTC/continuidade e julgar v2 | Desenvolvimento contaminado; nunca teste cego |
| REF-02 | Método A faster-whisper, 23 palavras | Saída automática | 23 palavras; sílabas proporcionais derivadas | Comparado à REF-01; erro exposto | Não é referência; é objeto medido |
| REF-03 | Segundo “chove chuva” por padrão + waveform | Inferência de curadoria | 2 palavras | Rejeitado por Angelo; depois corroborado por CTC | Inferência; nunca ground truth |
| REF-04 | CTC + ataque + continuidade (v2), mesmo trecho | Saída assistida + curadoria | 23 palavras | Ajustado com feedback de Angelo; “MUITO bom” | Desenvolvimento; avaliação perceptiva |
| REF-05 | Segundo trecho 51,2–76,2 s | Saída do método + julgamento perceptivo | 45 ocorrências após correção da repetição | Erro “a flor” diagnosticado e corrigido; “muito bom” | Desenvolvimento; sem tempos humanos |
| REF-06 | Chico Buarque, “Construção” | Saída + julgamento perceptivo | 25 ocorrências + guardas | Erro “único” corrigido; “perfeito” | Perceptivo; sem referência temporal |
| REF-07 | Gal Costa, “Eternamente” | Saída automática, zero flags/manual | 19 ocorrências | “Ficou ótimo, está aprovado o método” | Perceptivo; sem referência temporal |
| REF-08 | Método B ChatGPT | `NOT_PRODUCED` | 0 | Limitação perceptiva declarada | Inexistente; sem concordância A×B |
| REF-09 | Concordância mix×stem, score CTC, onsets, F0/RMS | Concordância entre vistas do mesmo áudio | vários | Usados em travas e diagnóstico | Não substitui referência humana |

Licenças/escopos: Jorge Ben autorizado por Angelo para teste pessoal não comercial, com única publicação autorizada do recorte de 25 s para o Método B; Chico/Gal autorizados por ele para teste local pessoal, sem publicar áudio/vídeo. Nenhum escopo novo é presumido aqui.

## Respostas às perguntas da instrução

1. **Conjunto nunca visto?** Não. REF-01 é a única referência temporal humana e foi amplamente usada.
2. **Subconjunto não exposto isolável?** Não sem fabricar: os demais eventos não têm marcação humana; ausência de rótulo não é conjunto cego.
3. **Erro de palavra calculável?** Só retrospectivo e descritivo nos 4 eventos de REF-01 (ver [relatório retrospectivo](RELATORIO-RETROSPECTIVO-ERROS-REFERENCIA-HUMANA-PARCIAL.md)). **Sílaba cantada: não** — só há divisão proporcional e agrupamento ortográfico, nenhum dos dois é anotação acústica.
4. **Uso permitido:** REF-01–REF-07 para desenvolvimento, demonstração e análise de falhas. Nenhum para avaliação independente.
5. **Métricas inválidas aqui:** percentis inferenciais com N=4, precisão geral, erro de sílaba proporcional, concordância mix×stem como acurácia, score/confiança como erro temporal, aprovação perceptiva convertida em milissegundos.
6. **O que falta:** referência humana nova, independente e congelada antes da execução, com custodiante separado — desenho em [protocolo prospectivo](PROTOCOLO-PROSPECTIVO-VALIDACAO-CEGA-PRECISAO-SINCRONISMO.md). Menor caminho sem contratação: Angelo ou pessoa de confiança marca tempos de um trecho novo sem mostrar à Muse, congela (hash), Muse executa o método congelado, só então compara. Limitação: se Angelo marcar, ele é proprietário e avaliador perceptivo histórico; o cegamento é parcial e deve ser declarado.

## Conclusão

Preparação concluída sem custo, sem novo áudio processado e sem métrica fabricada. Precisão independente segue **não demonstrada**; método segue aprovado perceptivamente por Angelo em três vozes, com regra pré-edit obrigatória. REQ-SIN-06/G1/G2/G3 pendentes. Parado para Angelo avaliar.
