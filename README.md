# Estúdio de Reels, TikTok e fotos — Dona Bella

**17 skills próprias** para planejar, analisar, editar e revisar conteúdo de calçados. O presidente coordena o trabalho e só libera a edição após **três respostas**. Não há postagem automática.

## Começar
[Instruções prontas para Gemini/Antigravity](docs/instrucoes-gemini.md).

Peça: “Leia AGENTS.md e use presidente-editorial para começar esta peça.”
As perguntas são produto/objetivo; destino/duração (ou formato/quantidade de fotos); arquivos e informações obrigatórias. Respostas já fornecidas são aproveitadas; “você decide” vale para escolhas criativas, nunca para inventar fatos.

## Catálogo e justificativas
| Skill | Por que existe |
|---|---|
| [Presidente editorial](.agents/skills/presidente-editorial/SKILL.md) | Concentrar decisões e impedir que uma edição comece sem briefing respondido. |
| [Analisar vídeos de referência](.agents/skills/analise-referencias/SKILL.md) | Transformar exemplos reais em decisões de estilo verificáveis. |
| [Adaptar referências à loja](.agents/skills/adaptacao-referencias/SKILL.md) | Aproveitar a linguagem de uma referência sem importar produto ou identidade. |
| [Estratégia do conteúdo](.agents/skills/estrategia-conteudo/SKILL.md) | Fazer o vídeo servir ao objetivo em vez de acumular efeitos. |
| [Roteiro de Reels e TikTok](.agents/skills/roteiro-reels/SKILL.md) | Transformar direção em uma sequência que possa ser gravada e montada. |
| [Direção de gravação de calçados](.agents/skills/direcao-gravacao/SKILL.md) | Conseguir material suficiente sem equipamento ou movimentos desnecessários. |
| [Edição de vídeo](.agents/skills/edicao-video/SKILL.md) | Editar com controle de versão e sincronização verificável. |
| [Áudio e música](.agents/skills/audio-musica/SKILL.md) | Fazer o áudio apoiar o produto sem encobrir fala ou criar excesso. |
| [Identidade visual da loja](.agents/skills/identidade-marca/SKILL.md) | Criar consistência visual sem inventar uma identidade nova por peça. |
| [Edição de fotos do Instagram](.agents/skills/edicao-fotos-instagram/SKILL.md) | Melhorar a apresentação sem alterar o que a cliente receberá. |
| [Revisão técnica e visual](.agents/skills/revisao-tecnica/SKILL.md) | Revisar o arquivo final em vez de confiar no sucesso do render. |
| [Retenção e potencial de alcance](.agents/skills/retencao-alcance/SKILL.md) | Avaliar potencial editorial separadamente de conversão em compra. |
| [Sinais de artificialidade](.agents/skills/sinais-artificialidade/SKILL.md) | Identificar defeitos que prejudicam confiança e apresentação do produto. |
| [Olhar do consumidor](.agents/skills/olhar-consumidor/SKILL.md) | Distinguir atenção pelo vídeo de interesse no produto. |
| [Fidelidade do produto e da oferta](.agents/skills/produto-oferta/SKILL.md) | Evitar trocar o produto visualmente ou divulgar informação não confirmada. |
| [Resultados e experimentos](.agents/skills/resultados-experimentos/SKILL.md) | Transformar resultados em hipóteses de teste e preferências úteis. |
| [Exportação e enquadramento](.agents/skills/exportacao-plataformas/SKILL.md) | Adaptar a peça a cada plataforma sem perder produto e informação. |

## Como funciona
Referências e briefing → presidente define direção → roteiro/gravação → edição/foto/áudio → revisão → parecer do presidente.
Papéis não significam 17 agentes rodando. Carregar somente os necessários. Revisão separada é usada quando disponível, declarando quando houve só autoavaliação.
O parecer separa potencial de alcance e estímulo à compra; não prevê viralização. Aprovação editorial significa “apto para revisão do usuário”, não publicação.

## Usar no navegador ou com execução
- **Gemini no navegador:** fornecer AGENTS.md, contrato, catálogo e skills pertinentes como instruções/arquivos acessíveis. Link público não instala ferramentas ou skills automaticamente.
- **Antigravity/Gemini CLI:** usar GEMINI.md e arquivos do projeto; verificar ferramentas reais antes de executar.
- **Codex:** pastas em .agents/skills; outras integrações dependem do cliente.
- **Claude:** CLAUDE.md aponta para AGENTS.md; ler as skills indicadas. Não há alegação de instalação pessoal.
- Para CapCut/Edits sem controle direto, entregar instruções aplicáveis manualmente.
- FFmpeg/MoviePy/HyperFrames/Remotion são rotas opcionais. Não estão incluídos nem instalados.

## Fontes, tutoriais e limites
Ver [fontes e decisões](docs/fontes.md), [três vídeos analisados](docs/tutoriais.md) e sources.lock.json. Inclui pesquisa de 18 repositórios, com novas opções para vertical ads, aberturas e fotografia comercial.
Esta coleção adapta métodos; não é um espelho dos repositórios externos e não inclui seus executáveis.
Os vídeos foram lidos por transcrições automáticas completas; não foi feita inspeção visual integral das demonstrações.
Preços, modelos e especificações de plataformas devem ser conferidos no uso, não congelados dos tutoriais.

## Arquivos de trabalho
Modelos em studio/modelos/: briefing, referência, identidade, timeline e revisão. Não enviar imagens de clientes, credenciais ou materiais privados para o GitHub público.
O script .agents/skills/revisao-tecnica/scripts/inspect_media.py lê metadados locais sem editar; usa ffprobe ou Pillow conforme o arquivo e não certifica qualidade.

## Verificação
As 17 skills passaram pelo validador de estrutura; links locais e metadados foram conferidos. Dois revisores aplicaram cenários de briefing, acesso parcial e bloqueios comerciais. O verificador de mídia foi testado com imagem, vídeo sintético e arquivo inexistente. Isso não equivale a testar uma campanha real, ouvir trilhas comerciais ou operar editores não disponíveis.

