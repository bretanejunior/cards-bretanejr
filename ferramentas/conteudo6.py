# -*- coding: utf-8 -*-
# Lote 6 — pesquisa de dez/2026 (STJ Tema 1.370; STF Tema 1.236 + STJ REsp 2.217.405; golpe da falsa central/spoofing e MP 1.396/2026;
# STJ MS 32.435/DF; planos "falso coletivo"; CF art. 5º, X). Conteúdo EDUCATIVO, sem casos do escritório.
from conteudo import HASHTAGS_BASE as H
D = "\n\nConteúdo informativo. Cada caso exige análise individual."

CF6_X = "São invioláveis a intimidade,<br>a vida privada, a honra e a imagem<br>das pessoas, assegurado o direito<br>a indenização pelo dano material<br>ou moral decorrente de sua violação."

POSTS6 = [
dict(id="P61", tipo="post", area="Direito Previdenciário", titulo="Revisão do benefício do INSS: o prazo é de 10 anos, e pedir de novo não reinicia.",
 items=["Em 03/12/2026 a 1ª Seção do STJ rejeitou a tese do “10 + 10” (dupla decadência) no Tema 1.370","O prazo para pedir a revisão do ato de concessão é único: 10 anos, contados a partir do mês seguinte ao primeiro pagamento","Novo pedido administrativo ao INSS não interrompe, não suspende e não reinicia essa contagem"],
 ref="STJ, 1ª Seção, Tema 1.370 (julg. 03/12/2026; acórdão a publicar) · Lei 8.213/91, art. 103",
 legenda="Acha que a sua aposentadoria foi calculada errado? Fique de olho no calendário.\n\nO STJ decidiu que o prazo para revisar um benefício do INSS é de 10 anos e que fazer um novo pedido ao INSS não abre um novo prazo. Quem recebe há quase 10 anos e desconfia do valor deve buscar orientação logo, com a carta de concessão e o CNIS em mãos. Ainda falta a publicação do acórdão, que pode trazer detalhes sobre os processos em andamento.\n\n📌 Salve e confira há quanto tempo você recebe.\n🔁 Compartilhe com os aposentados da família."+D,
 hashtags="#revisaodeaposentadoria #inss #aposentado #previdenciario #stj "+H),

dict(id="P62", tipo="carrossel", area="Direito de Família", titulo="Casou ou vive em união depois dos 70? Veja o regime de bens.",
 sub="O STF permitiu escolher o regime, mas o STJ lembrou que a regra nova não vale para o passado.",
 slides=[
  dict(h="A regra antiga", txt="O Código Civil impõe a separação obrigatória de bens para quem se casa com mais de 70 anos. A Justiça estendia essa regra também à união estável."),
  dict(h="O que o STF mudou", txt="No Tema 1.236, o Supremo decidiu que a separação obrigatória pode ser afastada por vontade expressa do casal, em escritura pública. A tese vale para o futuro."),
  dict(h="E as uniões já encerradas?", txt="Em novembro de 2026, a 3ª Turma do STJ decidiu que a tese não alcança uniões que terminaram antes dela, por exemplo pela morte de um dos companheiros. Vale a regra da época."),
  dict(h="Viúvo ou viúva com filhos", items=["Sem inventário do casamento anterior, a nova união também fica, em regra, com separação obrigatória","Isso independe da idade","Faça o inventário antes de formalizar a nova união","Planeje o regime de bens em escritura pública"]),
 ],
 ref="STF, Tema 1.236 (ARE 1.309.642) · STJ, 3ª Turma, REsp 2.217.405 (nov/2026) · CC, arts. 1.523, I, 1.641 e 1.725",
 legenda="Casamento ou união estável depois dos 70 anos: quem fica com os bens?\n\nO STF passou a permitir que o casal com mais de 70 anos escolha o regime de bens por escritura pública. Mas o STJ deixou claro que essa mudança não vale para uniões que já tinham terminado antes da decisão. E atenção: quem ficou viúvo e ainda não fez o inventário do casamento anterior pode ter a nova união presa à separação obrigatória.\n\n➡️ Arraste e entenda.\n📌 Salve e mande para quem está planejando casar ou formalizar a união."+D,
 hashtags="#regimedebens #uniaoestavel #casamento #idosos #direitodefamilia "+H,
 reels="GANCHO: “Casou depois dos 70? O regime de bens pode não ser o que você pensa.” · MEIO: STF permitiu escolher por escritura + STJ: não vale para uniões já encerradas + viúvo sem inventário · FINAL: “Planeja com escritura e salva esse vídeo.”"),

dict(id="P63", tipo="carrossel", area="Golpes e Fraudes", titulo="O número do banco apareceu na tela? Pode ser golpe.",
 sub="Golpistas conseguem falsificar o número que aparece no seu celular. Saiba se proteger.",
 slides=[
  dict(h="Como o golpe funciona", txt="Com programas de falsificação de chamada (spoofing), o criminoso faz o número verdadeiro do banco aparecer na tela. Depois fala de compra suspeita ou PIX não reconhecido."),
  dict(h="O que o banco nunca pede", items=["Senha, token ou código por telefone","Transferência ou PIX “de teste” para proteger a conta","Instalar aplicativo","Entregar o cartão a um motoboy"]),
  dict(h="O que fazer", txt="Desligue. Ligue você para o banco pelo número do verso do cartão, de preferência de outro telefone. Se já passou dados, peça o bloqueio, troque as senhas e registre boletim de ocorrência."),
  dict(h="E a responsabilidade do banco?", txt="Banco responde por fraudes ligadas ao seu serviço (Súmula 479 do STJ). Cada caso é analisado: guarde prints, horários, extratos e protocolos. Uma MP de 2026 obriga a autenticação de chamadas."),
 ],
 ref="STJ, Súmula 479 · CDC, art. 14 · MP 1.396/2026 (autenticação de chamadas; regras da Anatel)",
 legenda="Seu celular mostrou o número do banco. Ainda assim pode ser golpe.\n\nCriminosos conseguem falsificar o número que aparece na tela e se passar pela central do banco. O roteiro é sempre parecido: compra suspeita, PIX estranho e um pedido de senha, código ou transferência. Banco nenhum pede isso por telefone. Na dúvida, desligue e ligue você mesmo para o número oficial.\n\n➡️ Arraste e veja como se proteger.\n🔁 Compartilhe com seus pais e avós: eles são os alvos preferidos.\n💬 Já recebeu uma ligação assim? Conte nos comentários."+D,
 hashtags="#golpe #falsacentral #golpedobanco #fraudebancaria #pix "+H,
 reels="GANCHO: “O número do banco apareceu na tela… e mesmo assim era golpe.” · MEIO: spoofing falsifica o número + banco nunca pede senha, código ou PIX de teste + desligue e ligue você · FINAL: “Manda esse vídeo pros seus pais agora.”"),

dict(id="S12", tipo="story", area="Quiz", titulo="Verdadeiro ou falso: fazer um novo pedido ao INSS reinicia o prazo de 10 anos para revisar a aposentadoria.",
 enquete=["Verdadeiro","Falso"],
 resposta="FALSO! O STJ decidiu que o prazo é único, de 10 anos, e novo pedido não reinicia a contagem (Tema 1.370).",
 legenda="(Story) Use a figurinha de QUIZ. No story seguinte, revele a resposta e direcione para o post P61.", hashtags=""),

dict(id="P64", tipo="post", area="Servidor Público e Concursos", titulo="Foi nomeado muito tempo depois do resultado? Você precisa ser avisado pessoalmente.",
 items=["Quando a nomeação sai muito tempo após a homologação do concurso, só a publicação no Diário Oficial pode não bastar","O STJ tem exigido comunicação pessoal do candidato (e-mail, carta, telefone) nesses casos","Perdeu a posse por não saber? Há prazo de 120 dias para o mandado de segurança"],
 ref="STJ, MS 32.435/DF (decisão de 11/11/2026) e RMS 78.734/BA (2ª Turma, 2026) · CF, art. 37 · Lei 8.112/90, art. 13",
 legenda="Aprovado em concurso: a sua nomeação pode sair quando você nem está mais olhando o Diário Oficial.\n\nO STJ tem entendido que, se a convocação acontece muito tempo depois do resultado, a Administração precisa avisar o candidato pessoalmente. Sem esse aviso, a nomeação tornada sem efeito por falta de posse pode ser questionada. Mantenha seus dados atualizados no órgão e acompanhe as publicações.\n\n📌 Salve e mande para quem está aguardando nomeação.\n💬 Você está em cadastro de reserva? Comente."+D,
 hashtags="#concursopublico #nomeacao #posse #concurseiro #servidorpublico "+H),

dict(id="P65", tipo="carrossel", area="Direito à Saúde", titulo="Plano “empresarial” só com a família? Pode ser um falso coletivo.",
 sub="Planos contratados por CNPJ, mas usados só pela família, podem ter as regras de plano familiar.",
 slides=[
  dict(h="O que é falso coletivo", txt="É o plano empresarial contratado por um pequeno CNPJ (às vezes um MEI) em que, na prática, só a família usa. A forma é coletiva, mas a realidade é de plano familiar."),
  dict(h="Por que isso importa", txt="Planos coletivos não seguem o teto de reajuste anual da ANS e podem ser cancelados com mais facilidade. Planos individuais e familiares têm mais proteção."),
  dict(h="O que o STJ tem dito", txt="Turmas do STJ têm reconhecido que, quando o vínculo real é familiar, aplicam-se os índices de reajuste da ANS e limites ao cancelamento unilateral. Não é automático: cada caso é analisado."),
  dict(h="Confira o seu plano", items=["Quantas pessoas estão no contrato","Se todos são da mesma família","Os reajustes dos últimos anos","Guarde boletos, contrato e cartas de reajuste"]),
 ],
 ref="STJ, REsp 2.203.816/SP (3ª Turma) e REsp 2.234.713/SP (4ª Turma) · Lei 9.656/98 · CDC, art. 51",
 legenda="Abriu um CNPJ só para contratar plano de saúde mais barato? Leia isto.\n\nMuitas famílias contratam plano “empresarial” por meio de um pequeno CNPJ. Depois vêm reajustes altos, bem acima do teto da ANS, ou até o cancelamento do contrato. O STJ tem reconhecido que, quando o plano é usado só pela família, ele pode ser tratado como familiar, com reajustes limitados aos índices da ANS.\n\n➡️ Arraste e confira o seu contrato.\n📌 Salve e compartilhe com quem tem plano por CNPJ ou MEI."+D,
 hashtags="#planodesaude #falsocoletivo #reajuste #ans #direitoasaude "+H,
 reels="GANCHO: “Seu plano de saúde é empresarial, mas só a sua família usa?” · MEIO: falso coletivo + reajuste acima do teto da ANS + STJ aplica regras de plano familiar · FINAL: “Pega o contrato e os boletos e salva esse vídeo.”"),

dict(id="P66", tipo="arte", formato="post", area="Frases do Direito", titulo="Constituição: intimidade, honra e imagem (art. 5º, X)",
 pages=[("citacao", (1080, 1350, CF6_X, "CONSTITUIÇÃO FEDERAL", "ART. 5º, X"))],
 legenda="Sua intimidade, sua honra e sua imagem são protegidas pela Constituição.\n\nÉ esse artigo que fundamenta a proteção contra exposição indevida, vazamento de dados, uso de foto sem autorização e ofensas na internet. Quem viola esses direitos pode ter de indenizar.\n\n💬 Você já viu sua imagem usada sem autorização? Comente."+D,
 hashtags="#constituicao #direitoaimagem #privacidade #frasesdodireito #direitodigital "+H),
]
