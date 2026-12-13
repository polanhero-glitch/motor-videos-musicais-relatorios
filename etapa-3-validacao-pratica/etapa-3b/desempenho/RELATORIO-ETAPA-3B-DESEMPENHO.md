# Etapa 3B — Frente 3: perfil de desempenho + layout de fonte variável

Cena da Etapa 3 sem alteração (`etapa-3/codigo/cena.py`), 10 s, 1080×1920,
300 frames. **Sem amostragem**: perfil e otimização rodaram os 300 frames
completos, 3 reps por modo, processo novo por rep, ordem
base1, otimizado1, otimizado2, base2, base3, otimizado3. Valores abaixo são
**medianas entre reps** (a rep base1 sofreu contenção da VM compartilhada —
596 ms/frame com todos os passes inflados, inclusive os não tocados pela
otimização; o dado bruto foi mantido, não apagado). Base2/base3 concordam
(417/416 ms/frame, contra 409,6 ms/frame e 2,44 fps do render original).

Instrumentação por monkey-patch (`scripts/perfil.py`), tempos **exclusivos**
hierárquicos por passe; o resíduo é o código inline de `render_frame`.
Encode pelo mesmo pipe FFmpeg do render original (libx264 medium, crf 18).

## 1. Tempo por passe (ms/frame, mediana de 3 reps × 300 frames)

| Passe | Base | % do frame | Otimizado | Δ |
|---|---:|---:|---:|---:|
| Textura sintética (arco + herói) | 186,4 | 44,7% | 190,0 | +3,6 (ruído) |
| Resíduo inline (fundo, grão, vinheta, quantização, anel/contorno) | 88,9 | 21,3% | 92,3 | +3,4 (ruído) |
| Blend `compor_sobre` (+ sombra-blend 1,7) | 79,9 | 19,1% | 76,6 | −3,3 |
| Blur (sombra raio 22, anel raio 3, contorno raio 2) | 33,6 | 8,0% | 16,3 | **−17,3** |
| Máscaras (arco 15,1 + texto 1,7) | 16,9 | 4,0% | 2,3 | **−14,6** |
| Sombra: preparo excl. blur | 4,9 | 1,2% | 0,7 | **−4,2** |
| Raster glyph (bitmaps, incl. spawn do helper nos misses) | 4,0 | 1,0% | 3,9 | −0,1 |
| Displacement | 3,2 | 0,8% | 3,1 | −0,0 |
| Shaping (6 runs, 1× no setup: 19,1 ms total; amortizado) | 0,06 | ~0% | 0,06 | 0 |
| **Total render/frame** | **417,3** | 100% | **386,8** | **−30,5 (−7,3%)** |
| Encode: bloqueio de escrita no pipe/frame (+ espera final 1,36 s) | 7,2 | — | 7,2 | 0 |
| Wall render+encode (300 frames) | 130,9 s (2,40 fps render) | — | 121,8 s (2,59 fps) | −9,2 s (−7,0%) |

Detalhes da base: textura 561 chamadas/300 frames (254 Mpx); blend
2.438 chamadas (905 Mpx); blur 1.122 chamadas (561×raio22, 299×raio3,
262×raio2); raster 1.017 chamadas a `bitmaps()`, das quais 165 com miss,
1.822 bitmaps rasterizados no total — o cache de bitmaps já existente
absorve o resto. Shaping é irrelevante no custo (1× por run); raster
também (~1%), mesmo pagando spawn de processo em cada miss.

**Gargalo: a textura sintética procedural** (44,7%), seguida do trabalho
de quadro/crop cheio em float32 — resíduo inline + blend somam ~40%.
Microbenchmark isolado do resíduo (`dados/microbench_inline.json`,
declarado: cache quente, sem contenção): grão overlay 32,6 ms, quantização
12,4 ms, vinheta 10,1 ms, mistura de fundo 3,2 ms, aritmética do anel
2,2 ms (soma 60,5 dos 88,9 ms; o restante é conversão/aritmética de
contorno, cores e Python, não repartido in-situ). Textura isolada:
arco (828×834) 157,8 ms + herói (837×229) 40,6 ms, coerente com o in-situ.
Blur isolado: sombra do arco 14,2 ms, anel raio3 10,5 ms, sombra do herói
5,2 ms, contorno raio2 2,9 ms (soma ≈ 33 ms do in-situ).

Encode não é gargalo neste regime: o x264 roda em paralelo e só bloqueia
o pipe 7,2 ms/frame + 1,36 s de espera final. Isto mede bloqueio/espera,
**não** o custo de CPU isolado do encoder; se o render acelerar muito, o
encode pode virar o limite e precisará de medição própria.

## 2. Otimização testada: cache de máscaras/sombras repetidas

Cache LRU com teto de bytes, sem tocar na cena: (a) máscara do arco em
`revela==1` (estática após a entrada); (b) máscaras de texto em repouso de
entrada (p=1 para todos os glifos; chave inclui as coords, cobrindo wght
quantizado repetido); (c) sombra+blur por identidade da máscara.
Arrays cacheados tratados como somente leitura.

- **Ganho medido**: −30,5 ms/frame (−7,3%), 2,40 → 2,59 fps de render,
  wall −9,2 s. Soma dos passes-alvo: blur −17,3, máscara do arco −13,4,
  preparo de sombra −4,2, máscara de texto −1,2 ms/frame.
- **Cache**: arco 265 hits/1 miss; texto 725 hits/66 misses; sombra
  470 hits/91 misses/56 evictions. Retido ao fim: ~81 MB (sombra ~50 MB
  no teto, texto 28,7 MB, arco 2,8 MB) — custo de memória declarado.
- **Diff visual: zero.** SHA-256 dos 300 frames-fonte idênticos entre
  base, otimizado e o manifest da Etapa 3, em todas as reps; o MP4 final
  é bit a bit o mesmo nas 6 reps e igual ao original
  (`8b1a9be1…`, 5.474.610 bytes). Logo, 0 pixels diferentes.
- Próximo alvo óbvio (não testado aqui, sem ganho prometido): cache da
  camada do anel (blur raio3 ≈ 10,5 ms/frame) e do contorno; e atacar a
  textura (cache de grades/componentes estáticos) e a fusão
  grão+vinheta+quantização de quadro cheio.

## 3. Layout congelado × relayout controlado (fonte variável)

Runs animados da cena: herói Fraunces 258 (ref wght=650, demais eixos
fixos) e frase Montserrat 64 em 2 linhas (ref wght=600). Pesos = mínimo/
meio/máximo do eixo wght (100/500/900). Congelado = origens do shaping de
referência (o que a cena faz); relayout = re-shape do run completo no peso
testado, recentrado, mesma baseline. Métricas sobre os bitmaps reais por
glyph ID: overlap de tinta entre pares (px equivalentes = Σ min(a,b)/255),
gap horizontal de tinta entre adjacentes, largura de avanço, margem mínima
ao quadro. Glyph IDs não mudaram em nenhum peso; no peso de referência os
dois modos são idênticos (sanidade). Pranchas em `evidencias/layout_*.png`,
dados completos em `dados/layout.{json,csv}`.

| Run | wght | Avanço cong.→relayout (px) | Gap mín. cong.→rel. | Gap mediano cong.→rel. | Overlap tinta cong.→rel. (px eq.) | Margem mín. cong.→rel. |
|---|---:|---:|---:|---:|---:|---:|
| herói | 100 | 833,1 → 717,1 | 24 → 9 | 27,0 → 10,0 | 0 → 0 | 131 → 188 |
| herói | 500 | 833,1 → 799,9 | 11 → 6 | 13,0 → 7,5 | 0 → 0 | 128 → 145 |
| herói | 900 | 833,1 → 883,4 | −7 → 3 | −2,0 → 4,5 | **10,31 (1 par r\|a; 22 px >0, 10 px >127)** → 0 | 122 → 101 |
| frase1 | 100 | 877,9 → 830,2 | 5 → 4 | 11,0 → 9,0 | 0 → 0 | 106 → 128 |
| frase1 | 500 | 877,9 → 864,4 | 2 → 2 | 7,5 → 7,5 | 0 → 0 | 104 → 110 |
| frase1 | 900 | 877,9 → 926,1 | −3 → −1 | 1,0 → 4,0 | **4,18 (5 pares)** → 0 | 100 → 78 |
| frase2 | 100 | 862,8 → 816,3 | 3 → −1 | 12,0 → 10,0 | 0 → 0 | 112 → 136 |
| frase2 | 500 | 862,8 → 850,1 | 0 → −1 | 8,0 → 8,0 | 0 → 0 | 111 → 118 |
| frase2 | 900 | 862,8 → 907,9 | −5 → −2 | 2,0 → 4,0 | **4,68 (3 pares)** → 0 | 107 → 87 |

Gap de bbox negativo sem overlap de tinta (frase em relayout) é forma
diagonal/kerning, não colisão. Gap mínimo entre palavras: no congelado
encolhe com o peso (frase1: 26 → 23 → 17 px de wght100 a 900); no
relayout fica estável (22 → 22 → 21 px). Nenhum modo estoura o quadro
(margem mínima 78 px). O preço do relayout é movimento: origens deslocam
em média até 32,2 px (máx. 58,0 px) no herói wght100 e 13,4/24,4 px na
frase1 wght900 em relação ao congelado — reflow visível se animado.

**Na faixa realmente animada na cena** (herói 420→880, frase 350→820), o
congelado é quase limpo: herói wght880 tem 1 par com overlap fraco
(1,47 px eq., 15 px >0, **0 px >127**); frase wght820 tem 0 (frase1) e
0,18 px eq. (frase2, par f|é); nos mínimos, overlap zero e gaps folgados.
Conclusão medida: layout congelado é seguro **nesta faixa e nestes
textos/fontes/tamanhos**; no extremo do eixo (900) a colisão de tinta é
pequena mas real, e o relayout a elimina ao custo de largura variável
(herói: 717→883 px ao longo do eixo) e origens móveis. Isto mede
colisão/espaçamento — não é teste de legibilidade humana, e não se
generaliza para outras fontes, textos ou tamanhos sem repetir a medição.

## 4. Ressalva de sincronia (declaração, sem novo teste)

O onset usado na Etapa 3 é **sintético e controlado** (áudio gerado por
código, verdade de construção conhecida): valida o caminho
detecção→evento→animação neste teste, **não** é validação musical geral
nem de sílaba vocal. Nenhum teste de áudio novo foi feito nesta frente.

## 5. Limites

- VM compartilhada: tempos absolutos variam (rep base1 = outlier de
  contenção, mantido nos dados); medianas de 3 reps e concordância
  base2/base3 com o render original sustentam as conclusões relativas.
- O perfil é **desta cena**: a textura é procedural sintética; com
  foto/vídeo real o gargalo muda. Grão/vinheta de quadro cheio são
  escolhas desta cena, não custo inevitável do motor.
- Overhead da instrumentação não isolado; a base instrumentada
  (417 ms/frame) ficou a ~2% do render original sem instrumentação
  (409,6 ms), dentro do ruído entre reps.
- Cache testado retém ~81 MB e pressupõe máscaras/sombras repetidas;
  cena com tudo mudando a cada frame não ganha (e não perde imagem:
  miss = caminho original).
- Encode medido como bloqueio+espera, não como CPU isolada do x264.

## Arquivos

- `scripts/perfil.py` — perfil por passe + otimização (modos base/otimizado)
- `scripts/teste_layout.py` — congelado × relayout + pranchas
- `scripts/microbench_inline.py` — repartição do resíduo inline
- `scripts/agregar.py` — medianas, ganho, igualdade de hashes → `dados/resumo.json`
- `dados/perfil_{base,otimizado}_rep{1,2,3}.{json,csv,log}` — bruto por frame
- `dados/layout.{json,csv}`, `dados/microbench_inline.json`, `dados/resumo.json`
- `evidencias/layout_{heroi,frase}_congelado_vs_relayout.png`
