# Fechamento do segundo teste de transferência de sincronia — REQ-SIN-06

Data do julgamento: 2026-12-15 06:26 (America/Sao_Paulo). Registro documental; nenhum áudio ou vídeo publicado neste repositório, nada baixado, nenhum novo teste executado para este fechamento.

## Resultado

Angelo ouviu o vídeo diagnóstico corrigido do segundo trecho e julgou, literalmente:

> “Ficou muito bom”

É evidência perceptiva qualitativa, intra-gravação e não cega, de que o método transferiu para um trecho novo da mesma gravação depois da correção da causa raiz abaixo. Não é validação geral, não aprova REQ-SIN-06 nem G1/G2/G3, e não prova sincronia perfeita em outras músicas, vozes ou estilos.

## Desenho do teste

- Trecho novo, sem sobreposição com o primeiro teste (26,2–51,2 s): **51,2–76,2 s** da mesma gravação autorizada de “Chove Chuva” (Jorge Ben), recorte de 25,0 s, uso privado de diagnóstico.
- Método congelado antes da execução: âncora CTC com letra conhecida, refino de ataque consonantal por fluxo espectral/RMS no stem existente, fim de vogal prolongada por continuidade vozeada limitada pela próxima articulação, automático preservado e curadoria separada.
- Só arquivos e ferramentas locais já existentes; sem downloads, instalações, novo stem, outra gravação ou gasto com anotadores, conforme a instrução publicada no commit `c6f242185c7e184db7d4635f4c40986c06b59ddb`.

## Primeira versão: começo perfeito, quebra em “a flor”

Angelo avaliou a primeira versão do segundo teste assim: o começo estava perfeito e começou a ficar errado em “a flor”, com o erro depois de 10,90 s do clipe.

## Causa raiz

Não foi deriva de relógio, palavra trocada nem regra de exibição. **A letra de entrada do alinhamento forçado omitiu a repetição cantada.** A letra do projeto traz “Por favor, chuva ruim / Não molhe mais o meu amor assim” duas vezes; a entrada tinha uma só (34 palavras). Como o alinhamento forçado é obrigado a encaixar toda a sequência, ele esticou a única ocorrência sobre as duas repetições cantadas: na mixagem, “flor” foi para 11,96 s (score −7,2), “por” 13,72 s, “favor” 14,38 s, “chuva” 16,24–18,80 s — deriva de cerca de 1,3 s a partir de “a flor”, exatamente onde Angelo apontou, reconvergindo em “molhe” 20,62 s.

Os sinais do erro já existiam e foram ignorados por falta de trava de sanidade: o stem já mostrava os tempos certos (“flor” 10,66 s, “por” 11,16 s, “favor” 11,38 s, “chuva” 11,86 s, “não” 13,72 s) e a transcrição greedy das duas fontes já continha a frase repetida.

## Correção do método, para não ocorrer mais

1. **Letra expandida com todas as repetições cantadas** (45 palavras), conferida contra a letra do projeto e contra o greedy CTC antes de alinhar.
2. **Trava pré-render de sanidade:** divergência de início mixagem × stem maior que 0,30 s, ou score médio menor que −5 nas duas fontes (palavra com mais de uma letra), marca o resultado como inconclusivo e impede renderizar silenciosamente. No teste errado, “flor/por/favor/chuva” divergiam de 0,9 a 4,4 s entre fontes — a trava teria barrado a entrega.
3. **Refino de ataque fricativo limitado:** no máximo 0,20 s para trás, nunca antes de 0,10 s após o início da palavra anterior, rejeitando pico de fluxo colado na borda esquerda da janela (antes, “flor” era puxado para dentro de “como a”).

## Resultado corrigido

Começo inalterado (era perfeito). A partir de “a flor” (tempos relativos ao clipe): a 10,50–10,61 · flor 10,66–11,22 · por 11,18–11,42 · favor 11,38–11,98 · chuva 11,84–12,23 · ruim 12,30–12,96 · não 13,72–13,99 · molhe 13,94–14,43 · mais 14,38–15,19 · o 15,14–15,35 · meu 15,30–15,64 · amor 15,60–15,94 · assim 16,00–16,83 · por 18,18–18,47 · favor 18,42–18,96 · chuva 18,92–19,38 · ruim 19,56–20,32 · não 20,34–20,66 · molhe 20,62–21,36 · mais 21,32–22,33 · o 22,28–22,49 · meu 22,44–22,80 · amor 22,78–23,20 · assim 23,18–24,22.

Mixagem e stem passaram a concordar em até 0,08 s em todas as palavras após “flor”; o score do caminho na mixagem melhorou de −633,8 para −455,6. A trava ainda sinaliza “de” no início do clipe (o stem o coloca em 0,02 s por causa do “parar” prolongado do trecho anterior; mantido o tempo da mixagem, 1,36 s) — conflito preservado, não escondido.

Vídeo diagnóstico corrigido (privado, não publicado): `e4nh_transferencia2_corrigido.mp4`, vertical 720×1280, 30 fps, 25,0 s, SHA-256 `d17ca78c3b114e3df1c729307e113ab39730006bcf50b30c3fb05aff770ad351`. Primeira versão do segundo teste: SHA-256 `a0c009f975033c6364d8e13d86c2de6c0c164b49dc96f0394400a31b18aa6731`. Tempos corrigidos (45 palavras): SHA-256 `9ce1461886cfda7e3553a218b6e1d712a884313e0540168073802b7d3f324f5b`. Nota de causa/correção: SHA-256 `77a2fb355e6de2bd1bfa907328afe15ec726d69f84c1697b2b6e08f6cb5a2fd6`. Arquivos locais em `~/workspace/motor-validacao/sin06-transferencia2-correcao/`.

## Lição permanente para o motor

A letra do alinhamento forçado deve incluir **todas** as repetições cantadas, conferida contra a letra do projeto e contra a transcrição greedy antes de alinhar; e nenhuma entrega sai sem a trava de sanidade mixagem × stem/score. Letra incompleta não gera erro local: gera deriva silenciosa a partir do ponto da omissão, que só o ouvido percebeu.

## Limites honestos

- Um segundo trecho da mesma gravação, avaliador não cego e sem referência temporal independente: evidência de transferência intra-gravação, não validação geral.
- Sílabas ainda não são medidas foneticamente; inícios de fricativa mantêm incerteza de cerca de 50–100 ms.
- O método segue sendo evidência automática com curadoria e ouvido humano, não pipeline 100% automático demonstrado.
- REQ-SIN-06 e G1/G2/G3 continuam pendentes; tolerâncias e validação humana maior seguem sem decisão de execução.

## Próximo passo proposto

Revisão independente deste fechamento. Depois dela, decidir entre (a) validar em outra música/voz já local, com o mesmo desenho e a trava nova, ou (b) desenhar a validação humana independente/cega prevista na Fase 3C. Nenhum novo teste, vídeo ou implementação sem nova decisão.
