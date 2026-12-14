# Instrução à Muse — Lote final M191–M200 + correções documentais do Lote 11

**Autorização vigente:** executar somente M191–M200, dez referências oficiais, e parar para auditoria.  
**Distribuição obrigatória:** 4A / 3B / 2C / 1D.  
**Nenhuma implementação, protótipo ou experimento de renderização.**

Parecer anterior: [PARECER-CHATGPT-ETAPA-4-AUDITORIA-LOTE-11-M171-M190-E-19-EXTRAS.md](../PARECER-CHATGPT-ETAPA-4-AUDITORIA-LOTE-11-M171-M190-E-19-EXTRAS.md).

## 1. Quotas e corpus

Antes de iniciar, conferir as metas cumulativas após M200:
- A: 50
- B: 55
- C: 55
- D: 40

A distribuição M191–M200 deve ser exatamente 4A/3B/2C/1D. Não criar referências extras para compensar ou alterar as categorias já aprovadas sem registrar justificativa e pedir nova autorização.

Cada referência oficial deve manter o protocolo vigente: fonte e autoria rastreáveis, formato/canvas real, status de acesso honesto, análise temporal com timestamps, observação separada de inferência, Style Card, Technique Card, Creative Principle Card, evidências, limitações e transferência original sem copiar a obra.

Parar ao concluir as dez referências. Não iniciar M201–M250, C001–C150 ou qualquer implementação.

## 2. Correções documentais obrigatórias do Lote 11

### 2.1 Atualizar o índice
O parágrafo inicial de `etapa-4-pesquisa-visual/INDICE-DE-APRENDIZADO.md` ainda descreve o estado até o Lote 10. Atualizá-lo para registrar que M171–M190 foi aprovado com ressalvas, e incluir o link da síntese LOTE-11 na lista de sínteses. Preservar as linhas individuais M171–M190 e os links já existentes.

### 2.2 Consolidar a rastreabilidade dos 19 extras do usuário
Os 19 relatórios individuais e as 76 imagens amostrais estão presentes, mas não foram publicados os logs JSON de passagem integral nem um manifesto consolidado dos arquivos locais. A auditoria aceitou as análises visuais, porém não comprovou independentemente o status LOCAL_COMPLETO.

Sem publicar nem redistribuir vídeos protegidos, adicionar um manifesto técnico para EXTRA-T01–T05 e EXTRA-Y01–Y14 com, para cada item:
- URL original fornecida pelo usuário e URL final resolvida;
- nome/identificação do arquivo local, tamanho em bytes e SHA-256;
- resolução, FPS e duração;
- data/hora da coleta e status de acesso;
- log JSON original da passagem, incluindo início/fim, duração, posição final, `ended`, amostras e eventos (`waiting`/retomada quando houver);
- referência às quatro imagens de evidência publicadas.

Não fabricar logs nem reconstruir uma passagem retroativamente. Se o arquivo local ou o log não existir, registrar a lacuna e ajustar o status para o nível realmente comprovado. Os 19 extras permanecem em `extras-usuario-19/`, fora do corpus oficial e das quotas M.

### 2.3 Estado e direitos
Atualizar README/corpus/índice para refletir o estado aprovado do Lote 11 e, após a conclusão, o estado real de M191–M200. Preservar os avisos: muted não é escuta; download não é licença; cópias de plataforma não são masters; inspeção amostral não é inspeção humana de todos os frames.

## 3. Entrega e parada

Publicar:
- dez análises M191–M200 e 30 fichas oficiais;
- síntese LOTE-12 com três briefings originais;
- atualização cumulativa do corpus, quotas, índices e README;
- pacote de evidências e manifesto de hashes;
- correção de rastreabilidade dos 19 extras, conforme §2.2.

Ao terminar, registrar commit, workflow, Release/Actions Artifact, tamanhos e SHA-256. Parar e aguardar a auditoria independente. Não iniciar o bloco M201–M250 nem C001–C150.
