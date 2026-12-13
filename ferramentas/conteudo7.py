# -*- coding: utf-8 -*-
# Lote 7 — pesquisa de dez/2026 (STJ REsp 2.106.293 milhas na herança; STJ REsp 2.294.561 exclusão de perfil;
# STJ Tema 1.352 período de graça; STJ REsp 2.016.029/MG contrato com analfabeto; STJ AREsp 2.983.084 usucapião
# entre herdeiros; Lei 15.438/2026 prazo de representação; CF art. 5º, XXX). Conteúdo EDUCATIVO, sem casos do escritório.
from conteudo import HASHTAGS_BASE as H
D = "\n\nConteúdo informativo. Cada caso exige análise individual."

CF7_XXX = "É garantido<br>o direito de herança."

POSTS7 = [
dict(id="P67", tipo="carrossel", area="Sucessões", titulo="Milhas aéreas entram na herança? O STJ disse que sim.",
 sub="As milhas com valor econômico fazem parte do patrimônio e passam aos herdeiros.",
 slides=[
  dict(h="O que o STJ decidiu", txt="Em dezembro de 2026, a 3ª Turma do STJ decidiu que milhas de programas de fidelidade, por terem valor econômico, integram o patrimônio do titular e podem ser transmitidas por herança."),
  dict(h="E a cláusula que cancela tudo?", txt="A Turma manteve a decisão que considerou abusiva a cláusula do programa que encerrava a conta e cancelava os pontos com a morte do titular (CDC, art. 51, IV)."),
  dict(h="O que não passa aos herdeiros", items=["Benefícios pessoais, sem valor de mercado","Acesso a sala VIP","Prioridade no embarque","Franquia extra de bagagem"]),
  dict(h="O que a família deve fazer", items=["Consultar o saldo e a validade das milhas","Avisar o programa sobre o falecimento","Incluir as milhas no inventário ou na partilha","Guardar extratos, certidão de óbito e protocolos"]),
 ],
 ref="STJ, 3ª Turma, REsp 2.106.293 (dez/2026) · CC, arts. 1.784 e 1.791 · CDC, art. 51, IV",
 legenda="Quando alguém morre, o que acontece com as milhas que ele juntou?\n\nO STJ decidiu que as milhas com valor econômico fazem parte do patrimônio da pessoa e podem ir para os herdeiros. A cláusula que simplesmente cancelava tudo com a morte do titular foi considerada abusiva. Benefícios pessoais, como sala VIP e prioridade no embarque, podem acabar com o titular.\n\n➡️ Arraste e veja o que fazer.\n📌 Salve e compartilhe com quem está cuidando de um inventário.\n💬 Você sabia disso? Comente."+D,
 hashtags="#milhas #heranca #inventario #sucessoes #direitodoconsumidor "+H,
 reels="GANCHO: “Seu pai morreu e deixou 200 mil milhas. Elas somem?” · MEIO: STJ: milhas com valor econômico entram na herança + cláusula de cancelamento é abusiva + sala VIP e prioridade não passam · FINAL: “Inclui as milhas no inventário e salva esse vídeo.”"),

dict(id="S13", tipo="story", area="Quiz", titulo="Verdadeiro ou falso: quando o titular morre, as milhas aéreas dele são canceladas e a família perde tudo.",
 enquete=["Verdadeiro","Falso"],
 resposta="FALSO! O STJ decidiu que milhas com valor econômico entram na herança (REsp 2.106.293).",
 legenda="(Story) Use a figurinha de QUIZ. No story seguinte, revele a resposta e direcione para o post P67.", hashtags=""),

dict(id="P68", tipo="carrossel", area="Direito Digital", titulo="A plataforma apagou seu perfil sem explicar? Ela precisa provar o motivo.",
 sub="O STJ decidiu que excluir conta sem motivo, sem aviso e sem defesa é ato ilícito.",
 slides=[
  dict(h="O caso no STJ", txt="Um canal foi excluído de uma plataforma de vídeos sem explicação clara. Em dezembro de 2026, a 3ª Turma do STJ decidiu que a exclusão unilateral sem motivo, aviso prévio e direito de defesa é ato ilícito."),
  dict(h="O que a plataforma deve fazer", items=["Informar qual regra foi violada","Mostrar a prova da violação","Avisar o usuário antes","Permitir que ele se defenda"]),
  dict(h="Quem tem de provar?", txt="A plataforma. O STJ afirmou que o ônus de demonstrar a infração é de quem exclui o perfil, por força da boa-fé objetiva que rege o contrato com o usuário."),
  dict(h="Se acontecer com você", items=["Tire prints do perfil e das mensagens","Guarde e-mails e protocolos de recurso","Use o canal de contestação da plataforma","Anote seguidores, vendas e prejuízos"]),
 ],
 ref="STJ, 3ª Turma, REsp 2.294.561 (dez/2026) · Marco Civil da Internet (Lei 12.965/14) · CC, art. 422",
 legenda="Seu perfil ou canal sumiu de uma hora para outra, sem explicação?\n\nO STJ decidiu que a plataforma não pode excluir uma conta sem dizer o motivo, sem avisar e sem dar chance de defesa. E mais: é a plataforma que precisa provar a violação das regras. Isso vale muito para quem trabalha e vende pelas redes.\n\n➡️ Arraste e veja como se proteger.\n🔁 Compartilhe com quem vive das redes sociais.\n💬 Já perdeu uma conta assim? Conte nos comentários."+D,
 hashtags="#redessociais #contabloqueada #instagram #youtube #direitodigital "+H,
 reels="GANCHO: “Apagaram seu perfil sem explicar nada? Isso pode ser ilegal.” · MEIO: STJ: exclusão sem motivo, aviso e defesa é ato ilícito + a plataforma tem de provar a violação + guarde prints e protocolos · FINAL: “Salva e manda pra quem vende pelo Instagram.”"),

dict(id="P69", tipo="post", area="Direito Previdenciário", titulo="Contribuiu mais de 120 meses ao INSS? Sua proteção depois do desemprego pode ser maior.",
 items=["Quem já pagou mais de 120 contribuições sem perder a qualidade de segurado tem o “período de graça” estendido para até 24 meses","Em 11/11/2026 o STJ decidiu que essa extensão se incorpora ao seu histórico de forma permanente (Tema 1.352)","Saiu e voltou ao trabalho? A extensão continua valendo, sem precisar juntar outras 120 contribuições"],
 ref="STJ, 1ª Seção, Tema 1.352 (REsp 2.189.004/SP, julg. 11/11/2026) · Lei 8.213/91, art. 15, II e §§ 1º e 2º",
 legenda="Ficou sem emprego e parou de contribuir? Você pode continuar protegido pelo INSS por mais tempo do que imagina.\n\nO chamado período de graça é o tempo em que a pessoa mantém a qualidade de segurado mesmo sem pagar. Quem já tem mais de 120 contribuições tem esse prazo estendido, e o STJ decidiu que essa vantagem não se perde depois: ela acompanha o segurado nas próximas vezes em que ficar sem contribuir. Somada à prorrogação para quem está desempregado, a proteção pode chegar a 36 meses.\n\n📌 Salve e confira seu CNIS no Meu INSS.\n🔁 Compartilhe com quem está desempregado."+D,
 hashtags="#inss #periododegraca #desempregado #previdenciario #stj "+H),

dict(id="P70", tipo="post", area="Direito Bancário", titulo="Empréstimo feito por quem não sabe ler precisa de formalidades. Sem elas, pode ser anulado.",
 items=["Contrato com pessoa que não sabe ler nem escrever deve ser assinado a rogo (por alguém de confiança) e por duas testemunhas","Só cartão, chip e senha não bastam, segundo a 3ª Turma do STJ","Sem essas formalidades, o contrato pode ser invalidado e os descontos devolvidos"],
 ref="STJ, 3ª Turma, REsp 2.016.029/MG e AREsp 3.101.046/PB (2026) · CC, art. 595 · CDC, arts. 6º, III, e 39, IV",
 legenda="Seu pai, sua mãe ou seus avós não sabem ler e apareceu um empréstimo no benefício?\n\nO STJ tem decidido que o contrato com pessoa analfabeta precisa seguir formalidades: assinatura a rogo e duas testemunhas. Usar só cartão e senha não é suficiente. Sem isso, o empréstimo pode ser anulado e os valores descontados podem ter de ser devolvidos.\n\n📌 Salve e confira o extrato do benefício no Meu INSS.\n🔁 Compartilhe com quem cuida de idosos na família."+D,
 hashtags="#emprestimoconsignado #analfabeto #inss #direitobancario #idosos "+H),

dict(id="P71", tipo="carrossel", area="Direito Imobiliário", titulo="Mora há anos na casa da família? Isso, sozinho, não dá direito à usucapião.",
 sub="O STJ decidiu que o herdeiro precisa provar que agia como único dono, e não por tolerância da família.",
 slides=[
  dict(h="O caso", txt="Um descendente morou por décadas em imóvel da família e pediu usucapião extraordinária. A 4ª Turma do STJ negou: o tempo de ocupação, por si só, não basta."),
  dict(h="O que faltou", txt="Faltou provar a posse com intenção de dono (animus domini). Quando a família permite que um parente more no imóvel, há mera tolerância, que não gera usucapião."),
  dict(h="Usucapião entre herdeiros é proibida?", txt="Não. Mas é excepcional: o herdeiro precisa mostrar que exerceu a posse com exclusividade, como dono, sem oposição e reconhecido assim pelos demais."),
  dict(h="O caminho mais seguro", items=["Fazer o inventário e a partilha","Negociar a compra das partes dos irmãos","Formalizar acordos por escrito","Guardar comprovantes de IPTU, reformas e contas"]),
 ],
 ref="STJ, 4ª Turma, AREsp 2.983.084 (notícia de 30/09/2026) · CC, arts. 1.238 e 1.784",
 legenda="Você mora há muitos anos na casa que era dos seus pais? Isso não faz de você o único dono.\n\nO STJ decidiu que morar por longo tempo no imóvel da família não basta para a usucapião. É preciso provar que a posse era de dono, e não um favor ou uma tolerância dos parentes. Na maioria dos casos, o caminho é o inventário e a partilha, ou um acordo entre os herdeiros.\n\n➡️ Arraste e entenda.\n📌 Salve e mande para os seus irmãos."+D,
 hashtags="#usucapiao #heranca #inventario #imoveis #direitoimobiliario "+H,
 reels="GANCHO: “Mora há 20 anos na casa dos seus pais? Ela ainda não é só sua.” · MEIO: STJ: tempo de ocupação não basta + precisa de posse de dono, não tolerância + inventário e acordo entre irmãos · FINAL: “Manda esse vídeo no grupo da família.”"),

dict(id="P72", tipo="post", area="Violência Doméstica", titulo="Violência contra a mulher: o prazo para representar agora é de 12 meses.",
 items=["A Lei 15.438/2026 dobrou de 6 para 12 meses o prazo para a vítima apresentar queixa ou representação nos crimes de violência doméstica e familiar contra a mulher","Vale para fatos ocorridos a partir de 19/06/2026","Lesão corporal no ambiente doméstico não depende de representação: a polícia e o Ministério Público agem mesmo sem ela"],
 ref="Lei 15.438/2026 · CP, art. 103 · CPP, art. 38 · Lei 11.340/06 (Maria da Penha), art. 16-A · STJ, Súmula 542",
 legenda="Romper o ciclo da violência leva tempo. A lei reconheceu isso.\n\nDesde junho de 2026, a mulher vítima de violência doméstica tem 12 meses, e não mais 6, para decidir se apresenta a queixa ou a representação contra o agressor nos crimes que dependem dela. Nos casos de lesão corporal, a investigação não depende da vontade da vítima.\n\n📞 Em perigo, ligue 190. Para orientação e denúncia, ligue 180.\n🔁 Compartilhe: essa informação pode ajudar alguém perto de você."+D,
 hashtags="#mariadapenha #violenciadomestica #ligue180 #direitosdamulher #leinova "+H),

dict(id="P73", tipo="arte", formato="post", area="Frases do Direito", titulo="Constituição: direito de herança (art. 5º, XXX)",
 pages=[("citacao", (1080, 1350, CF7_XXX, "CONSTITUIÇÃO FEDERAL", "ART. 5º, XXX"))],
 legenda="A herança é um direito fundamental, garantido pela Constituição.\n\nÉ por isso que bens, dinheiro e até direitos com valor econômico, como as milhas aéreas, segundo o STJ, passam para os herdeiros. Para que isso aconteça com segurança, o caminho é o inventário.\n\n💬 Sua família já fez o inventário? Comente."+D,
 hashtags="#constituicao #heranca #inventario #frasesdodireito #sucessoes "+H),
]
