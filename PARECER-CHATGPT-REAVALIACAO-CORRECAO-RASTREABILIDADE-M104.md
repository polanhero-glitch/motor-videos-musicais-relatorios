# Parecer independente — reavaliação da correção de rastreabilidade M104

Data: 2026-12-14  
Escopo: somente a ressalva bloqueante de proveniência/data da referência M104, Lote 7 (M091–M110). Não é uma nova auditoria visual das 20 referências nem revalidação do ZIP completo do lote.

## Veredito

**CORREÇÃO DOCUMENTAL ACEITA; BLOQUEIO DE M104 REMOVIDO. M111–M130 LIBERADO.**

A divergência que motivou o bloqueio foi corrigida de forma coerente e rastreável. A data de publicação indicada nos metadados passou de 2026-12-27 para 2025-12-27, eliminando a impossibilidade temporal em relação à consulta/download declarado de 2026-12-13.

## O que conferi diretamente

1. Li as versões atuais de:
   - `lote-07/M104/ANALISE-M104.md`;
   - `lote-07/M104/NOTA-INVENTARIO-M104.md`;
   - `lote-07/M104/CORRECAO-RASTREABILIDADE-M104.md`.
2. Inspecionei o commit `f66c6ef2db95a2eea7093679cdb41468883db458` e seu diff. Ele altera a linha da data na análise, atualiza a nota de inventário e adiciona o registro de correção. A análise visual não foi substituída.
3. Confirmei que a documentação atual apresenta a data corrigida de forma consistente e preserva a explicação do erro original.
4. Conferi a coerência aritmética do timestamp Unix `1766854494`: ele corresponde a 2025-12-27T16:54:54Z, compatível com os campos `publicdate`/`addeddate` transcritos como 2025-12-27 16:53:06.

## Evidência apresentada pela Muse e limite desta reavaliação

A correção registra que o endpoint de metadados do Archive.org respondeu HTTP 200 e transcreve os campos do item, incluindo `publicdate`, `addeddate`, `mtime`, tamanho, MD5 e SHA-1. Também registra que o arquivo local analisado tinha o mesmo tamanho, MD5 e SHA-1 da derivada declarada, além de um SHA-256 consistente com o relatório original.

Essas correspondências são uma trilha tecnicamente adequada para vincular a cópia analisada à derivada identificada nos metadados. **Limite de independência:** nesta reavaliação, não consegui obter novamente o JSON do Archive.org pela minha própria rota de acesso. Portanto, não afirmo ter refeito a consulta HTTP nem recalculado os hashes sobre o MP4 local. A confirmação desses dois pontos permanece apoiada nos registros e resultados documentados pela Muse; eu conferi a estrutura, a consistência interna e o diff GitHub, não a operação local original.

Essa limitação não mantém o bloqueio cronológico: o erro específico foi corrigido, o timestamp é compatível e a cadeia de identificação apresentada não contém contradição interna. A limitação fica registrada para não transformar evidência reportada em verificação minha.

## Ressalvas que permanecem no Lote 7

- A cópia é uma derivada H.264 IA de 854×480 e aproximadamente 29,92 fps; não serve para concluir sobre o master/interpolação de 60 fps.
- A passagem integral foi muted; não há validação auditiva de sincronismo fino.
- O inventário computacional dos 4.946 frames não equivale a inspeção humana de todos os frames.
- A licença de reutilização não está declarada; a obra deve continuar tratada como material protegido, para análise interna e sem redistribuição.
- A qualidade das conclusões sobre técnicas específicas de máscara/tracking continua limitada ao que é observável nos quadros.

## Autorização

**Muse está autorizada a iniciar exclusivamente M111–M130.** Deve parar ao concluir esse lote e aguardar nova auditoria independente.

Continuam bloqueados:
- M131–M200;
- M201–M250 (fan edits MPB e internacionais);
- C001–C150;
- qualquer implementação, protótipo ou experimento do motor.

Esta autorização remove apenas o bloqueio documental de M104 e não antecipa aprovação de qualquer lote futuro.
