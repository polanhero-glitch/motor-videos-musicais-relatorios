# Plano de execução e QA — R8-B1-R3-A (somente após aprovação do roteiro)

Status: `WAITING_FOR_STORYBOARD_APPROVAL`. Nada aqui autoriza render antes da aprovação explícita de Angelo do roteiro exato.

## Assets e ferramentas já disponíveis (sem baixar/instalar nada)

- Recortes fotográficos do Jorge já no projeto (`recursos_v3/jorge_novos/sem_borda/`, 10 recortes) — proveniência registrada no projeto; uso privado, sem publicação.
- Fontes OFL locais: Dela Gothic One e Anton (biblioteca de fontes do projeto, com `OFL.txt`).
- Motor local existente: HTML/SVG + Chrome headless + ffmpeg + Python/Pillow (mesma rota dos edits anteriores); HarfBuzz/FreeType já validados para shaping.
- Áudio/tempos: manifesto `R8-B1-R1-M1` congelado; nenhuma alteração.

## Ordem de produção futura (se aprovado)

1. Preparar recortes/tratamentos (duotone/retícula, sombra, contorno) e conferir ampliados.
2. Construir cena por cena na ordem P01→P14, cada plano com folha de quadros própria antes de seguir.
3. Montar timeline 1080×1920/30 fps/426 quadros com tempos do manifesto travados.
4. QA integral, correções versionadas, nova inspeção completa antes de entregar.

## Riscos e alternativas

- Plano 3D/túnel ilegível → reduzir ecos, aumentar contraste da palavra frontal, encurtar voo.
- Máscara fotográfica ilegível → foto de maior contraste ou palavra em cor sólida com foto só no contorno.
- Deformação mata leitura → limitar escala X mínima a 0,72 e manter âncora legível.
- Flicker em flash/retícula → flash máx. 2 quadros, retícula com escala segura, checar quadro a quadro.
- Performance na VM → render em 1 processo, cache de camadas, pré-render por plano.

## Critérios objetivos de aceite da futura prévia

- 1080×1920, 30 fps, 14,2 s, 426 quadros, decodificação integral sem quadros pretos/perdidos.
- Palavra visível no ataque aprovado e fora antes da próxima (`display_end <= next_start`, zero sobreposições).
- Nenhuma palavra sobre rosto; título completo legível; `@tchelo.mp4` fora da linha da letra e dentro da safe area.
- Câmera nunca assenta (diff mediano entre quadros ≥4; nenhum trecho de 0,5 s parado).
- Inspeção visual integral + folha de contato 18–22 quadros + revisão em escala de celular antes da entrega.
- Nada da direção rejeitada; nenhum glitch em letra; flash só 2 quadros.

## O que não será feito

Render final, escala de duração, publicação/compartilhamento, download/instalação/contratação/gasto, alteração de áudio/letra/tempos, tracking fotográfico alegado sem demonstração.
