# Registro de decisões em aberto — Angelo

Companheiro de [ESPECIFICACAO-INTEGRADA-V1.md](ESPECIFICACAO-INTEGRADA-V1.md). Só decisões reais do proprietário; nenhuma decisão técnica escondida aqui, nenhuma decisão de produto escondida como técnica nos outros documentos.

## D-01 · Orçamento de tempo de prévia e render final — DECIDIDA
- **Decisão de Angelo (2026-12-14, registrada no repositório em 2026-12-15 UTC):** tempo de espera do render não é problema — “pode demorar o tempo que for de render, eu espero”; “não faça nada correndo, pode demorar, mas quero perfeito”. Não estabelecer teto de tempo para prévia/render nem reprovar gate apenas porque o processamento demora.
- **Consequência:** qualidade, liberdade criativa e conclusão confiável têm prioridade sobre velocidade. Não amputar efeitos/capacidades para reduzir tempo.
- **Ainda medir e reportar:** duração total, ms/frame, throughput, memória, disco temporário, cache, falhas, retomada, exportação e estabilidade. Esses dados dimensionam o ambiente e revelam falhas; não constituem um orçamento de velocidade.
- **Limite da decisão:** demora é aceitável; travamento, falha, corrupção, perda de determinismo, consumo não recuperável ou incapacidade de concluir o render não são dispensados.

## D-02 · Limiar de legibilidade formal L3
- **Impacto:** define quando texto protagonista reprova por ilegível em tamanho real no celular; afeta REQ-TIP-09 e cenas-padrão.
- **Alternativas:** (a) régua por tamanho/contraste/tempo de repouso medida em celular; (b) julgamento humano estruturado com rubrica, sem número único; (c) híbrido: piso numérico + veto humano.
- **Recomendação:** (c) — número sozinho não captura direção de arte, julgamento sozinho não é reproduzível.
- **Custo de adiar:** legibilidade segue avaliada caso a caso; nenhum requisito de legibilidade pode ser declarado aprovado.

## D-03 · Limiares eliminatórios de sincronismo (E4)
- **Impacto:** erro máximo aceitável de palavra/sílaba e custo de correção tolerável definem aprovação do G1.
- **Alternativas:** definir antes do E4 com exemplos ouvidos; ou medir primeiro e decidir com os números na mesa.
- **Recomendação:** medir primeiro em piloto curto do E4 e decidir com evidência audível, registrando o limiar antes da rodada completa — evita número chutado e evita aprovar depois do fato sem critério.
- **Custo de adiar:** E4 completo não pode emitir veredito, só medidas.

## D-04 · Política de flash além da régua WCAG 2.3.1
- **Impacto:** a especificação adota WCAG 2.3.1 (e ITU-R BT.1702 para definição de flash) como régua de produto; Angelo pode querer regra mais estrita para os próprios edits.
- **Alternativas:** (a) só a régua adotada, com bloqueio e relatório; (b) régua + proibição interna de strobe sustentado mesmo abaixo do limiar; (c) aviso sem bloqueio.
- **Recomendação:** (a) com bloqueio de aprovação, exceção só registrada por Angelo caso a caso. Não recomendo (c): segurança não deveria depender de lembrar de olhar o relatório.
- **Custo de adiar:** vale (a) como escrito na v1.

## D-05 · GPU e ambiente além da VM
- **Impacto:** só entra se E3/E5 demonstrarem necessidade concreta; envolve custo e onde o motor roda na produção.
- **Alternativas:** manter VM com pré-render/cache; máquina com GPU local; GPU sob demanda externa.
- **Recomendação:** decidir só com medidas de E3/E5 e comparação de custo/capacidade preservada; nenhuma compra agora.
- **Custo de adiar:** nenhum até os experimentos; decidir antes seria chute.

## D-06 · Autorizar E3 e E4 (e depois E5)
- **Impacto:** são os próximos trabalhos reais; cada um exige autorização própria, assets autorizados e protocolo com limiares registrados.
- **Alternativas:** E3 e E4 em paralelo; um de cada vez; pausar após a especificação.
- **Recomendação:** E4 primeiro ou em paralelo — sincronia de sílaba é a maior lacuna e o maior risco do produto; E3 tem mais evidência parcial a favor.
- **Custo de adiar:** projeto fica na planta; nenhum gate avança.

## Decisões já tomadas e não reabertas nesta v1
Saída inicial 1080×1920/30 fps · tempo de espera de render sem teto eliminatório (D-01) · liberdade criativa acima de velocidade · sem teto de template/preset · motor de materiais existentes, não gerador de imagens · @tchelo.mp4 dentro da cena nos edits MPB · sem pulso automático de câmera na batida · corpora M/V encerrados sem ampliação · arquitetura só após G3.
