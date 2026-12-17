# Projects, company, safety, careers, contact, bid center and brand pages.
from layout import *
from data import PEOPLE

CHECK = ico('check')


def projects_page():
    R = ''
    chips = [('all', 'All projects')] + [(m['slug'], m['name']) for m in MARKETS]
    ch = ''.join(f'<button class="chip" type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{e(t)} <span class="n"></span></button>' for k, t in chips)
    order = ['brendan-plant', 'northridge-ms', 'harmon-fire', 'colo-hall', 'alder-labs', 'meridian-process', 'county-911', 'mercy-pharmacy', 'justice-repipe', 'logistics-rtu', 'district-service']
    cards = ''.join(pj_card(R, p, feat=(i == 0)) for i, p in enumerate(order))
    main = f'''{phero(R, "site-aerial", "Construction crew standing on a large concrete deck, seen from above", [("Projects", None)], "Work we are proud to put our name on.",
        "Central plants replaced in hospitals that never closed. Classrooms renewed in a single summer. Data halls proven under load. A selection of recent Conlee work.",
        facts=[("11", "Featured case studies"), ("$90M+", "Mechanical value shown"), ("0", "Unplanned outages")], kick="Projects")}
<section class="band"><div class="wrap">
<div class="filters" role="group" aria-label="Filter projects by market">{ch}</div>
<div class="pj-grid" data-pj-grid>{cards}</div>
<p class="empty" data-empty hidden>No projects in this market yet.</p>
</div></section>
<section class="band band-mist"><div class="wrap"><div class="callout rv">{ico("clipboard")}<div><h3>Need references for a bid?</h3><p>Our bid center has project lists by market, owner references and key personnel resumes, ready for your prequalification.</p></div><a class="btn btn-white" href="prequal.html">Go to the bid center {ico("arrow")}</a></div></div></section>
{cta(R)}'''
    page('projects.html', 'Projects | Conlee Mechanical', 'Case studies from Conlee Mechanical: hospital central plants, school HVAC replacements, fire stations, 911 centers, process piping and data centers.', main,
         active='projects', search='Project portfolio with market filters and case-study dialogs: healthcare, education, public safety, industrial, mission critical.', extra=modal(R))


def about_page():
    R = ''
    hist = [('1986', 'Raymond Conlee, a journeyman pipefitter, opens a four-person shop in Columbus.'),
            ('1998', 'First hospital central plant. The first dedicated fabrication shop opens.'),
            ('2009', 'Dayton branch opens. Design-build and in-house engineering added.'),
            ('2016', 'Erin Conlee becomes President. VDC group and controls division formed.'),
            ('2024', 'Shop expands to 62,000 sq ft. Cincinnati service branch opens.')]
    h = ''.join(f'<li class="rv"><strong>{y}</strong><p>{e(t)}</p></li>' for y, t in hist)
    people = ''.join(f'<article class="person rv"><span class="mono" aria-hidden="true">{i}</span><h3>{e(n)}</h3><div class="role">{e(r)}</div><p>{e(b)}</p></article>' for i, n, r, b in PEOPLE)
    vals = [('hardhat', 'Do the work ourselves', 'We self-perform the trades that decide quality, so one company owns the result.'),
            ('target', 'Plan it before we build it', 'Every job is modeled, sequenced and staffed before the first crew arrives.'),
            ('shield', 'Nobody gets hurt', 'Stop-work authority belongs to every person on every Conlee job.'),
            ('users', 'Grow our own', 'Nearly half of our superintendents started as Conlee apprentices.'),
            ('clock', 'Answer the call', 'A live dispatcher, every hour of every day, for every customer.'),
            ('book', 'Tell owners the truth', 'Including when the right answer is to repair, not replace.')]
    v = ''.join(f'<div class="cap rv">{ico(i)}<h3>{e(t)}</h3><p>{e(p)}</p></div>' for i, t, p in vals)
    locs = ''.join(f'<div class="loc rv"><h3>{o["city"]}</h3><p class="t">{e(o["t"])}</p><p>{o["addr"]}</p><p class="tnum" style="margin-top:6px;font-weight:600">{o["ph"]}</p></div>' for o in OFFICES)
    lic = [['Ohio Construction Industry Licensing Board', 'HVAC, hydronics and plumbing contractor', 'Sample license numbers available in the prequalification packet'],
           ['ASME Section IX', 'Qualified welding procedures (WPS/PQR) and welder qualifications', 'Carbon steel, stainless and orbital procedures'],
           ['ASSE 6010', 'Medical gas installer certification', 'Healthcare plumbing crews'],
           ['EPA Section 608', 'Refrigerant technician certification', 'All service technicians'],
           ['OSHA 30-hour', 'Construction safety training', 'Every foreman and superintendent'],
           ['Backflow prevention', 'Certified tester credentials', 'Service plumbing team']]
    main = f'''{phero(R, "skyline", "City skyline seen from above at dusk", [("Company", None)], "Forty years of building what institutions depend on.",
        "Conlee Mechanical is a second-generation, family-owned mechanical contractor: 420 people in three Ohio offices who build, fabricate, service and improve the systems inside the region’s most important buildings.",
        facts=[("1986", "Founded in Columbus"), ("420+", "Employees"), ("3", "Ohio offices"), ("2nd", "Generation, family owned")], kick="Company")}
{subnav([("story", "Our story"), ("history", "History"), ("leadership", "Leadership"), ("values", "How we work"), ("credentials", "Credentials"), ("locations", "Locations")])}
<section class="band" id="story"><div class="wrap ov"><div class="rv"><p class="kick">Our story</p><h2 class="h-l">Started by a pipefitter. Still run by people who build.</h2>
<div class="prose" style="margin-top:22px"><p>Raymond Conlee started the company in 1986 with a truck, a welding rig and three other pipefitters. The first jobs were boiler replacements in Columbus schools. Forty years later, schools are still the core of our work, alongside hospitals, fire stations, public buildings, plants and data centers across Ohio.</p>
<p>The company has grown, but the idea has not changed: do the critical work with our own people, plan it carefully, and stay with the building long after the ribbon is cut. That is why our construction, service, controls and energy teams share one set of records, and why so many owners have worked with us for decades.</p></div></div>
<aside class="glance rv rv-d1"><h3>Company facts</h3><dl><div><dt>Headquarters</dt><dd>Columbus, Ohio, with fabrication shop</dd></div><div><dt>Ownership</dt><dd>Private, second-generation family ownership</dd></div><div><dt>People</dt><dd>420+ employees, 310 in the field</dd></div><div><dt>Annual volume</dt><dd>$185 million</dd></div><div><dt>Bonding</dt><dd>$80M single / $200M aggregate</dd></div><div><dt>NAICS</dt><dd>238220 · Plumbing, heating and air-conditioning contractors</dd></div></dl><a class="btn" href="prequal.html">Prequalification packet {ico("arrow")}</a></aside></div></section>
<section class="band band-mist" id="history"><div class="wrap">{sh("History", "Four decades, five milestones.", "In 2026 we mark forty years in business.")}<ol class="hist">{h}</ol></div></section>
<section class="band" id="leadership"><div class="wrap">{sh("Leadership", "Led by people who came up through the work.", "")}<div class="people">{people}</div></div></section>
<section class="band band-deep" id="values"><div class="grid-bg"></div><div class="wrap on-dark">{sh("How we work", "Six commitments behind every Conlee job.", "")}<div class="cap-grid">{v}</div></div></section>
<section class="band" id="credentials"><div class="wrap">{sh("Licenses & credentials", "Licensed, certified and qualified.", "Detailed certificates, license numbers and welder qualifications are included in our prequalification packet.")}<div class="rv">{table(["Credential", "Scope", "Who holds it"], [[e(c) for c in r] for r in lic])}</div></div></section>
<section class="band band-mist" id="locations"><div class="wrap">{sh("Locations", "Three offices. One standard.", "Construction crews and service technicians are based across central, western and southwest Ohio.")}<div class="locs">{locs}</div></div></section>
{cta(R)}'''
    page('about.html', 'Company | Conlee Mechanical', 'Second-generation, family-owned mechanical contractor founded in Columbus, Ohio in 1986. History, leadership, values, credentials and locations.', main,
         active='about', search='About Conlee Mechanical: story, history timeline, leadership team, values, licenses and credentials, office locations.')


def safety_page():
    R = ''
    prog = [('clipboard', 'Pre-task planning, every crew, every day', 'Each crew reviews the day’s tasks, hazards and controls before work starts, and signs the plan.'),
            ('alert', 'Stop-work authority', 'Anyone on a Conlee job can stop work they believe is unsafe, without fear of consequences.'),
            ('hardhat', 'Trained field leadership', 'Every foreman holds OSHA 30 and completes our supervisor safety leadership program.'),
            ('layers', 'Lifts, rigging and fall protection', 'Written rigging plans for critical lifts and 100% tie-off above six feet.'),
            ('hospital', 'Healthcare and occupied buildings', 'ICRA training, interim life safety measures and background-checked crews for schools and hospitals.'),
            ('van', 'Fleet and driver safety', 'Telematics, defensive driving training and inspections for our 180-vehicle service fleet.')]
    p = ''.join(f'<div class="cap rv">{ico(i)}<h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, t, d in prog)
    rows = [['Experience modification rate', '0.64', '0.61', '0.58'], ['Total recordable incident rate', '0.92', '0.84', '0.76'],
            ['DART rate', '0.41', '0.36', '0.30'], ['Lost-time incidents', '1', '0', '0'], ['Hours worked', '642,000', '691,000', '735,000']]
    train = [['All field employees', 'OSHA 10, site orientation, fall protection, first aid & CPR', 'Annual refreshers'],
             ['Foremen & superintendents', 'OSHA 30, competent person, supervisor leadership', 'Every 3 years'],
             ['Healthcare crews', 'ICRA, interim life safety measures, hospital orientation', 'Annual'],
             ['Welders', 'Hot work, fire watch, ASME qualification', 'Per procedure'],
             ['Service technicians', 'EPA 608, A2L refrigerants, arc flash & LOTO, confined space', 'Annual'],
             ['Rigging crews', 'Qualified rigger and signal person', 'Every 5 years']]
    main = f'''{phero(R, "rebar-crew", "Construction workers in harnesses placing reinforcing steel", [("Safety", None)], "Everyone goes home the way they came in.",
        "Safety at Conlee is planned like any other part of the work, led by supervisors and owned by every person on the job.",
        facts=[("0.61", "Three-year EMR"), ("0.84", "Three-year TRIR"), ("2.1M", "Hours without lost time"), ("100%", "Foremen with OSHA 30")], kick="Safety")}
<section class="band" id="program"><div class="wrap">{sh("Our program", "A safety program run by the field, not the binder.", "Our safety team supports the work. Our foremen lead it.")}<div class="cap-grid">{p}</div></div></section>
<section class="band band-mist" id="record"><div class="wrap ov"><div class="rv"><p class="kick">Our record</p><h2 class="h-l">Three years of results.</h2><p class="lead" style="margin-top:16px;margin-bottom:28px">Sample figures for this concept site. Rates are per 200,000 hours worked. An EMR below 1.00 means fewer claims than the industry baseline.</p>{table(["Measure", "2023", "2024", "2025"], rows)}</div>
<aside class="aside-card rv rv-d1">{ico("shield")}<h3>Need our safety documents?</h3><p>OSHA 300A logs, our EMR letter and the complete safety manual are part of the prequalification packet.</p><a class="btn btn-white" href="prequal.html#packet">Request the packet {ico("arrow")}</a></aside></div></section>
<section class="band" id="training"><div class="wrap">{sh("Training", "Training matched to the work each person does.", "")}<div class="rv">{table(["Role", "Required training", "Renewal"], [[e(c) for c in r] for r in train])}</div></div></section>
{cta(R)}'''
    page('safety.html', 'Safety | Conlee Mechanical', 'Conlee Mechanical safety program, record and training: EMR 0.61, TRIR 0.84, daily pre-task planning and stop-work authority.', main,
         active='safety', search='Safety page: program, three-year record (EMR, TRIR, DART), training matrix.')


def careers_page():
    R = ''
    perks = [('heart', 'Health coverage', 'Medical, dental and vision for you and your family from day one.'), ('graph', 'Retirement', 'A 401(k) with company match, plus profit sharing in good years.'),
             ('grad', 'Paid training', 'Apprenticeship tuition, certifications and leadership programs, paid.'), ('van', 'Service trucks', 'Take-home vehicles, tools and tablets for service technicians.'),
             ('cal', 'Time off', 'Paid holidays and vacation that grows with your years of service.'), ('shield', 'Safe jobs', 'An industry-leading safety record and the gear to keep it.'),
             ('users', 'Promotion from within', 'Most of our superintendents and managers started in the field.'), ('award', 'Steady work', 'A backlog of public and private work and 1,900 buildings under service.')]
    pk = ''.join(f'<div class="perk rv">{ico(i)}<h3>{e(t)}</h3><p>{e(p)}</p></div>' for i, t, p in perks)
    path = [('grad', 'Apprentice', 'Five years of paid on-the-job training and classroom instruction.'), ('wrench', 'Journeyworker', 'Licensed tradesperson leading tasks on site.'),
            ('users', 'Foreman', 'Runs a crew, plans the work and leads safety.'), ('hardhat', 'Superintendent', 'Runs the field operation on a project.'), ('award', 'Field leadership', 'General superintendent and operations roles.')]
    steps = '<ol class="steps" style="--n:5">' + ''.join(f'<li class="step rv"><span class="node">{ico(i)}</span><h3>{e(t)}</h3><p>{e(p)}</p></li>' for i, t, p in path) + '</ol>'
    jobs = [('Pipefitter / Welder (Journeyworker)', 'Construction', 'Columbus, OH'), ('HVAC Service Technician', 'Service', 'Dayton, OH'),
            ('Commercial Plumber', 'Construction', 'Cincinnati, OH'), ('Building Automation Technician', 'Controls', 'Columbus, OH'),
            ('Project Manager, Healthcare', 'Operations', 'Columbus, OH'), ('Mechanical Estimator', 'Preconstruction', 'Columbus, OH'),
            ('VDC Detailer', 'Preconstruction', 'Columbus, OH'), ('Sheet Metal Apprentice', 'Fabrication', 'Columbus, OH')]
    jl = ''.join(f'<div class="job rv"><div><h3>{e(t)}</h3><small>Full time</small></div><span>{ico("layers")}{e(d)}</span><span>{ico("pin")}{e(l)}</span><a class="btn btn-sm btn-line" href="#apply">Apply</a></div>' for t, d, l in jobs)
    opts = ''.join(f'<option>{e(t)}</option>' for t, _, _ in jobs)
    form = f'''<div class="panel rv"><form data-form="CAR" novalidate>
<div class="fgrid">
<label class="field"><span>Full name <em>*</em></span><input name="name" autocomplete="name" required><span class="err">Enter your name.</span></label>
<label class="field"><span>Email <em>*</em></span><input type="email" name="email" autocomplete="email" required><span class="err">Enter a valid email address.</span></label>
<label class="field"><span>Phone <em>*</em></span><input type="tel" name="phone" autocomplete="tel" required><span class="err">Enter a 10-digit phone number.</span></label>
<label class="field"><span>Position <em>*</em></span><select name="position" required><option value="">Choose a position</option>{opts}<option>General application</option></select><span class="err">Choose a position.</span></label>
<label class="field full"><span>Experience and certifications</span><textarea name="exp" placeholder="Years in the trade, licenses, certifications"></textarea></label>
<div class="field full"><span>Resume</span><div class="drop">{ico("upload")}<p><strong>Choose a file</strong> or drag it here</p><small>PDF or Word, up to 10 MB</small><input type="file" name="resume" accept=".pdf,.doc,.docx" aria-label="Upload resume"></div><ul class="files"></ul></div>
</div>
<div class="form-foot"><p>Concept site: applications are not sent anywhere.</p><button class="btn" type="submit" data-submit>Submit application {ico("arrow")}</button></div>
</form>
<div class="ok" data-ok hidden tabindex="-1">{ico("check")}<h3>Application received</h3><p>This is a concept site, so nothing was sent. On a live site, our recruiting team would reply within three business days.</p><span class="ref"></span><div class="actions" style="justify-content:center;margin-top:20px"><button class="btn btn-line" type="button" data-reset>Start over</button></div></div></div>'''
    main = f'''{phero(R, "crew-aerial", "Aerial view of a construction crew working on a building deck", [("Careers", None)], "Build a career that lasts longer than the building.",
        "Pipefitters, plumbers, sheet metal workers, technicians, engineers and project managers. We train you, pay you well and give you work you are proud to point at.",
        actions=f'<a class="btn" href="#openings">See open positions {ico("arrow")}</a><a class="btn btn-ghost" href="#apprentice">Apprenticeships</a>', facts=[("48", "Apprentices in training"), ("310", "Skilled tradespeople"), ("46%", "Superintendents who started as apprentices")], kick="Careers")}
<section class="band" id="benefits"><div class="wrap">{sh("Why Conlee", "What you get when you join.", "")}<div class="perks">{pk}</div></div></section>
<section class="band band-deep" id="apprentice"><div class="grid-bg"></div><div class="wrap on-dark">{sh("Apprenticeship", "From your first day to running the job.", "Our apprenticeship pays from day one and covers tuition. Graduates leave with a trade, a license and no debt.")}{steps}</div></section>
<section class="band" id="openings"><div class="wrap">{sh("Open positions", "Current openings.", "Sample listings for this concept site.")}<div class="jobs">{jl}</div></div></section>
<section class="band band-mist" id="apply"><div class="wrap form-shell"><div>{form}</div><aside class="rv rv-d1"><div class="aside-card">{ico("users")}<h3>Prefer to talk first?</h3><p>Our recruiting team is happy to answer questions about pay, schedules and training.</p><p class="tnum" style="font:700 22px var(--fd)">{CO["main"]}</p><p>{CO["jobs_mail"]}</p></div></aside></div></section>
{cta(R)}'''
    page('careers.html', 'Careers | Conlee Mechanical', 'Careers at Conlee Mechanical: apprenticeships, benefits and open positions for pipefitters, plumbers, technicians, engineers and project managers.', main,
         active='careers', search='Careers: benefits, apprenticeship path, open positions, application form with resume upload.')


def _opts(name, items, req=True, typ='radio'):
    return '<div class="opts">' + ''.join(f'<label class="opt"><input type="{typ}" name="{name}" value="{v}"{" required" if req and typ == "radio" and i == 0 else ""}><span>{ico(ic) if ic else ""}{e(t)}</span></label>' for i, (v, t, ic) in enumerate(items)) + '</div>'


def contact_page():
    R = ''
    svc_opts = ''.join(f'<option>{e(s["name"])}</option>' for s in SERVICES)
    mk_opts = ''.join(f'<option>{e(m["name"])}</option>' for m in MARKETS)
    rfp = f'''<form data-form="RFP" novalidate>
<p class="stepper-lbl" data-step-lbl>Step 1 of 3 · Project</p><div class="prog" aria-hidden="true"><i class="on"></i><i></i><i></i></div>
<fieldset class="fs" data-title="Project" style="border:0;padding:0;margin:0"><legend class="sr">Project</legend><div class="fgrid">
<label class="field full"><span>Project name <em>*</em></span><input name="project" required><span class="err">Enter a project name.</span></label>
<label class="field"><span>Market <em>*</em></span><select name="market" required><option value="">Choose a market</option>{mk_opts}<option>Commercial / other</option></select><span class="err">Choose a market.</span></label>
<label class="field"><span>Project location <em>*</em></span><input name="loc" placeholder="City, state" required><span class="err">Enter a location.</span></label>
<div class="field full"><span>Delivery method <em>*</em></span>{_opts("delivery", [("plan", "Plan & spec bid", ""), ("da", "Design-assist", ""), ("db", "Design-build", ""), ("cm", "CM at risk", ""), ("budget", "Budget only", "")])}<span class="err">Choose a delivery method.</span></div>
<label class="field"><span>Bid or proposal due date</span><input type="date" name="due"></label>
<label class="field"><span>Estimated mechanical value</span><select name="value"><option>Not sure</option><option>Under $500K</option><option>$500K to $2M</option><option>$2M to $10M</option><option>$10M to $25M</option><option>Over $25M</option></select></label>
</div></fieldset>
<fieldset class="fs" data-title="Scope" hidden style="border:0;padding:0;margin:0"><legend class="sr">Scope</legend><div class="fgrid">
<div class="field full"><span>Scope of work</span>{_opts("scope", [(s["slug"], s["name"], s["icon"]) for s in SERVICES], typ="checkbox")}</div>
<label class="field full"><span>Project description <em>*</em></span><textarea name="desc" required placeholder="Building type, size, schedule, phasing or occupancy constraints"></textarea><span class="err">Describe the project.</span></label>
<div class="field full"><span>Drawings and specifications</span><div class="drop">{ico("upload")}<p><strong>Choose files</strong> or drag them here</p><small>PDF, DWG or ZIP, up to 250 MB. Or paste a plan room link below.</small><input type="file" name="docs" multiple aria-label="Upload drawings and specifications"></div><ul class="files"></ul></div>
<label class="field full"><span>Plan room link</span><input type="url" name="link" placeholder="https://"></label>
</div></fieldset>
<fieldset class="fs" data-title="Contact" hidden style="border:0;padding:0;margin:0"><legend class="sr">Contact</legend><div class="fgrid">
<label class="field"><span>Full name <em>*</em></span><input name="name" autocomplete="name" required><span class="err">Enter your name.</span></label>
<label class="field"><span>Company <em>*</em></span><input name="company" autocomplete="organization" required><span class="err">Enter your company.</span></label>
<label class="field"><span>Email <em>*</em></span><input type="email" name="email" autocomplete="email" required><span class="err">Enter a valid email address.</span></label>
<label class="field"><span>Phone <em>*</em></span><input type="tel" name="phone" autocomplete="tel" required><span class="err">Enter a 10-digit phone number.</span></label>
<div class="field full"><span>Your role</span>{_opts("role", [("owner", "Owner / facility", ""), ("gc", "General contractor / CM", ""), ("eng", "Architect / engineer", ""), ("other", "Other", "")], req=False)}</div>
</div></fieldset>
<div class="form-foot"><p>Concept site: nothing is sent. On a live site, an estimator replies within two business days.</p><div class="actions"><button class="btn btn-line" type="button" data-back hidden>{ico("arrowl")}Back</button><button class="btn" type="button" data-next>Continue {ico("arrow")}</button><button class="btn" type="submit" data-submit hidden>Submit request {ico("arrow")}</button></div></div>
</form>
<div class="ok" data-ok hidden tabindex="-1">{ico("check")}<h3>Request received</h3><p>This is a concept site, so nothing was sent. On a live site, an estimator would confirm receipt and next steps within two business days.</p><span class="ref"></span><div class="actions" style="justify-content:center;margin-top:20px"><button class="btn btn-line" type="button" data-reset>Start a new request</button></div></div>'''
    svc = f'''<form data-form="SVC" novalidate><div class="fgrid">
<div class="field full"><span>Priority <em>*</em></span>{_opts("priority", [("emergency", "Emergency: system down", "alert"), ("urgent", "Urgent: within 24 hours", "clock"), ("routine", "Routine", "wrench"), ("pm", "Maintenance agreement quote", "clipboard")])}<span class="err">Choose a priority.</span></div>
<div class="callout full" data-em hidden style="padding:20px 22px">{ico("phone")}<div><h3>Call for emergencies</h3><p>For a system that is down, call 24/7 dispatch at <strong class="tnum" style="color:#fff">{CO["svc"]}</strong>. Online requests are reviewed during business hours.</p></div></div>
<label class="field"><span>Facility name <em>*</em></span><input name="facility" required><span class="err">Enter the facility name.</span></label>
<label class="field"><span>Facility address <em>*</em></span><input name="addr" autocomplete="street-address" required><span class="err">Enter the address.</span></label>
<label class="field"><span>System</span><select name="system"><option>Cooling / chiller</option><option>Heating / boiler</option><option>Air handling / ventilation</option><option>Plumbing / water</option><option>Building automation</option><option>Process system</option><option>Not sure</option></select></label>
<label class="field"><span>Equipment tag or make</span><input name="tag" placeholder="e.g. CH-1, RTU-6"></label>
<label class="field full"><span>What is happening? <em>*</em></span><textarea name="issue" required placeholder="Symptoms, alarms, when it started"></textarea><span class="err">Describe the issue.</span></label>
<label class="field"><span>Your name <em>*</em></span><input name="name" autocomplete="name" required><span class="err">Enter your name.</span></label>
<label class="field"><span>Phone <em>*</em></span><input type="tel" name="phone" autocomplete="tel" required><span class="err">Enter a 10-digit phone number.</span></label>
</div>
<div class="form-foot"><p>Concept site: nothing is sent. Online requests are not monitored for emergencies.</p><button class="btn" type="submit" data-submit>Request service {ico("arrow")}</button></div></form>
<div class="ok" data-ok hidden tabindex="-1">{ico("check")}<h3>Service request received</h3><p>This is a concept site, so nothing was sent. On a live site, dispatch would call to confirm a technician and arrival time.</p><span class="ref"></span><div class="actions" style="justify-content:center;margin-top:20px"><button class="btn btn-line" type="button" data-reset>New request</button></div></div>'''
    gen = f'''<form data-form="GEN" novalidate><div class="fgrid">
<label class="field"><span>Full name <em>*</em></span><input name="name" autocomplete="name" required><span class="err">Enter your name.</span></label>
<label class="field"><span>Email <em>*</em></span><input type="email" name="email" autocomplete="email" required><span class="err">Enter a valid email address.</span></label>
<label class="field"><span>Company</span><input name="company" autocomplete="organization"></label>
<label class="field"><span>Topic</span><select name="topic"><option>General question</option>{svc_opts}<option>Supplier or vendor</option><option>Media</option></select></label>
<label class="field full"><span>Message <em>*</em></span><textarea name="msg" required></textarea><span class="err">Enter a message.</span></label>
</div><div class="form-foot"><p>Concept site: nothing is sent.</p><button class="btn" type="submit" data-submit>Send message {ico("arrow")}</button></div></form>
<div class="ok" data-ok hidden tabindex="-1">{ico("check")}<h3>Message received</h3><p>This is a concept site, so nothing was sent. On a live site, the right person would reply within one business day.</p><span class="ref"></span><div class="actions" style="justify-content:center;margin-top:20px"><button class="btn btn-line" type="button" data-reset>New message</button></div></div>'''
    tabs = [('proposal', 'Request a proposal', 'blueprint', rfp), ('service', 'Request service', 'wrench', svc), ('general', 'General inquiry', 'mail', gen)]
    tl = ''.join(f'<button class="tab" type="button" role="tab" id="t-{k}" data-hash="{k}" aria-controls="p-{k}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{ico(ic)}{t}</button>' for i, (k, t, ic, _) in enumerate(tabs))
    tp = ''.join(f'<div role="tabpanel" id="p-{k}" aria-labelledby="t-{k}"{"" if i == 0 else " hidden"}>{body}</div>' for i, (k, t, ic, body) in enumerate(tabs))
    offices = ''.join(f'<li>{ico("pin")}<span><strong>{o["city"]}</strong>{o["addr"]}<br><span class="tnum">{o["ph"]}</span></span></li>' for o in OFFICES)
    main = f'''{phero(R, "whiteboard", "Two colleagues planning a project at a whiteboard", [("Contact", None)], "Let’s talk about your building.",
        "Request a proposal, schedule service or ask a question. Our estimators reply within two business days, and our dispatchers answer around the clock.", kick="Contact")}
<section class="band band-mist"><div class="wrap form-shell"><div class="panel rv"><div class="tabs" role="tablist" aria-label="Request type">{tl}</div>{tp}</div>
<aside class="rv rv-d1"><div class="aside-card">{ico("alert")}<h3>Emergency service, 24/7</h3><p>A live dispatcher answers every call, every hour of every day.</p><p class="big tnum" style="font:700 28px/1.1 var(--fd)">{CO["svc"]}</p><button class="btn btn-white btn-sm" type="button" data-copy="{CO["svc"]}">{ico("copy")}Copy number</button></div>
<ul class="aside-list">{"".join(f"<li>{ico(i)}<span><strong>{a}</strong>{b}</span></li>" for i, a, b in [("blueprint", "Estimating", CO["est_mail"]), ("wrench", "Service", CO["svc_mail"]), ("clipboard", "Prequalification", CO["pq_mail"])])}{offices}</ul></aside></div></section>'''
    page('contact.html', 'Contact | Conlee Mechanical', 'Request a proposal, schedule service or contact Conlee Mechanical offices in Columbus, Dayton and Cincinnati. 24/7 service dispatch.', main,
         active='contact', search='Contact page: multi-step proposal request with file upload, service request with priority, general inquiry, offices and 24/7 dispatch.')


def prequal_page():
    R = ''
    facts = [['Legal name', 'Conlee Mechanical, Inc.'], ['Founded', '1986, Columbus, Ohio'], ['NAICS', '238220 · Plumbing, heating and air-conditioning contractors'],
             ['Bonding capacity', '$80M single project / $200M aggregate'], ['Surety', 'A-rated surety; bonding letter on request'],
             ['General liability', '$2M per occurrence / $4M aggregate'], ['Umbrella / excess', '$25M'], ['Professional liability', '$5M (design-build)'],
             ["Workers' compensation", 'Ohio BWC state fund'], ['Experience modification rate', '0.61 (three-year)'], ['TRIR / DART', '0.84 / 0.36 (three-year averages)'],
             ['Prevailing wage', 'Certified payroll submitted weekly; 30+ years of public work'], ['Annual volume', '$185M']]
    docs = [('doc', 'W-9', 'Current signed form'), ('shield', 'Certificate of insurance', 'Naming your project as required'), ('award', 'Bonding letter', 'From our surety, with capacity'),
            ('graph', 'EMR letter', 'Three-year experience modification rate'), ('clipboard', 'OSHA 300A summaries', 'Last three years'), ('book', 'Safety manual', 'Complete written program'),
            ('award', 'Licenses & certifications', 'OCILB, ASME IX, ASSE 6010, EPA 608'), ('users', 'Key personnel resumes', 'PMs, superintendents and engineers'),
            ('layers', 'Project references', 'By market, with owner contacts'), ('doc', 'Financial statements', 'Reviewed statements, under NDA'),
            ('spool', 'Fabrication capabilities', 'Shop equipment and capacity'), ('gov', 'Certified payroll sample', 'Prevailing-wage reporting example')]
    dl = ''.join(f'<div class="doc">{ico(i)}<div><strong>{e(t)}</strong><small>{e(d)}</small><label><input type="checkbox" data-doc="{e(t)}"{" checked" if n < 6 else ""}>Include</label></div></div>' for n, (i, t, d) in enumerate(docs))
    scope = ''.join(f'<label class="opt"><input type="checkbox" name="scope" value="{s["slug"]}"><span>{e(s["name"])}</span></label>' for s in SERVICES[:4])
    itb = f'''<div class="panel rv"><form data-form="ITB" novalidate><div class="fgrid">
<label class="field full"><span>Project name <em>*</em></span><input name="project" required><span class="err">Enter a project name.</span></label>
<label class="field"><span>Owner</span><input name="owner"></label>
<label class="field"><span>General contractor / CM</span><input name="gc"></label>
<label class="field"><span>Bid date <em>*</em></span><input type="date" name="bid" required><span class="err">Choose a bid date.</span></label>
<label class="field"><span>Location <em>*</em></span><input name="loc" required placeholder="City, state"><span class="err">Enter a location.</span></label>
<div class="field full"><span>Trade packages</span><div class="opts">{scope}</div></div>
<label class="field full"><span>Plan room link</span><input type="url" name="link" placeholder="https://"></label>
<label class="field"><span>Your name <em>*</em></span><input name="name" autocomplete="name" required><span class="err">Enter your name.</span></label>
<label class="field"><span>Email <em>*</em></span><input type="email" name="email" autocomplete="email" required><span class="err">Enter a valid email address.</span></label>
</div><div class="form-foot"><p>Concept site: nothing is sent.</p><button class="btn" type="submit" data-submit>Send invitation {ico("arrow")}</button></div></form>
<div class="ok" data-ok hidden tabindex="-1">{ico("check")}<h3>Invitation received</h3><p>This is a concept site, so nothing was sent. On a live site, our chief estimator would confirm whether we will bid within two business days.</p><span class="ref"></span><div class="actions" style="justify-content:center;margin-top:20px"><button class="btn btn-line" type="button" data-reset>Invite another project</button></div></div></div>'''
    main = f'''{phero(R, "drafting", "Estimator marking up a set of construction drawings", [("Bid center", None)], "Everything you need to put us on your bid list.",
        "Company facts, safety record, bonding and insurance, and a prequalification packet you can request in one step. For owners, construction managers and general contractors.",
        actions=f'<a class="btn" href="#packet">Build a packet request {ico("arrow")}</a><a class="btn btn-ghost" href="#invite">Invite us to bid</a>',
        facts=[("$80M", "Single-project bonding"), ("0.61", "Three-year EMR"), ("238220", "NAICS code")], kick="Bid center")}
{subnav([("facts", "Company facts"), ("packet", "Prequalification packet"), ("invite", "Invite to bid")])}
<section class="band" id="facts"><div class="wrap ov"><div class="rv"><p class="kick">Company facts</p><h2 class="h-l">The numbers your prequalification form asks for.</h2><p class="lead" style="margin:16px 0 28px">Sample data for this concept site.</p>{table(["Item", "Detail"], [[e(a), e(b)] for a, b in facts])}</div>
<aside class="glance rv rv-d1"><h3>Bid desk</h3><dl><div><dt>Chief estimator</dt><dd>Priya Raman, PE</dd></div><div><dt>Email</dt><dd>{CO["est_mail"]}</dd></div><div><dt>Phone</dt><dd class="tnum">{CO["main"]}</dd></div><div><dt>Response</dt><dd>Bid / no-bid decision within two business days</dd></div></dl>
<button class="btn" type="button" data-copy="{CO["est_mail"]}">{ico("copy")}Copy estimating email</button></aside></div></section>
<section class="band band-mist" id="packet"><div class="wrap">{sh("Prequalification packet", "Choose the documents you need.", "Select documents and copy a ready-to-send request. Our prequalification team returns complete packets within one business day.")}
<div data-packet><div class="docs">{dl}</div>
<div class="copybox rv"><span><strong data-packet-n>6 documents</strong> selected · send to <code>{CO["pq_mail"]}</code></span><span class="actions"><button class="btn btn-sm btn-line" type="button" data-all>Select all</button><button class="btn btn-sm" type="button" data-copy-packet>{ico("copy")}Copy request</button></span></div>
<pre data-packet-out class="muted" style="white-space:pre-wrap;font:14px/1.6 var(--fc);margin-top:14px" aria-live="polite"></pre></div></div></section>
<section class="band" id="invite"><div class="wrap form-shell"><div><p class="kick">Invite to bid</p><h2 class="h-l" style="margin-bottom:24px">Send us your next project.</h2>{itb}</div>
<aside class="rv rv-d1"><ul class="aside-list">{"".join(f"<li>{ico(i)}<span><strong>{a}</strong>{b}</span></li>" for i, a, b in [("blueprint", "Plan & spec bids", "Public and private hard-bid work"), ("users", "Design-assist & CMAR", "Early budgets and GMP proposals"), ("award", "Design-build", "Mechanical design and construction under one contract"), ("cal", "JOC & cooperative contracts", "Task orders for recurring work")])}</ul></aside></div></section>
{cta(R)}'''
    page('prequal.html', 'Bid Center & Prequalification | Conlee Mechanical', 'Conlee Mechanical bid center: company facts, bonding, insurance, safety record, prequalification packet and invitations to bid.', main,
         active='prequal', search='Bid center: company facts table, prequalification packet builder with copy-to-clipboard, invite-to-bid form.')


def brand_page():
    R = ''
    sw = [('#0F2C35', 'Hydronic Slate', 'Primary. Headers, dark bands, the logo.'), ('#C2652A', 'Copper', 'Accent. Flanges, flow arrows, highlights.'),
          ('#B65A24', 'Copper Button', 'Buttons with white text (4.69:1).'), ('#0B1A1F', 'Ink', 'Footer, stats, body text.'),
          ('#4E6772', 'Steel', 'Secondary text and icons.'), ('#B9C8CE', 'Steel Light', 'Lines and text on dark.'),
          ('#EEF3F4', 'Mist', 'Alternate section background.'), ('#FFFFFF', 'White', 'Page background.')]
    s = ''.join(f'<div class="sw rv"><i style="background:{c}"></i><div><strong>{n}</strong><code>{c}</code><p class="muted">{d}</p></div></div>' for c, n, d in sw)
    sys = [('var(--chw)', '#4A9CC0', 'Chilled water'), ('var(--hw)', '#D0574A', 'Heating hot water'), ('var(--dw)', '#5AA77A', 'Domestic water'), ('var(--gas)', '#D6B247', 'Natural gas')]
    s2 = ''.join(f'<div class="sw rv"><i style="background:{c};height:60px"></i><div><strong>{n}</strong><code>{h}</code></div></div>' for c, h, n in sys)
    icons = ['chiller', 'ahu', 'duct', 'valve', 'faucet', 'flame', 'snow', 'gauge', 'chip', 'spool', 'hardhat', 'shield', 'school', 'hospital', 'station', 'factory', 'server', 'blueprint', 'cube', 'wrench']
    ic = ''.join(f'<span title="{n}">{ico(n)}</span>' for n in icons)
    main = f'''{phero(R, "glass", "Modern glass and steel building against a pale sky", [("Brand", None)], "The Conlee Mechanical identity.",
        "A mark drawn from a pipe bend and two copper flanges, a palette taken from hydronic piping and copper, and a typographic system that reads like a well-made drawing set.", kick="Brand standards")}
<section class="band" id="logo"><div class="wrap">{sh("Logo", "A C, drawn as a pipe.", "The mark is a single run of pipe that bends back on itself to form a C. Two copper flanges mark the joint: the connection between systems, trades and the people who maintain them.")}
<div class="logo-tiles"><div class="lt wt rv"><img src="assets/brand/conlee-logo.svg" alt="Conlee Mechanical logo, full color"></div><div class="lt dk rv rv-d1"><img src="assets/brand/conlee-logo-reverse.svg" alt="Conlee Mechanical logo, reversed for dark backgrounds"></div>
<div class="lt ms rv"><img src="assets/brand/conlee-logo-stacked.svg" alt="Conlee Mechanical stacked logo" style="max-height:150px"></div><div class="lt dk rv rv-d1"><img src="assets/brand/conlee-mark-reverse.svg" alt="Conlee Mechanical mark" style="max-height:120px"></div></div>
<p class="fig-cap">Keep clear space equal to the height of one flange around the logo. Never recolor the flanges, which are always copper.</p></div></section>
<section class="band band-mist" id="color"><div class="wrap">{sh("Color", "Slate, steel and one copper accent.", "Copper is used sparingly, for action and emphasis. Everything else is slate, steel and white.")}<div class="swatches">{s}</div>
<h3 class="h-m" style="margin:48px 0 18px">System colors for drawings</h3><div class="swatches">{s2}</div></div></section>
<section class="band" id="type"><div class="wrap">{sh("Typography", "Three typefaces, one voice.", "")}
<div class="type-spec"><div><small>Display · Hanken Grotesk 700</small><p style="font:700 clamp(30px,4vw,52px)/1.05 var(--fd);letter-spacing:-.025em">From first drawing to fiftieth year.</p></div>
<div><small>Text · Public Sans 400</small><p class="lead">Conlee Mechanical builds and services the HVAC, plumbing and process piping systems behind Ohio’s schools, hospitals and plants.</p></div>
<div><small>Callouts · IBM Plex Sans Condensed 600</small><p style="font:600 18px var(--fc);letter-spacing:.04em">CH-1 · 800 TONS · CHW 44°F / 56°F · LEVEL 4 FPT</p></div></div></div></section>
<section class="band band-deep" id="icons"><div class="grid-bg"></div><div class="wrap on-dark">{sh("Iconography", "Line icons drawn from the equipment we install.", "1.7 px strokes, round joins, no fills.")}<div class="icon-grid">{ic}</div></div></section>'''
    page('brand.html', 'Brand Standards | Conlee Mechanical', 'Conlee Mechanical brand standards: logo, color palette, typography and iconography.', main,
         active='brand', search='Brand standards: logo variations, color palette with hex values, typography, iconography.')


def build():
    projects_page(); about_page(); safety_page(); careers_page(); contact_page(); prequal_page(); brand_page()
