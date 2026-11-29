# Explainer: FSSAI's testing scheme for packaged drinking water (in force from January 1, 2026). A bottling line with generic
# bottles (no brand); above it one year drawn to scale as 12 months, with a test tube for each test the scheme requires:
# microbial tests including coliform every month (12), metals and chemicals every three months (4), every parameter and
# pesticides every six months (2). On the right, what happens when a batch fails a microbial test: the batch is stopped and
# production restarts only after 5 consecutive clean batches. Bottles and tubes are schematic; all figures from the scheme.
from gnig import *
STR = {
 'en': dict(kicker='Explained · Bottled water', headline='Coliform test every month, every test twice a year',
            dek="FSSAI's scheme of testing, in force from January 1, 2026",
            source='FSSAI order RCD-15001/19/2025-Regulatory-FSSAI of December 17, 2025, scheme for packaged drinking water (FSSR 2.10.8)',
            year='One year of tests at one plant', year_t='Each tube is one test round, at an FSSAI-notified NABL lab',
            r1='Every month', r1t='Coliform and seven other microbial tests',
            r2='Every 3 months', r2t='Metals and chemicals',
            r3='Every 6 months', r3t='Every parameter, and pesticides',
            m='Month', fail='When a batch fails a microbial test', fail_t=['Stock is held back and rechecked;', 'production stops'],
            five='5 clean batches', five_t=['in a row before production', 'and dispatch restart'],
            line='The plant tests its own output; state food safety officers take samples from outside',
            bis='BIS mark no longer compulsory since October 17, 2024'),
 'hi': dict(kicker='समझिए · बोतलबंद पानी', headline='कोलीफ़ॉर्म जांच हर महीने, हर जांच साल में दो बार',
            dek='एफ़एसएसएआई की जांच योजना, 1 जनवरी 2026 से लागू',
            source='एफ़एसएसएआई आदेश RCD-15001/19/2025-Regulatory-FSSAI, 17 दिसंबर 2025, पैकेटबंद पेयजल की जांच योजना (FSSR 2.10.8)',
            year='एक प्लांट की एक साल की जांचें', year_t='हर ट्यूब एक दौर की जांच है, एफ़एसएसएआई से अधिसूचित एनएबीएल प्रयोगशाला में',
            r1='हर महीने', r1t='कोलीफ़ॉर्म और सात दूसरी सूक्ष्मजीव जांचें',
            r2='हर 3 महीने', r2t='धातुएं और रसायन',
            r3='हर 6 महीने', r3t='हर पैमाना, और कीटनाशक',
            m='महीना', fail='जब कोई बैच सूक्ष्मजीव जांच में फ़ेल हो', fail_t=['स्टॉक रोककर दोबारा जांचा जाता है;', 'उत्पादन रुकता है'],
            five='लगातार 5 साफ़ बैच', five_t=['उसके बाद ही उत्पादन और', 'आपूर्ति दोबारा शुरू'],
            line='प्लांट अपने उत्पादन की ख़ुद जांच करता है; राज्यों के खाद्य सुरक्षा अधिकारी बाहर से नमूने लेते हैं',
            bis='17 अक्टूबर 2024 से बीआईएस मार्क अनिवार्य नहीं'),
}
def bottle(x, y, P, h=118, w=44, mark=None):
    """A generic water bottle standing on y (its base). No brand."""
    nk = w * 0.36; cap = 12
    top = y - h
    body = (f'M{x-w/2} {y-6} q0 6 6 6 h{w-12} q6 0 6 -6 V{top+h*0.34} q0 -12 -{(w-nk)/2:.1f} -{h*0.18:.1f} V{top+cap} '
            f'h-{nk:.1f} V{top+h*0.16} q-{(w-nk)/2:.1f} {h*0.06:.1f} -{(w-nk)/2:.1f} {h*0.18:.1f} Z')
    s = f'<path d="{body}" fill="{P.sh}" stroke="#fff" stroke-width="2.2" stroke-linejoin="round"/>'
    s += f'<rect x="{x-nk/2-2:.1f}" y="{top}" width="{nk+4:.1f}" height="{cap}" fill="#fff"/>'
    ly = top + h * 0.48
    s += f'<rect x="{x-w/2:.1f}" y="{ly:.1f}" width="{w}" height="{h*0.24:.1f}" {A} stroke-width="1.6"/>'
    s += ''.join(f'<path d="M{x-w/2+3:.1f} {yy:.1f} h{w-6}" {A} stroke-width="1"/>' for yy in (y - h * 0.16, y - h * 0.09))
    if mark == 'x':
        s += f'<path d="M{x-w*0.75:.1f} {top+h*0.2:.1f} L{x+w*0.75:.1f} {y-h*0.1:.1f} M{x+w*0.75:.1f} {top+h*0.2:.1f} L{x-w*0.75:.1f} {y-h*0.1:.1f}" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
    if mark == 'ok':
        s += f'<path d="M{x-9} {ly+h*0.12:.1f} l6 7 l12 -14" {A} stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    return s
def tube(x, y, P, h=40, filled=True):
    """A test tube standing at x with its rim at y."""
    w = 13
    s = f'<path d="M{x-w/2} {y} V{y+h-w/2} a{w/2} {w/2} 0 0 0 {w} 0 V{y}" fill="none" stroke="#fff" stroke-width="2"/>'
    s += f'<path d="M{x-w/2-3} {y} h{w+6}" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>'
    if filled:
        s += f'<path d="M{x-w/2+2.5} {y+h*0.45:.1f} V{y+h-w/2} a{w/2-2.5} {w/2-2.5} 0 0 0 {w-5} 0 V{y+h*0.45:.1f} Z" fill="#fff"/>'
    return s
def draw(P, S, lang):
    a, n = [], []
    G = 650
    # the bottling line
    a.append(f'<rect x="48" y="{G}" width="1184" height="16" rx="8" fill="{P.sh}" stroke="#fff" stroke-width="2.2"/>')
    a.append(''.join(f'<circle cx="{x}" cy="{G+8}" r="4.5" {A} stroke-width="1.6"/>' for x in range(66, 1220, 38)))
    a.append(''.join(f'<path d="M{x} {G+16} v52" stroke="#fff" stroke-width="2.4"/>' for x in (90, 640, 1190)))
    # one year to scale: 12 months
    x0, x1 = 300, 770; mw = (x1 - x0) / 12
    rows = [(282, 'r1', range(12)), (362, 'r2', (2, 5, 8, 11)), (442, 'r3', (5, 11))]
    for ry, k, months in rows:
        a.append(f'<path d="M{x0} {ry+46} H{x1}" stroke="#fff" stroke-width="1.4"/>')
        for m in range(12):
            cx = x0 + mw * (m + 0.5)
            a.append(tube(cx, ry, P, filled=(m in months)) if m in months else f'<circle cx="{cx:.1f}" cy="{ry+40}" r="2" fill="#fff"/>')
        n.append(T(x0 - 18, ry + 20, S[k], 17, 700, 'end') + T(x0 - 18, ry + 40, S[k + 't'], 12.5, 400, 'end'))
    for m in range(12):
        cx = x0 + mw * (m + 0.5)
        n.append(T(cx, 516, str(m + 1), 12, 400, 'middle'))
    n.append(T((x0 + x1) / 2, 536, S['m'], 12, 400, 'middle'))
    # bottles on the line, under the year
    for i, x in enumerate(range(120, 780, 66)):
        a.append(bottle(x, G, P, h=92, w=36))
    # a batch fails: stopped, then five clean batches
    fx = 880
    a.append(bottle(fx, G, P, h=118, w=46, mark='x'))
    a.append(f'<path d="M{fx+44} {G-60} h40 M{fx+72} {G-70} l12 10 l-12 10" {A} stroke-width="2.4"/>')
    for i in range(5):
        a.append(bottle(980 + i * 52, G, P, h=100, w=38, mark='ok'))
    n.append(T(840, 292, S['fail'], 17, 700) + TL(840, 316, S['fail_t'], 13.5, lh=1.35))
    n.append(T(1232, 440, S['five'], 22, 700, 'end') + TL(1232, 464, S['five_t'], 13.5, 400, 'end', lh=1.35))
    # headings and footer notes
    n.append(T(48, 198, S['year'], 18, 700) + T(48, 220, S['year_t'], 14))
    n.append(T(48, 732, S['line'], 14) + T(48, 756, S['bis'], 14))
    return ''.join(a), ''.join(n), (60, 262, 1180, 400)
