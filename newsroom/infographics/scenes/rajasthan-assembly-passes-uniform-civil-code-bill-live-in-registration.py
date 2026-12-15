# News: Rajasthan passes its Uniform Civil Code Bill. India locator, Rajasthan drawn large, a Registrar's open register
# (generic, schematic) with the two registration rules from the bill, two rings for marriage and a house for a shared home,
# and a timeline to scale from August 21, 2026 (introduced) to December 14, 2026 (passed), with the President's assent next.
from gnig import *
import datetime as dt
STR = {
 'en': dict(kicker='States · Rajasthan', headline='One family law for Rajasthan',
            dek="Passed by voice vote on December 14, awaiting the President's assent",
            source='Rajasthan Uniform Civil Code Bill, 2026 (Bill No. 13 of 2026), as introduced',
            india='India', rj='Rajasthan', st=['Scheduled Tribes', 'are exempt'],
            reg="The Registrar's register",
            p1h='Marriages', p1=['Register within', '60 days', 'Penalty up to ₹10,000'],
            p2h='Live-in relationships', p2=['Statement within', '1 month', 'Or up to 3 months in jail'],
            div=['Ending a marriage outside the Code: up to 3 years in jail'],
            ev=[('August 21, 2026', ['Bill introduced', 'in the Assembly']), ('December 14, 2026', ['Passed by voice vote,', 'Congress walks out'])],
            nxt=["Next: the President's assent,", 'then a date the state notifies']),
 'hi': dict(kicker='राज्य · राजस्थान', headline='राजस्थान के लिए एक पारिवारिक कानून',
            dek='14 दिसंबर को ध्वनिमत से पारित, राष्ट्रपति की मंजूरी का इंतजार',
            source='राजस्थान समान सिविल संहिता विधेयक, 2026 (2026 का विधेयक सं. 13), जैसा पेश हुआ',
            india='भारत', rj='राजस्थान', st=['अनुसूचित जनजातियां', 'बाहर'],
            reg='रजिस्ट्रार का रजिस्टर',
            p1h='विवाह', p1=['पंजीकरण', '60 दिन में', 'जुर्माना ₹10,000 तक'],
            p2h='लिव-इन संबंध', p2=['बयान', '1 महीने में', 'वरना 3 महीने तक जेल'],
            div=['संहिता के बाहर शादी खत्म करने पर 3 साल तक की जेल'],
            ev=[('21 अगस्त 2026', ['विधानसभा में', 'विधेयक पेश']), ('14 दिसंबर 2026', ['ध्वनिमत से पारित,', 'कांग्रेस का बहिर्गमन'])],
            nxt=['आगे: राष्ट्रपति की मंजूरी,', 'फिर राज्य की अधिसूचित तारीख']),
}

def rings(x, y, r=17):
    return f'<circle cx="{x-r*0.55:.1f}" cy="{y:.1f}" r="{r}" {A} stroke-width="3"/><circle cx="{x+r*0.55:.1f}" cy="{y:.1f}" r="{r}" {A} stroke-width="3"/>'

def home(x, y):
    """A small house with a door: a shared home (generic)."""
    return (f'<path d="M{x-26} {y+2} L{x} {y-22} L{x+26} {y+2}" {A} stroke-width="3"/>'
            f'<path d="M{x-19} {y-4} V{y+26} H{x+19} V{y-4}" {A} stroke-width="3"/>'
            f'<path d="M{x-6} {y+26} V{y+10} H{x+6} V{y+26}" {A} stroke-width="2.4"/>')

def book(x, y, P, w=560, h=330):
    """An open register: two pages, a spine, ruled lines at the foot of each page."""
    hw = w / 2
    s = f'<path d="M{x} {y+10} Q{x+hw/2} {y-8} {x+hw} {y+12} L{x+hw} {y+h} Q{x+hw/2} {y+h-18} {x} {y+h-2} Z" fill="{P.sh}" stroke="#fff" stroke-width="2.5" stroke-linejoin="round"/>'
    s += f'<path d="M{x+hw} {y+12} Q{x+hw*1.5} {y-8} {x+w} {y+10} L{x+w} {y+h-2} Q{x+hw*1.5} {y+h-18} {x+hw} {y+h} Z" fill="{P.sh}" stroke="#fff" stroke-width="2.5" stroke-linejoin="round"/>'
    s += f'<path d="M{x-8} {y+18} L{x-8} {y+h+8} Q{x+hw/2} {y+h-8} {x+hw} {y+h+12} Q{x+hw*1.5} {y+h-8} {x+w+8} {y+h+8} L{x+w+8} {y+18}" {A} stroke-width="2"/>'
    for k in range(4):
        yy = y + h - 92 + k * 18
        s += f'<path d="M{x+28} {yy} H{x+hw-28} M{x+hw+28} {yy} H{x+w-28}" stroke="#fff" stroke-width="1.2" stroke-dasharray="1 0" opacity="1"/>'
    return s

def draw(P, S, lang):
    a, n = [], []
    loc, s0 = india_locator(40, 180, 130, marked=('rj',)); n.append(loc)
    n.append(T(40, 180 + 130 + 20, S['india'], 13, 700))
    ry, rh = 196, 330
    shape, rw, at = state_shape('rj', 150, ry, rh, P); a.append(shape)
    n.append(T(150 + rw / 2, ry + rh + 24, S['rj'], 16, 700, 'middle'))
    n.append(TL(150 + rw / 2, ry + rh + 46, S['st'], 13, 400, 'middle', 1.25))
    # the register
    bx, by, bw, bh = 640, 214, 560, 330
    a.append(book(bx, by, P, bw, bh))
    a.append(rings(bx + bw / 4, by + 62) + home(bx + bw * 3 / 4, by + 58))
    for i, (hd, lines) in enumerate(((S['p1h'], S['p1']), (S['p2h'], S['p2']))):
        cx = bx + bw / 4 + i * bw / 2
        n.append(T(cx, by + 124, hd, 17, 700, 'middle'))
        n.append(T(cx, by + 152, lines[0], 14, 400, 'middle') + T(cx, by + 188, lines[1], 30, 700, 'middle') + T(cx, by + 214, lines[2], 13, 400, 'middle'))
    n.append(T(bx + bw / 2, by + bh + 40, S['reg'], 14, 700, 'middle'))
    n.append(T(bx + bw / 2, by + bh + 62, S['div'][0], 14, 400, 'middle'))
    # timeline to scale, August 1, 2026 to January 31, 2027
    ty = 690; t0, t1 = dt.date(2026, 8, 1), dt.date(2027, 1, 31); TX = lambda d: 48 + (d - t0).days / (t1 - t0).days * 1184
    d1, d2 = dt.date(2026, 8, 21), dt.date(2026, 12, 14)
    n.append(timeline(48, 1232, ty, [(TX(d1), S['ev'][0][0], S['ev'][0][1], 'start'), (TX(d2), S['ev'][1][0], S['ev'][1][1], 'end')], lang))
    n.append(f'<path d="M{TX(d2)+14:.1f} {ty} H1226" stroke="{P.bg}" stroke-width="4"/><path d="M{TX(d2)+14:.1f} {ty} H1220" stroke="#fff" stroke-width="2.5" stroke-dasharray="6 6"/><path d="M1218 {ty-7} l12 7 l-12 7" {A} stroke-width="2.5"/>')
    n.append(TL(1232, ty - 40, S['nxt'], 14, 700, 'end', 1.25))
    return ''.join(a), ''.join(n), (140, 180, 1080, 400)
