# -*- coding: utf-8 -*-
# Lote 9 — pesquisa de dez/2026 (Resolução ANAC 813/2026, que altera a Res. 400/2016 — atualiza o P40;
# STJ Tema 1.082 e REsp 2.236.609/SP plano coletivo; STJ REsp 2.281.517 transações atípicas;
# STJ REsp 2.170.130 pensão de servidor a ex-cônjuge com alimentos em escritura;
# EC 143/2026 e Portaria DIRBEN/INSS 1.363/2026; CF art. 196).
# Conteúdo EDUCATIVO, sem casos do escritório.
from conteudo import HASHTAGS_BASE as H
D = "\n\nConteúdo informativo. Cada caso exige análise individual."

CF9_196 = "A saúde é direito de todos<br>e dever do Estado, garantido<br>mediante políticas sociais<br>e econômicas que visem<br>à redução do risco de doença (...)"

POSTS9 = [
dict(id="P81", tipo="carrossel", area="Direito do Passageiro", titulo="Voo atrasado ou cancelado: as regras da ANAC mudaram.",
 sub="A Resolução ANAC 813/2026 alterou a Resolução 400 e vale desde 26 de outubro de 2026.",
 slides=[
  dict(h="O que mudou", items=["Acabou a obrigação de oferecer internet ou ligação com 1 hora de atraso","A empresa deve informar o atraso assim que souber, também pelos canais digitais","Antes da compra, deve avisar que o voo está sujeito a fatores operacionais"]),
  dict(h="O que continua", items=["A partir de 2 horas: alimentação (voucher, lanche ou refeição)","A partir de 4 horas: hospedagem, se precisar pernoitar, e traslado","Atraso acima de 4 horas ou cancelamento: escolha entre reacomodação, reembolso integral ou outro transporte"]),
  dict(h="Atenção à nova regra", txt="Se a empresa não conseguir prestar a assistência no local, ela pode reembolsar os gastos necessários, razoáveis e comprovados em até 7 dias após você apresentar os comprovantes. Guarde notas fiscais e recibos."),
  dict(h="Seus direitos não acabaram", items=["O Código de Defesa do Consumidor continua valendo","Assistência material não é indenização","Prejuízos e danos são analisados caso a caso","Registre reclamação no consumidor.gov.br e guarde prints, cartões de embarque e protocolos"]),
 ],
 ref="Resolução ANAC 813/2026 (vigência em 26/10/2026), que alterou a Resolução ANAC 400/2016, arts. 20, 26, 27 e 27-B · CDC, art. 14",
 legenda="Vai viajar nas férias? As regras para voo atrasado mudaram.\n\nDesde 26 de outubro de 2026, a companhia aérea não é mais obrigada a oferecer internet ou ligação depois de 1 hora de atraso. Mas a alimentação a partir de 2 horas e a hospedagem a partir de 4 horas continuam garantidas, assim como a escolha entre reacomodação e reembolso. E, se a empresa não conseguir dar assistência no aeroporto, ela pode devolver o que você gastou em até 7 dias, desde que você tenha os comprovantes.\n\n➡️ Arraste e veja o que mudou.\n📌 Salve antes de embarcar.\n💬 Já passou horas esperando no aeroporto? Conte."+D,
 hashtags="#vooatrasado #voocancelado #anac #direitodopassageiro #ferias "+H,
 reels="GANCHO: “A regra do voo atrasado mudou. Você sabia?” · MEIO: acabou a comunicação com 1h + alimentação a partir de 2h continua + hospedagem e reembolso a partir de 4h continuam + reembolso de gastos em 7 dias com nota · FINAL: “Salva e manda para quem vai viajar.”"),

dict(id="P82", tipo="carrossel", area="Direito à Saúde", titulo="O plano coletivo foi cancelado no meio do tratamento?",
 sub="O STJ garante a continuidade do tratamento até a alta, em casos graves.",
 slides=[
  dict(h="A regra do STJ", txt="Mesmo quando a operadora cancela o plano coletivo de forma regular, ela deve manter os cuidados de quem está internado ou em tratamento necessário para a sobrevivência ou a integridade física, até a efetiva alta."),
  dict(h="Condições", items=["Vale para planos coletivos empresariais e por adesão","O paciente precisa estar internado ou em tratamento essencial","O titular deve continuar pagando a mensalidade integral","A proteção dura até a alta médica"]),
  dict(h="Decisão recente", txt="Em novembro de 2026, a 4ª Turma do STJ voltou a aplicar essa tese e negou o recurso de uma operadora que queria interromper o tratamento após o fim do contrato coletivo."),
  dict(h="O que fazer", items=["Guarde a carta de cancelamento e a data","Peça ao médico um relatório sobre o tratamento em curso","Registre reclamação na ANS (0800 701 9656)","Pergunte sobre portabilidade de carências para outro plano"]),
 ],
 ref="STJ, Tema Repetitivo 1.082 · STJ, 4ª Turma, REsp 2.236.609/SP (nov/2026) · Lei 9.656/98",
 legenda="Recebeu a carta dizendo que o plano coletivo vai acabar, mas você está no meio de um tratamento?\n\nO STJ já definiu que, mesmo quando o cancelamento do plano coletivo é permitido, a operadora deve manter o tratamento de quem está internado ou em tratamento essencial para a vida ou a saúde, até a alta. A condição é que a mensalidade continue sendo paga integralmente. Em novembro, o tribunal reafirmou essa regra.\n\n➡️ Arraste e veja as condições.\n🔁 Compartilhe com quem tem plano pela empresa.\n💬 Dúvidas? Comente."+D,
 hashtags="#planodesaude #planocoletivo #ans #direitoasaude #stj "+H,
 reels="GANCHO: “O plano acabou, mas o tratamento não pode parar.” · MEIO: tese do STJ (Tema 1.082) + vale para internado ou em tratamento essencial + até a alta + mensalidade em dia + reclamação na ANS · FINAL: “Manda para quem tem plano pela empresa.”"),

dict(id="S15", tipo="story", area="Quiz", titulo="Verdadeiro ou falso: com a nova regra da ANAC, a companhia aérea não precisa mais dar alimentação no atraso.",
 enquete=["Verdadeiro","Falso"],
 resposta="FALSO! A alimentação a partir de 2 horas continua obrigatória. O que acabou foi a comunicação com 1 hora.",
 legenda="(Story) Use a figurinha de QUIZ. No story seguinte, revele a resposta e direcione para o post P81.", hashtags=""),

dict(id="P83", tipo="post", area="Direito Bancário", titulo="Golpe com transferências fora do seu perfil? O banco deveria ter bloqueado.",
 items=["O STJ condenou um banco que não barrou transferências atípicas feitas por uma idosa vítima do golpe da falsa central","Para o tribunal, seguir orientações do golpista não afasta, por si só, a responsabilidade do banco","Cada caso depende do perfil da conta: guarde extratos, prints e o protocolo do aviso ao banco"],
 ref="STJ, 3ª Turma, REsp 2.281.517 (dez/2026) · STJ, Súmula 479 · CDC, art. 14",
 legenda="Transferências seguidas, valores altos e fora do seu costume: o banco tem o dever de desconfiar.\n\nO STJ decidiu que o banco responde quando valida operações incompatíveis com o perfil do cliente e não detecta nem bloqueia o golpe. No caso, uma idosa enganada por uma falsa ligação do banco fez três transferências que fugiam totalmente do seu padrão. O fato de ela ter seguido as instruções do golpista não livrou o banco.\n\n📌 Salve e mande para seus pais e avós.\n💬 Já recebeu ligação da “central do banco”? Conte."+D,
 hashtags="#golpe #falsacentral #direitobancario #idosos #stj "+H),

dict(id="P84", tipo="post", area="Servidor Público e Concursos", titulo="Pensão alimentícia feita no cartório garante pensão por morte de servidor?",
 items=["A 1ª Turma do STJ reconheceu a pensão por morte à ex-esposa de servidor federal que recebia alimentos fixados na escritura de divórcio","Para a maioria, os alimentos definidos em escritura pública cumprem o requisito da Lei 8.112/90","A decisão trata do regime dos servidores federais; INSS e regimes estaduais e municipais têm regras próprias"],
 ref="STJ, 1ª Turma, REsp 2.170.130 (nov/2026) · Lei 8.112/90, art. 217, II · CPC, art. 733",
 legenda="Divorciou no cartório e ficou combinada uma pensão? Isso pode fazer diferença no futuro.\n\nO STJ decidiu que a ex-esposa de um servidor público federal tem direito à pensão por morte porque recebia pensão alimentícia fixada na escritura do divórcio consensual, feita em cartório. Para a maioria dos ministros, não é preciso que os alimentos tenham sido fixados por um juiz. Atenção: a decisão vale para servidores federais; outros regimes têm regras próprias.\n\n📌 Salve.\n💬 Você sabia que o divórcio pode ser feito em cartório? Comente."+D,
 hashtags="#pensaopormorte #servidorpublico #divorcio #cartorio #stj "+H),

dict(id="P85", tipo="carrossel", area="Direito Previdenciário", titulo="Vai pedir benefício ao INSS? Leve todos os documentos já no primeiro pedido.",
 sub="Uma nova portaria do INSS e a Emenda Constitucional 143/2026 tornaram isso ainda mais importante.",
 slides=[
  dict(h="Exigência tem prazo", txt="Desde a Portaria 1.363/2026, se o INSS pedir documentos e você não responder em 30 dias da ciência, ou responder sem os documentos suficientes, o pedido é encerrado como desistência, sem análise do direito."),
  dict(h="Documento novo na Justiça", txt="A Emenda Constitucional 143/2026 prevê que documentos ou fatos apresentados só no processo judicial levam à suspensão do processo por até 60 dias, para o INSS analisar de novo."),
  dict(h="Outras mudanças da emenda", items=["O juiz que discordar de laudo do INSS deve justificar de forma expressa e específica","Deduções de renda no cálculo do BPC: só na forma que a lei definir","A OAB questiona a emenda no STF (ADI 8074), ainda sem decisão"]),
  dict(h="Como se proteger", items=["Acompanhe o Meu INSS toda semana","Responda às exigências dentro do prazo","Junte CNIS, carteira, laudos e PPP desde o início","Guarde o número do protocolo"]),
 ],
 ref="Portaria DIRBEN/INSS 1.363/2026, arts. 105, § 3º, e 110, § 4º · EC 143/2026 (art. 195, §§ 20, 23 e 24, da CF) · STF, Tema 350",
 legenda="Pedido no INSS não é lugar para deixar documento para depois.\n\nDesde novembro, quem não cumpre uma exigência do INSS em 30 dias tem o pedido encerrado como desistência. E a Emenda Constitucional 143, publicada em dezembro, prevê que documento apresentado só na Justiça pode suspender o processo por até 60 dias para nova análise do INSS. Resultado: quem organiza tudo desde o primeiro pedido economiza tempo.\n\n➡️ Arraste e veja como se proteger.\n📌 Salve e mande para quem vai se aposentar.\n💬 Dúvidas? Comente."+D,
 hashtags="#inss #meuinss #aposentadoria #bpc #previdencia "+H,
 reels="GANCHO: “Deixou documento para depois no INSS? Pode perder o pedido.” · MEIO: exigência = 30 dias ou desistência + documento novo só na Justiça suspende o processo por até 60 dias + junte tudo no primeiro pedido · FINAL: “Salva e confere o seu Meu INSS hoje.”"),

dict(id="P86", tipo="arte", formato="post", area="Frases do Direito", titulo="Constituição: a saúde é direito de todos (art. 196)",
 pages=[("citacao", (1080, 1350, CF9_196, "CONSTITUIÇÃO FEDERAL", "ART. 196"))],
 legenda="Saúde é direito de todos e dever do Estado. Está no artigo 196 da Constituição.\n\nE, quando a saúde é prestada por um plano particular, o contrato também tem limites: a lei e o Código de Defesa do Consumidor protegem quem paga em dia e depende do tratamento.\n\n💬 Você conhecia esse artigo? Comente."+D,
 hashtags="#constituicao #saude #sus #frasesdodireito #direitoasaude "+H),
]
