# News: the first challenge to the delimitation law reaches the Supreme Court. Two Lok Sabha chambers drawn as seats in
# arcs, every seat a dot: 543 elected seats today and the 850 ceiling under the 107th Amendment (the arcs are schematic, the
# seat counts exact). Between them a court's columns (generic) with the hearing date.
from gnig import *
STR = {
 'en': dict(kicker='Law · Supreme Court', headline='Delimitation law challenged in court',
            dek='Hearing fixed for January 6, 2027',
            source='Constitution (107th Amendment) Act, 2026, Gazette of India, December 12, 2026',
            now='543', nowl=['elected Lok Sabha seats', 'today'],
            new='850', newl=['ceiling after delimitation:', '815 from states, 35 from UTs'],
            court=['Supreme Court', 'hears the challenge', 'January 6, 2027'],
            q=['"We are not the third chamber', 'of the Parliament": Justice', 'Joymalya Bagchi, December 15'],
            arg=['The petition: reserve one-third of', 'the 543 seats, about 181, without', 'growing the House by 50%']),
 'hi': dict(kicker='कानून · सुप्रीम कोर्ट', headline='परिसीमन कानून को अदालत में चुनौती',
            dek='सुनवाई 6 जनवरी 2027 को',
            source='संविधान (107वां संशोधन) अधिनियम, 2026, भारत का राजपत्र, 12 दिसंबर 2026',
            now='543', nowl=['लोकसभा की निर्वाचित सीटें', 'आज'],
            new='850', newl=['परिसीमन के बाद अधिकतम:', 'राज्यों से 815, केंद्र शासित प्रदेशों से 35'],
            court=['सुप्रीम कोर्ट', 'चुनौती पर सुनवाई', '6 जनवरी 2027'],
            q=['"हम संसद का तीसरा सदन', 'नहीं हैं": जस्टिस जॉयमाल्य', 'बागची, 15 दिसंबर'],
            arg=['याचिका: मौजूदा 543 में से एक-तिहाई,', 'करीब 181 सीटें, सदन को 50%', 'बढ़ाए बिना आरक्षित हों']),
}

def chamber(cx, cy, n, r0, r1, rows, dot):
    """n seats as dots on `rows` arcs between radius r0 and r1, seats per arc in proportion to its length."""
    radii = [r0 + (r1 - r0) * i / (rows - 1) for i in range(rows)]
    tot = sum(radii); counts = [round(n * r / tot) for r in radii]; counts[-1] += n - sum(counts)
    s = ''
    for r, c in zip(radii, counts):
        for i in range(c):
            a = math.pi - math.pi * (i + 0.5) / c
            s += f'<circle cx="{cx + r*math.cos(a):.1f}" cy="{cy - r*math.sin(a):.1f}" r="{dot}" fill="#fff"/>'
    s += f'<path d="M{cx-r1-14} {cy+8} H{cx+r1+14}" stroke="#fff" stroke-width="2.5"/>'
    return s

def columns(x, y, P, w=150, h=170):
    """A court front: pediment, five columns, steps (generic)."""
    s = f'<path d="M{x-10} {y} L{x+w/2} {y-46} L{x+w+10} {y} Z" fill="{P.sh}" stroke="#fff" stroke-width="2.5" stroke-linejoin="round"/>'
    s += f'<rect x="{x-6}" y="{y}" width="{w+12}" height="12" fill="{P.sh}" stroke="#fff" stroke-width="2.2"/>'
    for k in range(5):
        cx = x + 10 + k * (w - 20) / 4
        s += f'<path d="M{cx-7} {y+12} V{y+h} M{cx+7} {y+12} V{y+h}" stroke="#fff" stroke-width="2.2"/>'
    for k in range(3):
        s += f'<rect x="{x-10-k*10}" y="{y+h+k*10}" width="{w+20+k*20}" height="10" fill="{P.sh}" stroke="#fff" stroke-width="2"/>'
    return s

def draw(P, S, lang):
    a, n = [], []
    a.append(chamber(250, 470, 543, 90, 200, 9, 3.3))
    a.append(chamber(1010, 470, 850, 90, 230, 12, 2.9))
    n.append(T(250, 440, S['now'], 40, 700, 'middle') + TL(250, 512, S['nowl'], 15, 400, 'middle', 1.25))
    n.append(T(1010, 440, S['new'], 40, 700, 'middle') + TL(1010, 512, S['newl'], 15, 400, 'middle', 1.25))
    a.append(f'<path d="M470 360 H780" {A} stroke-width="2.5" stroke-dasharray="7 6"/><path d="M768 352 l12 8 l-12 8" {A} stroke-width="2.5"/>')
    a.append(columns(550, 420, P))
    n.append(TL(625, 650, S['court'], 16, 700, 'middle', 1.3))
    n.append(TL(250, 610, S['arg'], 14, 400, 'middle', 1.3))
    n.append(TL(1010, 610, S['q'], 16, 700, 'middle', 1.3))
    return ''.join(a), ''.join(n), (30, 220, 1220, 420)
