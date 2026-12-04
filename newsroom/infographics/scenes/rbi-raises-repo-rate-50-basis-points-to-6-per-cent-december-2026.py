# News: RBI raises the repo rate to 6% (December 4, 2026). A generic central-bank building (schematic, no emblem),
# the repo rate drawn as two steps and CPI inflation as a thermometer, both on the same scale: 66 px = 1 percentage point.
# Figures from the story: repo 5.5% after October 7, 6% after December 4; CPI 6.1% in October; band 2% to 6%, target 4%.
from gnig import *
STR = {
 'en': dict(kicker='RBI policy, December 4, 2026', headline='Repo rate rises to 6%', dek='The second increase in two months, as inflation crosses 6%',
            source='RBI Monetary Policy Statement, December 4, 2026',
            bank=['The Monetary Policy Committee', 'met in Mumbai, December 2 to 4'],
            repo='Repo rate', oct='October 7', dec='December 4', v1='5.5%', v2='6%', up='+0.5 point',
            cpi='Retail inflation', cpiv='6.1% in October', top='6% upper limit', tgt='4% target', low='2% lower limit',
            scale='Same scale for both: one step of the ruler = 1 percentage point',
            cap=[('Vote', ['5 members for 50 basis points,', '1 for 25']), ('Growth forecast', ['2026-27 raised to 7.5%', 'from 7.1%']),
                 ('Next meeting', ['February 3 to 5, 2027;', 'minutes on December 18'])]),
 'hi': dict(kicker='आरबीआई नीति, 4 दिसंबर 2026', headline='रेपो रेट बढ़कर 6% हुआ', dek='दो महीने में दूसरी बढ़ोतरी, महंगाई 6% के पार',
            source='आरबीआई मौद्रिक नीति वक्तव्य, 4 दिसंबर 2026',
            bank=['मौद्रिक नीति समिति की बैठक', 'मुंबई में, 2 से 4 दिसंबर'],
            repo='रेपो रेट', oct='7 अक्टूबर', dec='4 दिसंबर', v1='5.5%', v2='6%', up='+0.5 अंक',
            cpi='खुदरा महंगाई', cpiv='अक्टूबर में 6.1%', top='6% ऊपरी सीमा', tgt='4% लक्ष्य', low='2% निचली सीमा',
            scale='दोनों का पैमाना एक: पैमाने का एक खाना = 1 प्रतिशत अंक',
            cap=[('वोट', ['5 सदस्य 50 बेसिस पॉइंट के पक्ष में,', '1 सदस्य 25 के पक्ष में']), ('विकास का अनुमान', ['2026-27 के लिए 7.5%,', 'पहले 7.1%']),
                 ('अगली बैठक', ['3 से 5 फ़रवरी 2027;', 'ब्योरा 18 दिसंबर को'])]),
}
G = 630; U = 66   # ground line; px per percentage point
def yv(v): return G - v * U
def bank(x, y, P, w=330):
    s = ''
    # three steps
    for i in range(3):
        s += f'<rect x="{x-12+i*8}" y="{y-(i+1)*10}" width="{w+24-i*16}" height="10" fill="{P.sh}" stroke="#fff" stroke-width="2"/>'
    base = y - 30; ch = 190
    s += f'<rect x="{x+8}" y="{base-ch}" width="{w-16}" height="{ch}" fill="none" stroke="#fff" stroke-width="2.5"/>'
    n = 6; gap = (w - 16 - 40) / (n - 1)
    for i in range(n):
        cx = x + 28 + i * gap
        s += f'<rect x="{cx-11:.1f}" y="{base-ch+22}" width="22" height="{ch-34}" fill="{P.sh}" stroke="#fff" stroke-width="2"/>'
        s += f'<rect x="{cx-15:.1f}" y="{base-ch+14}" width="30" height="8" fill="#fff"/><rect x="{cx-15:.1f}" y="{base-12}" width="30" height="10" fill="#fff"/>'
        s += ''.join(f'<path d="M{cx-6+k*6:.1f} {base-ch+26} V{base-16}" stroke="#fff" stroke-width="1.2" opacity="1"/>' for k in range(3))
    # entablature and pediment
    s += f'<rect x="{x}" y="{base-ch-26}" width="{w}" height="26" fill="{P.sh}" stroke="#fff" stroke-width="2.5"/>'
    s += f'<path d="M{x-6} {base-ch-26} L{x+w/2:.1f} {base-ch-96} L{x+w+6} {base-ch-26} Z" fill="none" stroke="#fff" stroke-width="2.5" stroke-linejoin="round"/>'
    s += f'<path d="M{x+30} {base-ch-34} L{x+w/2:.1f} {base-ch-82} L{x+w-30} {base-ch-34} Z" fill="{P.sh}" stroke="#fff" stroke-width="1.8" stroke-linejoin="round"/>'
    s += f'<circle cx="{x+w/2:.1f}" cy="{base-ch-50}" r="10" fill="none" stroke="#fff" stroke-width="2"/>'
    # flagpole
    s += f'<path d="M{x+w/2:.1f} {base-ch-96} V{base-ch-140}" stroke="#fff" stroke-width="2.2"/><path d="M{x+w/2:.1f} {base-ch-140} h30 v18 h-30" fill="#fff"/>'
    return s
def draw(P, S, lang):
    a, n = [], []
    a.append(f'<rect x="0" y="{G}" width="{W}" height="34" fill="{P.sh}"/><path d="M0 {G} H{W}" stroke="#fff" stroke-width="2.5"/>')
    a.append(bank(50, G, P))
    a.append(birds([(120, 232, 0.8), (168, 214, 0.7), (330, 226, 0.65)]))
    n.append(TL(50, G + 24, S['bank'], 15))
    # ruler shared by the steps and the thermometer
    rx = 520
    a.append(f'<path d="M{rx} {G} V{yv(7)}" {A} stroke-width="2"/>')
    for v in range(0, 8):
        a.append(f'<path d="M{rx-8} {yv(v)} H{rx}" {A} stroke-width="2"/>')
        n.append(T(rx - 14, yv(v) + 5, f'{v}%', 13, 400, 'end'))
    # repo rate steps
    sx = 560; sw = 110
    for i, (v, lab, val) in enumerate([(5.5, S['oct'], S['v1']), (6.0, S['dec'], S['v2'])]):
        x = sx + i * sw
        a.append(f'<rect x="{x}" y="{yv(v):.1f}" width="{sw}" height="{v*U:.1f}" fill="{P.sh if i == 0 else "#fff"}" stroke="#fff" stroke-width="2.5"/>')
        for k in range(1, int(v) + 1):
            a.append(f'<path d="M{x} {yv(k):.1f} h{sw}" stroke="{"#fff" if i == 0 else P.sh}" stroke-width="1.4" stroke-dasharray="4 5"/>')
        n.append(T(x + sw / 2, yv(v) - 34, val, 26, 700, 'middle') + T(x + sw / 2, yv(v) - 12, lab, 14, 400, 'middle'))
    n.append(T(sx + sw, G + 30, S['repo'], 17, 700, 'middle'))
    n.append(f'<path d="M{sx+2*sw+10} {yv(5.5):.1f} h14 M{sx+2*sw+17} {yv(5.5):.1f} V{yv(6):.1f} M{sx+2*sw+10} {yv(6):.1f} h14" {A} stroke-width="2"/>' + T(sx + 2 * sw + 30, yv(5.75) + 5, S['up'], 14, 700))
    # thermometer
    tx = 1010; tw = 30
    a.append(f'<rect x="{tx-tw/2}" y="{yv(7.3):.1f}" width="{tw}" height="{G-yv(7.3)-8:.1f}" rx="15" fill="none" stroke="#fff" stroke-width="2.5"/>')
    a.append(f'<circle cx="{tx}" cy="{G+2}" r="26" fill="#fff" stroke="#fff" stroke-width="2.5"/>')
    a.append(f'<rect x="{tx-8}" y="{yv(6.1):.1f}" width="16" height="{G-yv(6.1):.1f}" fill="#fff"/>')
    # band 2% to 6% beside the tube
    bx = tx + 34
    a.append(f'<rect x="{bx}" y="{yv(6):.1f}" width="16" height="{4*U}" fill="{P.sh}" stroke="#fff" stroke-width="2"/>')
    for v in (2, 4, 6):
        a.append(f'<path d="M{tx-tw/2-10} {yv(v)} H{bx+16}" stroke="#fff" stroke-width="{2.5 if v == 6 else 1.6}" {"stroke-dasharray=\"6 5\"" if v == 4 else ""}/>')
    n.append(T(bx + 26, yv(6) + 5, S['top'], 15, 700) + T(bx + 26, yv(4) + 5, S['tgt'], 14) + T(bx + 26, yv(2) + 5, S['low'], 14))
    n.append(f'<path d="M{tx-tw/2-6} {yv(6.1):.1f} H{tx-34}" {A} stroke-width="2"/>' + T(tx - 40, yv(6.1) - 8, S['cpiv'], 17, 700, 'end'))
    n.append(T(tx, G + 52, S['cpi'], 17, 700, 'middle'))
    n.append(T(W - 40, yv(7.3) - 14, S['scale'], 13, 400, 'end'))
    for i, (x, (h, lines)) in enumerate(zip((48, 470, 870), S['cap'])):
        n.append(f'<circle cx="{x+11}" cy="724" r="11" fill="#fff"/>' + T(x + 11, 729, str(i + 1), 14, 700, 'middle', fill=P.bg) + T(x + 30, 730, h, 17, 700) + TL(x + 30, 754, lines, 14))
    return ''.join(a), ''.join(n), (20, 220, 1240, 440)
