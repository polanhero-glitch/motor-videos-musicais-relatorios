# E4-NH — Método A executado: “Chove Chuva” (Jorge Ben)

**Data:** 2026-12-14 (America/Sao_Paulo)  
**Autorização registrada:** Angelo autorizou baixar/usar a música por ser projeto pessoal dele, não comercial; cancelou a alternativa da frase original; se ficar muito errado depois do primeiro teste, ele entra para ajudar. Áudio usado só internamente, **não publicado neste repositório nem redistribuído**.

## Gravação e trecho
- Fonte já presente no projeto MPB: “Jorge Ben - Chove Chuva (Áudio Oficial)”, canal Jorge Ben Jor, vídeo `Ubol9NyLWZc`, duração 186,53 s.
- Arquivo local da faixa (WAV) SHA-256 `fdeecf7999b7fb8cc6b0e4d8b0572b2660027958e63c2d834b4483810786bfa6`.
- Trecho do teste: 26,2–51,2 s da faixa (25,0 s), clipe local WAV SHA-256 `e97f6b13876c9d59e5d1c91bbee18dfaba426c4232ed658100310fe38af07c9e`; MP3 para anexo ao Método B SHA-256 `2fdc86fddb67434b04e9e11704d21a157d9dba095c796ad3e65d05b19585295d`. Tempos abaixo são relativos ao clipe (somar 26,2 s para tempo na faixa).

## Método A
faster-whisper 1.2.1, modelo medium já em cache (nada instalado), CPU int8, idioma pt, word_timestamps, beam 5. Sílabas derivadas por regra PT-BR proporcional à duração da palavra — derivação declarada, não escuta. Incerteza: ±0,15 s em palavra confiante, ±0,30 s em baixa probabilidade, ±0,40 s em palavra longa suspeita; sílaba com ±0,05 s adicional. Referência de IA, nunca humana; não aprova G1.

## Marcações de palavra (23)

| id | palavra | início s | fim s | confiança |
|---|---|---|---|---|
| E4NH-A-W001 | chove | 3.940 | 4.840 | 0.61 |
| E4NH-A-W002 | chuva | 4.840 | 5.740 | 0.98 |
| E4NH-A-W003 | chove | 6.100 | 6.480 | 0.88 |
| E4NH-A-W004 | sem | 6.480 | 6.920 | 0.98 |
| E4NH-A-W005 | parar | 6.920 | 8.000 | 1.0 |
| E4NH-A-W006 | chove | 11.080 | 11.980 | 0.57 |
| E4NH-A-W007 | chuva | 11.980 | 12.880 | 1.0 |
| E4NH-A-W008 | chove | 13.300 | 13.660 | 0.99 |
| E4NH-A-W009 | sem | 13.660 | 14.120 | 1.0 |
| E4NH-A-W010 | parar | 14.120 | 15.000 | 1.0 |
| E4NH-A-W011 | pois | 15.580 | 16.540 | 0.98 |
| E4NH-A-W012 | eu | 16.540 | 16.880 | 0.93 |
| E4NH-A-W013 | vou | 16.880 | 17.100 | 0.99 |
| E4NH-A-W014 | fazer | 17.100 | 17.540 | 1.0 |
| E4NH-A-W015 | uma | 17.540 | 18.000 | 0.99 |
| E4NH-A-W016 | prece | 18.000 | 19.220 | 0.97 |
| E4NH-A-W017 | pra | 19.220 | 19.660 | 0.65 |
| E4NH-A-W018 | deus | 19.660 | 20.480 | 0.99 |
| E4NH-A-W019 | nosso | 20.780 | 21.080 | 0.82 |
| E4NH-A-W020 | senhor | 21.080 | 22.320 | 0.91 |
| E4NH-A-W021 | pra | 22.320 | 24.100 | 0.87 |
| E4NH-A-W022 | chuva | 24.100 | 24.820 | 0.99 |
| E4NH-A-W023 | parar | 24.820 | 24.980 | 0.99 |

Marcações completas com sílabas e intervalos: [METODO-A-MARCACOES-E4-NH.md](METODO-A-MARCACOES-E4-NH.md). Hash do JSON local de marcações: `efab6c3c67e104ae6c295e340b3945c8bbd29532b77d98fd32bf5a936b82cad3`.

## Limitações honestas
- Último segmento (“Pra chuva parar”, 22,32–24,98 s no clipe) tem palavra inicial longa suspeita; incerteza ampliada e dúvida registrada.
- Sílabas são derivação proporcional, não medição acústica por sílaba.
- Método B ainda pendente: ChatGPT deve analisar o mesmo clipe sem ver estes valores.

**Parada:** aguardando Método B independente e conferência de Angelo no vídeo/folha locais.
