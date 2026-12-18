# News: the collegium recommends ASG K.M. Nataraj for the Supreme Court, two days after Justice Ashwani Kumar Mishra.
# A court front (generic columns, not the real building) above a bench of 38 chairs in two rows, one chair per sanctioned
# post: 36 filled (judges on the court's website, December 18, 2026) and 2 open, marked for the two names recommended this
# week. The chairs are schematic; the counts are exact.
from gnig import *
STR = {
 'en': dict(kicker='Law · Judges', headline='A full Supreme Court, if both names are cleared',
            dek='Collegium recommends K.M. Nataraj, December 18, 2026',
            source='Supreme Court Collegium statements of December 16 and 18, 2026; Supreme Court of India, Chief Justice and Judges',
            key=['One chair = one sanctioned post'],
            sit=['36 judges', 'on the court today'],
            m=['Justice Ashwani Kumar Mishra', 'recommended December 16'],
            n=['K.M. Nataraj, from the Bar', 'recommended December 18'],
            tot=['38', 'sanctioned posts']),
 'hi': dict(kicker='कानून · जज', headline='दोनों नाम मंज़ूर हुए तो सुप्रीम कोर्ट पूरा',
            dek='कॉलेजियम ने के.एम. नटराज की सिफ़ारिश की, 18 दिसंबर 2026',
            source='सुप्रीम कोर्ट कॉलेजियम के 16 और 18 दिसंबर 2026 के बयान; भारत का सुप्रीम कोर्ट, मुख्य न्यायाधीश और जज',
            key=['एक कुर्सी = एक स्वीकृत पद'],
            sit=['36 जज', 'आज कोर्ट में'],
            m=['जस्टिस अश्विनी कुमार मिश्रा', 'सिफ़ारिश 16 दिसंबर'],
            n=['के.एम. नटराज, बार से', 'सिफ़ारिश 18 दिसंबर'],
            tot=['38', 'स्वीकृत पद']),
}

def front(x, y, P, w=520, h=150):
    """A court front: pediment, eight columns, steps (generic)."""
    s = f'<path d="M{x-14} {y} L{x+w/2} {y-60} L{x+w+14} {y} Z" fill="{P.sh}" stroke="#fff" stroke-width="2.5" stroke-linejoin="round"/>'
    s += f'<rect x="{x-8}" y="{y}" width="{w+16}" height="14" fill="{P.sh}" stroke="#fff" stroke-width="2.2"/>'
    for k in range(8):
        cx = x + 18 + k * (w - 36) / 7
        s += f'<path d="M{cx-8} {y+14} V{y+h} M{cx+8} {y+14} V{y+h}" stroke="#fff" stroke-width="2.2"/>'
    for k in range(3):
        s += f'<rect x="{x-12-k*12}" y="{y+h+k*10}" width="{w+24+k*24}" height="10" fill="{P.sh}" stroke="#fff" stroke-width="2"/>'
    return s

def chair(cx, by, filled, P):
    """A high-backed judge's chair, about 34 px wide, base at by."""
    f = '#fff' if filled else P.sh
    s = f'<path d="M{cx-12} {by-62} Q{cx} {by-72} {cx+12} {by-62} V{by-30} H{cx-12} Z" fill="{f}" stroke="#fff" stroke-width="2"/>'
    s += f'<rect x="{cx-16}" y="{by-30}" width="32" height="9" fill="{f}" stroke="#fff" stroke-width="2"/>'
    s += f'<path d="M{cx-13} {by-21} V{by} M{cx+13} {by-21} V{by}" stroke="#fff" stroke-width="2.2"/>'
    return s

def draw(P, S, lang):
    a, n = [], []
    a.append(front(380, 250, P))
    # bench: 19 chairs a row, two rows; the last two chairs of the front row are open
    x0, dx = 96, 48
    rows = [(560, 19), (680, 19)]
    k = 0
    open_pos = []
    for by, c in rows:
        for i in range(c):
            cx = x0 + i * dx
            filled = k < 36
            if not filled: open_pos.append((cx, by))
            a.append(chair(cx, by, filled, P))
            k += 1
        a.append(f'<path d="M{x0-30} {by+4} H{x0+(c-1)*dx+30}" stroke="#fff" stroke-width="2.5"/>')
    n.append(TL(96, 730, S['sit'], 16, 700, 'start', 1.25))
    n.append(TL(1150, 230, S['tot'], 18, 700, 'middle', 1.3))
    n.append(T(120, 225, S['key'][0], 14, 400, 'start'))
    (mx, my), (nx, ny) = open_pos
    n.append(f'<path d="M{mx} {my-74} V{my-86} H{1000}" {A} stroke-width="2"/>')
    n.append(f'<path d="M{nx+18} {ny-40} H{1000}" {A} stroke-width="2"/>')
    n.append(TL(1010, my-90, S['m'], 14, 700, 'start', 1.25))
    n.append(TL(1010, ny-44, S['n'], 14, 700, 'start', 1.25))
    return ''.join(a), ''.join(n), (60, 180, 1160, 560)
