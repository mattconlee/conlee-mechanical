# Service pages, market pages and the two overview pages.
from layout import *
from drawings import station_zones, redundancy

CHECK = ico('check')
NO = '<span class="no" aria-label="Not included">—</span>'
YES = f'<span class="sr">Included</span>{CHECK}'
YEAR = 2026


def steps_block(steps):
    return f'<ol class="steps" style="--n:{len(steps)}">' + ''.join(
        f'<li class="step rv{" rv-d" + str(min(i, 3)) if i else ""}"><span class="node">{ico(ic)}</span><h3>{e(t)}</h3><p>{e(p)}</p></li>' for i, (ic, t, p) in enumerate(steps)) + '</ol>'


def spotlight(R, pid, kick='Project spotlight'):
    p = PROJECTS[pid]
    kpi = ''.join(f'<div><strong>{e(b)}</strong><span>{e(a)}</span></div>' for a, b in p['kpi'])
    return f'''<div class="split"><div class="split-media rv">{img(R, p["img"], p["alt"], sizes="(max-width:900px) 100vw, 600px")}<div class="badge">{ico("pin")}<span><strong style="font-size:17px;display:block">{e(p["loc"])}</strong>{e(p["market"])}</span></div></div>
<div class="rv rv-d1"><p class="kick">{kick}</p><h2 class="h-l">{e(p["title"])}</h2><p class="lead" style="margin-top:16px">{e(p["sum"])}</p><div class="prose" style="margin-top:14px"><p>{e(p["body"][0])}</p></div>
<div class="mini-stats">{kpi}</div><div class="actions" style="margin-top:28px"><button class="btn" type="button" data-pj="{pid}" aria-haspopup="dialog">Read the case study {ico("arrow")}</button><a class="btn btn-line" href="{R}projects.html">All projects</a></div></div></div>'''


# ---------------------------------------------------------------- special modules for services
def svc_module(R, s):
    slug = s['slug']
    if slug == 'process-piping':
        t = s['table']
        return 'materials', 'Materials & codes', f'''<section class="band" id="materials"><div class="wrap">{sh("Materials & codes", e(t["title"]) + ".", "Every system is built to the governing ASME or NFPA code, with the joining method and test your engineer specifies.")}
<div class="rv">{table(t["cols"], [[e(c) for c in r] for r in t["rows"]])}</div><p class="fig-cap">Typical combinations. Final materials, joining methods and test pressures follow the project specification and the engineer of record.</p></div></section>'''
    if slug == 'service':
        rows = [['Scheduled inspections and PM tasks', YES, YES, YES], ['Filter, belt and lubrication program', YES, YES, YES],
                ['Emergency response target (metro)', '4 hours', '2 hours', '2 hours'], ['Discount on repair labor', '10%', '15%', 'Included'],
                ['Water treatment program', NO, YES, YES], ['Remote BAS alarm monitoring', NO, YES, YES], ['Parts and repair coverage', NO, NO, YES],
                ['Condition report and capital forecast', 'Annual', 'Semi-annual', 'Quarterly'],
                ['Best for', 'Buildings with strong in-house staff', 'Most schools, offices and public buildings', 'Critical facilities that need a fixed annual cost']]
        return 'agreements', 'Agreements', f'''<section class="band" id="agreements"><div class="wrap">{sh("Service agreements", "Three levels of coverage. One standard of work.", "Every agreement starts with a baseline audit and uses the same manufacturer-based task lists. The difference is how much risk you want us to carry.")}
<div class="rv">{table(["Coverage", "Essential", "Performance", "Comprehensive"], rows)}</div><p class="fig-cap">Sample agreement structure. Response targets apply in metro service areas around Columbus, Dayton and Cincinnati.</p></div></section>'''
    if slug == 'controls':
        cards = ''.join(f'<div class="cap rv">{ico("alert")}<h3>{e(t)}</h3><p>{e(p)}</p></div>' for t, p in s['findings'])
        return 'findings', 'What analytics find', f'''<section class="band" id="findings"><div class="wrap">{sh("Analytics & fault detection", "What analytics usually find in the first 90 days.", "Fault detection software reads every trend in your system, every few minutes. These are the faults it flags most often in buildings we take over.")}
<div class="cap-grid">{cards}</div></div></section>'''
    if slug == 'energy':
        rows = []
        for name, tag, yr, life in s['rul']:
            age = YEAR - yr
            rem = life - age
            st = ('<span class="st r">Past median life</span>' if rem <= 0 else '<span class="st a">Plan replacement</span>' if rem <= 3 else '<span class="st g">Monitor</span>')
            rows.append([e(name), tag, str(yr), f'{life} yrs', f'{age} yrs', st])
        return 'assessment', 'Sample assessment', f'''<section class="band" id="assessment"><div class="wrap">{sh("Sample condition assessment", "Know what will fail before it fails.", "An excerpt from a sample assessment of a 1990s middle school. Each asset is compared to its median service life, then ranked by risk and the cost of failure.")}
<div class="rv">{table(["Equipment", "Tag", "Installed", "Median service life", f"Age in {YEAR}", "Status"], rows)}</div>
<p class="fig-cap">Median service life values from ASHRAE equipment life data. Actual life depends on maintenance, water treatment and operating hours, which is why we inspect before we recommend.</p></div></section>'''
    if slug == 'preconstruction':
        rows = [['Plan & spec (design-bid-build)', 'Owner’s engineer', 'At bid, after design is complete', 'Public work awarded to the lowest responsive, responsible bidder'],
                ['Design-assist', 'Owner’s engineer, with our input', 'Schematic design or design development', 'Complex projects where cost and constructability need early input'],
                ['Design-build', 'Conlee, with a licensed engineer of record', 'Concept', 'Fast schedules and single-point accountability'],
                ['CM at risk trade partner', 'Owner’s engineer', 'Often at design development, then GMP', 'Large institutional projects led by a construction manager'],
                ['Job order contracting & cooperatives', 'Defined per task order', 'Per task order', 'Recurring renovation and repair work without a full bid cycle'],
                ['Energy savings performance contract', 'Conlee or ESCO team', 'Investment-grade audit', 'Upgrades paid from guaranteed energy and maintenance savings']]
        return 'delivery', 'Delivery methods', f'''<section class="band" id="delivery"><div class="wrap">{sh("Delivery methods", "However your project is bought, we know how to deliver it.", "We work under every common public and private delivery method, and help owners choose the one that fits the project.")}
<div class="rv">{table(["Method", "Design responsibility", "When we join", "Best suited for"], rows)}</div></div></section>'''
    if slug == 'fabrication':
        rows = [['Work position', 'Bench height, with fixtures and pipe rotators', 'Overhead, on lifts and ladders'],
                ['Quality control', 'Inspected and tested before it ships', 'Inspected after it is installed'],
                ['Weather and access', 'Controlled, year round', 'Weather, other trades and occupied areas'],
                ['Hot work in your building', 'Minimal', 'At nearly every joint'],
                ['Material', 'Cut from the model with little waste', 'Cut to field measurements'],
                ['Schedule', 'Built in parallel with site work', 'Built in sequence on site']]
        return 'compare', 'Shop vs. field', f'''<section class="band" id="compare"><div class="wrap">{sh("Shop vs. field", "Why we build as much as we can in the shop.", "The same assembly, built in two places.")}
<div class="rv">{table(["", "In our shop", "In the field"], rows)}</div></div></section>'''
    if slug == 'hvac-construction':
        return 'refrigerants', 'Refrigerants', f'''<section class="band band-tight" id="refrigerants"><div class="wrap"><div class="callout rv">{ico("snow")}<div><h3>Ready for the refrigerant transition</h3><p>New comfort-cooling equipment is moving to lower-GWP refrigerants, many of them mildly flammable A2L blends. Our technicians are trained on A2L handling, and we design machine rooms and leak detection to ASHRAE 15 and 34.</p></div><a class="btn btn-white" href="{svc_url(R, "energy")}">Plan your transition {ico("arrow")}</a></div></div></section>'''
    if slug == 'plumbing':
        return 'medgas', 'Medical gas', f'''<section class="band band-tight" id="medgas"><div class="wrap"><div class="callout rv">{ico("hospital")}<div><h3>Medical gas, installed by certified hands</h3><p>Oxygen, medical air, vacuum and nitrous oxide systems are installed by ASSE 6010 certified plumbers to NFPA 99, then verified by an independent ASSE 6030 verifier before any patient is connected.</p></div><a class="btn btn-white" href="{mkt_url(R, "healthcare")}">Healthcare work {ico("arrow")}</a></div></div></section>'''
    return None, None, ''


def service_page(s):
    R = '../'
    mod_id, mod_t, mod = svc_module(R, s)
    nav = [('overview', 'Overview'), ('capabilities', 'Capabilities')] + ([('systems', 'Systems')] if s.get('systems') else [])
    if mod_id: nav.append((mod_id, mod_t))
    nav += [('process', 'Process'), ('project', 'Project'), ('faq', 'FAQ')]
    glance = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in s['glance'])
    caps = ''.join(f'<div class="cap rv">{ico(i)}<h3>{e(t)}</h3><p>{e(p)}</p></div>' for i, t, p in s['caps'])
    cols = ''.join(f'<div class="rv"><h3>{ico(i)}{e(t)}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in items)}</ul></div>' for t, i, items in s.get('systems', []))
    sys_sec = f'<section class="band" id="systems"><div class="wrap">{sh("Systems & equipment", "Systems we install and maintain.", "")}<div class="sys-cols">{cols}</div></div></section>' if cols else ''
    mk = ''.join(f'<a href="{mkt_url(R, k)}">{ico(MKT[k]["icon"])}{e(MKT[k]["name"])}</a>' for k in s['markets'])
    rel = ''.join(f'<a href="{svc_url(R, k)}">{ico(SVC[k]["icon"])}<span><strong>{e(SVC[k]["name"])}</strong><small>{e(SVC[k]["short"])}</small></span>{ico("arrow")}</a>' for k in s['related'])
    main = f'''{phero(R, s["hero"], s["hero_alt"], [("Services", "../services.html"), (s["name"], None)], e(s["h1"]), e(s["lead"]),
        actions=f'<a class="btn" href="../contact.html">Request a proposal {ico("arrow")}</a><a class="btn btn-ghost" href="../contact.html#service">Request service</a>',
        facts=s["facts"], kick=s["name"])}
{subnav(nav)}
<section class="band" id="overview"><div class="wrap ov"><div class="rv"><p class="kick">Overview</p><h2 class="h-l">{e(s["short"])}</h2><div class="prose" style="margin-top:22px">{"".join(f"<p>{e(p)}</p>" for p in s["ov"])}</div>
<h3 style="font-size:17px;margin:32px 0 12px">Markets we serve with this work</h3><div class="tags">{mk}</div></div>
<aside class="glance rv rv-d1"><h3>At a glance</h3><dl>{glance}</dl><a class="btn" href="../contact.html">Talk to an estimator {ico("arrow")}</a></aside></div></section>
<section class="band band-mist" id="capabilities"><div class="wrap">{sh("Capabilities", f"What our {e(s['name'].lower()) if not s['name'].isupper() else e(s['name'])} teams deliver.", "Self-performed by Conlee crews and engineers, coordinated under one superintendent.")}<div class="cap-grid">{caps}</div></div></section>
{sys_sec}
{mod}
<section class="band band-deep" id="process"><div class="grid-bg"></div><div class="wrap on-dark">{sh("How we work", "A process built around fewer surprises.", "")}{steps_block(s["steps"])}</div></section>
<section class="band" id="project"><div class="wrap">{spotlight(R, s["project"])}</div></section>
<section class="band band-mist" id="faq"><div class="wrap">{faq_block(s["faq"], R=R)}</div></section>
<section class="band band-tight"><div class="wrap"><h2 class="h-m rv" style="margin-bottom:22px">Related services</h2><div class="rel rv">{rel}</div></div></section>
{cta(R)}'''
    page(f'services/{s["slug"]}.html', f'{s["name"]} | Conlee Mechanical', s['short'] + ' ' + s['lead'][:120],
         main, active='services', search=f'{s["name"]} service page: {s["short"]}', extra=modal(R))


# ---------------------------------------------------------------- market modules
MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']


def gantt():
    rows = [('Board approval & award', 'Contract and early equipment release', 0, 2, 'dk'),
            ('Submittals & 3D coordination', 'Clash-free model before fabrication', 1, 7, ''),
            ('Equipment manufacturing', 'Chillers, air handlers, boilers', 2, 10, ''),
            ('Shop prefabrication', 'Spools, duct and racks staged by wing', 5, 10, ''),
            ('Mobilize, demolition & rough-in', 'Day one of summer break', 10, 12, 'cu'),
            ('Set equipment & install', 'Two shifts when needed', 11, 14, 'cu'),
            ('Startup, TAB & commissioning', 'Before teachers return', 14, 15, 'cu'),
            ('Training & closeout', 'Custodial and maintenance staff', 15, 18, 'dk')]
    h = '<div class="gantt-h" aria-hidden="true"><div>Phase</div>' + ''.join(f'<div{" class=sum" if m in ("Jun", "Jul", "Aug") else ""}>{m}</div>' for m in MONTHS) + '</div>'
    body = ''
    for t, sub, a, b, c in rows:
        when = f'{MONTHS[a // 2]} {"1" if a % 2 == 0 else "15"} to {MONTHS[(b - 1) // 2]} {"15" if (b - 1) % 2 == 0 else "end"}'
        body += f'<div class="gantt-r"><span>{e(t)}<small>{e(sub)}</small></span><i class="bar2 {c}" style="grid-column:{a + 2}/{b + 2}" title="{when}"></i><span class="sr">{when}</span></div>'
    key = '<div class="key"><span><i style="background:var(--deep)"></i>Owner & closeout</span><span><i style="background:var(--steel-lt)"></i>Preconstruction & procurement</span><span><i style="background:var(--copper)"></i>On-site work</span><span><i class="ks"></i>Summer break (about 74 days)</span></div>'
    return f'<div class="gantt rv" role="figure" aria-label="Typical K-12 summer HVAC replacement schedule">{h}<div class="gantt-body"><div class="gantt-sum" style="--a:10;--b:15"></div>{body}</div></div>{key}'


def icra_module():
    rows = [['Low', 'I', 'II', 'II', 'III / IV'], ['Medium', 'I', 'II', 'III', 'IV'], ['High', 'I', 'II', 'III / IV', 'IV'], ['Highest', 'II', 'III / IV', 'III / IV', 'IV']]
    CL = {'I': '1', 'II': '2', 'III': '3', 'IV': '4', 'III / IV': '4'}
    rows = [[r[0]] + [f'<span class="cls c{CL[c]}">Class {c}</span>' for c in r[1:]] for r in rows]
    t = table(['Patient risk', 'A · Inspection', 'B · Small scale', 'C · Demolition', 'D · Major work'], rows)
    mop = ''.join(f'<li>{ico(i)}<span><strong>{a}</strong>{b}</span></li>' for i, a, b in [
        ('doc', 'Scope and affected areas', 'Every room, system and service the shutdown touches.'),
        ('users', 'Notifications', 'Clinical leaders, infection prevention, safety and facilities, signed off in advance.'),
        ('layers', 'Temporary services', 'Backup air, water, medical gas or power for every affected area.'),
        ('clock', 'Sequence and timing', 'Step-by-step, minute-by-minute, at the lowest-impact hour.'),
        ('alert', 'Rollback plan', 'How to restore service immediately if anything goes wrong.'),
        ('check', 'Restoration and verification', 'Pressures, temperatures and alarms verified before handback.')])
    return f'''<div class="ov"><div class="rv"><h3 class="h-m" style="margin-bottom:8px">Typical ICRA precaution class</h3><p class="muted" style="margin-bottom:20px">By construction activity type and patient risk group.</p>{t}
<p class="fig-cap">Activity types: A, inspection and non-invasive work; B, small-scale, short-duration work with minimal dust; C, work that generates moderate to high dust or requires demolition; D, major demolition and construction. Based on the widely used ICRA matrix. The final class for every project is set with the facility’s infection prevention team. Class III and IV work requires sealed containment, negative pressure with HEPA filtration and daily inspection.</p></div>
<aside class="rv rv-d1"><h3 class="h-m">Every shutdown has a written method of procedure</h3><ul class="aside-list">{mop}</ul></aside></div>'''


def shutdown_module():
    ph = [(2, 'Line stop & lockout', 'c1', 'Operations stops the line; every energy source is locked out, tagged and verified.'),
          (3, 'Drain & isolate', '', 'Systems are drained, isolated and confirmed safe for hot work and entry.'),
          (5, 'Demolition', '', 'Existing piping is removed at each pre-marked tie-in point.'),
          (12, 'Set spools & tie in', 'c2', 'Pre-tested spools staged at each location are set, welded and bolted up.'),
          (6, 'Test, flush & inspect', '', 'Pressure tests, flushing and inspection against the turnover checklist.'),
          (8, 'Restart & stabilize', 'c1', 'Operations restarts the line with our crew standing by until it is stable.')]
    bar, lst, t = '', '', 0
    for i, (hrs, name, c, d) in enumerate(ph):
        bar += f'<div class="{c}" style="--h:{hrs}"><span>{e(name)}</span></div>'
        lst += f'<li class="rv"><b>Hours {t}–{t + hrs}</b><h3>{e(name)}</h3><p>{e(d)}</p></li>'
        t += hrs
    axis = ''.join(f'<span style="left:{h / 36 * 100:.3f}%">{h}h</span>' for h in range(0, 37, 6))
    return f'<div class="sd rv" role="figure" aria-label="A 36-hour weekend shutdown plan, in six phases"><div class="sd-bar">{bar}</div><div class="sd-axis" aria-hidden="true">{axis}</div></div><ol class="sd-list">{lst}</ol>'


def redundancy_module():
    cards = ''
    for k, t, p in (('n', 'N', 'Exactly enough capacity for the load. Any failure or maintenance outage reduces cooling.'),
                    ('n1', 'N+1', 'One additional unit beyond what the load needs, so any single component can fail or be serviced.'),
                    ('2n', '2N', 'Two complete, independent systems, each able to carry the full load on its own.')):
        cards += f'<div class="red rv">{redundancy(k)}<h3>{t}</h3><p>{e(p)}</p></div>'
    rows = [['Level 1', 'Factory witness testing', 'Chillers, CRAH units and pumps tested at the factory before they ship.'],
            ['Level 2', 'Delivery & installation inspection', 'Equipment received undamaged and installed to the drawings and the manufacturer’s requirements.'],
            ['Level 3', 'Startup & pre-functional checks', 'Manufacturer startup, point-to-point checks, flushing and pre-functional checklists.'],
            ['Level 4', 'Functional performance testing', 'Each system run through its sequences of operation across the full range of conditions.'],
            ['Level 5', 'Integrated systems testing', 'All systems tested together under load banks, including utility failure and failover.']]
    return f'''<div class="red-grid">{cards}</div>
<div style="margin-top:56px" class="rv"><h3 class="h-m" style="margin-bottom:8px">Commissioning, level by level</h3><p class="muted" style="margin-bottom:20px">We plan for all five levels from the first coordination meeting.</p>{table(["Level", "Name", "What is verified"], rows)}</div>'''


def market_page(m):
    R = '../'
    slug = m['slug']
    mods = {
        'education': ('schedule', 'Summer schedule', 'The summer window', 'One summer. A schedule that works backward from the first day of school.', 'A typical single-building HVAC replacement. Equipment is bought in winter, prefabrication happens in spring, and the building is commissioned before teachers return.', gantt(), ''),
        'healthcare': ('icra', 'Infection control', 'Infection control & shutdowns', 'Infection control is planned, not improvised.', 'We work under ICRA permits every day. The precaution class is set before work starts, and every utility interruption follows a written method of procedure.', icra_module(), ''),
        'public-safety': ('zones', 'Station design', 'Station zoning', 'Hot, transition and cold zones, held apart by air.', 'Firefighter cancer prevention starts with the building. Pressure relationships and dedicated exhaust keep diesel exhaust and contaminated gear out of the spaces where crews eat and sleep.',
                          f'<figure class="fig-card rv">{station_zones()}</figure><p class="fig-cap">Concept plan. Air moves from the positively pressurized living quarters toward the negatively pressurized apparatus bay, never the reverse. Source-capture exhaust starts automatically on dispatch.</p>', ''),
        'industrial': ('shutdown', 'Shutdown plan', 'Shutdown execution', 'A 36-hour weekend shutdown, planned to the hour.', 'Tie-ins are the only work that needs your line down. Everything else is fabricated, tested and staged before the shutdown starts.', shutdown_module(), ''),
        'mission-critical': ('redundancy', 'Redundancy', 'Redundancy & commissioning', 'Redundancy you can prove, not just draw.', 'Cooling architectures are chosen for the uptime the facility promises. Then every level of commissioning proves they behave as designed.', redundancy_module(), 'band-ink'),
    }
    mid, mnav, mk, mh, ml, mbody, mband = mods[slug]
    nav = [('matters', 'What matters'), ('approach', 'Our approach'), (mid, mnav), ('capabilities', 'Capabilities'), ('projects', 'Projects'), ('faq', 'FAQ')]
    matters = ''.join(f'<div class="cap rv">{ico(i)}<h3>{e(t)}</h3><p>{e(p)}</p></div>' for i, t, p in m['matters'])
    at, ap, al = m['approach']
    cols = ''.join(f'<div class="rv"><h3>{ico(i)}{e(t)}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in items)}</ul></div>' for t, i, items in m['cols'])
    pjs = ''.join(pj_card(R, p) for p in m['projects'])
    dark = mband in ('band-ink', 'band-deep')
    main = f'''{phero(R, m["hero"], m["alt"], [("Markets", "../markets.html"), (m["name"], None)], e(m["h1"]), e(m["lead"]),
        actions=f'<a class="btn" href="../contact.html">Request a proposal {ico("arrow")}</a><a class="btn btn-ghost" href="#projects">See projects</a>',
        facts=m["facts"], kick=m["label"])}
{subnav(nav)}
<section class="band" id="matters"><div class="wrap">{sh("What matters", f"What {e(m['name'].lower() if slug != 'mission-critical' else 'mission-critical')} owners need from a mechanical contractor.", "")}<div class="cap-grid c4">{matters}</div></div></section>
<section class="band band-mist" id="approach"><div class="wrap split"><div class="split-media rv">{img(R, m["split"], m["split_alt"], sizes="(max-width:900px) 100vw, 600px")}</div>
<div class="rv rv-d1"><p class="kick">Our approach</p><h2 class="h-l">{e(at)}</h2><p class="lead" style="margin-top:16px">{e(ap)}</p><ul class="checks">{"".join(f"<li>{CHECK}<span>{x}</span></li>" for x in al)}</ul></div></div></section>
<section class="band {mband}" id="{mid}">{'<div class="grid-bg"></div>' if dark else ''}<div class="wrap{' on-dark' if dark else ''}">{sh(mk, e(mh), e(ml))}{mbody}</div></section>
<section class="band{'' if dark else ' band-mist'}" id="capabilities"><div class="wrap">{sh("Capabilities", f"Systems we build and maintain for {e(m['name'].lower() if slug not in ('mission-critical',) else 'mission-critical')} clients.", "")}<div class="sys-cols">{cols}</div></div></section>
<section class="band{' band-mist' if dark else ''}" id="projects"><div class="wrap">{sh("Projects", f"Recent {e(m['name'].split(' &')[0].lower())} work.", right=f'<p><a class="link" href="../projects.html#{slug}">All {e(m["name"].lower())} projects {ico("arrow")}</a></p>')}<div class="pj-grid">{pjs}</div></div></section>
<section class="band band-mist" id="faq"><div class="wrap">{faq_block(m["faq"], R=R)}</div></section>
{cta(R)}'''
    page(f'markets/{slug}.html', f'{m["name"]} Mechanical Contractor | Conlee Mechanical', m['lead'][:155],
         main, active='markets', search=f'{m["name"]} market page: {m["short"]}', extra=modal(R))


# ---------------------------------------------------------------- overview pages
def services_overview():
    R = ''
    trades = [['Pipefitting & welding', YES, 'ASME Section IX procedures'], ['Sheet metal & ductwork', YES, '62,000 sq ft shop with coil line'],
              ['Plumbing & medical gas', YES, 'Licensed plumbers, ASSE 6010'], ['Building automation', YES, 'Open-protocol design and programming'],
              ['Startup & service', YES, '60+ technicians, 24/7 dispatch'], ['VDC & engineering', YES, 'Licensed PEs and fabrication-level models'],
              ['Test & balance', 'Partner', 'Independent, NEBB or AABC certified'], ['Insulation', 'Partner', 'Long-term specialty partners']]
    main = f'''{phero(R, "reel-piping", "Stainless process piping in a production plant", [("Services", None)], "Every mechanical discipline your building needs, under one roof.",
        "Construction, fabrication, service, controls and energy expertise that share one model, one schedule and one standard of work, from preconstruction to the fiftieth year.",
        actions=f'<a class="btn" href="contact.html">Request a proposal {ico("arrow")}</a>', facts=[("8", "Service lines"), ("6", "Self-performed trades"), ("24/7", "Service dispatch")], kick="Services")}
<section class="band band-mist"><div class="wrap">{sh("Services", "Choose a discipline.", "Each service page covers capabilities, systems, our process, a project and common questions.")}<div class="svc-grid">{"".join(svc_card(R, s) for s in SERVICES)}</div></div></section>
<section class="band"><div class="wrap ov"><div class="rv"><p class="kick">Self-performed</p><h2 class="h-l">The trades that decide quality are ours.</h2><p class="lead" style="margin-top:18px">We self-perform the work that determines whether a system runs well for decades. Where an independent party protects the owner, as with test and balance, we bring in certified specialists.</p>
<div style="margin-top:28px">{table(["Trade", "Self-performed", "Notes"], trades)}</div></div>
<aside class="glance rv rv-d1"><h3>One contract, one point of accountability</h3><dl><div><dt>Superintendent</dt><dd>One for the whole mechanical scope</dd></div><div><dt>Model</dt><dd>One coordinated model, from VDC to the field</dd></div><div><dt>Records</dt><dd>Turnover data loaded straight into our service system</dd></div><div><dt>Warranty</dt><dd>Handled by the same service team that maintains it</dd></div></dl><a class="btn" href="prequal.html">Bid center {ico("arrow")}</a></aside></div></section>
{cta(R)}'''
    page('services.html', 'Services | Conlee Mechanical', 'HVAC construction, commercial plumbing, process piping, service, building automation, energy renewal, preconstruction and fabrication.', main, active='services',
         search='Services overview: HVAC construction, plumbing, process piping, service & maintenance, controls, energy, preconstruction & design-build, fabrication.')


def markets_overview():
    R = ''
    rows = ''
    for i, m in enumerate(MARKETS):
        proof = ''.join(f'<div><strong>{e(a)}</strong><span>{e(b)}</span></div>' for a, b in m['facts'])
        rows += f'''<section class="band{" band-mist" if i % 2 else ""}" id="{m["slug"]}"><div class="wrap split{" rev" if i % 2 else ""}"><div class="split-media rv">{img(R, m["hero"], m["alt"], sizes="(max-width:900px) 100vw, 600px")}</div>
<div class="rv rv-d1"><p class="kick">{e(m["label"])}</p><h2 class="h-l">{e(m["h1"])}</h2><p class="lead" style="margin-top:16px">{e(m["short"])}</p><ul class="checks">{"".join(f"<li>{CHECK}<span><strong>{e(t)}.</strong> {e(p.split('.')[0])}.</span></li>" for _, t, p in m["matters"][:3])}</ul>
<div class="mini-stats">{proof}</div><div class="actions" style="margin-top:28px"><a class="btn" href="markets/{m["slug"]}.html">{e(m["name"])} {ico("arrow")}</a></div></div></div></section>'''
    main = f'''{phero(R, "civic", "Brick public building with a covered entry drive", [("Markets", None)], "The buildings communities depend on.",
        "Five markets, each with its own rules: summer windows, infection control, public bidding, shutdown planning and uptime. We know them because we work in them every day.",
        facts=[("180+", "School buildings"), ("6", "Hospitals with on-site teams"), ("38", "Fire & EMS stations"), ("42 MW", "IT load cooled")], kick="Markets")}
{subnav([(m["slug"], m["name"]) for m in MARKETS])}
{rows}{cta(R)}'''
    page('markets.html', 'Markets | Conlee Mechanical', 'Mechanical contractor for K-12 and higher education, healthcare, public safety and government, industrial and mission-critical facilities.', main, active='markets',
         search='Markets overview: education, healthcare, public safety & government, industrial & manufacturing, mission critical & life science.')


def build():
    for s in SERVICES: service_page(s)
    for m in MARKETS: market_page(m)
    services_overview(); markets_overview()
