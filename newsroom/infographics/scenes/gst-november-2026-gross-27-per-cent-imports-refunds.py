# News: GST collections, November 2026. A container ship and quay crane (GST on imports), a row of shops and a lorry (domestic GST),
# and coins for the money: one coin for each Rs 10,000 crore of gross GST, rounded to the nearest coin (17 in November 2025, 22 in November 2026).
# The ship, crane, shops and lorry are generic and schematic.
from gnig import *
STR = {
 'en': dict(kicker='GST, November 2026', headline='Gross GST up 27%, net domestic revenue up 8%', dek='Import tax and refunds both surged', source='GST Network, provisional figures, December 1, 2026',
            pays='Gross GST collected in November', last='Nov 2025', this='Nov 2026', v1='₹1,70,276 crore', v2='₹2,16,548 crore',
            more='up 27.2%', coin='One coin = ₹10,000 crore (rounded)',
            cap=[('Imports', ['GST at the border rose', '40.7% to ₹64,697 crore']), ('Inside India', ['Gross domestic GST rose', '22.2% to ₹1,51,850 crore']),
                 ('Refunds', ['More than doubled', 'to ₹38,865 crore']), ('What is kept', ['Net domestic revenue rose', 'only 8.2%'])]),
 'hi': dict(kicker='जीएसटी, नवंबर 2026', headline='सकल जीएसटी 27% ऊपर, शुद्ध घरेलू राजस्व 8% ऊपर', dek='आयात टैक्स और रिफंड, दोनों में तेज़ उछाल', source='जीएसटी नेटवर्क, अस्थायी आंकड़े, 1 दिसंबर 2026',
            pays='नवंबर में वसूला गया सकल जीएसटी', last='नवंबर 2025', this='नवंबर 2026', v1='₹1,70,276 करोड़', v2='₹2,16,548 करोड़',
            more='27.2% ज़्यादा', coin='एक सिक्का = ₹10,000 करोड़ (पूर्णांकित)',
            cap=[('आयात', ['सीमा पर जीएसटी 40.7%', 'बढ़कर ₹64,697 करोड़']), ('भारत के भीतर', ['सकल घरेलू जीएसटी 22.2%', 'बढ़कर ₹1,51,850 करोड़']),
                 ('रिफंड', ['दोगुने से ज़्यादा होकर', '₹38,865 करोड़']), ('जो बचा', ['शुद्ध घरेलू राजस्व', 'सिर्फ़ 8.2% बढ़ा'])]),
}
def containers(x, y, P, cols=5, rows=2, w=26, h=16):
    s = ''
    for r in range(rows):
        for c in range(cols):
            fill = P.sh if (r + c) % 2 else 'none'
            s += f'<rect x="{x+c*w}" y="{y-(r+1)*h}" width="{w-2}" height="{h-2}" fill="{fill}" stroke="#fff" stroke-width="2"/>'
    return s
def shopfront(x, y, P, w=96, h=78):
    s = f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="none" stroke="#fff" stroke-width="2.5"/>'
    s += f'<path d="M{x-6} {y-h} L{x+8} {y-h-22} H{x+w-8} L{x+w+6} {y-h} Z" fill="{P.sh}" stroke="#fff" stroke-width="2.2"/>'
    for i in range(4):
        s += f'<path d="M{x+8+i*(w-16)/4:.1f} {y-h} q{(w-16)/8:.1f} 12 {(w-16)/4:.1f} 0" fill="none" stroke="#fff" stroke-width="1.8"/>'
    s += f'<rect x="{x+12}" y="{y-h+20}" width="{w*0.42:.0f}" height="{h-20}" fill="none" stroke="#fff" stroke-width="2"/>'
    s += f'<rect x="{x+w*0.6:.0f}" y="{y-h+22}" width="{w*0.3:.0f}" height="24" fill="none" stroke="#fff" stroke-width="2"/>'
    return s
def draw(P, S, lang):
    a, n = [], []; G = 590
    a.append(f'<rect x="330" y="{G}" width="{W-330}" height="62" fill="{P.sh}"/><path d="M330 {G} H{W} M330 {G} V{G+62}" stroke="#fff" stroke-width="2.5" fill="none"/>')
    a.append('<clipPath id="sea"><rect x="0" y="560" width="326" height="120"/></clipPath>' + waves(0, 330, G + 6, clip='sea'))
    a.append(ship(52, G, P) + quay_crane(352, G, P))
    a.append(containers(520, G, P, 5, 3) + containers(660, G, P, 4, 2))
    a.append(truck(790, G, P))
    a += [shopfront(x, G, P) for x in (940, 1052, 1164)]
    a.append(birds([(250, 250, 1), (314, 224, 0.86), (210, 280, 0.72)]))
    cx0, sp = 790, 17.5
    n.append(T(520, 188, S['pays'], 18, 700))
    for row, (lab, val, cnt) in enumerate([(S['last'], S['v1'], 17), (S['this'], S['v2'], 22)]):
        y = 222 + row * 32
        n.append(T(520, y, lab, 14) + T(616, y + 1, val, 19, 700) + ''.join(coin(cx0 + i * sp, y - 6, P, i >= 17) for i in range(cnt)))
    y2 = 254
    n.append(f'<path d="M{cx0+17*sp-8:.1f} {y2+8} v7 H{cx0+21*sp+8:.1f} v-7" {A} stroke-width="2"/>' + T(cx0 + 21 * sp + 8, y2 + 36, S['more'], 15, 700, 'end') + T(520, y2 + 36, S['coin'], 13))
    for i, (x, (h, lines)) in enumerate(zip((48, 360, 700, 1000), S['cap'])):
        n.append(f'<circle cx="{x+11}" cy="684" r="11" fill="#fff"/>' + T(x + 11, 689, str(i + 1), 14, 700, 'middle', fill=P.bg) + T(x + 30, 690, h, 17, 700) + TL(x, 716, lines, 14))
    n += [f'<path d="M{x-16} 684 h14 M{x-8} 678 l7 6 l-7 6" {A} stroke-width="2"/>' for x in (336, 676, 976)]
    return ''.join(a), ''.join(n), (20, 300, 1240, 360)
