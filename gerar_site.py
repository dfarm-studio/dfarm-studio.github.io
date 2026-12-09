"""Gera o site da d.Farm (PT e EN) e o índice de amostras a partir de um só lugar.

Uso: python3 gerar_site.py   → reescreve index.html, en/index.html e amostras/index.html.
As amostras ficam em amostras/<slug>/index.html e são registradas em amostras/amostras.json pelo Prospector.
"""
import html
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
EMAIL = "d.farm.enterprise1@gmail.com"
LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#0f3d2e"/>'
        '<path d="M9 21c5-1 9-5 10-12 2 6 1 11-4 13-2 .8-4 .5-6-1Z" fill="#b6e35a"/>'
        '<circle cx="22.5" cy="21.5" r="2.2" fill="#b6e35a"/></svg>')

SERVICOS = [
    ("Sites e landing pages", "Websites & landing pages",
     "Site novo, redesign ou versão mobile, rápido e pronto para converter. Em HTML, React ou WordPress.",
     "New site, redesign or mobile version, fast and built to convert. HTML, React or WordPress.",
     "a partir de R$ 900", "from US$ 250"),
    ("Lojas e catálogos online", "Online stores & catalogs",
     "Cadastro e descrições de produtos que vendem e aparecem nas buscas, em lotes.",
     "Product listings and descriptions that sell and rank, in batches.",
     "R$ 400 / 50 produtos", "US$ 100 / 50 products"),
    ("Chatbots de atendimento", "Customer-service chatbots",
     "Atendimento automático no site, WhatsApp ou e-mail, treinado com as perguntas reais dos seus clientes.",
     "Automated support on your site, WhatsApp or email, trained on your customers' real questions.",
     "a partir de R$ 1.200", "from US$ 300"),
    ("Automações e integrações", "Automations & integrations",
     "Fim do retrabalho: planilhas automáticas, Python, APIs, Zapier, Make e n8n ligando seus sistemas.",
     "No more busywork: automated spreadsheets, Python, APIs, Zapier, Make and n8n connecting your tools.",
     "a partir de R$ 300", "from US$ 80"),
    ("Dashboards e dados", "Dashboards & data",
     "Painéis em Looker Studio, Power BI ou Sheets; limpeza e conciliação de dados.",
     "Dashboards in Looker Studio, Power BI or Sheets; data cleaning and reconciliation.",
     "a partir de R$ 500", "from US$ 120"),
    ("Coleta de dados da web", "Web data extraction",
     "Listas, preços de concorrentes e informações públicas coletadas por robôs, prontas em planilha.",
     "Lists, competitor prices and public information collected by bots, delivered as spreadsheets.",
     "a partir de R$ 300", "from US$ 80"),
    ("Apps internos e MVPs", "Internal apps & MVPs",
     "Painéis, formulários, sistemas simples e protótipos para validar uma ideia rápido.",
     "Admin panels, forms, simple systems and prototypes to validate an idea fast.",
     "a partir de R$ 2.000", "from US$ 500"),
    ("Conteúdo e marketing", "Content & marketing",
     "Artigos de blog para Google, textos de site e anúncios, e-mails e roteiros, em pacote mensal.",
     "SEO blog posts, website and ad copy, emails and scripts, as a monthly package.",
     "a partir de R$ 600/mês", "from US$ 150/month"),
    ("Tradução e localização", "Translation & localization",
     "Português, inglês e espanhol para sites, apps, documentos e legendas.",
     "Portuguese, English and Spanish for websites, apps, documents and subtitles.",
     "R$ 0,25 por palavra", "US$ 0.05 per word"),
    ("Pesquisa de mercado", "Market research",
     "Concorrentes, fornecedores e oportunidades no Brasil e na América Latina, com relatório claro.",
     "Competitors, suppliers and opportunities in Brazil and Latin America, in a clear report.",
     "a partir de R$ 400", "from US$ 100"),
    ("Documentos", "Documents",
     "PDF para Word ou Excel, digitação, formatação, modelos e propostas comerciais.",
     "PDF to Word or Excel, typing, formatting, templates and sales proposals.",
     "a partir de R$ 150", "from US$ 40"),
    ("Código e testes", "Code & testing",
     "Correção de bugs, testes automatizados, revisão de código e documentação técnica.",
     "Bug fixes, automated tests, code review and technical documentation.",
     "a partir de R$ 300", "from US$ 60"),
    ("Terceirização para agências", "White-label for agencies",
     "Desenvolvimento, conteúdo e automação entregues com a marca da sua agência.",
     "Development, content and automation delivered under your agency's brand.",
     "preço de parceiro", "partner pricing"),
]

TXT = {
 "pt": dict(
  lang="pt-BR", title="d.Farm — estúdio digital com IA", other="en/", other_label="EN",
  desc="Sites, chatbots, automações, dados, conteúdo e tradução feitos com IA de ponta. Amostra grátis antes de fechar.",
  nav=("Como funciona", "Serviços", "Amostras", "Parceiros", "Perguntas"),
  eyebrow="Estúdio digital com IA",
  h1="O trabalho digital da sua empresa, pronto em dias.",
  lead=("A d.Farm faz sites, chatbots, automações, dados, conteúdo e tradução usando IA de ponta (Claude e Codex), "
        "com checagem automática em cada etapa. Você vê uma amostra grátis antes de pagar qualquer coisa."),
  cta="Pedir uma amostra grátis", cta2="Ver serviços e preços",
  how_h="Como funciona", how_sub="Sem reunião longa e sem proposta de 20 páginas.",
  steps=[("Conte o problema", "Um e-mail com o que você precisa e, se tiver, o link do seu site."),
         ("Receba a amostra grátis", "Fazemos uma parte real do trabalho para você avaliar a qualidade."),
         ("Preço fechado", "Escopo, prazo e valor claros, sem surpresa no fim."),
         ("Entrega", "Primeiro trabalho pago adiantado por Pix ou USDC; projetos grandes em 50% + 50%.")],
  svc_h="Serviços", svc_sub="Preços de referência. O valor final depende do escopo e vem fechado antes de começar.",
  smp_h="Colhido recentemente", smp_sub="Trabalhos que os clientes autorizaram mostrar.",
  smp_link="Ver todas as amostras", smp_vazio="As primeiras amostras entram aqui assim que um cliente autorizar mostrar.",
  par_h="Programa de parceiros",
  par_sub=("Agências, freelancers e consultores: indique clientes ou revenda nossos serviços com a sua marca."),
  par_items=["<strong>20%</strong> de comissão sobre o valor pago de cada cliente indicado, nos primeiros 12 meses.",
             "Revenda com a sua marca (white-label) com <strong>15% de desconto</strong> sobre a tabela.",
             "Sem contrato, sem mensalidade e sem meta mínima.",
             "Comissão paga por Pix ou USDC assim que o cliente paga."],
  par_cta="Quero ser parceiro", par_box="Condições",
  par_big="Indique um cliente e receba <strong>20%</strong> do que ele pagar. Ou revenda com a sua marca com <strong>15%</strong> de desconto.",
  faq_h="Perguntas frequentes",
  faq=[("O trabalho é feito por IA?", "Sim. Usamos IA de ponta (Claude e Codex) com checagem automática em várias etapas. "
        "Não temos uma equipe humana revisando cada entrega, e dizemos isso com clareza. Você aprova a amostra antes de pagar."),
       ("Quanto tempo leva?", "A amostra sai em até 1 dia útil. Trabalhos pequenos em 1 a 3 dias; projetos maiores combinados no orçamento."),
       ("Como eu pago?", "Pix para clientes no Brasil e USDC (rede Base ou Ethereum) para clientes no exterior."),
       ("E se eu não gostar?", "Se a amostra não te convencer, você não paga nada. Depois do pagamento, ajustamos até o escopo combinado ser entregue."),
       ("Atendem fora do Brasil?", "Sim, em português, inglês e espanhol.")],
  foot="© 2026 d.Farm, estúdio digital operado com IA.", contact="Fale com a gente",
  mail_subject="Amostra grátis",
 ),
 "en": dict(
  lang="en", title="d.Farm — AI-powered digital studio", other="../", other_label="PT",
  desc="Websites, chatbots, automations, data, content and translation built with frontier AI. Free sample before you commit.",
  nav=("How it works", "Services", "Samples", "Partners", "FAQ"),
  eyebrow="AI-powered digital studio",
  h1="Your company's digital work, done in days.",
  lead=("d.Farm builds websites, chatbots, automations, data pipelines, content and translations using frontier AI "
        "(Claude and Codex), with automated checks at every step. You see a free sample before paying anything."),
  cta="Get a free sample", cta2="See services and prices",
  how_h="How it works", how_sub="No long meetings, no 20-page proposals.",
  steps=[("Tell us the problem", "One email with what you need and, if you have one, your website."),
         ("Get a free sample", "We do a real piece of the work so you can judge the quality."),
         ("Fixed price", "Clear scope, deadline and price, no surprises at the end."),
         ("Delivery", "First job paid upfront in USDC or Pix; larger projects 50% + 50%.")],
  svc_h="Services", svc_sub="Reference prices. The final quote depends on scope and is fixed before we start.",
  smp_h="Recently harvested", smp_sub="Work our clients allowed us to show.",
  smp_link="See all samples", smp_vazio="Samples appear here once a client allows us to show them.",
  par_h="Partner program",
  par_sub="Agencies, freelancers and consultants: refer clients or resell our services under your brand.",
  par_items=["<strong>20%</strong> commission on what each referred client pays, for the first 12 months.",
             "White-label resale at <strong>15% off</strong> our list prices.",
             "No contract, no monthly fee, no minimums.",
             "Commission paid in USDC or Pix as soon as the client pays."],
  par_cta="Become a partner", par_box="Terms",
  par_big="Refer a client and get <strong>20%</strong> of what they pay. Or resell under your brand at <strong>15%</strong> off.",
  faq_h="FAQ",
  faq=[("Is the work done by AI?", "Yes. We use frontier AI (Claude and Codex) with automated checks at several steps. "
        "We don't have a human team reviewing every delivery, and we say so plainly. You approve the sample before paying."),
       ("How long does it take?", "Samples within 1 business day. Small jobs in 1–3 days; larger projects scheduled in the quote."),
       ("How do I pay?", "USDC (Base or Ethereum network) for international clients, Pix in Brazil."),
       ("What if I don't like it?", "If the sample doesn't convince you, you pay nothing. After payment we iterate until the agreed scope is delivered."),
       ("Which languages?", "English, Portuguese and Spanish.")],
  foot="© 2026 d.Farm, an AI-operated digital studio.", contact="Contact us",
  mail_subject="Free sample",
 ),
}


def amostras():
    arq = RAIZ / "amostras" / "amostras.json"
    try:
        itens = json.loads(arq.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        itens = []
    return [i for i in itens if i.get("publica", True)]


EXTRA = {
    "pt": dict(h1="Sites, automações e IA para a sua empresa, prontos em dias.",
               lead=("A d.Farm é um estúdio digital que trabalha com IA de ponta (Claude e Codex). Fazemos sites, "
                     "chatbots, automações, painéis de dados e conteúdo, e você vê uma amostra grátis antes de pagar."),
               trust=["<b>Amostra grátis</b> em até 1 dia útil", "<b>Preço fechado</b> antes de começar",
                      "<b>Pix ou USDC</b>, em português, inglês e espanhol"],
               show_h="O tipo de coisa que entregamos", show_sub="Dois projetos de demonstração, feitos do jeito que fazemos para clientes.",
               cap1="<b>Painel de vendas</b> com faturamento, pedidos e mais vendidos, atualizado sozinho a partir da planilha ou da loja.",
               cap2="<b>Atendimento automático</b> no WhatsApp ou no site, respondendo dúvidas e fechando o pedido.",
               demo="Empresa fictícia, só para demonstração.", nav_cta="Pedir amostra",
               fim_h="Quer ver uma amostra do seu projeto?", fim_sub="Mande o link do seu site e o que você precisa. Respondemos em até 1 dia útil com uma amostra pronta, sem compromisso."),
    "en": dict(h1="Websites, automations and AI for your business, done in days.",
               lead=("d.Farm is a digital studio working with frontier AI (Claude and Codex). We build websites, chatbots, "
                     "automations, data dashboards and content, and you see a free sample before you pay."),
               trust=["<b>Free sample</b> within 1 business day", "<b>Fixed price</b> before we start",
                      "<b>USDC or Pix</b>, in English, Portuguese and Spanish"],
               show_h="The kind of work we deliver", show_sub="Two demo projects, built the way we build for clients.",
               cap1="<b>Sales dashboard</b> with revenue, orders and best sellers, updated automatically from your sheet or store.",
               cap2="<b>Automated support</b> on WhatsApp or your site, answering questions and closing the order.",
               demo="Fictional company, for demonstration only.", nav_cta="Get a sample",
               fim_h="Want to see a sample of your project?", fim_sub="Send your website and what you need. We reply within 1 business day with a ready sample, no strings attached."),
}
FONTES = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
          '<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;600;700&family=Bricolage+Grotesque:opsz,wght@12..96,600..800&display=swap" rel="stylesheet">')
GRUPOS = {
    "pt": [("Construir", "Para estar no ar e vender online.", [0, 1, 6, 2]),
           ("Automatizar", "Para parar de perder horas com tarefa repetida.", [3, 4, 5, 11]),
           ("Comunicar", "Para ser entendido e encontrado.", [7, 8, 9, 10])],
    "en": [("Build", "To be online and sell online.", [0, 1, 6, 2]),
           ("Automate", "To stop losing hours to repetitive work.", [3, 4, 5, 11]),
           ("Communicate", "To be understood and found.", [7, 8, 9, 10])],
}


def pagina(lg):
    t, x, e = TXT[lg], EXTRA[lg], html.escape
    pre = "" if lg == "pt" else "../"
    i = 0 if lg == "pt" else 1
    grupos = ""
    for nome, porque, idx in GRUPOS[lg]:
        itens = "".join(f'<div class="item"><b>{e(SERVICOS[k][i])}</b><span>{e(SERVICOS[k][2 + i])}</span>'
                        f'<em>{e(SERVICOS[k][4 + i])}</em></div>' for k in idx)
        grupos += f'<div class="group"><h3>{e(nome)}</h3><p class="why">{e(porque)}</p>{itens}</div>'
    ag = SERVICOS[12]
    passos = "".join(f'<div class="step"><small>{n}</small><h3>{e(a)}</h3><p>{e(b)}</p></div>'
                     for n, (a, b) in enumerate(t["steps"], 1))
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    recentes = amostras()[-6:][::-1]
    colhido = (f'<section id="amostras" class="band"><div class="wrap"><h2>{e(t["smp_h"])}</h2><p class="sub">{e(t["smp_sub"])}</p>'
               '<ul class="harvest">' + "".join(f'<li><a href="{pre}amostras/{e(a["slug"])}/">{e(a["titulo"])}</a>'
                                                f'<small>{e(a["servico"])}</small></li>' for a in recentes)
               + "</ul></div></section>") if recentes else ""
    mail = f"mailto:{EMAIL}?subject={t['mail_subject'].replace(' ', '%20')}"
    pmail = f"mailto:{EMAIL}?subject={'Parceria' if lg == 'pt' else 'Partnership'}"
    n = t["nav"]
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t['title'])}</title><meta name="description" content="{e(t['desc'])}">
<meta property="og:title" content="{e(t['title'])}"><meta property="og:description" content="{e(t['desc'])}">
<meta property="og:image" content="https://dfarm-studio.github.io/assets/capa.jpg">
<link rel="icon" type="image/png" href="{pre}assets/logo.png">{FONTES}
<link rel="stylesheet" href="{pre}assets/style.css"></head><body>
<header class="top"><div class="wrap"><a class="brand" href="{pre or './'}"><img src="{pre}assets/logo.png" alt="">d.Farm</a>
<nav><a href="#servicos">{n[1]}</a><a href="#como">{n[0]}</a><a href="#parceiros">{n[3]}</a><a href="#faq">{n[4]}</a>
<a class="lang" href="{t['other']}" hreflang="{'en' if lg == 'pt' else 'pt-BR'}">{t['other_label']}</a>
<a class="pill" href="{mail}">{e(x['nav_cta'])}</a></nav></div></header>
<main>
<section class="hero"><div class="wrap"><div><h1>{e(x['h1'])}</h1><p class="lead">{e(x['lead'])}</p>
<div class="btns"><a class="btn main" href="{mail}">{e(t['cta'])}</a><a class="btn line" href="#servicos">{e(t['cta2'])}</a></div>
<div class="trust">{''.join(f'<span>{y}</span>' for y in x['trust'])}</div></div>
<div class="shot"><img src="{pre}assets/capa.jpg" alt="" width="1600" height="1000"></div></div></section>
<section class="band"><div class="wrap"><h2>{e(x['show_h'])}</h2><p class="sub">{e(x['show_sub'])}</p>
<div class="show"><div class="laptop"><img src="{pre}assets/demo-painel.png" alt="{e(x['cap1'].split('</b>')[0].replace('<b>', ''))}" loading="lazy"></div>
<div class="phone"><img src="{pre}assets/demo-chat.png" alt="{e(x['cap2'].split('</b>')[0].replace('<b>', ''))}" loading="lazy"></div></div>
<div class="caps"><p>{x['cap1']} <small>{e(x['demo'])}</small></p><p>{x['cap2']}</p></div></div></section>
<section id="servicos" class="band mint"><div class="wrap"><h2>{e(t['svc_h'])}</h2><p class="sub">{e(t['svc_sub'])}</p>
<div class="groups">{grupos}</div>
<div class="wl"><span><b>{e(ag[i])}.</b> {e(ag[2 + i])}</span><a href="#parceiros">{e(t['par_cta'])}</a></div></div></section>
<section id="como" class="band"><div class="wrap"><h2>{e(t['how_h'])}</h2><p class="sub">{e(t['how_sub'])}</p><div class="steps">{passos}</div></div></section>
{colhido}
<section id="parceiros" class="band dark"><div class="wrap partner"><div><h2>{e(t['par_h'])}</h2><p class="big">{t['par_big']}</p>
<a class="btn main" href="{pmail}">{e(t['par_cta'])}</a></div><ul class="terms">{''.join(f'<li>{y}</li>' for y in t['par_items'])}</ul></div></section>
<section id="faq" class="band faq"><div class="wrap"><h2>{e(t['faq_h'])}</h2>{faq}</div></section>
<section class="band mint final"><div class="wrap"><h2>{e(x['fim_h'])}</h2><p class="sub">{e(x['fim_sub'])}</p>
<a class="btn main" href="{mail}">{e(t['cta'])}</a></div></section>
</main><footer><div class="wrap"><a class="brand" href="{pre or './'}"><img src="{pre}assets/logo.png" alt="">d.Farm</a>
<span>{e(t['contact'])}: <a href="mailto:{EMAIL}">{EMAIL}</a></span></div></footer>
</body></html>
"""


def indice_amostras():
    e = html.escape
    itens = amostras()[::-1]
    lista = ('<ul class="harvest">' + "".join(f'<li><a href="{e(a["slug"])}/">{e(a["titulo"])}</a><small>{e(a["servico"])}, {e(a.get("data", ""))}</small></li>'
             for a in itens) + "</ul>") if itens else '<p class="empty">As primeiras amostras entram aqui assim que um cliente autorizar mostrar. Samples appear here once a client allows it.</p>'
    return f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Amostras d.Farm</title>{FONTES}<link rel="stylesheet" href="../assets/style.css"><meta name="robots" content="noindex"></head><body>
<header class="top"><div class="wrap"><a class="brand" href="../"><img src="../assets/logo.png" alt="">d.Farm</a><nav><a href="../#servicos">Serviços</a><a class="lang" href="../en/">EN</a></nav></div></header>
<main class="page"><div class="wrap"><h2>Amostras</h2><p class="sub">Trabalhos que os clientes autorizaram mostrar. Work our clients allowed us to show.</p>{lista}</div></main>
<footer><div class="wrap"><span>© 2026 d.Farm</span><a href="mailto:{EMAIL}">{EMAIL}</a></div></footer></body></html>
"""


def gerar():
    (RAIZ / "index.html").write_text(pagina("pt"), encoding="utf-8")
    (RAIZ / "en").mkdir(exist_ok=True)
    (RAIZ / "en" / "index.html").write_text(pagina("en"), encoding="utf-8")
    (RAIZ / "amostras").mkdir(exist_ok=True)
    (RAIZ / "amostras" / "index.html").write_text(indice_amostras(), encoding="utf-8")
    return RAIZ


if __name__ == "__main__":
    print(gerar())
