# V003 — "Mina do Condomínio" (Seu Jorge) — @ilustrandomusicas_ (animação narrativa vertical)

**Status: ANALISADA_COMPLETA**. **Nível de esforço: PROFUNDO** — fan edit/animação narrativa 2D vertical (73,00 s; acima dos 60 s preferidos, abaixo do teto de 90 s). Sem duplicar obra/editor do corpus/extras (grep em 2026-12-14, sem ocorrências).

## Identificação e acesso
- Obra: "Mina do Condomínio" — Seu Jorge (samba/MPB), creditada no cartão final e na legenda ("Pedido atendido! 10 de vocês pediram"). **Editor/uploader: Ilustrando Músicas (@ilustrandomusicas_)** — marca no topo dos quadros, abertura com pedidos de seguidores e créditos finais da série. **Confiança de autoria: ALTA para a animação/edição**.
- Fonte direta: https://www.instagram.com/reel/DgZ7ibWR7W0/ — cópia local baixada sem login em 2026-12-14; publicado em 2026-12-01 (`upload_date 20261201`, ano conferido). **Status: LOCAL_COMPLETO**. Não redistribuído.
- Licença: nenhuma de reutilização demonstrada.
- Arquivo: 1080×1920 (**9:16**), 30 fps, VP9, 2190 frames, SHA-256 `182909fd0e221c4d1c9f59d88a17b44328d50ce303e789f088f731f91aee0778`.
- **Vertical (medição):** área ativa altura 100% nas 73 amostras, cropdetect `1080:1920:0:0` em 71; ex. 0,5 s ativo 98,3%. **FORTE**: prédios ocupam a coluna inteira (janelas empilhadas), rua na base, céu/balões de onomatopeia no topo, painéis de quadrinhos dividem a altura e a grade final de vizinhos usa a fachada como página vertical. Não é crop nem letterbox.
- Popularidade observada em 2026-12-14: 9.097 curtidas, 505 comentários (metadados baixados; visualizações não expostas).

## Método — amostragem ampliada
Passagem integral muted (ended=true) + contato 1 fps (73), **4 fps 100%** (292), **8 fps em 3 janelas** (16,5–18,5 s; 28,8–30,8 s; 53,3–55,3 s — 48) e **12 fps** (65–66,5 s, 18). **Total: 433 thumbs** (+ capturas e 2 crops). Sem escuta; sincronismo fino não alegado.

## Inventário temporal (observado/medido)
- Diff mediano 6,56, p90 26,49; 8 cortes candidatos (17,40; 19,73; 25,13; 29,80; 46,83; 54,30; 56,63; 65,77 s) e 121 grupos diff ≥ 10 — animação densa, com muitas transições por blur/fade que o limiar subconta. Áudio (medição): RMS mediano 0,138, silêncio 0,0%, 9 onsets.
1. **0–6,3 s — pedidos.** Balões de comentários empilham de 1 a 10 pedidos ocupando a altura; carimbo "PEDIDO ATENDIDO!" e zoom de entrada.
2. **6,3–17,4 s — encontro e varanda.** Ele vê a moça de fone na rua, congela ("CRI CRI"), corre ("VUPT!") e tenta da varanda com sol de papelão; ela passa sem tirar o fone.
3. **17,4–31,0 s — tentativas.** Pausa congelada com ícone ⏸, coração nos olhos ("BLOING"), súplica com mão gigante ("POR FAVOR..."), assobio ("FIU..."), beijo em outro ("SMACK!"), piscada ("PISC!") e mão de "NÃO" em fundo roxo.
4. **31,0–46,8 s — piscina, violão, banco, avião de papel.** Queda na piscina ("SPLASH!"), serenata sob a janela que fecha, banco compartilhado que esvazia ("ZUUP") e bilhete em avião de papel que pousa na varanda do gato dormindo.
5. **46,8–59,3 s — fantasia.** Painéis empilhados, fio vermelho do destino ligando os dois, ela como quadro/musa e sobre concha com coroa; ele desmaia de olhos em espiral.
6. **59,3–73,0 s — vizinhos e "TCHAN!".** Fachada vira grade de janelas com casais e corações; ele ajoelha com flor, ela finalmente tira o fone, diz "OI!"/"TCHAN!", ele cai; montagem-recap em painéis e cartão laranja "ILUSTRANDO MÚSICAS" com créditos.

## Eventos antes/durante/depois
| Evento | Antes | Durante | Depois |
|---|---|---|---|
| Carimbo do pedido | 4,50 s 10 pedidos | 4,75 s "PEDIDO ATENDIDO!" explode | 6,25 s zoom para a rua |
| Mão gigante | 21,75 s ele andando | 22,25 s fundo verde, "POR FAVOR..." | 25,13 s volta à rua |
| Ela tira o fone | 64,75 s fone rosa | 65,33 s "OI!" surge, mão no fone | 66,75 s "TCHAN!", ele cai |

## Refinamento 8/12 fps + crops
8 fps 16,5–18,5 s mostra a transição varanda→rua com ícone de pausa e a moça atravessando em ciclo de caminhada; 28,8–30,8 s isola o fade para o fundo amarelo do "PISC!"; 53,3–55,3 s mostra o zoom-out do quadro-musa para a concha. **12 fps 65–66,5 s** detalha o microevento: nota musical, mão subindo ao fone, balão "OI!" crescendo e corte para ele de coração nos olhos. Crops 22,0 s (personagem em movimento com blur, fachada como fundo vertical) e 59,0 s (casal frente a frente, corações subindo pela altura).

## Tracking / composição
Sem tracking fotográfico: personagens 2D em screen-space sobre fundos desenhados, com parallax simples de fachadas e z-order por camadas (fundo, personagens, onomatopeias, marca). Painéis de quadrinhos e grade de janelas são composição por divisão da coluna. Método de animação exato indeterminado a partir dos quadros.

## Leitura humanizada
Comédia romântica de condomínio em linguagem de quadrinhos: cada verso vira gag visual e a indiferença dela (fone sempre no ouvido) é o motor cômico. Gancho forte já nos pedidos empilhados e no carimbo. Momento memorável: a mão gigante do "POR FAVOR..." e o "TCHAN!" final. Defeitos: 73 s com abertura de 6 s de meta-pedidos, alguns fundos de fantasia vazios na base e repetição do cenário de rua.

## Transferência para o motor de vídeos musicais (sem copiar)
Princípio: [PRINCIPIO-V003-pedido-da-audiencia-vira-narrativa](../../principios/PRINCIPIO-V003-pedido-da-audiencia-vira-narrativa.md). Style: [STYLE-V003-animacao-pop-condominio-onomatopeia](../../estilos/STYLE-V003-animacao-pop-condominio-onomatopeia.md). Técnica: [TECH-V003-gags-verticais-paineis-onomatopeia](../../tecnicas/TECH-V003-gags-verticais-paineis-onomatopeia.md). Ideia original: narrativa vertical em que a arquitetura (fachada, escada, varandas) é a página e cada verso vira gag com onomatopeia no topo, sem copiar personagens, obra ou conta. O motor precisa de: rig 2D reutilizável, balões de efeito ancorados, painéis que dividem a altura e recap final em grade.

## Veredito
**ANALISADA_COMPLETA** (animação narrativa, vertical FORTE). Limitações: sem escuta; duração acima da preferida registrada.

## Registro da passagem integral
Chrome/Xvfb (:91, 8911), muted — `log-reproducao-integral-V003.json` (ended=true); capturas em `~/workspace/motor-validacao/etapa-vertical-v1/evidencias/V003/capturas-passagem-integral-V003.jpg`. Inspeção: 73 + 292 + 48 + 18 + 2 = 433 thumbs.
