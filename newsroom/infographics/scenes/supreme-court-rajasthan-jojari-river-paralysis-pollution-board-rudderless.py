# News: Supreme Court finds Rajasthan in "complete paralysis" over the Jojari-Bandi-Luni rivers. India locator, Rajasthan
# drawn large with Jodhpur, Pali and Balotra marked (the dots and the river line between them are placed schematically, not
# surveyed), a riverside dyeing unit with an outfall into a river, Nehda Dam with its sludge drawn as hatching, and a
# timeline to scale from March 18, 2026 to the next hearing on January 20, 2027.
from gnig import *
import datetime as dt
STR = {
 'en': dict(kicker='Policy · Supreme Court', headline='Three rivers, one clean-up the court says has stalled',
            dek='The Supreme Court set Rajasthan ten priorities and a January 20, 2027 date',
            source='Supreme Court of India, Suo Motu Writ Petition (Civil) No. 8 of 2025, order of December 10, 2026',
            india='India', rj='Rajasthan', jod='Jodhpur', pali='Pali', bal='Balotra', riv='Jojari, Bandi, Luni (schematic)',
            unit=['306 textile units', 'in Jodhpur closed'], out='effluent', dam='Nehda Dam, Pali', sludge=['wastewater and', 'sludge, unchanged', 'since March 18'],
            cetp=['7 MLD treatment plant', 'for Pali: sanctioned,', 'not built'], board=['Pollution board:', '"a rudderless ship"'],
            ev=[('Mar 18, 2026', ['Court notes', 'Nehda Dam']), ('Jun 11, 2026', ['Dam water let', 'into the Bandi']),
                ('Oct 26, 2026', ['No new industry', 'near the rivers']), ('Dec 10, 2026', ['"Complete', 'paralysis"']),
                ('Jan 20, 2027', ['Next', 'hearing'])]),
 'hi': dict(kicker='नीति · सुप्रीम कोर्ट', headline='तीन नदियां, एक सफ़ाई जो कोर्ट के मुताबिक़ ठप है',
            dek='सुप्रीम कोर्ट ने राजस्थान को दस प्राथमिकताएं और 20 जनवरी 2027 की तारीख़ दी',
            source='सुप्रीम कोर्ट, स्वतः संज्ञान रिट याचिका (सिविल) संख्या 8/2025, 10 दिसंबर 2026 का आदेश',
            india='भारत', rj='राजस्थान', jod='जोधपुर', pali='पाली', bal='बालोतरा', riv='जोजरी, बांडी, लूनी (सांकेतिक)',
            unit=['जोधपुर की 306 कपड़ा', 'इकाइयां बंद'], out='अपशिष्ट', dam='नेहड़ा बांध, पाली', sludge=['अपशिष्ट जल और गाद,', '18 मार्च से', 'जस की तस'],
            cetp=['पाली का 7 एमएलडी', 'उपचार संयंत्र: मंज़ूर,', 'पर बना नहीं'], board=['प्रदूषण बोर्ड:', '"बिना पतवार का जहाज़"'],
            ev=[('18 मार्च 2026', ['कोर्ट ने नेहड़ा', 'बांध देखा']), ('11 जून 2026', ['बांध का पानी', 'बांडी में']),
                ('26 अक्टूबर 2026', ['नदियों के पास', 'नए उद्योग पर रोक']), ('10 दिसंबर 2026', ['"पूरी तरह', 'पंगु"']),
                ('20 जनवरी 2027', ['अगली', 'सुनवाई'])]),
}

def factory(x, y, P):
    """A dyeing unit: two sheds, a chimney with smoke, and an outfall pipe; y is the ground."""
    s = shed(x, y, P, w=70, h=56) + shed(x + 76, y, P, w=70, h=56) + chimney(x + 168, y, P, h=150) + smoke(x + 168, y - 158)
    s += f'<path d="M{x+146} {y-16} H{x+210} V{y+30}" {A} stroke-width="5"/>'
    return s

def dam(x, y, P, w=200, h=110):
    """Nehda Dam drawn as a wall with a reservoir behind it; the stored sludge as hatching."""
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{P.sh}" stroke="#fff" stroke-width="2.4"/>'
    s += ''.join(f'<path d="M{x+6} {yy} q{(w-12)/4} -6 {(w-12)/2} 0 t{(w-12)/2} 0" {A} stroke-width="1.4"/>' for yy in range(y + 18, y + 46, 12))
    s += ''.join(f'<path d="M{x+xx} {y+h-4} l16 -30" stroke="#fff" stroke-width="1.6"/>' for xx in range(10, w - 16, 14))
    s += f'<path d="M{x+w} {y-14} L{x+w+34} {y-14} L{x+w+58} {y+h} L{x+w} {y+h} Z" fill="#fff"/>'
    return s

def draw(P, S, lang):
    a, n = [], []
    loc, s0 = india_locator(40, 180, 140, marked=('rj',)); n.append(loc)
    n.append(T(40, 180 + 140 + 20, S['india'], 13, 700))
    ry, rh = 200, 330
    shape, rw, at = state_shape('rj', 170, ry, rh, P); a.append(shape)
    jx, jy = at(0.40, 0.50); px, py = at(0.47, 0.64); bx, by = at(0.27, 0.62)
    a.append(f'<path d="M{jx:.1f} {jy:.1f} Q{(jx+bx)/2:.1f} {jy+30:.1f} {bx:.1f} {by:.1f} M{px:.1f} {py:.1f} Q{(px+bx)/2:.1f} {py+16:.1f} {bx:.1f} {by:.1f} M{bx:.1f} {by:.1f} q-30 40 -50 70" {A} stroke-width="3" stroke-dasharray="7 5"/>')
    for (cx, cy) in ((jx, jy), (px, py), (bx, by)):
        a.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="6" fill="#fff"/>')
    n.append(T(jx + 10, jy - 10, S['jod'], 14, 700) + T(px + 10, py + 6, S['pali'], 14, 700) + T(bx - 10, by - 12, S['bal'], 14, 700, 'end'))
    n.append(T(170 + rw / 2, ry + rh + 24, S['rj'], 16, 700, 'middle'))
    n.append(T(170 + rw / 2, ry + rh + 44, S['riv'], 12, 400, 'middle'))
    # riverside unit and river
    gx = 170 + rw + 40; gy = 380
    a.append(factory(gx, gy, P))
    a.append(f'<path d="M{gx-10} {gy+40} H{gx+300}" stroke="#fff" stroke-width="2.5"/>' + waves(gx - 10, gx + 300, gy + 52, rows=3, gap=13))
    n.append(TL(gx, 200, S['unit'], 15, 700, lh=1.25))
    n.append(T(gx + 220, gy + 22, S['out'], 13, 700))
    n.append(TL(gx, gy + 120, S['board'], 15, 700, lh=1.25))
    # dam
    dx = gx + 350; dy = 260
    a.append(dam(dx, dy, P))
    n.append(T(dx, dy - 18, S['dam'], 15, 700))
    n.append(TL(dx, dy + 110 + 26, S['sludge'], 14, 400, lh=1.25))
    n.append(TL(dx, dy + 110 + 106, S['cetp'], 14, 700, lh=1.25))
    # timeline to scale
    ty = 640; t0, t1 = dt.date(2026, 3, 1), dt.date(2027, 2, 10); TX = lambda d: 70 + (d - t0).days / (t1 - t0).days * 1140
    ds = [dt.date(2026, 3, 18), dt.date(2026, 6, 11), dt.date(2026, 10, 26), dt.date(2026, 12, 10), dt.date(2027, 1, 20)]
    anc = ['start', 'middle', 'end', 'middle', 'start']
    evs = [(TX(d), S['ev'][i][0], S['ev'][i][1], anc[i]) for i, d in enumerate(ds)]
    n.append(timeline(60, 1220, ty, evs, lang))
    return ''.join(a), ''.join(n), (178, 180, 1040, 400)
