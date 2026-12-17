# Shared layout and components for the Conlee Mechanical concept site.
import os, json, html
from PIL import Image
from icons import sprite, ico
from data import CO, OFFICES, SERVICES, SVC, MARKETS, MKT, PROJECTS

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)  # the repository root, where the site is served from
IMG = os.path.join(OUT, 'assets/img')
LOGO = open(os.path.join(HERE, 'logo_inline.txt')).read().strip()

MK_ICON = {'education': 'school', 'healthcare': 'hospital', 'public-safety': 'station', 'industrial': 'factory', 'mission-critical': 'server'}


def e(s):
    return html.escape(str(s), quote=True)


_sz = {}
def size(name):
    if name not in _sz:
        with Image.open(f'{IMG}/{name}.webp') as im:
            _sz[name] = im.size
    return _sz[name]


def img(R, name, alt='', sizes='100vw', lazy=True, cls='', style='', prio=False):
    w, h = size(name)
    reel = name.startswith('reel-')
    small, sw = (f'{name}-1280', 1280) if reel else (f'{name}-800', 800)
    a = [f'src="{R}assets/img/{small}.webp"',
         f'srcset="{R}assets/img/{small}.webp {sw}w, {R}assets/img/{name}.webp {w}w"',
         f'sizes="{sizes}"', f'width="{w}"', f'height="{h}"', f'alt="{e(alt)}"']
    if lazy: a.append('loading="lazy"')
    a.append('decoding="async"')
    if prio: a.append('fetchpriority="high"')
    if cls: a.append(f'class="{cls}"')
    if style: a.append(f'style="{style}"')
    return '<img ' + ' '.join(a) + '>'


def svc_url(R, slug): return f'{R}services/{slug}.html'
def mkt_url(R, slug): return f'{R}markets/{slug}.html'


STACK_JS = """<script>
/* Label stacked table cells so they read as label/value pairs on narrow screens. */
(function(){function lab(t){var h=[].map.call(t.querySelectorAll('thead th'),function(x){return x.textContent.trim()});[].forEach.call(t.querySelectorAll('tbody tr'),function(r){[].forEach.call(r.children,function(c,i){if(!c.hasAttribute('data-l')&&h[i])c.setAttribute('data-l',h[i])})})}
function run(){[].forEach.call(document.querySelectorAll('table.stack'),lab)}
var mo=new MutationObserver(run);mo.observe(document.documentElement,{childList:true,subtree:true});
document.addEventListener('DOMContentLoaded',function(){run();mo.disconnect()})})();
</script>"""


def head(R, title, desc, search):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="{e(search)}">
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0f2c35">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{R}assets/img/og.jpg">
<link rel="artifact-thumbnail" href="{R}assets/img/og.jpg">
<link rel="icon" href="{R}assets/brand/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{R}assets/fonts/hanken-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{R}assets/fonts/publicsans-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{R}assets/css/site.css">
{STACK_JS}
</head>'''


def header(R, active):
    cur = lambda k: ' aria-current="page"' if active == k else ''
    svc_links = ''.join(
        f'<a class="mega-a" href="{svc_url(R, s["slug"])}">{ico(s["icon"])}<span><strong>{e(s["name"])}</strong><small>{e(s["short"])}</small></span></a>'
        for s in SERVICES)
    mk_links = ''.join(
        f'<a class="mk-a" href="{mkt_url(R, m["slug"])}">{img(R, m["img"], "", sizes="240px")}<span>{e(m["name"])}</span></a>'
        for m in MARKETS)
    mk_links += f'<a class="mk-a" href="{R}markets.html" style="background:var(--deep)"><span>All markets {ico("arrow")}</span></a>'
    return f'''<a class="skip" href="#main">Skip to content</a>
{sprite()}
<div class="demo" data-demo role="note"><div class="wrap"><p><span class="demo-l">Concept website: Conlee Mechanical is a fictional company. Projects, people, figures and quotes are sample content. Photos: Unsplash.</span><span class="demo-s">Concept site: fictional company, sample content.</span></p><button type="button" data-demo-x aria-label="Dismiss notice">{ico("close")}</button></div></div>
<div class="util"><div class="wrap">
<p class="util-hide">{ico("pin")}Columbus · Dayton · Cincinnati</p>
<div class="util-r"><span class="em"><span class="dot" aria-hidden="true"></span>24/7 service dispatch <span class="tnum">{CO["svc"]}</span></span><a class="util-hide" href="{R}safety.html">Safety</a><a class="util-hide" href="{R}careers.html">Careers</a><a class="util-hide" href="{R}prequal.html">Prequalification</a></div>
</div></div>
<header class="hdr" data-hdr><div class="wrap hdr-in">
<a class="brand" href="{R}index.html" aria-label="Conlee Mechanical home">{LOGO}</a>
<nav class="nav" aria-label="Primary"><ul>
<li><button class="nav-a" type="button" data-mega aria-expanded="false" aria-controls="mega-svc"{' aria-current="true"' if active == "services" else ""}>Services {ico("chev")}</button>
<div class="mega" id="mega-svc"><div class="wrap mega-in"><div class="mega-grid">{svc_links}</div>
<aside class="mega-side"><span class="kick lt">One accountable contractor</span><h3>Design, build, maintain and optimize under one roof.</h3><p>Construction, service, controls and energy teams who share one model, one schedule and one standard of work.</p><a class="link" href="{R}services.html">All services {ico("arrow")}</a><p class="big">{ico("phone")}<span class="tnum">{CO["svc"]}</span></p><p>24/7 emergency service dispatch</p></aside></div></div></li>
<li><button class="nav-a" type="button" data-mega aria-expanded="false" aria-controls="mega-mkt"{' aria-current="true"' if active == "markets" else ""}>Markets {ico("chev")}</button>
<div class="mega" id="mega-mkt"><div class="wrap mega-in"><div class="mega-grid mega-mk">{mk_links}</div>
<aside class="mega-side"><span class="kick lt">For owners & builders</span><h3>Bidding public or private work?</h3><p>Our prequalification packet, safety record and bonding letter are ready for your bid list.</p><a class="link" href="{R}prequal.html">Visit the bid center {ico("arrow")}</a></aside></div></div></li>
<li><a class="nav-a" href="{R}projects.html"{cur("projects")}>Projects</a></li>
<li><a class="nav-a" href="{R}about.html"{cur("about")}>Company</a></li>
<li><a class="nav-a" href="{R}prequal.html"{cur("prequal")}>Bid center</a></li>
</ul></nav>
<div class="hdr-cta"><a class="btn btn-sm btn-ghost" href="{R}contact.html#service">Request service</a><a class="btn btn-sm" href="{R}contact.html">Request a proposal</a></div>
<button class="burger" type="button" data-burger aria-expanded="false" aria-controls="mnav" aria-label="Open menu">{ico("menu")}</button>
</div></header>
<div class="mnav" id="mnav" hidden role="dialog" aria-modal="true" aria-label="Site menu">
<div class="mnav-top"><a class="brand" href="{R}index.html" aria-label="Conlee Mechanical home">{LOGO}</a><button class="mnav-x" type="button" data-mnav-x aria-label="Close menu">{ico("close")}</button></div>
<details><summary>Services {ico("chev")}</summary><ul>{"".join(f'<li><a href="{svc_url(R, s["slug"])}">{ico(s["icon"])}{e(s["name"])}</a></li>' for s in SERVICES)}<li><a href="{R}services.html">{ico("arrow")}All services</a></li></ul></details>
<details><summary>Markets {ico("chev")}</summary><ul>{"".join(f'<li><a href="{mkt_url(R, m["slug"])}">{ico(m["icon"])}{e(m["name"])}</a></li>' for m in MARKETS)}<li><a href="{R}markets.html">{ico("arrow")}All markets</a></li></ul></details>
<a class="mn" href="{R}projects.html">Projects</a>
<a class="mn" href="{R}about.html">Company</a>
<a class="mn" href="{R}safety.html">Safety</a>
<a class="mn" href="{R}careers.html">Careers</a>
<a class="mn" href="{R}prequal.html">Bid center</a>
<div class="mnav-foot"><a class="btn" href="{R}contact.html">Request a proposal</a><a class="btn btn-ghost" href="{R}contact.html#service">Request service</a><p>24/7 dispatch: <span class="tnum">{CO["svc"]}</span></p></div>
</div>'''


def footer(R):
    col = lambda title, items: f'<div><h4>{title}</h4><ul>' + ''.join(f'<li><a href="{h}">{e(t)}</a></li>' for t, h in items) + '</ul></div>'
    offices = ''.join(f'<div><strong>{o["city"]} · {e(o["t"])}</strong><p>{o["addr"]}<br><span class="tnum">{o["ph"]}</span></p></div>' for o in OFFICES)
    return f'''<footer class="ftr"><div class="wrap">
<div class="ftr-top">
<div class="ftr-brand">{LOGO}<p>Commercial, institutional and industrial HVAC, plumbing and process piping contractor. Construction, fabrication, service, controls and energy for Ohio facilities since 1986.</p><p class="em">{ico("phone")}24/7 service <span class="tnum">{CO["svc"]}</span></p></div>
{col("Services", [(s["name"], svc_url(R, s["slug"])) for s in SERVICES])}
{col("Markets", [(m["name"], mkt_url(R, m["slug"])) for m in MARKETS])}
{col("Company", [("About Conlee", f"{R}about.html"), ("Projects", f"{R}projects.html"), ("Safety", f"{R}safety.html"), ("Careers", f"{R}careers.html"), ("Contact", f"{R}contact.html")])}
{col("Builders & owners", [("Bid center", f"{R}prequal.html"), ("Prequalification packet", f"{R}prequal.html#packet"), ("Invite us to bid", f"{R}prequal.html#invite"), ("Request service", f"{R}contact.html#service"), ("Brand standards", f"{R}brand.html")])}
</div>
<div class="ftr-mid">{offices}</div>
<div class="ftr-bot"><div><p>© <span data-year>2026</span> Conlee Mechanical, Inc. · NAICS 238220 · Ohio OCILB HVAC, hydronics and plumbing contractor (sample license data)</p><p class="lic">Concept website. Conlee Mechanical is a fictional company; all projects, people, figures and quotes are sample content. Photography from Unsplash.</p></div>
<ul><li><a href="{R}brand.html">Brand</a></li><li><a href="{R}prequal.html">Bid center</a></li><li><a href="{R}contact.html">Contact</a></li></ul></div>
</div></footer>'''


def modal(R):
    data = {k: dict(img=p['img'], alt=p['alt'], market=p['market'], loc=p['loc'], title=p['title'], body=p['body'], scope=p['scope'], facts=p['facts']) for k, p in PROJECTS.items()}
    js = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    return f'''<script type="application/json" id="pj-data">{js}</script>
<dialog class="modal" id="pj-modal" data-root="{R}" aria-labelledby="pj-m-title">
<button class="modal-x" type="button" data-m-x aria-label="Close case study">{ico("close")}</button>
<div class="modal-img" data-m-img></div>
<div class="modal-b">
<div><p class="kick" data-m-tag></p><h2 id="pj-m-title" data-m-title></h2><div class="prose" data-m-body></div></div>
<div><h3>Scope highlights</h3><ul class="checks" data-m-scope></ul><h3>Project facts</h3><dl class="facts" data-m-facts></dl></div>
</div>
</dialog>'''


def page(path, title, desc, main, active='', search='', R=None, extra=''):
    R = '../' * path.count('/') if R is None else R
    doc = (head(R, title, desc, search or desc) + '\n<body>\n' + header(R, active) +
           f'\n<main id="main">\n{main}\n</main>\n' + footer(R) + extra +
           f'\n<script src="{R}assets/js/site.js" defer></script>\n</body>\n</html>\n')
    fp = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, 'w') as f:
        f.write(doc)
    return fp


# ---------- Components ----------
def phero(R, image, alt, crumbs, h1, lead, actions='', facts=None, kick='', pos=''):
    cr = f'<a href="{R}index.html">Home</a>' + ''.join(
        f'{ico("chevr")}' + (f'<a href="{h}">{e(t)}</a>' if h else f'<span aria-current="page">{e(t)}</span>') for t, h in crumbs)
    fx = ''
    if facts:
        fx = '<div class="phero-facts">' + ''.join(f'<div><strong>{e(a)}</strong>{e(b)}</div>' for a, b in facts) + '</div>'
    k = f'<p class="kick lt">{e(kick)}</p>' if kick else ''
    return f'''<section class="phero">{img(R, image, alt, lazy=False, prio=True, style=f"object-position:{pos}" if pos else "")}<div class="grid-bg"></div>
<div class="wrap"><nav class="crumbs" aria-label="Breadcrumb">{cr}</nav>{k}<h1>{h1}</h1><p class="lead">{lead}</p>{f'<div class="actions">{actions}</div>' if actions else ''}{fx}</div></section>'''


def subnav(items):
    return '<nav class="subnav" aria-label="On this page"><div class="wrap">' + ''.join(f'<a href="#{i}">{e(t)}</a>' for i, t in items) + '</div></nav>'


def sh(kick, h2, lead='', right='', center=False, h='h-l', dark=False):
    k = f'<p class="kick">{e(kick)}</p>' if kick else ''
    if center:
        return f'<div class="sh-c rv">{k}<h2 class="{h}">{h2}</h2>{f"<p class=lead>{lead}</p>" if lead else ""}</div>'
    r = right or (f'<p class="lead">{lead}</p>' if lead else '')
    return f'<div class="sh"><div class="rv">{k}<h2 class="{h}">{h2}</h2></div><div class="rv rv-d1">{r}</div></div>'


def pj_card(R, pid, feat=False):
    p = PROJECTS[pid]
    cat0 = p['cat'].split()[0]
    kpi = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in p['kpi'])
    sizes = '(max-width:640px) 100vw, (max-width:1000px) 50vw, 640px' if feat else '(max-width:640px) 100vw, (max-width:1000px) 50vw, 400px'
    return f'''<article class="pj{" pj-feat" if feat else ""} rv" data-cat="{p["cat"]}">
<div class="pj-img">{img(R, p["img"], p["alt"], sizes=sizes)}<span class="pj-tag">{ico(MK_ICON[cat0])}{e(p["market"])}</span></div>
<div class="pj-b"><p class="meta">{ico("pin")}{e(p["loc"])}</p><h3>{e(p["title"])}</h3><p>{e(p["sum"])}</p><dl class="pj-kpi">{kpi}</dl></div>
<button class="cover" type="button" data-pj="{pid}" aria-label="Open case study: {e(p["title"])}" aria-haspopup="dialog"></button></article>'''


def svc_card(R, s, sizes='(max-width:560px) 1px, (max-width:1080px) 50vw, 300px'):
    return f'''<article class="svc rv"><div class="svc-img">{img(R, s["img"], s["alt"], sizes=sizes)}</div>
<div class="svc-b">{ico(s["icon"])}<h3>{e(s["name"])}</h3><p>{e(s["short"])}</p><span class="link">Explore {ico("arrow")}</span></div>
<a class="cover" href="{svc_url(R, s["slug"])}"><span class="sr">{e(s["name"])}</span></a></article>'''


def faq_block(items, title='Questions owners ask', lead='', R=''):
    det = ''.join(f'<details><summary>{e(q)}{ico("plus")}</summary><div class="a"><p>{e(a)}</p></div></details>' for q, a in items)
    return f'''<div class="faq-grid"><div class="rv"><p class="kick">FAQ</p><h2 class="h-l">{title}</h2>{f"<p class='lead' style='margin-top:16px'>{lead}</p>" if lead else ""}<div class="actions" style="margin-top:26px"><a class="btn btn-line" href="{R}contact.html">Ask our team {ico("arrow")}</a></div></div><div class="faq rv rv-d1">{det}</div></div>'''


def cta(R, image='cranes', h2='Bidding a project? Bring us in early.', lead='Send drawings for a budget, a design-assist proposal or a hard bid. Our estimators respond within two business days, and our service team answers around the clock.'):
    return f'''<section class="cta band">{img(R, image, "", sizes="100vw")}<div class="wrap cta-in">
<div class="rv"><p class="kick lt">Start a conversation</p><h2 class="h-l">{h2}</h2><p class="lead">{lead}</p></div>
<div class="cta-cards rv rv-d1">
<a class="cta-card" href="{R}contact.html">{ico("blueprint")}<span><strong>Request a proposal</strong><small>Budgets, design-assist and hard bids</small></span>{ico("arrow")}</a>
<a class="cta-card" href="{R}prequal.html">{ico("clipboard")}<span><strong>Prequalification packet</strong><small>Safety, bonding, insurance and licenses</small></span>{ico("arrow")}</a>
<a class="cta-card" href="{R}contact.html#service">{ico("alert")}<span><strong>24/7 service: <span class="tnum">{CO["svc"]}</span></strong><small>Emergency dispatch for critical systems</small></span>{ico("arrow")}</a>
</div></div></section>'''


def table(cols, rows, cls='stack', first_th=True):
    th = ''.join(f'<th scope="col">{c}</th>' for c in cols)
    body = ''
    for r in rows:
        cells = ''
        for i, c in enumerate(r):
            lab = f' data-l="{e(html.unescape(cols[i]))}"' if i < len(cols) else ''
            if i == 0 and first_th:
                cells += f'<th scope="row"{lab}>{c}</th>'
            else:
                cells += f'<td{lab}>{c}</td>'
        body += f'<tr>{cells}</tr>'
    return f'<div class="tbl-wrap"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'
