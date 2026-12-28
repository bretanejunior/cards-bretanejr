# -*- coding: utf-8 -*-
"""Gera o site estático (docs/) do escritório Bretane Júnior para o GitHub Pages."""
import os, re, sys, html, datetime
import markdown
sys.path.insert(0, os.path.dirname(__file__))
from marca import simbolo
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(R, "docs")
# Endereço atual do site. Quando o domínio for registrado, trocar aqui e criar o CNAME.
DOM = os.environ.get("SITE_DOM", "https://bretanejunior.adv.br")
CNAME = os.environ.get("SITE_CNAME", "bretanejunior.adv.br")
open(os.path.join(D, "img", "simbolo.svg"), "w").write(simbolo(270, uid="w"))
CSS = """:root{--navy:#0D2033;--navy2:#071422;--gold:#C9A66B;--ivory:#F7F3EA;--ink:#1B2430;--muted:#5B6573}
*{box-sizing:border-box}body{margin:0;font-family:Georgia,'Times New Roman',serif;color:var(--ink);background:var(--ivory);line-height:1.65;font-size:18px}
a{color:#7A5A26}header{background:var(--navy);color:var(--ivory)}
.wrap{max-width:960px;margin:0 auto;padding:0 20px}
.top{display:flex;align-items:center;justify-content:space-between;gap:12px 16px;padding:14px 20px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:12px;color:var(--ivory);text-decoration:none}
.brand img{height:54px}.brand b{display:block;font-family:Arial,sans-serif;letter-spacing:.14em;font-size:17px}
.brand small{font-family:Arial,sans-serif;font-size:11px;letter-spacing:.12em;color:var(--gold)}
nav a{color:var(--ivory);text-decoration:none;font-family:Arial,sans-serif;font-size:15px;margin-left:18px}nav a:hover{color:var(--gold)}
.hero{background:linear-gradient(160deg,var(--navy),var(--navy2));color:var(--ivory);padding:64px 0 72px}
.hero h1{font-size:40px;line-height:1.2;margin:0 0 14px;font-weight:normal}.hero p{max-width:640px;color:#D9D3C6}
.btn{display:inline-block;margin-top:18px;padding:12px 22px;border:1px solid var(--gold);color:var(--gold);text-decoration:none;font-family:Arial,sans-serif;font-size:15px;letter-spacing:.05em}
main{padding:44px 0 60px}h2{font-weight:normal;font-size:28px;border-bottom:1px solid #D8CBB0;padding-bottom:6px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px}
.card{background:#fff;border-top:3px solid var(--gold);padding:18px 20px;box-shadow:0 1px 3px rgba(0,0,0,.06)}
.card h3{margin:0 0 6px;font-size:20px;font-weight:normal}.card p{margin:0;font-size:16px;color:var(--muted)}
article h1{font-size:34px;line-height:1.25;font-weight:normal}article .meta{color:var(--muted);font-family:Arial,sans-serif;font-size:14px}
.aviso{font-size:14px;color:var(--muted);border-left:3px solid var(--gold);padding-left:12px;margin-top:32px}
footer{background:var(--navy2);color:#B9B2A3;font-family:Arial,sans-serif;font-size:13px;padding:26px 0}footer a{color:var(--gold)}
@media(max-width:600px){.hero h1{font-size:30px}nav{display:flex;flex-wrap:wrap;gap:6px 16px}nav a{margin:0}.brand small{font-size:9px}body{font-size:17px}}"""
open(os.path.join(D, "estilo.css"), "w").write(CSS)
NAV = [("index.html","Início"),("sobre.html","Sobre"),("atuacao.html","Atuação"),("blog/index.html","Blog"),("producao.html","Produção acadêmica"),("contato.html","Contato")]
def page(path, title, desc, body, hero=""):
    pre = "../" * path.count("/")
    nav = "".join(f'<a href="{pre}{h}">{t}</a>' for h, t in NAV)
    canon = DOM + "/" + ("" if path == "index.html" else path)
    ld = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"LegalService","name":"Bretane Júnior · Sociedade Individual de Advocacia",'
          '"url":"%s","areaServed":"Sergipe","address":{"@type":"PostalAddress","addressLocality":"Aracaju","addressRegion":"SE","addressCountry":"BR"},'
          '"founder":{"@type":"Person","name":"Bretane Ferreira da Silva Júnior","jobTitle":"Advogado","identifier":"OAB/SE 10.203"}}</script>' % DOM) if path == "index.html" else ""
    doc = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:type" content="website">
<link rel="icon" href="{pre}img/simbolo.svg"><link rel="stylesheet" href="{pre}estilo.css">{ld}</head><body>
<header><div class="wrap top"><a class="brand" href="{pre}index.html"><img src="{pre}img/simbolo.svg" alt="Símbolo do escritório"><span><b>BRETANE JÚNIOR</b><small>SOCIEDADE INDIVIDUAL DE ADVOCACIA · OAB/SE 10.203</small></span></a><nav>{nav}</nav></div></header>
{hero}<main><div class="wrap">{body}</div></main>
<footer><div class="wrap">Bretane Júnior · Sociedade Individual de Advocacia · OAB/SE 10.203 · Aracaju/SE<br>
Conteúdo informativo, nos termos do Provimento nº 205/2021 do Conselho Federal da OAB. Cada caso exige análise individual. · <a href="{pre}privacidade.html">Privacidade</a></div></footer></body></html>"""
    os.makedirs(os.path.dirname(os.path.join(D, path)) or D, exist_ok=True)
    open(os.path.join(D, path), "w").write(doc)
# ---------- blog
posts = []
for f in sorted(os.listdir(os.path.join(R, "blog"))):
    if not f.endswith(".md"): continue
    t = open(os.path.join(R, "blog", f), encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n", t, re.S); meta = {}
    if m:
        for ln in m.group(1).splitlines():
            k, _, v = ln.partition(":"); meta[k.strip()] = v.strip().strip('"')
        t = t[m.end():]
    t = re.sub(r"^# .*\n", "", t.lstrip(), count=1)
    t = re.sub(r"(?m)^\*Conteúdo informativo.*\*\s*$", "", t)
    slug = f[:-3]; body = markdown.markdown(t, extensions=["extra"])
    body = re.sub(r"(https?://[^\s<]+)", r'<a href="\1">\1</a>', body) if "<a " not in body else body
    posts.append((slug, meta))
    page(f"blog/{slug}.html", meta["titulo"], meta["descricao"],
         f'<article><h1>{html.escape(meta["titulo"])}</h1><p class="meta">{html.escape(meta["autor"])} · atualizado em {meta["atualizado_em"]}</p>{body}'
         '<p class="aviso">Conteúdo informativo. Cada caso exige análise individual.</p></article>')
lst = "".join(f'<div class="card"><h3><a href="{s}.html">{html.escape(m["titulo"])}</a></h3><p>{html.escape(m["descricao"])}</p></div>' for s, m in posts[::-1])
page("blog/index.html", "Blog · Bretane Júnior", "Artigos informativos sobre Direito Público, segurança pública municipal, previdência e direitos do cidadão.", f"<h2>Blog</h2><div class='cards'>{lst}</div>")
# ---------- páginas
AREAS = [("Direito do Consumidor e Bancário","Contratos, cobranças indevidas, juros, negativação e direitos do consumidor."),
 ("Direito Previdenciário","Aposentadorias, benefícios por incapacidade, BPC/LOAS, pensões e revisões junto ao INSS."),
 ("Família e Sucessões","Divórcio, guarda, pensão alimentícia, inventário e partilha."),
 ("Servidor Público","Direitos, vantagens, processos disciplinares e aposentadoria de servidores."),
 ("Direito Público e Municipal","Assessoria a Municípios e órgãos públicos, processo legislativo e segurança pública municipal."),
 ("Direito Eclesiástico","Organização jurídica de igrejas e organizações religiosas."),
 ("Direito Imobiliário","Compra e venda, contratos, regularização e locação de imóveis."),
 ("Golpes e Fraudes","Orientação sobre golpes bancários, PIX e fraudes contra o consumidor."),
 ("Direito Digital","Proteção de dados (LGPD), crimes e conflitos no ambiente digital.")]
cards = "".join(f'<div class="card"><h3>{a}</h3><p>{d}</p></div>' for a, d in AREAS)
hero = """<section class="hero"><div class="wrap"><h1>Direito explicado com clareza, para você decidir com segurança.</h1>
<p>Advocacia em Aracaju/SE, com atuação em Direito do Consumidor e Bancário, Previdenciário, Família, Servidor Público e Direito Público e Municipal.</p>
<a class="btn" href="blog/index.html">Leia os artigos</a></div></section>"""
ult = "".join(f'<div class="card"><h3><a href="blog/{s}.html">{html.escape(m["titulo"])}</a></h3><p>{html.escape(m["descricao"])}</p></div>' for s, m in posts[::-1][:3])
page("index.html", "Bretane Júnior · Sociedade Individual de Advocacia · Aracaju/SE", "Advocacia em Aracaju/SE: Consumidor e Bancário, Previdenciário, Família e Sucessões, Servidor Público e Direito Público e Municipal. OAB/SE 10.203.",
     f"<h2>Áreas de atuação</h2><div class='cards'>{cards}</div><h2 style='margin-top:40px'>Últimos artigos</h2><div class='cards'>{ult}</div>", hero)
page("atuacao.html", "Áreas de atuação · Bretane Júnior", "Áreas de atuação do escritório Bretane Júnior, em Aracaju/SE.", f"<h2>Áreas de atuação</h2><div class='cards'>{cards}</div>")
page("sobre.html", "Sobre · Bretane Júnior", "Formação e atuação do advogado Bretane Ferreira da Silva Júnior, OAB/SE 10.203.", """<h2>Sobre</h2>
<p><strong>Bretane Ferreira da Silva Júnior</strong> é advogado inscrito na OAB/SE sob o nº 10.203 e titular da Bretane Júnior · Sociedade Individual de Advocacia, em Aracaju/SE.</p>
<h3>Formação</h3><ul>
<li>Bacharel em Direito — Universidade Tiradentes (2015)</li>
<li>Licenciado em História — Universidade Federal de Sergipe (2022)</li>
<li>Especialista em Direito e Gestão Municipal — Centro Universitário FG (UNIFG, 2019)</li>
<li>Especialista em Direito Previdenciário — Faculdade Facuminas (2023)</li>
<li>Especialista em Direitos Humanos e Segurança Pública — Faculdade Facuminas (2023)</li>
<li>Graduando em Ciências da Religião — Universidade Federal de Sergipe (UFS)</li>
<li>Graduando em Jornalismo e em Pedagogia — Unifatecie</li></ul>
<h3>Atuação e pesquisa</h3><p>Atua como assessor parlamentar jurídico na Câmara Municipal de Aracaju e pesquisa o papel do Município na segurança pública, com trabalho apresentado no III CONFATECIE (2025) sobre a lavratura do termo circunstanciado de ocorrência pelas guardas municipais. Possui ainda estudos sobre patrimônio histórico e cultura popular de Japaratuba/SE.</p>""")
page("producao.html", "Produção acadêmica · Bretane Júnior", "Trabalhos acadêmicos e pesquisas de Bretane Ferreira da Silva Júnior.", """<h2>Produção acadêmica</h2>
<ul><li>SILVA JÚNIOR, Bretane Ferreira da. <em>Legalidade do TCO pelas guardas municipais e papel do Município na segurança pública.</em> Trabalho apresentado no III CONFATECIE, 2025.</li>
<li>SILVA JÚNIOR, Bretane Ferreira da. <em>O instituto do tombamento e a efetividade do interesse público no Município de Japaratuba/SE.</em> Trabalho de conclusão de curso (Direito) — Universidade Tiradentes, 2015; e (Especialização em Direito e Gestão Municipal) — UNIFG, 2019.</li>
<li>SILVA JÚNIOR, Bretane Ferreira da. <em>O papel da escola pública na preservação da cultura popular e da memória histórica de Japaratuba.</em> Trabalho de conclusão de curso (História) — Universidade Federal de Sergipe.</li></ul>
<p>Versões atualizadas desses trabalhos estão em preparação para publicação em periódicos científicos.</p>""")
page("contato.html", "Contato · Bretane Júnior", "Canais oficiais do escritório Bretane Júnior.", """<h2>Contato</h2>
<p>Atendimento somente pelos canais oficiais do escritório.</p>
<ul><li>Instagram: <a href="https://www.instagram.com/bretanejr/">@bretanejr</a></li><li>Site: bretanejunior.adv.br</li></ul>
<p class="aviso">O escritório não presta consultoria por comentários públicos e não solicita pagamentos por mensagens. Desconfie de contatos em nome do advogado fora dos canais oficiais.</p>""")
page("privacidade.html", "Privacidade · Bretane Júnior", "Aviso de privacidade do site.", """<h2>Aviso de privacidade</h2>
<p>Este site é apenas informativo. Ele não usa cookies de rastreamento, não tem formulários e não coleta dados pessoais de quem o visita.</p>
<p>Se você entrar em contato pelos canais oficiais, os dados que informar serão usados apenas para responder ao seu pedido, com sigilo profissional e nos termos da Lei Geral de Proteção de Dados (Lei nº 13.709/2018). Para pedir acesso, correção ou exclusão dos seus dados, use os mesmos canais.</p>""")
# ---------- SEO
urls = ["", "sobre.html", "atuacao.html", "blog/index.html", "producao.html", "contato.html"] + [f"blog/{s}.html" for s, _ in posts]
hoje = datetime.date.today().isoformat()
open(os.path.join(D, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{DOM}/{u}</loc><lastmod>{hoje}</lastmod></url>" for u in urls) + "</urlset>")
open(os.path.join(D, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {DOM}/sitemap.xml\n")
open(os.path.join(D, ".nojekyll"), "w").write("")
cn = os.path.join(D, "CNAME")
if CNAME: open(cn, "w").write(CNAME + "\n")
elif os.path.exists(cn): os.remove(cn)
print("ok", len(posts), "post(s)")
