# M089 — Coldplay, “Music Of The Spheres” (capa animada) — sair da capa e voltar à capa

**Status: ANALISADA_COMPLETA**.

## Identificação e acesso
- Obra: capa animada quadrada de 15 s — o sistema planetário da capa gira em órbitas desenhadas, a câmera mergulha e orbita pelo sistema e retorna exatamente à composição inicial, fechando o loop. Textos verticais nas bordas (“MUSIC of the SPHERES”, “COLDPLAY”) permanecem fixos como moldura da capa.
- Fonte direta: https://archive.org/details/coldplay-music-of-the-spheres — arquivo oferecido pelo archive.org (“ColdplayMusicOfTheSpheres.mp4”, 2.100.561 bytes, confere com os metadados) baixado em 2026-12-13. Item adicionado em 2023-02-06; criador declarado “Coldplay”, mas o upload é de terceiro — não se presume peça oficial só pelo campo de criador, e a data da obra não é declarada nos metadados principais.
- **Status de acesso: LOCAL_COMPLETO** (obra integral, 15,0 s). Data de consulta: 2026-12-13.
- Licença/origem: metadados sem licença declarada; arte de capa é material de terceiro protegido — análise interna apenas, não redistribuída; evidências só folhas reduzidas. Download oferecido não é licença de reutilização.
- Arquivo: 960×960 (quadrado), 30 fps, H.264, 450 frames, SHA-256 `c1a15a42e537279074a7765c911a38f139c91dd55cfc8bb6b66d98e68d7a42d1`. **Sem áudio** (envelope zerado, silêncio 100%): é capa animada muda, feita para acompanhar a faixa na plataforma.

## Método
Mesmo pipeline dos Lotes 1–5 (adaptação do piloto M001): todos os **450 frames** decodificados e medidos (decode integral em escala reduzida, aspecto preservado), contato 1 fps + 2 densas inspecionadas visualmente com timestamps, envelope/onsets de áudio medidos sem escuta, passagem integral em velocidade normal no Chrome/Xvfb com áudio `muted` e log. Sem áudio na cópia: envelope/onsets não se aplicam (registrados como zerados). Observação separada de medição e de hipótese; sincronismo fino corte×batida não é alegado (sem escuta) — apenas co-ocorrência medida entre onsets e grupos de mudança. Inventário integral no workspace de validação; aqui vão CSV resumido, métricas, envelope e nota. Inventário computacional de todos os frames ≠ inspeção visual humana de cada frame.

## Registro da passagem integral
Passagem integral muted no Chrome sobre Xvfb (display virtual, sem escuta): início 2026-12-13T20:09:16.504Z, fim 2026-12-13T20:09:41.709Z, duração 15.00 s, posição final 15.00 s, `ended`=true, 25 amostras a ~1/s com rate 1,0, eventos: play@0.0s, playing@0.0s, pause@15.0s, ended@15.0s. Sem seek, sem pausa intermediária. Capturas da janela em `evidencias/M089/capturas-passagem-integral-M089.jpg`; log completo em `log-reproducao-integral-M089.json`. O tempo de parede (25 s) excedeu a duração sob contenção de CPU de outros agentes na mesma VM; a posição final e o evento `ended` confirmam a reprodução integral sem seek, mas não se alega fluidez de exibição em tempo real.

## Inventário temporal (observado/medido)
- Diff mediano 2,79/255, p90 5,06, máximo 18,95; 1 único “corte candidato” (7,6 s, limiar 18,59) que na verdade é o planeta grande passando em frente à câmera — não há corte algum, é um plano-sequência orbital. Só 3 grupos a diff ≥ 10. Luma médio 38,7 (fundo escuro azul), saturação média 51,7%. Blocos de 5 s quase idênticos em agitação (2,6–3,0): movimento de câmera constante, sem clímax de edição.

### Blocos (observado nas folhas 1 fps e densas, com timestamps)
1. **0–2 s — a capa, reconhecível.** Composição frontal do sistema: sol amarelo central, órbitas circulares desenhadas, planetas coloridos, textos verticais nas bordas. Gancho de reconhecimento instantâneo para quem conhece o álbum; para quem não conhece, um diagrama bonito que já se move.
2. **2–7 s — mergulho.** A câmera inclina e entra no sistema: as órbitas viram elipses, os planetas ganham parallax, o sol sai do centro (densa 0–8 s). A capa vira espaço navegável sem trocar de elemento.
3. **7–9,5 s — o planeta atravessa.** Um planeta grande magenta/azul passa colado à câmera e ocupa o quadro (7,3–8 s), funcionando como wipe natural; atrás dele, o sistema reaparece de outro ângulo, com um plano azul atravessando o fundo (9,3 s).
4. **9,5–15 s — retorno à capa.** A câmera gira de volta, as órbitas se re-circularizam e aos 14–14,7 s a composição é de novo a inicial — loop perfeito, sem corte visível (densa 7–15 s).

## Técnica/visual
- **Gancho 1–3 s (observado)**: a própria capa em movimento; nenhum título novo, nenhuma promessa — reconhecimento + movimento orbital contínuo.
- **Sistema reproduzível**: um diagrama/capa em camadas (órbitas desenhadas + corpos) com câmera orbital que sai da frontalidade e retorna a ela. Custo qualitativo: **baixo/médio** — em 2D, é parallax de camadas com elipses; o custo está em desenhar a capa-sistema, não no movimento. No motor: capa animada gerada da mesma arte do single, com trajetória de câmera fechada.
- **Tipografia integrada**: textos verticais fixos nas bordas durante todo o mergulho — a moldura da capa nunca some, lembrando que é uma capa, não um clipe.
- **Arco**: capa → espaço → travessia → capa. O loop é a forma.

## Leitura humanizada
Sensação: a capa respirando — o disco ganha um sistema solar de bolso. Momento memorável: o planeta que passa colado à câmera aos 7,5 s e apaga o mundo por um instante. O que a música ganha: presença visual contínua em plataforma de streaming sem virar videoclipe; a identidade do álbum se move sem se desfazer. Autoral: peça de design de álbum (autoria exata não declarada no item — registrar a incerteza). Por que merece espaço entre 300: é o modelo mínimo de capa animada — um diagrama, uma câmera, um loop — diretamente aplicável a singles de MPB no motor.

## Transferência (sem copiar)
Princípio: [PRINCIPIO-M089](../../PRINCIPIOS-CRIATIVOS/PRINCIPIO-M089-sair-da-capa-e-voltar-a-capa.md). Style: [STYLE-M089](../../BIBLIOTECA-DE-ESTILOS/STYLE-M089-capa-que-respira-em-orbita.md). Técnica: [TECH-M089](../../BIBLIOTECA-DE-TECNICAS/TECH-M089-camera-orbital-que-fecha-o-loop.md). Ideia original derivada: capa animada quadrada/vertical gerada pelo motor a partir da arte do single — elementos da capa em camadas orbitam, a câmera mergulha, um elemento grande atravessa como wipe e a composição retorna à capa exata para loop perfeito, com @/título fixos nas bordas. Sem usar arte, planetas ou textos da obra analisada.

## Veredito
**ANALISADA_COMPLETA**: obra integral da fonte que oferece download, inventário completo medido, contato 1 fps + 2 densas inspecionadas, cards e princípio produzidos. Limitações: autoria oficial e data da obra não confirmadas (upload de terceiro, criador declarado apenas); cópia muda — nenhuma relação com faixa específica é alegada; licença não declarada — arte de terceiro protegida, uso interno.
