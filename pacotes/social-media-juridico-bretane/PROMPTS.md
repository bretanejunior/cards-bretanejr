# Prompts usados para criar cada peça

Use estes prompts para recriar ou melhorar as peças com o Claude (skill-creator / Claude Code).

## Skill `tom-de-voz`
> Crie uma skill em português chamada "tom-de-voz" para o advogado Bretane Júnior (OAB/SE 10.203, Aracaju). Ela deve (1) montar um perfil de voz só a partir de textos e áudios reais dele — tratamento do leitor, formalidade, tamanho de frase, expressões, regionalismos, como traduz termos jurídicos, aberturas, fechamentos, emoji — salvo em modelos/perfil-de-voz.md com "Faça", "Evite", exemplos e "Correções do Dr. Bretane"; (2) aplicar o perfil a qualquer texto público, com um filtro anti-cara-de-IA (sem "Você sabia" repetido, "É importante ressaltar", trios de adjetivos, excesso de emoji e travessões, fechamentos genéricos); (3) transformar cada correção dele em regra. Nunca inventar frases dele nem criar voz sintética. Respeitar o Provimento 205/2021 e a LGPD.

## Skill `raio-x-semanal`
> Crie uma skill "raio-x-semanal" que, toda semana, reúna os posts publicados (CSVs do repositório bretanejunior/cards-bretanejr e a planilha de histórico) e os números de cada um (Windsor.ai; se bloqueado, prints ou números colados por ele), calcule em script engajamento, salvamentos, compartilhamentos e retenção sobre o alcance, compare com a mediana das últimas 4 semanas, agrupe por formato, área, horário e gancho (grupo de 1 post = sinal fraco) e entregue resumo de 3 linhas, até 3 itens de Repetir, Parar e Testar com o número que prova, o plano da próxima semana e a tabela. Gravar relatorios/raio-x/AAAA-MM-DD.md, serie.csv e atualizar modelos/aprendizados.md. Não mudar a programação sem ele decidir.

## Skill `semana-pronta`
> Crie uma skill "semana-pronta" que junte numa visão só a semana de conteúdo (cards diários do controle_cards.csv, stories, dica animada de terça 19h, vídeo gravado de quinta 19h), com dia, horário, rede, formato, ID, gancho e por que entra (tendência pesquisada com link ou lição do aprendizados.md), sugerindo trocas de ordem sem aplicá-las sozinha e listando o que depende dele (áudio até terça 17h, vídeo até quarta à noite).

## Skill `bio-e-destaques`
> Crie uma skill "bio-e-destaques" que escreva 3 opções de bio por rede (Instagram 150, TikTok/Kwai 80, YouTube, Threads/X, Facebook "Sobre") com contagem de caracteres, sugira 5 a 7 destaques do Instagram com os cards que entram em cada um e a capa na identidade do escritório, e confira a OAB (sem "especialista" sem título, sem superlativos, preço, consulta grátis, promessa ou captação). Entregar o texto para ele colar.

## Skill `direct-e-comentarios`
> Crie uma skill "direct-e-comentarios" que classifique mensagens e comentários (dúvida geral, caso pessoal, preço, elogio, crítica, golpe/spam, urgência) e responda no tom dele, sem consultoria pelo chat, sem preço, sem captação e sem expor dados em público, levando ao atendimento formal; em urgência, indicar o caminho público imediato; no golpe do falso advogado, alertar que o escritório não pede PIX por WhatsApp. Manter modelos/respostas-prontas.md. Envio automático só dos tipos simples e com autorização escrita dele.

## Agentes
> Para cada skill, crie um agente do Claude Code (arquivo .md com frontmatter name, description com 2 exemplos <example> e tools mínimas) que execute a parte especializada: analista-tom-de-voz, analista-raio-x, redator-bio, atendente-direct e revisor-oab-lgpd (este último como conferência final independente contra o Provimento 205/2021, o Código de Ética e a LGPD, devolvendo APROVADO ou AJUSTAR com o trecho e a correção).

## Plugin
> Empacote as 5 skills, os 5 agentes e os modelos num plugin do Claude Code chamado "social-media-juridico-bretane" (.claude-plugin/plugin.json, skills/, agents/, modelos/, README.md, INSTALAR.md, PROMPTS.md), gere o .zip do plugin e um .zip por skill, e guarde tudo em pacotes/ no repositório bretanejunior/cards-bretanejr para a sincronização levar ao computador.
