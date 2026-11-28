---
name: revisao-tecnica
description: "Inspecionar vídeo ou fotos exportadas quanto a legibilidade, enquadramento, cortes, áudio, codecs e qualidade; usar antes do parecer do presidente."
---

# Revisão técnica e visual

Revisar o arquivo final em vez de confiar no sucesso do render.

## Procedimento

1. Obter arquivo exportado, briefing, timeline e base. Sem arquivo ou ferramenta para inspecionar, marcar não avaliável ou inspeção parcial. Roteiro não prova resultado.
2. Em vídeo, conferir começo, meio, fim e cada corte/transição relevante; amostragem não equivale a assistir tudo. Rever som quando acessível. Em fotos/carrossel, inspecionar cada peça.
3. Verificar texto, preço/ortografia, bordas, sombras, deformações, produto cortado, quadros pretos, congelamentos e sincronização. Registrar tempo/região e impacto.
4. Se houver runtime, usar [inspect_media.py](scripts/inspect_media.py) para metadados reais; ausência de erro não certifica qualidade. Detecção de silêncio/quadro preto precisa interpretação (pode ser intencional).
5. Conferir tamanho, aspecto, orientação e exportação apropriados ao destino e à fonte. Não impor fps que piore o material nem números de safe-zone como regra eterna.
6. Classificar bloqueante/relevante/menor com evidência. Informar o não verificado, inclusive áudio e plataforma.
7. Encaminhar relatório curto ao presidente e tarefas ao editor; não alterar silenciosamente nem publicar.

## Exemplo

Render abre mas corta o preço no fim: reprovar esse requisito com timestamp; sucesso de ffmpeg não libera o arquivo.

## Limite e encaminhamento

Seguir [o contrato do estúdio](../../../studio/contrato.md), carregar apenas conteúdo necessário e registrar evidência/limitações. Entregar ao presidente quando for uma etapa de produção; não publicar nem afirmar aprovação do usuário.

