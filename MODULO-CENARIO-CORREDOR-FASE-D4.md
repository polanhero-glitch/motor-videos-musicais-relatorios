# Módulo reutilizável — cenário elogiado da V3 (recurso, não padrão)

Julgamento de Angelo sobre a V3 (2026-12-15): “bem melhor que antes, gostei
bastante também do cenário. Isso será recursos, não padrão, entendeu??”

Ou seja: o cenário da prova 3 da D3 (corredor de arcos de pedra com arandelas
quentes, névoa, poeira e palavra em latão diante do sol âmbar) fica guardado
como **um recurso entre vários** da biblioteca do motor. Não é a identidade
visual padrão, não deve aparecer em tudo e não substitui o estudo de outros
estilos (Fase D4).

## Componentes do módulo (código-fonte: `scenes_d3.py`, cena 3, local)
| Componente | Como é feito | Parâmetros-chave |
|---|---|---|
| Corredor de arcos | 7 pórticos (2 pilares + verga) recuando, pedra procedural | espaçamento 2,35; largura 2,25; altura 5,2 |
| Arandelas | esfera emissiva âmbar + luz pontual quente, alternando lados | emissão 6; luz 150; altura 3,5 |
| Palavra-monumento | texto extrudado em latão escovado (metal 1,0, rugosidade 0,24) | extrusão 0,30; bisel 0,04 |
| Sol âmbar | disco emissivo atrás da palavra | raio 2,3; emissão 0,7 |
| Piso reflexivo | plano metálico escuro com reflexo de tela (SSR) | metal 0,75; rugosidade 0,16 |
| Atmosfera | volume de névoa + 240 partículas de poeira emissivas | densidade 0,006 |
| Câmera | travessia pelo corredor com foco puxando para a palavra | lente 30; f/3,2; foco 20→8,2 |

## Variações previstas (sem virar padrão)
- Trocar pedra por outro material (concreto, madeira, gelo) e arandela por
  outra fonte de luz pontual (vela, neon, janela).
- Trocar latão/sol âmbar por outra dupla material+contraluz (cromo/lua,
  cerâmica/aurora) mantendo a estrutura de travessia.
- Usar só um componente isolado (ex.: névoa+poeira, ou piso reflexivo) em
  outro cenário, sem o corredor.
- Inverter o movimento: câmera recuando, palavra se afastando; ou palavra
  atravessando os arcos em vez da câmera.

## Regra de uso
Usar quando a música/cena pedir solenidade, passagem, revelação. Não usar
como abertura automática de todo edit. Cada uso deve variar material, luz ou
movimento para não virar assinatura repetida.
