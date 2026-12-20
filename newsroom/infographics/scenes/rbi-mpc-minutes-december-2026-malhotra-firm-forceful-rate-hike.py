# News: minutes of the RBI MPC meeting of December 2 to 4, 2026 (published December 18). A generic central-bank building
# (schematic, no emblem); the committee drawn as six chairs round a table, each marked with its vote (five for 50 basis
# points, one for 25); CPI inflation as a thermometer on a ruler of 66 px = 1 percentage point, with October (6.09%, final)
# and November (6.17%, provisional) from MoSPI's release of December 14, 2026. All figures from the story.
from gnig import *
STR = {
 'en': dict(kicker='RBI minutes, December 18, 2026', headline='Why the RBI chose a half-point rise', dek='Five members voted for 50 basis points, one for 25',
            source='RBI, minutes of the MPC meeting of December 2 to 4, 2026; MoSPI CPI release, December 14, 2026',
            bank=['The Monetary Policy Committee', 'met in Mumbai, December 2 to 4'],
            table='The six members and their votes', v50='50', v25='25', key='basis points each member voted for',
            cpi='Retail inflation', oct='October 6.09%', nov='November 6.17%', top='6% upper limit', tgt='4% target', low='2% lower limit',
            scale='Ruler: one step = 1 percentage point',
            cap=[('The Governor', ['"A firm and forceful', 'response is called for"']), ('The stance', ['Five for calibrated tightening,', 'Ram Singh for neutral']),
                 ('Next meeting', ['February 3 to 5, 2027'])]),
 'hi': dict(kicker='आरबीआई मिनट्स, 18 दिसंबर 2026', headline='आरबीआई ने आधा प्रतिशत बढ़ोतरी क्यों चुनी', dek='पांच सदस्यों ने 50 बेसिस पॉइंट के पक्ष में वोट दिया, एक ने 25 के',
            source='आरबीआई, 2 से 4 दिसंबर 2026 की एमपीसी बैठक के मिनट्स; सांख्यिकी मंत्रालय, सीपीआई, 14 दिसंबर 2026',
            bank=['मौद्रिक नीति समिति की बैठक', 'मुंबई में, 2 से 4 दिसंबर'],
            table='छह सदस्य और उनके वोट', v50='50', v25='25', key='हर सदस्य ने कितने बेसिस पॉइंट के पक्ष में वोट दिया',
            cpi='खुदरा महंगाई', oct='अक्टूबर 6.09%', nov='नवंबर 6.17%', top='6% ऊपरी सीमा', tgt='4% लक्ष्य', low='2% निचली सीमा',
            scale='पैमाना: एक खाना = 1 प्रतिशत अंक',
            cap=[('गवर्नर', ['"सख़्त और ज़ोरदार', 'प्रतिक्रिया ज़रूरी है"']), ('रुख', ['पांच सख़्ती के पक्ष में,', 'राम सिंह तटस्थ के पक्ष में']),
                 ('अगली बैठक', ['3 से 5 फ़रवरी 2027'])]),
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
def chair(cx, cy, P, up):
    # a chair seen from the front: back above (or below) the seat
    d = -1 if up else 1
    s = f'<rect x="{cx-22}" y="{cy-8}" width="44" height="16" rx="3" fill="{P.sh}" stroke="#fff" stroke-width="2"/>'
    by = cy - 8 - 34 if up else cy + 8
    s += f'<rect x="{cx-18}" y="{by}" width="36" height="34" rx="4" fill="none" stroke="#fff" stroke-width="2"/>'
    return s
def draw(P, S, lang):
    a, n = [], []
    a.append(f'<rect x="0" y="{G}" width="{W}" height="34" fill="{P.sh}"/><path d="M0 {G} H{W}" stroke="#fff" stroke-width="2.5"/>')
    a.append(bank(40, G, P, w=300))
    a.append(birds([(110, 232, 0.8), (158, 214, 0.7), (300, 226, 0.65)]))
    n.append(TL(40, G + 24, S['bank'], 15))
    # the table: three chairs each side
    tx0, ty, tw, th = 410, 370, 420, 140
    a.append(f'<rect x="{tx0}" y="{ty}" width="{tw}" height="{th}" rx="10" fill="{P.sh}" stroke="#fff" stroke-width="2.5"/>')
    a.append(f'<path d="M{tx0+30} {ty+th} V{ty+th+60} M{tx0+tw-30} {ty+th} V{ty+th+60}" stroke="#fff" stroke-width="2.5"/>')
    votes = ['50', '50', '50', '50', '50', '25']
    xs = [tx0 + 80 + i * 130 for i in range(3)]
    for i, v in enumerate(votes):
        cx = xs[i % 3]; top = i < 3
        cy = ty - 30 if top else ty + th + 30
        a.append(chair(cx, cy, P, top))
        # vote marker on the table
        my = ty + 32 if top else ty + th - 32
        fill = '#fff' if v == '50' else 'none'
        a.append(f'<circle cx="{cx}" cy="{my}" r="19" fill="{fill}" stroke="#fff" stroke-width="2.5"/>')
        n.append(T(cx, my + 6, v, 16, 700, 'middle', fill=(P.bg if v == '50' else '#fff')))
    n.append(T(tx0 + tw / 2, ty - 92, S['table'], 17, 700, 'middle'))
    n.append(T(tx0 + tw / 2, ty + th + 92, S['key'], 14, 400, 'middle'))
    # ruler and thermometer
    rx = 900
    a.append(f'<path d="M{rx} {G} V{yv(7)}" {A} stroke-width="2"/>')
    for v in range(0, 8):
        a.append(f'<path d="M{rx-8} {yv(v)} H{rx}" {A} stroke-width="2"/>')
        n.append(T(rx - 14, yv(v) + 5, f'{v}%', 13, 400, 'end'))
    tx = 970; tw2 = 30
    a.append(f'<rect x="{tx-tw2/2}" y="{yv(7.3):.1f}" width="{tw2}" height="{G-yv(7.3)-8:.1f}" rx="15" fill="none" stroke="#fff" stroke-width="2.5"/>')
    a.append(f'<circle cx="{tx}" cy="{G+2}" r="26" fill="#fff" stroke="#fff" stroke-width="2.5"/>')
    a.append(f'<rect x="{tx-8}" y="{yv(6.17):.1f}" width="16" height="{G-yv(6.17):.1f}" fill="#fff"/>')
    bx = tx + 34
    a.append(f'<rect x="{bx}" y="{yv(6):.1f}" width="16" height="{4*U}" fill="{P.sh}" stroke="#fff" stroke-width="2"/>')
    for v in (2, 4, 6):
        a.append(f'<path d="M{tx-tw2/2-10} {yv(v)} H{bx+16}" stroke="#fff" stroke-width="{2.5 if v == 6 else 1.6}" {"stroke-dasharray=\"6 5\"" if v == 4 else ""}/>')
    n.append(T(bx + 26, yv(6) + 22, S['top'], 15, 700) + T(bx + 26, yv(4) + 5, S['tgt'], 14) + T(bx + 26, yv(2) + 5, S['low'], 14))
    n.append(f'<path d="M{tx+tw2/2} {yv(6.17):.1f} H{bx+20}" {A} stroke-width="2"/>' + T(bx + 26, yv(6.17) - 22, S['nov'], 16, 700) + T(bx + 26, yv(6.17) - 4, S['oct'], 13))
    n.append(T(tx, G + 52, S['cpi'], 17, 700, 'middle'))
    n.append(T(W - 40, yv(7.3) - 14, S['scale'], 13, 400, 'end'))
    for i, (x, (h, lines)) in enumerate(zip((48, 470, 870), S['cap'])):
        n.append(f'<circle cx="{x+11}" cy="724" r="11" fill="#fff"/>' + T(x + 11, 729, str(i + 1), 14, 700, 'middle', fill=P.bg) + T(x + 30, 730, h, 17, 700) + TL(x + 30, 754, lines, 14))
    return ''.join(a), ''.join(n), (20, 220, 1240, 440)
