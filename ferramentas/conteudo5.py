# -*- coding: utf-8 -*-
# Lote 5 — pesquisa de nov/2026 (STF Temas 1.218, 1.308 e 1.324; STJ REsp 2.279.683 e REsp 2.280.772; STF ADPF 1236; CDC). Conteúdo EDUCATIVO, sem casos do escritório.
from conteudo import HASHTAGS_BASE as H
D = "\n\nConteúdo informativo. Cada caso exige análise individual."

CF5_XXXV = "A lei não excluirá da apreciação<br>do Poder Judiciário lesão<br>ou ameaça a direito."

POSTS5 = [
dict(id="P55", tipo="carrossel", area="Servidor Público e Concursos", titulo="Piso dos professores: o que o STF decidiu.",
 sub="Em novembro de 2026 o Supremo definiu como estados e municípios devem pagar o piso do magistério.",
 slides=[
  dict(h="Piso atualizado é obrigatório", txt="Estados, DF e municípios devem pagar o valor atualizado do piso nacional do magistério, fixado todo ano por ato do Governo Federal. Não basta a lei antiga do município."),
  dict(h="Se o ente não reajustar", txt="Se o vencimento inicial não for ajustado até o fim do ano em que saiu a atualização federal, a Justiça pode determinar o pagamento do valor correto, mesmo sem lei local."),
  dict(h="E o resto da carreira?", txt="O piso vale para o vencimento inicial. O reflexo nos demais níveis e classes depende do plano de carreira de cada ente. O STF deu 24 meses para os governos tratarem disso."),
  dict(h="Professor temporário", items=["Também tem direito ao piso (STF, Tema 1.308)","Onde ainda não é pago, vale a partir de 1º/01/2027","Confira seu contracheque e a lei do seu plano de carreira","Guarde contratos e fichas financeiras"]),
 ],
 ref="STF, Temas 1.324 (ARE 1.502.069) e 1.218 (RE 1.326.541), julg. 26/11/2026 · Tema 1.308 (ARE 1.487.739) · Lei 11.738/2008",
 legenda="Professor da rede pública: o STF decidiu como o piso deve ser pago.\n\nNo dia 26 de novembro, o Supremo fixou que estados e municípios devem seguir o valor atualizado do piso nacional e que, se não reajustarem até o fim do ano, a Justiça pode mandar pagar. O piso vale para o vencimento inicial; os reflexos na carreira dependem da lei de cada ente. E os professores temporários passam a ter direito ao piso a partir de janeiro de 2027 onde ele ainda não é pago.\n\n➡️ Arraste e entenda cada ponto.\n📌 Salve e mande no grupo dos professores da sua escola."+D,
 hashtags="#pisodosprofessores #professor #magisterio #stf #servidorpublico "+H,
 reels="GANCHO: “Professor, o STF decidiu sobre o seu piso.” · MEIO: piso atualizado é obrigatório + Justiça pode mandar pagar se não reajustar + temporários a partir de 2027 · FINAL: “Confere seu contracheque e manda pros colegas.”"),

dict(id="P56", tipo="carrossel", area="Direito do Consumidor", titulo="Proteção veicular negou o conserto? O STJ limitou as negativas.",
 sub="Associações de proteção veicular também precisam respeitar o Código de Defesa do Consumidor.",
 slides=[
  dict(h="CDC se aplica", txt="Em outubro de 2026, a 3ª Turma do STJ decidiu que o Código de Defesa do Consumidor vale para associações de proteção veicular, mesmo sem fins lucrativos."),
  dict(h="Prazo de 30 minutos", txt="É abusiva a cláusula que tira a cobertura de forma automática se o acidente não for comunicado em 30 minutos. O associado deve avisar sem demora injustificada, e cada caso deve ser analisado."),
  dict(h="Saiu do local do acidente?", txt="Também é abusivo perder a proteção só por ter deixado o local. A pessoa pode precisar de atendimento médico ou estar em risco. O que importa é se houve prejuízo real à apuração."),
  dict(h="Se a cobertura for negada", items=["Peça a negativa por escrito","Guarde boletim de ocorrência, fotos e protocolos","Comunique o acidente o quanto antes","Leia o regulamento da associação"]),
 ],
 ref="STJ, 3ª Turma, REsp 2.279.683/RS (Inf. 907, out/2026) · CDC, arts. 51 e 54",
 legenda="Tem proteção veicular por associação? Uma decisão do STJ mudou o jogo.\n\nA 3ª Turma entendeu que o CDC se aplica a essas associações e considerou abusivas as cláusulas que cortam a cobertura automaticamente por não avisar o acidente em 30 minutos ou por sair do local. Comunicar o acidente continua sendo obrigação do associado, mas a negativa não pode ser automática.\n\n➡️ Arraste e veja o que fazer.\n🚗🏍️ Compartilhe com motoristas, motoboys e entregadores."+D,
 hashtags="#protecaoveicular #associacao #direitodoconsumidor #stj #motorista "+H,
 reels="GANCHO: “A proteção veicular negou porque você não avisou em 30 minutos?” · MEIO: CDC se aplica + cláusula dos 30 minutos é abusiva + sair do local não tira a cobertura · FINAL: “Pede a negativa por escrito e salva esse vídeo.”"),

dict(id="P57", tipo="post", area="Direito Bancário", titulo="Dá para cancelar o débito automático do empréstimo? O STJ vai decidir.",
 items=["A 2ª Seção do STJ vai fixar se o correntista pode revogar sozinho a autorização de débito automático das parcelas de um empréstimo comum","Os recursos sobre o tema estão suspensos até o julgamento","Atenção: cancelar o débito não apaga a dívida. A parcela continua devida e o atraso gera juros e multa"],
 ref="STJ, 2ª Seção, REsp 2.280.772 (afetado em 11/11/2026) · Resolução CMN 4.790/2020 · STJ, Tema 1.085",
 legenda="O banco desconta a parcela do empréstimo direto da sua conta? O STJ vai decidir se você pode cancelar essa autorização.\n\nHoje há decisões dos dois lados: uma Turma entende que o correntista pode revogar o débito automático; outra só admite com justa causa. A 2ª Seção vai dar a palavra final, e os recursos estão suspensos. Isso não vale para o consignado em folha, que tem regra própria.\n\n📌 Salve e acompanhe.\n💬 O banco já descontou da sua conta mais do que você esperava? Comente."+D,
 hashtags="#debitoautomatico #emprestimo #direitobancario #stj #superendividamento "+H),

dict(id="P58", tipo="post", area="Direito Previdenciário", titulo="Desconto de associação no benefício do INSS? Há acordo para devolver.",
 items=["Descontos de mensalidade de associação ou sindicato que você não autorizou são indevidos","Em 2026 o STF homologou acordo entre AGU, INSS, MPF, DPU e OAB para ressarcir os aposentados e pensionistas lesados","Confira o extrato do benefício no Meu INSS e conteste pelo app ou pela Central 135"],
 ref="STF, ADPF 1.236 (acordo homologado em 2026) · Lei 8.213/91, art. 115, V · CDC, art. 42",
 legenda="Aposentado ou pensionista: olhe o seu extrato do INSS.\n\nMilhares de beneficiários tiveram descontos de associações sem autorização. O STF homologou um acordo para devolver esses valores, e quem ainda não contestou pode fazer isso pelo Meu INSS ou pela Central 135. Desconfie de quem cobra para “liberar” a devolução.\n\n📌 Salve e confira o extrato dos seus pais e avós.\n🔁 Compartilhe no grupo da família."+D,
 hashtags="#inss #descontoindevido #aposentado #pensionista #previdenciario "+H),

dict(id="P59", tipo="post", area="Direito do Consumidor", titulo="Comprou na Black Friday e se arrependeu? Veja seus 7 dias.",
 items=["Compra feita fora da loja física (site, app, telefone, WhatsApp) pode ser desistida em até 7 dias, sem precisar justificar","A devolução inclui o valor pago e o frete, com correção","Na loja física, a troca por arrependimento depende da política da loja, salvo defeito"],
 ref="CDC, art. 49 · Decreto 7.962/2013, art. 5º",
 legenda="Passou a Black Friday e bateu o arrependimento? A lei pode estar do seu lado.\n\nO direito de arrependimento vale para compras feitas fora do estabelecimento, como na internet: são 7 dias a partir da compra ou do recebimento do produto, com devolução integral do que foi pago. Faça o pedido por escrito e guarde o protocolo.\n\n📌 Salve para as compras de fim de ano.\n💬 Já desistiu de uma compra online? Conta como foi."+D,
 hashtags="#blackfriday #direitodearrependimento #comprasonline #direitodoconsumidor #cdc "+H),

dict(id="S11", tipo="story", area="Quiz", titulo="Verdadeiro ou falso: o direito de arrependimento de 7 dias vale também para compras feitas na loja física.",
 enquete=["Verdadeiro","Falso"],
 resposta="FALSO! Os 7 dias valem para compras fora da loja, como pela internet (CDC, art. 49).",
 legenda="(Story) Use a figurinha de QUIZ. No story seguinte, revele a resposta e direcione para o post P59.", hashtags=""),

dict(id="P60", tipo="arte", formato="post", area="Frases do Direito", titulo="Constituição: acesso à Justiça (art. 5º, XXXV)",
 pages=[("citacao", (1080, 1350, CF5_XXXV, "CONSTITUIÇÃO FEDERAL", "ART. 5º, XXXV"))],
 legenda="Esse é o princípio do acesso à Justiça: nenhuma lei pode impedir você de levar ao Judiciário uma lesão ou ameaça ao seu direito.\n\nÉ por causa dele que qualquer cidadão pode questionar uma decisão de banco, empresa, plano de saúde ou do próprio Poder Público.\n\n💬 Você conhecia esse direito? Comente."+D,
 hashtags="#constituicao #acessoajustica #direitosfundamentais #frasesdodireito #cidadania "+H),
]
