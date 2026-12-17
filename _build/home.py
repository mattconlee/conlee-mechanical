# Homepage
from layout import *
from drawings import building_section, life_wheel
from data import QUOTES
CHECK = ico('check')

SCENES = [
    ('reel-weld', 'Shop fabrication', 'Certified welders build pipe spools under controlled conditions before they reach your site.', '58% 50%', '3%', '1%', '1.16', '-2%', '-1%', '1.05', 8),
    ('reel-piping', 'Process piping', 'Stainless process utilities installed, tested and documented to ASME B31 codes.', '50% 50%', '-4%', '0%', '1.12', '3.5%', '-1%', '1.1', 8),
    ('reel-night', 'New construction', 'Central plants and air systems for institutions building for the next fifty years.', '50% 40%', '0%', '2%', '1.18', '0%', '-1.5%', '1.04', 8),
    ('reel-dc', 'Mission critical', 'Redundant cooling for data halls and 911 centers, proven under load before go-live.', '50% 50%', '2.5%', '0%', '1.06', '-3%', '0%', '1.14', 8),
    ('reel-plant', 'Industrial plants', 'Plant utilities, shutdown crews and 24/7 service that keep production running.', '50% 50%', '-2%', '-1%', '1.14', '2%', '1%', '1.06', 8),
]

LIFE = [
    ('blueprint', 'Plan', 'Preconstruction, budgets and design-build', 'Plan it before it is drawn.', 'Budgets, system options and constructability, settled while design changes are still cheap.', ['Estimating', 'Design-assist', 'VDC']),
    ('hardhat', 'Build', 'HVAC, plumbing and process piping construction', 'Build it once, build it right.', 'Self-performed trades, shop prefabrication and one superintendent accountable for the whole mechanical scope.', ['Self-perform', 'Prefab', 'Startup']),
    ('wrench', 'Maintain', 'Planned maintenance and 24/7 service', 'Keep it running.', 'Planned maintenance and 24/7 response from technicians who know how the systems were built.', ['PM agreements', '24/7 dispatch', 'Water treatment']),
    ('graph', 'Optimize', 'Controls, analytics and energy renewal', 'Make it better every year.', 'Automation, analytics and capital planning that cut energy and extend equipment life.', ['BAS', 'Analytics', 'Capital plans']),
]

BS_INFO = {
    'intro': ('Every system in the building, one contractor', 'Select a system, or tap a marker on the drawing, to see what we install, how we build it and how we keep it running.',
              ['Air handling, central plant and hydronic piping', 'Plumbing, medical gas and natural gas', 'Open-protocol building automation', '24/7 service for every piece of equipment'], None),
    'air': ('Air handling & ventilation', 'A dedicated outdoor-air unit delivers filtered, energy-recovered ventilation to every floor, while VAV terminals match airflow to how each room is used.',
            ['DOAS and air handlers with energy recovery', 'Ductwork fabricated in our shop to SMACNA', 'VAV terminals, diffusers and exhaust', 'Test, adjust and balance coordination'], 'hvac-construction'),
    'plant': ('Central plant', 'The chiller, cooling tower, boilers and pumps make chilled and hot water for the whole building. They are its most expensive equipment, and its most critical.',
              ['Chiller and boiler replacement in occupied buildings', 'Temporary equipment during changeovers', 'Factory startup and commissioning', 'Refrigerant transition planning'], 'hvac-construction'),
    'hydronic': ('Hydronic distribution', 'Chilled, heating-hot and condenser water piping carries energy from the plant to fan coils and air handlers on every floor.',
                 ['Welded, grooved and press-joined piping', 'Prefabricated riser and header assemblies', 'Flushing, cleaning and water treatment', 'Hydronic balancing'], 'fabrication'),
    'plumbing': ('Plumbing', 'Domestic water is boosted and heated in the basement, distributed to fixtures on every floor and carried away by sanitary and vent systems. Natural gas feeds the boilers.',
                 ['Booster pumps and water heating plants', 'Sanitary, storm and vent systems', 'Natural gas and medical gas', 'Backflow testing and certification'], 'plumbing'),
    'controls': ('Building automation', 'One open-protocol automation system ties the air handlers, VAV boxes, fan coils and central plant together, with alarms routed to our 24/7 dispatch center.',
                 ['BACnet controllers, sensors and graphics', 'Sequences of operation that operators trust', 'Analytics and fault detection', 'Segmented, documented OT networks'], 'controls'),
    'service': ('Service & maintenance', 'Every highlighted piece of equipment has a maintenance schedule, a condition history and a technician who knows it.',
                ['Planned maintenance agreements', '2-hour emergency response for agreement customers', 'Chiller, boiler and controls specialists', 'Ten-year capital forecasts'], 'service'),
}
BS_BTNS = [('air', 'ahu', 'Air & ventilation'), ('plant', 'chiller', 'Central plant'), ('hydronic', 'valve', 'Hydronic piping'),
           ('plumbing', 'faucet', 'Plumbing & gas'), ('controls', 'chip', 'Automation'), ('service', 'wrench', 'Service')]


def intro(t):
    parts = [p.strip() + '.' for p in t.replace('’', "'").split('. ') if p.strip()]
    parts = [p.replace("'", '’').replace('..', '.') for p in parts]
    return parts[0] if len(parts[0]) > 60 else ' '.join(parts[:2])


def build():
    R = ''
    # ---------- hero
    scenes, btns = '', ''
    for n, (im, t, cap, op, x0, y0, s0, x1, y1, s1, d) in enumerate(SCENES):
        scenes += (f'<div class="reel-s" data-dur="{d}" data-title="{e(t)}" data-cap="{e(cap)}" '
                   f'style="--op:{op};--x0:{x0};--y0:{y0};--s0:{s0};--x1:{x1};--y1:{y1};--s1:{s1}">'
                   f'{img(R, im, "", lazy=n > 0, prio=n == 0)}</div>')
        btns += f'<button class="reel-b" type="button" aria-label="Scene {n+1}: {e(t)}"><i></i><span>0{n+1} {e(t)}</span></button>'
    hero = f'''<section class="hero" data-reel aria-label="Introduction">
<div class="reel" aria-hidden="true">{scenes}</div><div class="hero-shade"></div><div class="grid-bg"></div>
<div class="wrap hero-in"><div class="hero-copy">
<p class="kick lt">Commercial · Institutional · Industrial</p>
<h1><span class="ln"><span>From first drawing</span></span><span class="ln"><span>to fiftieth year.</span></span></h1>
<p class="hero-lead">Conlee Mechanical builds and services the HVAC, plumbing and process piping systems behind Ohio’s schools, hospitals, fire stations, public buildings and plants. Then we keep them running with service, controls and energy expertise.</p>
<div class="actions"><a class="btn" href="contact.html">Request a proposal {ico("arrow")}</a><a class="btn btn-ghost" href="contact.html#service">{ico("phone")}24/7 service</a></div>
</div></div>
<div class="wrap hero-foot">
<div class="reel-nav" role="group" aria-label="Background reel scenes">{btns}</div>
<div class="reel-ctl"><p class="reel-cap" data-cap><strong>{SCENES[0][1]}</strong><span>{SCENES[0][2]}</span></p><button class="reel-pp" type="button" data-pp aria-label="Pause background reel">{ico("pause", "i-pause")}{ico("play", "i-play")}</button></div>
</div></section>'''

    stats = f'''<section class="stats" aria-label="Conlee Mechanical at a glance"><div class="wrap"><ul data-count-group>
<li><strong><span data-count="40">40</span></strong><span>Years building and servicing Ohio facilities</span></li>
<li><strong><span data-count="420">420</span><sup>+</sup></strong><span>Employees, including 310 skilled tradespeople</span></li>
<li><strong>$<span data-count="185">185</span>M</strong><span>Annual construction and service volume</span></li>
<li><strong><span data-count="1900">1,900</span></strong><span>Buildings under service agreements</span></li>
<li><strong><span data-count="0.61" data-dec="2">0.61</span></strong><span>Three-year experience modification rate</span></li>
</ul></div></section>'''

    creds = ''.join(f'<li>{ico(i)}<span><strong>{a}</strong>{b}</span></li>' for i, a, b in [
        ('award', 'OCILB licensed', 'HVAC, hydronics & plumbing'), ('spool', 'ASME Section IX', 'Qualified welding procedures'),
        ('hospital', 'ASSE 6010', 'Medical gas installers'), ('snow', 'EPA Section 608', 'Certified technicians'),
        ('shield', '$80M / $200M', 'Single / aggregate bonding')])
    creds = f'<section class="creds" aria-label="Licenses and credentials"><div class="wrap"><ul>{creds}</ul></div></section>'

    # ---------- lifecycle
    tabs, panels = '', ''
    for i, (ic, t, sub, h, p, tags) in enumerate(LIFE):
        tabs += (f'<button type="button" role="tab" id="lt-{i}" aria-controls="lp-{i}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">'
                 f'{ico(ic)}<span><strong>{t}</strong><small>{sub}</small></span>{ico("chevr", "chev")}</button>')
        panels += (f'<div class="life-panel" role="tabpanel" id="lp-{i}" aria-labelledby="lt-{i}"{"" if i == 0 else " hidden"}>'
                   f'<h3>{h}</h3><p>{p}</p><ul>{"".join(f"<li>{x}</li>" for x in tags)}</ul></div>')
    life = f'''<section class="band" id="lifecycle"><div class="wrap"><div class="life" data-life>
<div class="rv"><p class="kick">One partner, the whole life of the building</p><h2 class="h-l">We plan it, build it, maintain it and make it better.</h2>
<p class="lead" style="margin-top:18px">Most owners hire one firm to build a system and another to keep it running. Our construction, service, controls and energy teams work from the same model and the same records, so nothing is lost between the punch list and the twentieth summer.</p>
<div class="life-steps" role="tablist" aria-orientation="vertical" aria-label="Building lifecycle">{tabs}</div></div>
<div class="life-viz rv rv-d1">{life_wheel()}{panels}</div>
</div></div></section>'''

    services = f'''<section class="band band-mist" id="services"><div class="wrap">
{sh("Services", "Mechanical, plumbing and process systems, from preconstruction to the last service call.", right=f'<p class="lead">Eight disciplines under one roof, self-performed by our own crews and engineers.</p><p style="margin-top:18px"><a class="link" href="services.html">See all services {ico("arrow")}</a></p>')}
<div class="svc-grid">{"".join(svc_card(R, s) for s in SERVICES)}</div></div></section>'''

    # ---------- markets switcher
    mtabs, mpanels = '', ''
    for i, m in enumerate(MARKETS):
        sel = i == 0
        mtabs += (f'<button class="mk-tab" type="button" role="tab" id="mt-{m["slug"]}" aria-controls="mp-{m["slug"]}" aria-selected="{"true" if sel else "false"}" tabindex="{0 if sel else -1}">'
                  f'{ico(m["icon"])}{e(m["name"])}</button>')
        items = [x for c in m['cols'] for x in c[2]][:5]
        proof = ''.join(f'<span><strong>{e(a)}</strong>{e(b)}</span>' for a, b in m['facts'])
        mpanels += (f'<div class="mk-panel" role="tabpanel" id="mp-{m["slug"]}" aria-labelledby="mt-{m["slug"]}"{"" if sel else " hidden"}>'
                    f'{img(R, m["hero"], m["alt"], sizes="(max-width:980px) 100vw, 900px")}'
                    f'<div class="mk-body"><div><p class="kick lt">{e(m["label"])}</p><h3>{e(m["h1"])}</h3><p>{e(intro(m["lead"]))}</p>'
                    f'<div class="actions"><a class="btn btn-white btn-sm" href="{mkt_url(R, m["slug"])}">Explore {e(m["name"])} {ico("arrow")}</a></div></div>'
                    f'<ul class="mk-list">{"".join(f"<li>{CHECK}<span>{e(x)}</span></li>" for x in items)}</ul>'
                    f'<div class="mk-proof">{proof}</div></div></div>')
    markets = f'''<section class="band band-deep" id="markets"><div class="grid-bg"></div><div class="wrap on-dark">
{sh("Markets", "Built for the buildings that communities depend on.", "Schools that open on time, hospitals that never close, fire stations ready for the next call and plants that cannot stop. Each market has its own rules. We know them.")}
<div class="mk"><div class="mk-tabs" role="tablist" aria-orientation="vertical" aria-label="Markets">{mtabs}</div>{mpanels}</div>
</div></section>'''

    # ---------- featured projects
    pj = pj_card(R, 'brendan-plant', True) + pj_card(R, 'harmon-fire') + pj_card(R, 'northridge-ms') + pj_card(R, 'meridian-process') + pj_card(R, 'colo-hall')
    projects = f'''<section class="band" id="projects"><div class="wrap">
{sh("Selected projects", "Complex work, delivered without disruption.", right=f'<p class="lead">Occupied hospitals, summer school windows, live 911 centers and running production lines.</p><p style="margin-top:18px"><a class="link" href="projects.html">View all projects {ico("arrow")}</a></p>')}
<div class="pj-grid">{pj}</div></div></section>'''

    # ---------- building section explorer
    tpls = ''
    for k, (t, p, items, link) in BS_INFO.items():
        lk = f'<a class="link" href="{svc_url(R, link)}">{e(SVC[link]["name"])} {ico("arrow")}</a>' if link else f'<a class="link" href="services.html">All services {ico("arrow")}</a>'
        tpls += f'<template data-info="{k}"><h3>{e(t)}</h3><p>{e(p)}</p><ul>{"".join(f"<li>{CHECK}<span>{e(x)}</span></li>" for x in items)}</ul>{lk}</template>'
    bbtn = ''.join(f'<button class="bs-btn" type="button" data-sys="{k}" aria-pressed="false">{ico(i)}{t}</button>' for k, i, t in BS_BTNS)
    legend = ''.join(f'<span><i style="background:{c}"></i>{t}</span>' for c, t in [
        ('var(--chw)', 'Chilled water'), ('var(--hw)', 'Heating hot water'), ('#7fb7cf', 'Condenser water'), ('var(--dw)', 'Domestic water'),
        ('var(--san)', 'Sanitary'), ('var(--gas)', 'Natural gas'), ('repeating-linear-gradient(90deg,var(--sig) 0 5px,transparent 5px 9px)', 'Controls'), ('#a8bec5', 'Ductwork')])
    explorer = f'''<section class="band band-ink" id="systems"><div class="wrap on-dark">
{sh("Inside the building", "Every system we build, drawn in one section.", "From the cooling tower on the roof to the boilers in the basement, our crews install and maintain the systems that make a building work.")}
<div class="bs" data-bs><figure class="bs-fig rv">{building_section()}<figcaption class="bs-legend">{legend}</figcaption></figure>
<div class="bs-side rv rv-d1"><p class="sr" id="bs-help">Choose a system to highlight it in the drawing.</p>{bbtn}<div class="bs-info" aria-live="polite"></div>{tpls}</div></div>
</div></section>'''

    # ---------- prefab split
    prefab = f'''<section class="band" id="prefab"><div class="wrap split">
<div class="split-media rv">{img(R, "sparks", "Sparks from a grinder in the Conlee fabrication shop", sizes="(max-width:900px) 100vw, 600px")}<div class="badge"><strong>38%</strong><span>of our pipe labor now happens in the shop, not overhead in the field</span></div></div>
<div class="rv rv-d1"><p class="kick">Fabrication & VDC</p><h2 class="h-l">Modeled in 3D. Built in our shop. Installed in hours, not weeks.</h2>
<p class="lead" style="margin-top:18px">Our VDC team coordinates every pipe and duct with the other trades before anything is cut. Our 62,000 sq ft shop turns that model into labeled spools, duct and multi-trade racks that arrive in the order crews will hang them.</p>
<ul class="checks"><li>{ico("check")}<span><strong>Safer.</strong> Welding at bench height, not on a lift.</span></li><li>{ico("check")}<span><strong>Faster.</strong> Shorter schedules and smaller shutdown windows.</span></li><li>{ico("check")}<span><strong>Cleaner.</strong> Less material, noise and hot work in occupied buildings.</span></li></ul>
<div class="mini-stats"><div><strong>62,000</strong><span>sq ft fabrication and sheet metal shop</span></div><div><strong>LOD 400</strong><span>coordination on every job over $2M</span></div><div><strong>14</strong><span>engineers and VDC specialists</span></div></div>
<div class="actions" style="margin-top:30px"><a class="btn btn-line" href="services/fabrication.html">Inside the shop {ico("arrow")}</a></div></div>
</div></section>'''

    # ---------- safety
    safety = f'''<section class="band band-deep" id="safety"><div class="grid-bg"></div><div class="wrap safety on-dark">
<div class="rv"><p class="kick">Safety</p><h2 class="h-l">Everyone goes home the way they came in.</h2>
<p class="lead" style="margin-top:18px">Safety is planned like any other part of the work: a pre-task plan for every crew every morning, stop-work authority for every worker and supervisors trained to lead it.</p>
<ul class="checks"><li>{ico("check")}<span>Daily pre-task planning on every job site</span></li><li>{ico("check")}<span>Full-time safety professionals in every region</span></li><li>{ico("check")}<span>ICRA, confined space and rigging programs</span></li></ul>
<div class="actions" style="margin-top:30px"><a class="btn btn-white" href="safety.html">Our safety program {ico("arrow")}</a></div></div>
<div class="gauges rv rv-d1">
<div class="gauge"><span class="t">Experience modification rate</span><strong><span data-count="0.61" data-dec="2">0.61</span></strong><div class="bar" aria-hidden="true"><i style="--w:40.7%"></i><b style="--m:66.7%"></b></div><p>Three-year EMR. 1.00 is the industry baseline (marker).</p></div>
<div class="gauge"><span class="t">Total recordable incident rate</span><strong><span data-count="0.84" data-dec="2">0.84</span></strong><div class="bar" aria-hidden="true"><i style="--w:28%"></i></div><p>Recordable injuries per 200,000 hours worked, three-year average.</p></div>
<div class="gauge"><span class="t">Hours since last lost-time incident</span><strong><span data-count="2.1" data-dec="1">2.1</span>M</strong><div class="bar" aria-hidden="true"><i style="--w:84%"></i></div><p>Across construction, fabrication and service.</p></div>
<div class="gauge"><span class="t">Foremen with OSHA 30</span><strong><span data-count="100">100</span>%</strong><div class="bar" aria-hidden="true"><i style="--w:100%"></i></div><p>Every field leader, plus first aid, CPR and competent-person training.</p></div>
</div></div></section>'''

    quotes = ''.join(f'<figure class="q rv{" rv-d" + str(i) if i else ""}"><blockquote>{e(q)}</blockquote><figcaption><strong>{e(r)}</strong>{e(o)}</figcaption></figure>' for i, (q, r, o) in enumerate(QUOTES))
    quotes = f'''<section class="band band-mist" id="clients"><div class="wrap">{sh("", "What owners and builders say.", "", center=True)}<div class="quotes">{quotes}</div></div></section>'''

    careers = f'''<section class="band" id="careers"><div class="wrap split rev">
<div class="split-media rv">{img(R, "tradesman", "Tradesman holding a hard hat", sizes="(max-width:900px) 100vw, 600px", style="object-position:50% 22%")}<div class="badge"><strong>48</strong><span>apprentices in training this year across pipefitting, plumbing, sheet metal and HVAC service</span></div></div>
<div class="rv rv-d1"><p class="kick">Careers</p><h2 class="h-l">Build a career that lasts longer than the building.</h2>
<p class="lead" style="margin-top:18px">Pipefitters, plumbers, sheet metal workers, service technicians, project managers and engineers. We train them, promote them from within and give them work they are proud to point at.</p>
<ul class="checks"><li>{ico("check")}<span>Paid apprenticeship with tuition covered</span></li><li>{ico("check")}<span>Clear paths from apprentice to superintendent</span></li><li>{ico("check")}<span>Health, retirement and a company truck for service techs</span></li></ul>
<div class="actions" style="margin-top:30px"><a class="btn" href="careers.html">View open positions {ico("arrow")}</a><a class="btn btn-line" href="careers.html#apprentice">Apprenticeships</a></div></div>
</div></section>'''

    main = hero + stats + creds + life + services + markets + projects + explorer + prefab + safety + quotes + careers + cta(R)
    page('index.html', 'Conlee Mechanical | Commercial HVAC, Plumbing & Process Piping Contractor',
         'Commercial, institutional and industrial HVAC, plumbing and process piping contractor serving Ohio schools, hospitals, fire stations, government and industry since 1986.',
         main, search='Conlee Mechanical concept homepage: commercial HVAC, plumbing, process piping, service, controls and energy contractor in Ohio. Cinematic hero reel, lifecycle, markets, building systems explorer, projects, safety.',
         extra=modal(R))
