# -*- coding: utf-8 -*-
# Lote 8 — pesquisa de dez/2026 (Lei 15.371/2026 salário-paternidade; Resolução BCB 639/2026 limite noturno;
# Portaria Conjunta MPS/INSS 48/2026 afastamento protetivo; Lei 14.717/2023 pensão a órfãos do feminicídio;
# STJ REsp 1.728.623-SP publicidade infantil; STJ REsp 2.265.605-DF arrolamento sumário; CF art. 226, § 8º).
# Conteúdo EDUCATIVO, sem casos do escritório.
from conteudo import HASHTAGS_BASE as H
D = "\n\nConteúdo informativo. Cada caso exige análise individual."

CF8_226 = "O Estado assegurará a assistência<br>à família na pessoa de cada um<br>dos que a integram, criando<br>mecanismos para coibir a violência<br>no âmbito de suas relações."

POSTS8 = [
dict(id="P74", tipo="carrossel", area="Direito Previdenciário", titulo="Vai ser pai em 2027? A licença-paternidade dobra e vira benefício previdenciário.",
 sub="A Lei 15.371/2026 cria o salário-paternidade a partir de 1º de janeiro de 2027.",
 slides=[
  dict(h="O que muda", items=["Hoje: 5 dias de licença","2027: 10 dias","2028: 15 dias","2029: 20 dias, se cumprida a meta fiscal da LDO"]),
  dict(h="Quem paga", txt="Para o empregado, a empresa paga o salário-paternidade e é reembolsada pela Previdência. Para doméstico, avulso, contribuinte individual, MEI, segurado especial e facultativo, o pagamento é feito direto pelo INSS."),
  dict(h="Proteções da nova lei", items=["Vale também para adoção e guarda judicial","Acréscimo de 1/3 se a criança tiver deficiência","Proibida a dispensa sem justa causa até 1 mês após a licença","Aviso ao empregador com 30 dias de antecedência"]),
  dict(h="Como se preparar", items=["Avise a empresa sobre a data prevista do parto ou da adoção","Mantenha as contribuições ao INSS em dia","Confira seus vínculos no Meu INSS","Guarde a certidão de nascimento ou o termo de guarda"]),
 ],
 ref="Lei 15.371/2026 (vigência em 01/01/2027) · Lei 8.213/91, arts. 73-A a 73-H · CLT, arts. 392-D e 473",
 legenda="Vai ser pai no ano que vem? Então essa notícia é para você.\n\nA partir de 1º de janeiro de 2027, a licença-paternidade passa de 5 para 10 dias, sobe para 15 em 2028 e pode chegar a 20 em 2029. E o pai passa a ter um benefício próprio, o salário-paternidade, pago pela empresa com reembolso da Previdência ou direto pelo INSS, conforme o tipo de segurado. A lei também protege o emprego até um mês depois da licença.\n\n➡️ Arraste e veja os detalhes.\n📌 Salve e mande para o futuro papai.\n💬 Dúvidas? Comente."+D,
 hashtags="#licencapaternidade #salariopaternidade #inss #paternidade #leinova "+H,
 reels="GANCHO: “Vai ser pai em 2027? Sua licença vai dobrar.” · MEIO: 5 → 10 dias em 2027, 15 em 2028, até 20 em 2029 + salário-paternidade pago pela empresa ou pelo INSS + estabilidade até 1 mês depois · FINAL: “Marca o futuro papai nos comentários.”"),

dict(id="P75", tipo="post", area="Direito Bancário", titulo="Dinheiro recebido à noite ou no fim de semana terá limite de uso.",
 items=["Valores recebidos das 20h às 6h, em fins de semana e feriados: uso de até R$ 7 mil (pessoa física e MEI)","O excesso fica liberado às 6h do próximo dia útil; o saldo que você já tinha não conta","Obrigatória a partir de 1º/03/2027; dá para pedir ao banco um limite maior"],
 ref="Resolução BCB nº 639/2026 (anunciada em 18/12/2026)",
 legenda="O Banco Central criou uma trava para dificultar a fuga do dinheiro de golpes.\n\nA partir de março de 2027, o dinheiro que você receber à noite, no fim de semana ou no feriado só poderá ser usado até R$ 7 mil antes do próximo dia útil. O restante fica liberado às 6h do primeiro dia útil seguinte. A ideia é impedir que golpistas espalhem rapidamente o dinheiro por várias contas. Quem precisa movimentar mais pode pedir um limite maior ao banco.\n\n📌 Salve e avise quem vende ou recebe à noite.\n💬 Essa regra vai afetar você? Comente."+D,
 hashtags="#bancocentral #pix #golpe #direitobancario #seguranca "+H),

dict(id="P76", tipo="carrossel", area="Violência Doméstica", titulo="Afastada do trabalho por violência doméstica? O INSS paga até 6 meses.",
 sub="O Benefício Lei Maria da Penha garante renda à segurada afastada por ordem judicial.",
 slides=[
  dict(h="O que é", txt="Quando o juiz determina o afastamento da mulher do trabalho para protegê-la, a Lei Maria da Penha garante a manutenção do vínculo por até 6 meses. Desde outubro de 2026, o INSS paga um benefício nesse período."),
  dict(h="Requisitos", items=["Ser segurada do INSS (qualquer categoria)","Ter decisão judicial que determine o afastamento","Sem carência","Sem perícia médica"]),
  dict(h="Quem paga e quanto", txt="Para a empregada, a empresa paga os primeiros 15 dias e o INSS paga a partir do 16º. Para as demais seguradas, o INSS paga desde o início. O valor segue o cálculo do auxílio por incapacidade temporária."),
  dict(h="Como pedir", items=["Pelo Meu INSS ou pelo telefone 135","Tenha em mãos a decisão judicial de afastamento","Confira seus vínculos e contribuições no CNIS","Em perigo, ligue 190; para orientação, ligue 180"]),
 ],
 ref="Lei 11.340/06 (Maria da Penha), art. 9º, § 2º, II · Portaria Conjunta MPS/INSS nº 48/2026",
 legenda="Ninguém deveria escolher entre a própria segurança e o sustento.\n\nQuando a Justiça determina o afastamento da mulher do trabalho por violência doméstica, ela tem o emprego mantido por até seis meses. E, desde outubro de 2026, o INSS paga um benefício nesse período, sem carência e sem perícia: basta a decisão judicial e a qualidade de segurada. Para quem tem carteira assinada, a empresa paga os primeiros 15 dias.\n\n➡️ Arraste e veja como pedir.\n🔁 Compartilhe: pode ajudar alguém perto de você.\n📞 Em perigo, ligue 190. Para orientação, ligue 180."+D,
 hashtags="#mariadapenha #violenciadomestica #inss #direitosdamulher #ligue180 "+H,
 reels="GANCHO: “Foi afastada do trabalho por medida protetiva? O INSS paga.” · MEIO: até 6 meses + sem carência e sem perícia + empresa paga 15 dias e o INSS o resto + pedido no Meu INSS com a decisão do juiz · FINAL: “Compartilha. Essa informação pode salvar alguém.”"),

dict(id="S14", tipo="story", area="Quiz", titulo="Verdadeiro ou falso: a partir de 2027, a licença-paternidade passa de 5 para 10 dias.",
 enquete=["Verdadeiro","Falso"],
 resposta="VERDADEIRO! A Lei 15.371/2026 garante 10 dias em 2027, 15 em 2028 e até 20 em 2029.",
 legenda="(Story) Use a figurinha de QUIZ. No story seguinte, revele a resposta e direcione para o post P74.", hashtags=""),

dict(id="P77", tipo="post", area="Direito Previdenciário", titulo="Filhos de vítimas de feminicídio têm direito a pensão do INSS.",
 items=["Pensão especial de 1 salário mínimo, dividida entre os filhos ou dependentes menores de 18 anos","Renda por pessoa da família de até 1/4 do salário mínimo e CadÚnico atualizado; a mãe não precisava contribuir ao INSS","Basta comprovar o feminicídio (inquérito, denúncia ou decisão judicial); o pedido é feito pelo Meu INSS ou pelo 135"],
 ref="Lei 14.717/2023 · Portaria PRES/INSS nº 1.961/2026 · gov.br: Pensão Especial – Dependentes de Vítimas de Feminicídio",
 legenda="Quem perdeu a mãe para o feminicídio tem direito a uma pensão especial.\n\nOs filhos e dependentes menores de 18 anos recebem um salário mínimo por mês, dividido entre eles, se a renda da família for de até 1/4 do salário mínimo por pessoa. Não precisa de condenação definitiva: documentos como o inquérito ou a denúncia servem de prova. Quem participou do crime não pode ser o representante da criança.\n\n🔁 Compartilhe: muitas famílias não sabem desse direito.\n📌 Salve."+D,
 hashtags="#feminicidio #pensaoespecial #inss #orfaosdofeminicidio #direitosdacrianca "+H),

dict(id="P78", tipo="post", area="Direito do Consumidor", titulo="Propaganda de alimento feita para crianças? O STJ disse que é abusiva.",
 items=["A 4ª Turma do STJ manteve multa do Procon contra publicidade de alimentos dirigida ao público infantil","A propaganda que se aproveita da falta de julgamento e experiência da criança é abusiva (CDC, art. 37, § 2º)","Viu algo assim? É possível denunciar ao Procon, ao Ministério Público ou ao Conar"],
 ref="STJ, 4ª Turma, REsp 1.728.623/SP (julg. 01/12/2026) · CDC, arts. 37, § 2º, e 39, IV",
 legenda="Brinquedo de brinde, personagem de desenho e “colecione todos”: a propaganda é para os pais ou para as crianças?\n\nO STJ manteve a multa aplicada pelo Procon a uma empresa de alimentos por publicidade voltada ao público infantil. Para o tribunal, a criança ainda não tem maturidade para avaliar a propaganda, e explorar isso é prática abusiva proibida pelo Código de Defesa do Consumidor.\n\n📌 Salve.\n💬 Você já se sentiu pressionado pelo pedido dos filhos por causa de uma propaganda? Conte."+D,
 hashtags="#direitodoconsumidor #publicidadeinfantil #procon #criancas #stj "+H),

dict(id="P79", tipo="post", area="Sucessões", titulo="Inventário simplificado: dívida de tributo parcelada não trava a partilha.",
 items=["No arrolamento sumário, a partilha pode ser homologada com certidão positiva com efeito de negativa dos tributos do espólio","Isso vale, por exemplo, quando a dívida está parcelada ou suspensa; o ITCMD segue regra própria","Se o tributo não for pago, os herdeiros respondem até o limite do que receberam"],
 ref="STJ, 2ª Turma, REsp 2.265.605/DF (julg. 03/11/2026) · CPC, art. 659 · CTN, arts. 192 e 206",
 legenda="Seu pai deixou um IPTU atrasado e a família acha que o inventário vai ficar parado?\n\nO STJ decidiu que, no inventário simplificado (arrolamento sumário), basta a certidão positiva com efeito de negativa, aquela emitida quando a dívida está parcelada ou com a cobrança suspensa, para o juiz homologar a partilha. Mas atenção: a dívida não some. Se não for paga, os herdeiros respondem por ela até o valor que herdaram.\n\n📌 Salve e mande para quem está cuidando de um inventário."+D,
 hashtags="#inventario #heranca #sucessoes #partilha #stj "+H),

dict(id="P80", tipo="arte", formato="post", area="Frases do Direito", titulo="Constituição: proteção contra a violência na família (art. 226, § 8º)",
 pages=[("citacao", (1080, 1350, CF8_226, "CONSTITUIÇÃO FEDERAL", "ART. 226, § 8º"))],
 legenda="A Constituição manda o Estado criar mecanismos para coibir a violência dentro da família.\n\nÉ dessa ordem que nascem a Lei Maria da Penha, as medidas protetivas e, desde 2026, o benefício do INSS para a mulher afastada do trabalho por violência doméstica.\n\n📞 Em perigo, ligue 190. Para orientação, ligue 180.\n💬 Você conhecia esse artigo? Comente."+D,
 hashtags="#constituicao #mariadapenha #familia #frasesdodireito #violenciadomestica "+H),
]
