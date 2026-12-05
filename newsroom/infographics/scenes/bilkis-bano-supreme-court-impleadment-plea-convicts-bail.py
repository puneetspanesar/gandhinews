# News: Bilkis Bano's applications (reported December 4, 2026) to be made a party to two convicts' appeals,
# after the Supreme Court's order of October 28, 2026 suspended their life sentences.
# A schematic courtroom: the judges' bench (two generic seated figures, no faces), the bar with the two sides the
# order records hearing (the appellants' senior counsel, the Additional Solicitor General who opposed), and, outside
# the rail, an empty chair for the party who was not made a respondent. Below, a timeline to scale from 2002 to 2026.
# All figures generic; no faces, no names on people, no building of the real court.
from gnig import *
import datetime as dt
STR = {
 'en': dict(kicker='Bilkis Bano case', headline='Two sides heard, one chair empty',
            dek='Who the Supreme Court heard before suspending two convicts\' life sentences on October 28, 2026',
            source='Supreme Court orders of October 14 and October 28, 2026, SLP (Crl) 5265-5266/2026',
            bench='Bench of two judges', order=['Order of October 28, 2026:', 'sentences suspended, bail granted'],
            a=['Convicts\' counsel', 'heard'], b=['Additional Solicitor General', 'opposed, heard'],
            c=['Bilkis Bano', 'not a party, not heard'], cask=['She now asks to be made', 'a respondent and given the papers'],
            ev=[('2002', ['Attack on', 'her family']), ('2008', ['11 convicted']), ('2017', ['High Court', 'upholds']),
                ('2022', ['Early', 'release']), ('2024', ['Release', 'quashed']), ('2026', ['Bail for two;', 'her plea'])]),
 'hi': dict(kicker='बिलकिस बानो मामला', headline='दो पक्ष सुने गए, एक कुर्सी खाली',
            dek='28 अक्टूबर 2026 को दो दोषियों की उम्रकैद निलंबित करने से पहले सुप्रीम कोर्ट ने किसे सुना',
            source='सुप्रीम कोर्ट के 14 और 28 अक्टूबर 2026 के आदेश, एसएलपी (क्रि.) 5265-5266/2026',
            bench='दो जजों की पीठ', order=['28 अक्टूबर 2026 का आदेश:', 'सज़ा निलंबित, ज़मानत मंज़ूर'],
            a=['दोषियों के वकील', 'सुने गए'], b=['एडिशनल सॉलिसिटर जनरल', 'विरोध किया, सुने गए'],
            c=['बिलकिस बानो', 'पक्षकार नहीं, सुनी नहीं गईं'], cask=['अब वे प्रतिवादी बनने और', 'कागज़ात पाने की मांग कर रही हैं'],
            ev=[('2002', ['परिवार पर', 'हमला']), ('2008', ['11 दोषी']), ('2017', ['हाई कोर्ट ने', 'बरकरार रखा']),
                ('2022', ['समय से पहले', 'रिहाई']), ('2024', ['रिहाई', 'रद्द']), ('2026', ['दो को ज़मानत;', 'उनकी अर्ज़ी'])]),
}
def seated(x, y, P, s=1.0):
    """A generic seated figure behind a desk, head and shoulders only; no face."""
    return (f'<circle cx="{x}" cy="{y-58*s:.1f}" r="{15*s:.1f}" fill="#fff"/>'
            f'<path d="M{x-24*s:.1f} {y:.1f} q0 -36 24 -36 q24 0 24 36 z" fill="#fff"/>')
def standing(x, y, P, s=1.0):
    h = 150 * s
    o = f'<circle cx="{x}" cy="{y-h+14*s:.1f}" r="{14*s:.1f}" fill="#fff"/>'
    o += f'<path d="M{x-18*s:.1f} {y-h+34*s:.1f} h{36*s:.1f} l{5*s:.1f} {64*s:.1f} h{-46*s:.1f} z" fill="#fff"/>'
    o += f'<path d="M{x-7*s:.1f} {y-h+98*s:.1f} V{y:.1f} M{x+7*s:.1f} {y-h+98*s:.1f} V{y:.1f}" stroke="#fff" stroke-width="{9*s:.1f}" stroke-linecap="round"/>'
    return o
def chair(x, y, P):
    o = f'<path d="M{x-26} {y-110} V{y} M{x-26} {y-50} H{x+26} V{y} M{x-30} {y-50} H{x+30}" {A} stroke-width="5"/>'
    o += f'<rect x="{x-30}" y="{y-118}" width="56" height="64" rx="4" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="7 6"/>'
    return o
def draw(P, S, lang):
    a, n = [], []
    g = 560                                    # floor line
    a.append(f'<path d="M40 {g} H1240" stroke="#fff" stroke-width="3"/>')
    # the judges' bench: raised dais with two seats and lamps
    top = 300
    a.append(f'<rect x="440" y="{top+14}" width="420" height="{g-top-14}" fill="{P.sh}" stroke="#fff" stroke-width="2.6"/>')
    a.append(f'<rect x="420" y="{top}" width="460" height="16" fill="#fff"/>')
    a.append(f'<path d="M570 214 V{top} M730 214 V{top}" stroke="#fff" stroke-width="3"/><path d="M550 214 h40 M710 214 h40" stroke="#fff" stroke-width="3"/>')
    a.append(seated(570, top, P) + seated(730, top, P))
    a.append(''.join(f'<path d="M{470+k*45} 440 V{g-16}" stroke="#fff" stroke-width="2" opacity="0.6"/>' for k in range(9)))
    # the bar: a lectern on each side, with a standing figure
    for x in (330, 1020):
        a.append(f'<rect x="{x-40}" y="{g-92}" width="80" height="92" fill="{P.sh}" stroke="#fff" stroke-width="2.4"/><rect x="{x-48}" y="{g-102}" width="96" height="12" fill="#fff"/>')
        a.append(standing(x, g - 102, P, 0.62))
    # the rail, a vertical gate, and outside it the empty chair
    a.append(f'<path d="M200 {g} V{g-150} M206 {g-150} V{g}" stroke="#fff" stroke-width="3"/>' + ''.join(f'<path d="M200 {g-150+k*25} h-20" stroke="#fff" stroke-width="2"/>' for k in range(7)) + f'<path d="M180 {g-150} V{g}" stroke="#fff" stroke-width="3"/>')
    a.append(chair(100, g, P))
    # labels
    n.append(T(770, 226, S['bench'], 16, 700))
    n.append(T(650, 380, S['order'][0], 15, 700, 'middle') + T(650, 402, S['order'][1], 15, 400, 'middle'))
    n.append(T(330, 336, S['a'][0], 16, 700, 'middle') + T(330, 356, S['a'][1], 15, 400, 'middle'))
    n.append(T(1020, 336, S['b'][0], 16, 700, 'middle') + T(1020, 356, S['b'][1], 15, 400, 'middle'))
    n.append(T(60, g + 32, S['c'][0], 17, 700) + T(60, g + 52, S['c'][1], 15))
    n.append(T(420, g + 32, S['cask'][0], 15, 700) + T(420, g + 52, S['cask'][1], 15))
    # timeline to scale, 2002 to 2026
    ty = 670; y0, y1 = 2002.2, 2026.9; TX = lambda y: 110 + (y - y0) / (y1 - y0) * 1060
    yrs = [2002.2, 2008.05, 2017.34, 2022.62, 2024.02, 2026.85]
    anc = ['start', 'middle', 'middle', 'end', 'middle', 'end']
    n.append(timeline(90, 1200, ty, [(TX(x), S['ev'][i][0], S['ev'][i][1], anc[i]) for i, x in enumerate(yrs)], lang))
    return ''.join(a), ''.join(n), (40, 200, 1200, 380)
