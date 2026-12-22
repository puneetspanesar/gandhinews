# News: the Supreme Court reaches its full sanctioned strength of 38 judges. A court front (generic columns, schematic) and
# a bench of 38 seats drawn as arcs, one seat per judge: 36 filled for the sitting judges on the court's list of
# December 21, 2026, 2 open for the two appointed that day. Below, a timeline whose spacing is real time (December 16 to 22).
from gnig import *
STR = {
 'en': dict(kicker='Law · Supreme Court', headline='The Supreme Court at full strength',
            dek='Two judges appointed December 21, sworn in December 22',
            source="Supreme Court of India, list of judges, December 21, 2026; Law Minister's statement, December 21",
            sat='36', satl=['sitting judges on the', "court's list, December 21"],
            new='+2', newl=['Justice Ashwani Kumar Mishra', 'and K.M. Nataraj'],
            tot=['38 of 38', 'sanctioned posts filled'],
            seat='One seat = one judge',
            t1=['Collegium names', 'Justice Mishra'], t2=['Collegium names', 'K.M. Nataraj'],
            t3=['President', 'appoints both'], t4=['Oath,', '11 am'],
            d1='Dec 16', d2='Dec 18', d3='Dec 21', d4='Dec 22'),
 'hi': dict(kicker='कानून · सुप्रीम कोर्ट', headline='सुप्रीम कोर्ट में पूरे 38 जज',
            dek='21 दिसंबर को दो जज नियुक्त, 22 दिसंबर को शपथ',
            source='सुप्रीम कोर्ट की जजों की सूची, 21 दिसंबर 2026; कानून मंत्री का बयान, 21 दिसंबर',
            sat='36', satl=['21 दिसंबर की सूची में', 'मौजूदा जज'],
            new='+2', newl=['जस्टिस अश्विनी कुमार मिश्रा', 'और के.एम. नटराज'],
            tot=['38 में से 38', 'स्वीकृत पद भरे'],
            seat='एक सीट = एक जज',
            t1=['कॉलेजियम ने', 'जस्टिस मिश्रा का नाम भेजा'], t2=['कॉलेजियम ने', 'के.एम. नटराज का नाम भेजा'],
            t3=['राष्ट्रपति ने', 'दोनों को नियुक्त किया'], t4=['शपथ,', 'सुबह 11 बजे'],
            d1='16 दिसंबर', d2='18 दिसंबर', d3='21 दिसंबर', d4='22 दिसंबर'),
}

def columns(x, y, P, w=230, h=200):
    """A court front: dome, pediment, six columns, steps (generic)."""
    s = f'<path d="M{x+w/2-48} {y-58} A48 48 0 0 1 {x+w/2+48} {y-58} Z" fill="{P.sh}" stroke="#fff" stroke-width="2.5"/>'
    s += f'<path d="M{x+w/2} {y-106} V{y-126}" stroke="#fff" stroke-width="2.2"/>'
    s += f'<path d="M{x-10} {y} L{x+w/2} {y-58} L{x+w+10} {y} Z" fill="{P.sh}" stroke="#fff" stroke-width="2.5" stroke-linejoin="round"/>'
    s += f'<rect x="{x-6}" y="{y}" width="{w+12}" height="14" fill="{P.sh}" stroke="#fff" stroke-width="2.2"/>'
    for k in range(6):
        cx = x + 14 + k * (w - 28) / 5
        s += f'<path d="M{cx-8} {y+14} V{y+h} M{cx+8} {y+14} V{y+h}" stroke="#fff" stroke-width="2.2"/>'
    for k in range(3):
        s += f'<rect x="{x-10-k*12}" y="{y+h+k*11}" width="{w+20+k*24}" height="11" fill="{P.sh}" stroke="#fff" stroke-width="2"/>'
    return s

def bench(cx, cy, P):
    """38 seats on three arcs; the last two (far right) open."""
    rows = [(120, 9), (165, 13), (210, 16)]
    seats = []
    for rad, n in rows:
        seats += [(math.pi - math.pi * (i + 0.5) / n, rad) for i in range(n)]
    seats.sort(key=lambda t: (-t[0], t[1]))
    s = ''
    for k, (a, rad) in enumerate(seats):
        x, y = cx + rad * math.cos(a), cy - rad * math.sin(a)
        if k < 36:
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="#fff"/>'
        else:
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="none" stroke="#fff" stroke-width="3"/>'
    s += f'<path d="M{cx-236} {cy+14} H{cx+236}" stroke="#fff" stroke-width="2.5"/>'
    return s

def draw(P, S, lang):
    a, n = [], []
    a.append(columns(110, 330, P))
    a.append(bench(800, 520, P))
    n.append(T(800, 470, S['tot'][0], 34, 700, 'middle') + T(800, 500, S['tot'][1], 15, 400, 'middle'))
    n.append(T(530, 300, S['sat'], 30, 700, 'end') + TL(530, 324, S['satl'], 14, 400, 'end', 1.25))
    n.append(T(1045, 300, S['new'], 30, 700, 'start') + TL(1045, 324, S['newl'], 14, 400, 'start', 1.25))
    n.append(T(800, 562, S['seat'], 14, 400, 'middle'))
    # timeline: December 16 to December 22 on a real day scale
    x0, x1 = 160, 1120; day = (x1 - x0) / 6
    ev = [(x0, S['d1'], S['t1'], 'start'), (x0 + 2*day, S['d2'], S['t2'], 'middle'),
          (x0 + 5*day, S['d3'], S['t3'], 'middle'), (x1, S['d4'], S['t4'], 'end')]
    n.append(timeline(x0, x1, 640, ev, lang))
    return ''.join(a), ''.join(n), (60, 190, 1160, 380)
