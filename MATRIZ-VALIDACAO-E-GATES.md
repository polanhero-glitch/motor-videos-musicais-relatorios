# Matriz de validação e gates — Especificação Integrada v1

Companheira de [ESPECIFICACAO-INTEGRADA-V1.md](ESPECIFICACAO-INTEGRADA-V1.md). E3/E4/E5 são recuperados do plano da Etapa 2 e do plano-mestre, sem inventar conteúdo nem resultado. **Nenhum experimento foi executado nesta etapa; nenhum gate está aprovado.**

## Experimentos

### E3 — Composição, mídia e efeitos
- **Prova:** camadas/z-order/alpha/blend/cor; máscaras e matte; foto/vídeo reais autorizados; efeitos isolados, combinados e estressados com controle e caso negativo; oclusão texto×sujeito; tracking em casos controlados; estratégias direto/pré-render/cache/ROI/downscale com custo e diff medidos; vocabulário aberto (efeito novo entra combinável).
- **Não prova:** sincronia de voz/sílaba, cena longa, arquitetura, qualidade de direção de arte final.
- **Requisitos:** REQ-CORE-02/03/05, REQ-TIP-06/08/09/10, REQ-COM-01..04/06, REQ-EFE-01..03, REQ-MID-01/03, REQ-REN-02/05.
- **Critérios:** correção com zero ocorrência (frame errado silencioso, cache velho, vazamento de máscara, divergência sob mesmo manifesto); limiares numéricos de tempo/qualidade só valem se aprovados antes da execução e registrados no protocolo — nenhum herdado nem inventado aqui.
- **Parada/alternativa:** família que falhar muda de estratégia (pré-render, ROI, preparação, GPU futura), não sai do vocabulário; falha de correção bloqueia a família até causa identificada.

### E4 — Sincronização musical real
- **Prova:** BPM/beat/downbeat, onset, envelope, seções, frase, palavra e sílaba cantada em áudio real autorizado e variado (instrumental claro, MPB com voz, fraseado livre, melisma, mixagem densa, rubato, síncope, pausas), contra anotação humana de referência; erro temporal, confiança, precisão/recall quando aplicável, taxa e tempo de correção manual; mapeamento sílaba→clusters.
- **Não prova:** onset instrumental não aprova sílaba cantada; alinhamento automático não é resultado editorial final; imagem/RMS não provam alinhamento.
- **Requisitos:** REQ-TIP-05, REQ-SIN-01..05.
- **Critérios:** eliminatórios de sincronismo definidos antes da execução com Angelo/revisor (erro máximo aceitável por unidade e custo de correção); sem limiar aprovado, o experimento reporta medidas sem veredito de aprovação.
- **Parada/alternativa:** se automação de sílaba falhar, o requisito se cumpre por anotação/correção humana eficiente medida — automação perfeita nunca foi o critério.

### E5 — Cena representativa e escala
- **Prova:** cena com direção de arte e storyboard prévios, música real autorizada com voz, texto shaped, fonte variável, animação por palavra/sílaba com override, foto/vídeo real autorizado, máscara/recorte, oclusão, efeitos combinados, transições, gancho, @ na cena e exportação 1080×1920/30 fps; durações progressivas (10/30/60 s e maior definida pelo uso) sem extrapolação linear não medida.
- **Não prova:** estabilidade de produção longa além do medido, retenção de plataforma, arquitetura definitiva.
- **Requisitos:** REQ-PROD-03, REQ-CORE-01/03/04/06, REQ-TIP-02/05/09, REQ-COM-05..09, REQ-REN-01/03/04/05.
- **Critérios:** peça julgada como audiovisual (três níveis de qualidade), determinismo, integridade, estabilidade e exportação verificados. Tempo de render é medido e reportado, mas não há teto nem reprovação por demora (decisão D-01 de Angelo); falha, corrupção, travamento ou incapacidade de concluir continuam reprovando.
- **Parada/alternativa:** cena que só funciona como colagem de testes reprova como cena; problema de estabilidade, memória, disco ou conclusão gera investigação e alternativa técnica. Não cortar capacidade apenas para acelerar render.

## Gates — todos pendentes, nenhum aprovado

| Gate | Pergunta | Evidência exigida | Requisitos | Estado |
|---|---|---|---|---|
| G1 Tipografia e sincronização | shaping/rasterização granular confiáveis **e** método musical real editável? | Exp.2 + adendo (já existentes) **e** E4 executado com escuta e anotação | REQ-TIP-01..09, REQ-SIN-01..05 | **pendente** — metade tipográfica demonstrada no escopo, metade musical não |
| G2 Composição e mídia | multicamadas, máscaras, efeitos combinados e mídia real autorizada se sustentam? | E3 executado com tracking demonstrado por rota válida; refutar uma rota isolada não satisfaz REQ-COM-04 nem G2. Se uma rota falhar, testar alternativa; G2 só pode passar com tracking demonstrado ou após alteração formal de REQ-COM-04 por Angelo | REQ-COM-01..06, REQ-EFE-01..04, REQ-MID-01..03 | **pendente** |
| G3 Integração e escala | cena representativa, exportação, determinismo e estabilidade? | E5 + regressão + métricas de recursos/tempo reportadas (sem teto de velocidade) | REQ-CORE-01/04, REQ-REN-01..05 | **pendente** — decisão arquitetural só depois dele |

**Regras dos gates:** critério eliminatório reprovado bloqueia o gate mesmo com média alta; decisão do proprietário não se disfarça de critério técnico; gate aprovado exige evidência + parecer independente + registro — resultado parcial de vertical slice não aprova gate algum.

## Sequência e dependências

E3 e E4 podem correr em paralelo após autorização própria de cada um; E5 depende de resultados mínimos de ambos (tipografia sob efeito e sincronia corrigível). Arquitetura só após G3, com alternativas, riscos residuais e custo — decisão de Angelo. Implementação só após arquitetura aprovada e autorização explícita separada.
