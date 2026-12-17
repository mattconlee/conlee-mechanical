# Inline SVG drawings: building section, lifecycle wheel, fire station zones, redundancy diagrams.
import math
from icons import ico

def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')


# ---------------------------------------------------------------- Building section
def building_section():
    C = [154, 269, 384]           # ceiling (underside of slab) per floor: L3, L2, L1
    F = [261, 376, 496]           # floor (top of slab) per floor
    o = []
    a = o.append
    a('<svg class="dwg" viewBox="0 0 1000 620" role="img" aria-labelledby="bs-t bs-d">')
    a('<title id="bs-t">Building section showing mechanical, plumbing and control systems</title>')
    a('<desc id="bs-d">A three-storey building drawn in section. On the roof, a dedicated outdoor-air unit, an exhaust fan and a cooling tower. '
      'In the basement, a chiller, two boilers, pumps, a domestic water booster and a water heater. Ductwork, VAV boxes and fan coil units serve each floor, '
      'with chilled water, heating hot water, domestic water and sanitary risers, and a building automation panel on level 1.</desc>')
    a('<defs><pattern id="hatch" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
      '<rect width="9" height="9" fill="#0d262d"/><line x1="0" y1="0" x2="0" y2="9" stroke="#23404a" stroke-width="1.3"/></pattern></defs>')
    # earth + structure
    a('<path class="earth" fill="url(#hatch)" d="M0 500H106V608H894V500H1000V620H0Z"/>')
    a('<path class="ln" d="M0 500H106M894 500H1000"/>')
    for x in (106, 886):
        a(f'<rect class="slab" x="{x}" y="136" width="8" height="472"/>')
    a('<rect class="slab" x="106" y="146" width="788" height="8"/>')
    for y in (261, 376, 496):
        a(f'<rect class="slab" x="114" y="{y}" width="772" height="8"/>')
    a('<rect class="slab" x="106" y="600" width="788" height="8"/>')
    # level markers
    for y, t in ((150, 'ROOF'), (265, 'LEVEL 3'), (380, 'LEVEL 2'), (500, 'LEVEL 1'), (604, 'BASEMENT')):
        a(f'<path class="ln2" d="M898 {y}h8"/><path d="M902 {y-7}l5 7h-10z" fill="#5f7c86"/><text class="lbl-s" x="912" y="{y+4}">{t}</text>')
    for x, y, t in ((440, 250, 'CLASSROOMS'), (440, 365, 'TEACHING LABS'), (440, 485, 'ADMINISTRATION'), (300, 592, 'MECHANICAL ROOM')):
        a(f'<text class="lbl-s" x="{x}" y="{y}" opacity=".7">{t}</text>')

    # ---- AIR
    a('<g class="sys" data-sys="air service">')
    a('<rect class="eq" x="210" y="104" width="150" height="42" rx="3"/>')
    a('<path class="eqd" d="M216 110v30M222 110v30M228 110v30"/>')            # intake louver
    a('<circle class="eqd" cx="266" cy="125" r="14"/><path class="eqd" d="M256 115l20 20M276 115l-20 20"/>')  # energy wheel
    a('<path class="eqd" d="M292 110v30M298 110v30M304 110v30"/>')            # coils
    a('<circle class="eqd" cx="335" cy="125" r="13"/><path class="eqd" d="M335 112v26M322 125h26"/>')  # fan
    a('<text class="lbl" x="210" y="96">DOAS-1</text>')
    a('<rect class="eq" x="470" y="130" width="34" height="16" rx="2"/><path class="eqd" d="M474 130q13-18 26 0"/><rect class="duct" x="481" y="146" width="12" height="12"/>')
    a('<text class="lbl-s" x="470" y="112">EF-2</text>')
    a('</g>')
    a('<g class="sys" data-sys="air">')
    a('<rect class="duct" x="250" y="146" width="24" height="350"/>')
    for c in C:
        a(f'<rect class="duct" x="274" y="{c+6}" width="326" height="14"/>')
        a(f'<path class="flow" d="M262 {c+13}H596" stroke="#e6eef0" stroke-width="1.3" fill="none" opacity=".55"/>')
        for x in (430, 500, 570):
            a(f'<path class="eqd" d="M{x-8} {c+20}h16l-4 6h-8z"/>')
    a('<path class="flow" d="M262 150V490" stroke="#e6eef0" stroke-width="1.3" fill="none" opacity=".55"/>')
    a('</g>')
    a('<g class="sys" data-sys="air service">')
    for c in C:
        a(f'<rect class="eq" x="330" y="{c+3}" width="30" height="20" rx="2"/><path class="eqd" d="M335 {c+13}h20"/>')
    a(f'<text class="lbl-s" x="331" y="{C[0]+36}">VAV</text>')
    a('</g>')

    # ---- PLANT
    a('<g class="sys" data-sys="plant service">')
    a('<rect class="eq" x="700" y="80" width="120" height="66" rx="3"/><rect class="eq" x="734" y="64" width="52" height="16" rx="2"/>')
    a('<path class="eqd" d="M760 64v16M740 72h40"/>')
    a(''.join(f'<path class="eqd" d="M708 {y}h104"/>' for y in range(94, 142, 9)))
    a('<text class="lbl" x="828" y="100">CT-1</text>')
    a('<rect class="eq" x="560" y="528" width="140" height="60" rx="4"/><rect class="eqd" x="570" y="536" width="120" height="18" rx="9"/><rect class="eqd" x="570" y="562" width="120" height="18" rx="9"/>')
    a('<text class="lbl" x="560" y="520">CH-1</text>')
    a('<rect class="eq" x="822" y="530" width="26" height="58" rx="2"/><rect class="eq" x="852" y="530" width="26" height="58" rx="2"/><path class="eqd" d="M828 576h14M858 576h14"/>')
    a('<text class="lbl" x="848" y="522">B-1/2</text>')
    a('<path class="eqd" d="M832 530V122M842 530V122M828 122h18M830 116h14"/>')
    a('<circle class="eq" cx="738" cy="584" r="9"/><path class="eqd" d="M733 584h10"/>')
    a('<circle class="eq" cx="811" cy="572" r="8"/><path class="eqd" d="M807 572h8"/>')
    a('</g>')

    # ---- HYDRONIC
    a('<g class="sys" data-sys="hydronic plant">')
    a('<path class="pipe p-cw" d="M742 146V546H700"/><path class="pipe p-cw" d="M756 146V562H700"/>')
    a('</g>')
    a('<g class="sys" data-sys="hydronic">')
    chw = 'M700 584H775V' + str(C[0]+30) + ''.join(f'M775 {c+30}H660V{c+26}' for c in C)
    hw = 'M822 572H800V' + str(C[0]+38) + ''.join(f'M800 {c+38}H675V{c+26}' for c in C)
    a(f'<path class="pipe p-chw" d="{chw}"/><path class="pipe p-hw" d="{hw}"/>')
    a(f'<path class="flow" d="M700 584H775V{C[0]+30}" stroke="#e6eef0" stroke-width="1.2" fill="none" opacity=".5"/>')
    a('</g>')
    a('<g class="sys" data-sys="hydronic service">')
    for c in C:
        a(f'<rect class="eq" x="630" y="{c+6}" width="60" height="20" rx="2"/><circle class="eqd" cx="646" cy="{c+16}" r="6"/><path class="eqd" d="M660 {c+10}v12M666 {c+10}v12M672 {c+10}v12"/>')
    a(f'<text class="lbl-s" x="697" y="{C[0]+20}">FCU</text>')
    a('</g>')

    # ---- PLUMBING
    a('<g class="sys" data-sys="plumbing">')
    a('<path class="pipe p-dw" d="M0 556H130"/>')
    dw = 'M152 538V' + str(F[0]-30) + ''.join(f'M152 {y-30}H178' for y in F) + 'M174 562H214'
    a(f'<path class="pipe p-dw" d="{dw}"/>')
    san = 'M200 126V590H0' + ''.join(f'M190 {y-16}V{y-8}H200' for y in F)
    a(f'<path class="pipe p-san" d="{san}"/>')
    for y in F:
        a(f'<path class="eqd" d="M178 {y-36}h24v8a6 6 0 0 1-6 6h-12a6 6 0 0 1-6-6z"/>')
    a('<path class="pipe" style="stroke:var(--gas)" d="M1000 548H878"/>')
    a('<text class="lbl-s" x="10" y="548">WATER SERVICE</text><text class="lbl-s" x="10" y="582">SANITARY</text><text class="lbl-s" x="904" y="540">NATURAL GAS</text>')
    a('<text class="lbl-s" x="194" y="134" text-anchor="end">VTR</text>')
    a('</g>')
    a('<g class="sys" data-sys="plumbing service">')
    a('<rect class="eq" x="130" y="538" width="44" height="48" rx="3"/><circle class="eqd" cx="141" cy="570" r="6"/><circle class="eqd" cx="163" cy="570" r="6"/>')
    a('<text class="lbl-s" x="134" y="597">BP-1</text>')
    a('<rect class="eq" x="214" y="522" width="30" height="66" rx="12"/><path class="eqd" d="M222 572h14"/>')
    a('<text class="lbl-s" x="214" y="514">WH-1</text>')
    a('</g>')

    # ---- CONTROLS
    a('<g class="sys" data-sys="controls">')
    sig = 'M334 444H384V118H360' + ''.join(f'M384 {c+13}H360' for c in C) + ''.join(f'M384 {c+33}H645V{c+26}' for c in C) + 'M317 478V556H560'
    a(f'<path class="sig p-sig" d="{sig}"/>')
    a('<rect class="eq" x="300" y="428" width="34" height="50" rx="2"/><rect class="eqd" x="305" y="434" width="24" height="14"/><path class="eqd" d="M306 456h22M306 462h22M306 468h14"/>')
    a('<text class="lbl" x="342" y="472">BAS</text>')
    a('</g>')

    # ---- hotspots
    for k, x, y, lab in (('air', 298, 125, 'Air handling and ventilation'), ('plant', 630, 558, 'Central plant'),
                         ('hydronic', 775, 330, 'Hydronic distribution'), ('plumbing', 152, 440, 'Plumbing'),
                         ('controls', 317, 453, 'Building automation'), ('service', 760, 113, 'Service and maintenance')):
        a(f'<g class="hs" data-sys="{k}" tabindex="0" role="button" aria-label="Show {lab}"><circle class="p" cx="{x}" cy="{y}" r="11"/><circle class="r" cx="{x}" cy="{y}" r="11"/><path d="M{x-5} {y}h10M{x} {y-5}v10"/></g>')
    a('</svg>')
    return ''.join(o)


# ---------------------------------------------------------------- Lifecycle wheel
def life_wheel():
    cx = cy = 280
    P = lambda r, deg: (cx + r * math.cos(math.radians(deg)), cy + r * math.sin(math.radians(deg)))
    o = ['<svg viewBox="0 0 560 560" aria-hidden="true">']
    o.append(f'<circle class="lv-ring" cx="{cx}" cy="{cy}" r="236"/><circle class="lv-ring" cx="{cx}" cy="{cy}" r="184" stroke-dasharray="2 6"/>')
    for d in range(0, 360, 6):
        r2 = 230 if d % 30 == 0 else 233
        x1, y1 = P(236, d); x2, y2 = P(r2, d)
        o.append(f'<path class="lv-tick" d="M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}"/>')
    o.append(f'<circle class="lv-flow" cx="{cx}" cy="{cy}" r="166"/>')
    names = ['01 PLAN', '02 BUILD', '03 MAINTAIN', '04 OPTIMIZE']
    for i in range(4):
        a0, a1 = -90 + i * 90 + 5, -90 + (i + 1) * 90 - 5
        x0, y0 = P(208, a0); x1, y1 = P(208, a1)
        o.append(f'<path class="lv-arc" data-i="{i}" d="M{f(x0)} {f(y0)}A208 208 0 0 1 {f(x1)} {f(y1)}"/>')
        nx, ny = P(208, -90 + i * 90)
        o.append(f'<circle class="lv-node" data-i="{i}" cx="{f(nx)}" cy="{f(ny)}" r="8"/>')
        mid = -45 + i * 90
        lx, ly = P(262, mid)
        anchor = 'start' if i in (0, 1) else 'end'
        o.append(f'<text class="lv-lbl" data-i="{i}" x="{f(lx)}" y="{f(ly + 5)}" text-anchor="{anchor}">{names[i]}</text>')
        # arrowhead at arc end
        ax, ay = P(208, a1 + 1.5)
        ang = a1 + 90
        o.append(f'<path class="lv-head" data-i="{i}" d="M-6 -7L4 0L-6 7" transform="translate({f(ax)} {f(ay)}) rotate({f(ang)})"/>')
    o.append('</svg>')
    return ''.join(o)


# ---------------------------------------------------------------- Fire station zones (plan)
def station_zones():
    o = ['<svg class="dwg" viewBox="0 0 1000 470" role="img" aria-labelledby="st-t st-d">',
         '<title id="st-t">Fire station plan showing hot, transition and cold zones</title>',
         '<desc id="st-d">Plan of a fire station. The apparatus bay is the hot zone, held at negative pressure with source-capture exhaust on each vehicle. '
         'A transition zone with decontamination showers, gear storage and laundry separates it from the living quarters, which are held at positive pressure. Air moves from living quarters toward the bay.</desc>',
         '<defs><marker id="ar" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#ec9c66"/></marker></defs>']
    a = o.append
    # zones
    a('<rect x="40" y="70" width="440" height="330" fill="rgba(208,87,74,.13)"/>')
    a('<rect x="480" y="70" width="170" height="330" fill="rgba(214,178,71,.12)"/>')
    a('<rect x="650" y="70" width="310" height="330" fill="rgba(74,156,192,.13)"/>')
    a('<rect class="ln" x="40" y="70" width="920" height="330" fill="none" stroke-width="2.4"/>')
    a('<path class="ln" d="M480 70V180M480 230V306M480 352V400M650 70V160M650 210V306M650 352V400" stroke-width="2"/>')
    # bay doors
    for x in (70, 205, 340):
        a(f'<path class="ln2" d="M{x} 400h110" stroke-dasharray="6 4"/>')
    # apparatus
    for x in (78, 213, 348):
        a(f'<rect class="eq" x="{x}" y="150" width="94" height="200" rx="8"/><rect class="eqd" x="{x+8}" y="300" width="78" height="40" rx="4"/>'
          f'<path class="eqd" d="M{x+14} 170h66M{x+14} 190h66M{x+14} 210h66"/>')
        # exhaust hose from rail to tailpipe at rear (top)
        a(f'<circle cx="{x+70}" cy="150" r="5" fill="#ec9c66"/><path class="sig p-sig" d="M{x+70} 145V98"/>')
    a('<path class="ln" d="M60 96H460" stroke-width="3" stroke="#8fa8b0"/>')
    a('<text class="lbl-s" x="60" y="88">SOURCE-CAPTURE EXHAUST RAIL · AUTO-START ON DISPATCH</text>')
    # transition rooms
    a('<path class="ln2" d="M480 160H650M480 250H650M565 250V306M565 352V400"/>')
    a('<text class="lbl" x="494" y="120">DECON</text><text class="lbl-s" x="494" y="138">SHOWERS</text>')
    a('<text class="lbl" x="494" y="222">GEAR ROOM</text><text class="lbl-s" x="494" y="238">DEDICATED EXHAUST</text>')
    a('<text class="lbl" x="490" y="285">EXTRACTOR</text><text class="lbl" x="578" y="285">SCBA</text>')
    # living rooms
    a('<path class="ln2" d="M650 190H960M800 70V190M780 190V400M870 190V400"/>')
    a('<text class="lbl" x="664" y="120">DAY ROOM</text><text class="lbl" x="814" y="120">KITCHEN</text>')
    a('<text class="lbl" x="664" y="300">DORMS</text><text class="lbl" x="794" y="300">FITNESS</text><text class="lbl" x="884" y="300">OFFICE</text>')
    # airflow arrows (cold -> hot)
    for y in (195, 330):
        a(f'<path d="M760 {y}H560" stroke="#ec9c66" stroke-width="2.4" fill="none" stroke-dasharray="7 7" class="flow" marker-end="url(#ar)"/>')
        a(f'<path d="M545 {y}H420" stroke="#ec9c66" stroke-width="2.4" fill="none" stroke-dasharray="7 7" class="flow" marker-end="url(#ar)"/>')
    # zone headers
    for x, w, t, p, col in ((40, 440, 'HOT ZONE · APPARATUS BAY', 'NEGATIVE', '#e2786c'), (480, 170, 'TRANSITION', 'BUFFER', '#e0c063'), (650, 310, 'COLD ZONE · LIVING QUARTERS', 'POSITIVE', '#6fb5d6')):
        a(f'<text x="{x}" y="40" font-size="14" font-weight="600" fill="{col}" letter-spacing=".04em">{t}</text>')
        a(f'<rect x="{x}" y="420" width="{min(w-10, 150)}" height="30" rx="15" fill="none" stroke="{col}"/><text x="{x+14}" y="440" font-size="12.5" fill="{col}" font-weight="600">{p} PRESSURE</text>')
    a('</svg>')
    return ''.join(o)


# ---------------------------------------------------------------- Redundancy diagrams
def redundancy(kind):
    o = ['<svg viewBox="0 0 300 150" aria-hidden="true">']
    def unit(x, y, state, w=46, r=8):
        fill = 'none' if state == 'stby' else '#163a45'
        stroke = {'run': '#8fa8b0', 'stby': '#ec9c66', 'b': '#4a9cc0'}[state]
        dash = ' stroke-dasharray="4 3"' if state == 'stby' else ''
        return (f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="1.6"{dash}/>'
                f'<circle cx="{x + w / 2:g}" cy="{y + 17}" r="{r}" fill="none" stroke="{stroke}" stroke-width="1.3"{dash}/>')
    load = lambda x: (f'<rect x="{x}" y="110" width="100" height="26" rx="4" fill="none" stroke="#c9d6db"/>'
                      f'<text x="{x + 50}" y="128" text-anchor="middle" font-size="12" fill="#c9d6db" font-family="var(--fc)">IT LOAD</text>')
    if kind == 'n':
        o += [unit(20 + i * 58, 30, 'run') for i in range(4)]
        o.append('<path d="M43 64V96M101 64V96M159 64V96M217 64V96M30 96H230M130 96V110" stroke="#8fa8b0" stroke-width="2" fill="none"/>')
        o.append(load(80))
    elif kind == 'n1':
        o += [unit(10 + i * 56, 30, 'run') for i in range(4)] + [unit(234, 30, 'stby')]
        o.append('<path d="M33 64V96M89 64V96M145 64V96M201 64V96M20 96H270M140 96V110" stroke="#8fa8b0" stroke-width="2" fill="none"/>')
        o.append('<path d="M257 64V96" stroke="#ec9c66" stroke-width="2" stroke-dasharray="4 3"/>')
        o.append(load(90))
        o.append('<text x="257" y="22" text-anchor="middle" font-size="12" fill="#ec9c66" font-family="var(--fc)">+1 STANDBY</text>')
    else:
        for i in range(4):
            o.append(unit(6 + i * 36, 22, 'run', 30, 6))
            o.append(unit(156 + i * 36, 22, 'b', 30, 6))
        o.append('<text x="74" y="14" text-anchor="middle" font-size="11" fill="#8fa8b0" font-family="var(--fc)">SYSTEM A</text>'
                 '<text x="224" y="14" text-anchor="middle" font-size="11" fill="#4a9cc0" font-family="var(--fc)">SYSTEM B</text>')
        o.append('<path d="M21 56V82M57 56V82M93 56V82M129 56V82M21 82H129M75 82V96H130V110" stroke="#8fa8b0" stroke-width="2" fill="none"/>')
        o.append('<path d="M171 56V82M207 56V82M243 56V82M279 56V82M171 82H279M225 82V96H170V110" stroke="#4a9cc0" stroke-width="2" fill="none"/>')
        o.append(load(100))
    o.append('</svg>')
    return ''.join(o)
