# Plugin "social-media-juridico-bretane"

Completa o social media do escritório Bretane Júnior (OAB/SE 10.203) com o que ainda faltava, inspirado nas ideias de "Claude como social media" (tom de voz, semana pronta, raio-X), sem depender de serviço externo e dentro do Provimento 205/2021 da OAB e da LGPD.

| Skill | Para quê |
| --- | --- |
| `tom-de-voz` | Aprende o jeito dele de escrever e falar e tira a "cara de IA" de todo texto |
| `raio-x-semanal` | Lê os números da semana e diz o que repetir, parar e testar; grava `aprendizados.md` |
| `semana-pronta` | Mostra a semana inteira (cards, stories, dica de terça, vídeo de quinta) com formato e horário |
| `bio-e-destaques` | Bios de cada rede, "Sobre" do Facebook e destaques do Instagram |
| `direct-e-comentarios` | Respostas a DMs e comentários sem captação, com sigilo, e banco de respostas |
| `video-dica-animada` | Dica rápida em vídeo animado, trilha original e narração dele sincronizada |

| Agente | Papel |
| --- | --- |
| `analista-tom-de-voz` | Monta e aplica o perfil de voz |
| `analista-raio-x` | Calcula e interpreta as métricas |
| `redator-bio` | Escreve bios e destaques com contagem de caracteres |
| `atendente-direct` | Classifica e responde mensagens e comentários |
| `revisor-oab-lgpd` | Conferência final independente antes de publicar |
| `editor-video-dica` | Gera e confere as dicas animadas e edita os vídeos gravados |

`modelos/`: `perfil-de-voz.md`, `aprendizados.md`, `respostas-prontas.md` (arquivos vivos, atualizados pelas skills).

Já existentes e mantidos: tarefas "Cards do dia" (seg–sáb), "Novos cards jurídicos" (domingo), "Roteiros da semana" (segunda), "Dica rápida animada" (terça 19h); ferramentas em `ferramentas/` (cards, `video_animado.py`, `trilha.py`); skill `marketing-juridico-oab`.

Instalação: veja `INSTALAR.md`. Como cada peça foi pedida: `PROMPTS.md`.
