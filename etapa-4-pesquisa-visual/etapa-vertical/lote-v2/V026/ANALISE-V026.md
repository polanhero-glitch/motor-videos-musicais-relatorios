# V026 — samba autoral "Se fosse fácil, qualquer um faria" — @ditisantiago (curta narrativo animado, IA)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — animação narrativa vertical (79,73 s; acima dos 60 s preferidos, abaixo do teto de 90 s). Sem duplicar obra/editor do corpus M001–M250, extras nem V001–V025 (grep em 2026-12-14, sem ocorrências de editor/obra).

## Identificação e acesso
- Obra: samba autoral do refrão "Se fosse fácil, qualquer um faria" (letra legível nas legendas queimadas), creditado na legenda como composição do próprio autor (#samba #compositor). **Editor/uploader: Diti Santiago Rodrigues (@ditisantiago)**. **Confiança de autoria: ALTA para publicação/composição; animação com aparência de IA generativa 3D, sem declaração técnica localizada na legenda baixada — registrado como aparência, não como fato.**
- Fonte direta: https://www.instagram.com/reel/DcWdAQERSa2/ — cópia local baixada sem login em 2026-12-14; publicado em 2026-08-22 (`upload_date 20260822`, ano conferido). **Status: LOCAL_COMPLETO**. Não redistribuído.
- Licença: nenhuma de reutilização demonstrada; download não é licença.
- Arquivo: 1440×2560 (**9:16**), 30 fps, VP9, 2392 frames, SHA-256 `6ea00b7d78a1c6f1aa6dbc8f9bd0549bd9225c5b50441bf5bef36ae25fa102d9`.
- **Vertical (medição):** área ativa altura ≥99% em 79/80 amostras de 1 fps (mediana 100%, mín. 99%), cropdetect `1440:2560:0:0` em 78; ex. 0,5 s ativo 79,3%, 39,5 s 89,3%, 65,5 s 88,2%. **FORTE**: padaria com prateleiras empilhadas, rua de paralelepípedo em perspectiva vertical, foguete-violão ocupando a altura inteira e roda final com tambores na base e fachadas no topo. Não é crop nem letterbox.
- Popularidade observada em 2026-12-14: metadados baixados inconsistentes (3 curtidas/31 comentários) contra resumo público de busca (~4,8 mil curtidas); registrado sem resolver — visualizações não expostas.

## Método — amostragem ampliada
Passagem integral muted velocidade normal (ended=true) + contato 1 fps (80), **4 fps 100%** (319), **8 fps em 3 janelas** (9,4–11,4 s; 29,4–31,4 s; 54,3–56,3 s — 48) e **12 fps** (40,0–41,5 s, 18). **Total: 467 thumbs** (+ capturas e 2 crops). Sem escuta; sincronismo fino não alegado.

## Inventário temporal (observado/medido)
- Diff mediano 4,71, p90 11,42; 6 cortes candidatos (9,93; 18,60; 19,93; 29,90; 40,10; 54,83 s) e 47 grupos diff ≥ 10 — narrativa contínua com transições por luz azul que o limiar subconta. Áudio (medição): RMS mediano 0,148, silêncio 0,0%, 16 onsets.
1. **0–10 s — pão queimado.** Ela segura bandeja de pães carbonizados na padaria, fumaça subindo pela coluna; relógio na base, clientes atrás. Legenda apresenta o refrão.
2. **10–20 s — ele entra.** Rapaz de camisa laranja atravessa a padaria, conversa, aponta; ela de touca atrás do balcão com pães dourados em primeiro plano.
3. **20–30 s — mãos sobre a farinha.** Close dos dois de mãos dadas sobre a mesa enfarinhada, bandeja queimada na base do quadro — o erro vira centro visual.
4. **30–40 s — rua.** Casal caminha de mãos dadas pela rua de paralelepípedo, bandeirinhas e fachadas empilhadas; transição de luz azul em 30 s.
5. **40–50 s — cavaquinho na calçada.** Ele toca sentado, ela escuta; vizinhos nas janelas e portas ao fundo, luz quente de fim de tarde.
6. **50–55 s — foguete-violão.** Objeto fantástico em forma de violão/foguete decola sobre a roda, espiral de luz ocupando a altura; multidão com tambores na base.
7. **55–65 s — o velho do livro.** Senhor de óculos lê em banco sob poste, levanta sorrindo e dança; luz azul o envolve em 64–65 s.
8. **65–79,7 s — festa da rua.** Roda de samba com tambores, ela dança de saia rodada no centro, fachadas e varais fechando o topo; refrão repetido nas legendas.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Entrada dele | 9,0 s ela sozinha, fumaça | 9,93 s corte, ele na padaria | 12 s conversa no balcão |
| Foguete | 49 s cavaquinho na calçada | 50–51 s luz azul, decolagem | 52–54 s espiral sobre a roda |
| Velho dança | 60 s lendo | 62–63 s levanta e dança | 65 s luz azul, rua em festa |

## Refinamento 8/12 fps + crops
8 fps 9,4–11,4 s isola a troca ela→ele na padaria; 29,4–31,4 s mostra a transição de luz azul mãos→rua; 54,3–56,3 s o corte foguete→velho leitor. **12 fps 40,0–41,5 s** detalha a dissolução azul rua→cavaquinho quadro a quadro, sem corte seco. Crops 22,0 s (mãos e bandeja na base) e 62,0 s (velho de pé, rua ao fundo).

## Tracking / composição
Sem tracking fotográfico: personagens 3D em screen-space, profundidade por camadas (primeiro plano de pães/tambores, casal, fachadas). Transições por clarão azul recorrente funcionam como pontuação entre blocos. Método de geração exato indeterminado a partir dos quadros.

## Leitura humanizada
Fábula de samba: um erro no trabalho (pão queimado) vira encontro, música na calçada e festa coletiva; o refrão-mantra amarra os blocos. Gancho imediato na bandeja carbonizada. Defeitos: 79,7 s com refrão muito repetido, rostos/mãos com deriva típica de IA em alguns quadros e legenda pequena.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V026-erro-pequeno-vira-festa-da-rua](../../principios/PRINCIPIO-V026-erro-pequeno-vira-festa-da-rua.md). Style: [STYLE-V026-cinema-ia-padaria-rua-foguete](../../estilos/STYLE-V026-cinema-ia-padaria-rua-foguete.md). Técnica: [TECH-V026-transicao-luz-azul-objeto-foguete](../../tecnicas/TECH-V026-transicao-luz-azul-objeto-foguete.md). Ideia original: erro cotidiano em primeiro plano na base, rua em perspectiva como coluna e objeto-símbolo que cresce até ocupar a altura, sem copiar personagens, obra ou conta. O motor precisa de: camadas de profundidade reutilizáveis, transição luminosa parametrizável e legenda queimada legível.

## Veredito
**ANALISADA_COMPLETA** (animação narrativa, vertical FORTE). Limitações: sem escuta; autoria da animação por aparência; duração acima da preferida registrada.

## Registro da passagem integral
Chrome/Xvfb, muted, velocidade normal — `log-reproducao-integral-V026.json` (ended=true); capturas em `~/workspace/motor-validacao/etapa-vertical-v2/evidencias/V026/capturas-passagem-integral-V026.jpg`. Inspeção: 80 + 319 + 48 + 18 + 2 = 467 thumbs.
