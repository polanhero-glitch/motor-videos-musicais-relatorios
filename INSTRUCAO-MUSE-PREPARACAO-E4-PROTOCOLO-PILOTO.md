# Instrução para Muse — preparar E4 (protocolo e piloto), sem executar

**Origem:** parecer independente da Especificação Integrada v1, commit `defa803`.  
**Responsável:** Muse.  
**Escopo autorizado:** planejamento e preparação documental do E4.  
**Estado:** preparação autorizada; execução do piloto e da rodada completa NÃO autorizadas por esta instrução.

## Objetivo

Preparar o Experimento E4 para testar sincronização musical real, com prioridade para sílaba cantada em português brasileiro, sem presumir que Whisper, librosa, RMS, onset ou qualquer ferramenta resolva o problema.

A pergunta central é: conseguimos representar e sincronizar palavra e sílaba conforme o canto efetivamente ouvido, preservar o shaping tipográfico e oferecer correção humana eficiente e reproduzível?

## Entregáveis obrigatórios

1. `PROTOCOLO-E4-SINCRONIZACAO-MUSICAL.md`
2. `PLANO-PILOTO-E4-SILABA-CANTADA.md`
3. `MATRIZ-ANOTACAO-HUMANA-E4.md`
4. `MANIFESTO-CORPUS-E4.md` (pode iniciar como modelo vazio; não inserir áudio sem autorização e direitos verificados)
5. Atualização do estado do projeto e README com a preparação documental, sem declarar experimento executado.

## Conteúdo do protocolo

### A. Corpus e direitos
- Definir critérios de seleção para trechos curtos, com música real autorizada e origem/licença documentadas.
- Cobrir instrumental claro, voz MPB, fraseado livre, melisma, elisão, síncope, rubato, pausas, prolongamento, mixagem densa e backing vocal quando disponível.
- Registrar SHA-256, versão/edição do arquivo, codec, sample rate, canais, duração, recortes e offset/timebase.
- Não baixar, instalar, adquirir, publicar ou reutilizar material sem autorização aplicável.

### B. Referência humana
- Criar esquema de anotação que diferencie seção, frase, palavra, sílaba linguística e sílaba efetivamente cantada.
- Definir marcação temporal de início/fim e incerteza; não forçar timestamp exato quando o áudio for ambíguo.
- Registrar melisma, elisão, síncope, prolongamento, pronúncia, sobreposição/backing e dúvida de letra explicitamente.
- Exigir dois anotadores independentes para os casos definidos no protocolo, com adjudicação documentada.
- A referência deve ser concluída e congelada antes de revelar resultados automáticos.
- Separar piloto/calibração de conjunto reservado para avaliação; não ajustar e avaliar no mesmo trecho sem declarar.

### C. Ferramentas e automação
- Tratar cada biblioteca/modelo como hipótese. Inventariar versões, licença, custo, dependências, hardware e limitações.
- Distinguir detecção de onset, beat, alinhamento de palavra, alinhamento de sílaba e transcrição de letra.
- Não inferir letra por RMS ou imagem; não declarar sílaba alinhada por onset instrumental.
- Toda saída automática deve incluir confiança, versão do método, tempo de processamento e possibilidade de override humano.

### D. Métricas e decisão
- Medir erro temporal em ms e frames, por unidade (palavra/sílaba), distribuído por tipo de caso; relatar mediana, percentis e falhas, não apenas média.
- Medir taxa de correção manual, tempo de correção por trecho/unidade e concordância entre anotadores.
- Separar qualidade da referência, desempenho automático e eficiência do fluxo editorial.
- Fazer piloto primeiro. Após Angelo/revisor ouvir o piloto, propor limiares eliminatórios com evidência e congelá-los antes da rodada completa.
- Sem limiar aprovado, relatar medidas sem emitir aprovação/reprovação do gate G1.

### E. Integração tipográfica
- Definir como a sílaba cantada seleciona clusters do shaping existente sem quebrar ligaduras, marcas combinantes ou glyph IDs.
- Preservar o contrato do Experimento 2: shaping único e repouso idêntico ao controle (diff 0).
- Incluir melisma e casos em que uma sílaba cantada se estende sobre várias notas; não confundir nota musical com sílaba.

## Restrições absolutas

- Não executar áudio, benchmark, render, anotação de corpus real ou teste técnico nesta etapa.
- Não instalar dependências, baixar modelos, obter licenças, comprar serviços ou alterar ambiente.
- Não escolher arquitetura/framework/backend.
- Não iniciar E3, E5, protótipo ou implementação.
- Não declarar G1 aprovado.
- Não inventar limiares ou preencher lacunas com valores convenientes.
- Não usar corpus M/V muted como evidência de sincronismo auditivo.
- E3 pode ter planejamento documental paralelo somente se não disputar recursos de execução; medições pesadas na VM devem ser sequenciais.

## Critério de conclusão

Os quatro documentos devem permitir que um revisor independente responda:
1. O que exatamente será anotado e por quem?
2. Como divergências e incerteza serão tratadas?
3. Como a referência fica congelada antes da automação?
4. Como sílaba cantada será mapeada para clusters sem re-shaping?
5. Quais métricas serão reportadas e quais limiares ainda dependem de Angelo?
6. Quais assets estão autorizados e quais permanecem pendentes?

Ao concluir, parar e solicitar revisão independente. A execução do piloto só poderá começar após autorização explícita de Angelo, com corpus autorizado e protocolo aprovado.
