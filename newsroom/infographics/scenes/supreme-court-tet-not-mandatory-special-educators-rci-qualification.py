# News: Supreme Court holds the general TET cannot be made mandatory for special educators who hold the RCI qualification.
# A schematic classroom (blackboard, a teacher's desk, children's desks, one wheelchair at a desk) with the two qualifications
# written on the board: the RCI qualification and registration ticked, the general TET struck out. Below, a timeline to scale
# of the court's orders from November 25, 2025 to December 16, 2026 (all dates from the order of December 16, 2026).
from gnig import *
import datetime as dt
STR = {
 'en': dict(kicker='Law · Supreme Court', headline="For special educators, the RCI's qualification is the test",
            dek='The Supreme Court held that the general TET cannot be added on top, in every state and Union Territory',
            source='Supreme Court of India, Rajneesh Kumar Pandey v. Union of India, W.P.(C) No. 132 of 2016, order of December 16, 2026',
            board='To teach children with special needs', req=['RCI qualification', 'and registration'], need='required',
            tet='General TET', notneed='cannot be insisted upon', all=['Applies to all states', 'and Union Territories'],
            spec=['A TET in special education,', 'set by the RCI, applies', 'once prescribed'],
            ev=[('Nov 25, 2025', ['No appointment', 'without TET']), ('May 5, 2026', ['States with TET', 'may go ahead']),
                ('Oct 6, 2026', ['RCI draft syllabus', 'for special TET']), ('Dec 16, 2026', ['General TET', 'not mandatory'])]),
 'hi': dict(kicker='क़ानून · सुप्रीम कोर्ट', headline='विशेष शिक्षकों के लिए आरसीआई की योग्यता ही कसौटी',
            dek='सुप्रीम कोर्ट ने कहा कि हर राज्य और केंद्र शासित प्रदेश में इसके ऊपर सामान्य टीईटी नहीं जोड़ी जा सकती',
            source='सुप्रीम कोर्ट, रजनीश कुमार पांडेय बनाम भारत संघ, रिट याचिका (सिविल) 132/2016, आदेश 16 दिसंबर 2026',
            board='विशेष ज़रूरतों वाले बच्चों को पढ़ाने के लिए', req=['आरसीआई योग्यता', 'और पंजीकरण'], need='ज़रूरी',
            tet='सामान्य टीईटी', notneed='अनिवार्य नहीं की जा सकती', all=['सभी राज्यों और केंद्र', 'शासित प्रदेशों पर लागू'],
            spec=['आरसीआई की विशेष शिक्षा', 'टीईटी तय होने पर', 'लागू होगी'],
            ev=[('25 नवंबर 2025', ['टीईटी के बिना', 'नियुक्ति नहीं']), ('5 मई 2026', ['टीईटी वाले राज्य', 'आगे बढ़ें']),
                ('6 अक्टूबर 2026', ['विशेष टीईटी का', 'मसौदा पाठ्यक्रम']), ('16 दिसंबर 2026', ['सामान्य टीईटी', 'अनिवार्य नहीं'])]),
}

def desk(x, y, P, w=92):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="10" fill="#fff"/>'
    s += f'<path d="M{x+8} {y+10} v44 M{x+w-8} {y+10} v44" stroke="#fff" stroke-width="2.4"/>'
    return s

def child(x, y, P):
    # seated child seen from behind: head and shoulders, no face
    s = f'<circle cx="{x}" cy="{y}" r="13" fill="{P.sh}" stroke="#fff" stroke-width="2.2"/>'
    s += f'<path d="M{x-20} {y+42} q0 -26 20 -26 q20 0 20 26 z" fill="{P.sh}" stroke="#fff" stroke-width="2.2"/>'
    return s

def wheelchair(x, y, P):
    # big rear wheel with spokes and a push handle, seen from behind under the desk
    s = f'<circle cx="{x}" cy="{y}" r="26" fill="none" stroke="#fff" stroke-width="2.8"/>'
    s += ''.join(f'<path d="M{x} {y} l{dx} {dy}" stroke="#fff" stroke-width="1.4"/>' for dx, dy in ((26,0),(-26,0),(0,26),(0,-26),(18,18),(-18,-18),(18,-18),(-18,18)))
    s += f'<circle cx="{x}" cy="{y}" r="4" fill="#fff"/>'
    s += f'<path d="M{x-24} {y-30} v-30 h-12" fill="none" stroke="#fff" stroke-width="2.6" stroke-linejoin="round"/>'
    return s

def draw(P, S, lang):
    a, n = [], []
    # floor
    a.append(f'<rect x="40" y="596" width="1200" height="16" fill="{P.sh}"/>')
    # blackboard
    bx, by, bw, bh = 300, 180, 660, 250
    a.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="{P.sh}" stroke="#fff" stroke-width="3"/>')
    a.append(f'<rect x="{bx-8}" y="{by+bh}" width="{bw+16}" height="8" fill="#fff"/>')
    n.append(T(bx + bw / 2, by + 36, S['board'], 17, 700, 'middle'))
    # tick line
    ty = by + 86
    a.append(f'<path d="M{bx+40} {ty} l12 14 l24 -30" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    n.append(TL(bx + 96, ty - 8, S['req'], 20, 700, lh=1.2) + T(bx + 330, ty + 6, S['need'], 18, 400))
    # struck TET line
    ty2 = by + 180
    a.append(f'<path d="M{bx+40} {ty2-18} l32 32 M{bx+72} {ty2-18} l-32 32" stroke="#fff" stroke-width="4" stroke-linecap="round"/>')
    n.append(T(bx + 96, ty2 + 6, S['tet'], 20, 700) + T(bx + 290, ty2 + 6, S['notneed'], 18, 400))
    # teacher's desk on the left with a stack of books
    a.append(desk(70, 542, P, w=160))
    a.append(''.join(f'<rect x="{96+k*4}" y="{530-k*12}" width="70" height="11" fill="{P.sh}" stroke="#fff" stroke-width="1.8"/>' for k in range(3)))
    n.append(TL(64, 210, S['all'], 15, 700, lh=1.3))
    # children's desks
    for i, x in enumerate([330, 470, 610, 750]):
        if i == 2:
            a.append(wheelchair(x + 46, 570, P))
        a.append(child(x + 46, 500, P))
        a.append(desk(x, 542, P))
    # right note
    n.append(TL(1000, 510, S['spec'], 15, 400, lh=1.3))
    # timeline to scale
    tly = 690; t0, t1 = dt.date(2025, 11, 1), dt.date(2027, 1, 1)
    TX = lambda d: 70 + (d - t0).days / (t1 - t0).days * 1140
    ds = [dt.date(2025, 11, 25), dt.date(2026, 5, 5), dt.date(2026, 10, 6), dt.date(2026, 12, 16)]
    anc = ['start', 'middle', 'middle', 'end']
    n.append(timeline(70, 1210, tly, [(TX(d), S['ev'][i][0], S['ev'][i][1], anc[i]) for i, d in enumerate(ds)], lang))
    n.append(f'<path d="M{TX(dt.date(2026, 1, 1)):.1f} {tly-6} v12" stroke="#fff" stroke-width="1.4"/>' + T(TX(dt.date(2026, 1, 1)), tly - 14, '2026', 12, 400, 'middle'))
    return ''.join(a), ''.join(n), (40, 170, 1200, 420)
