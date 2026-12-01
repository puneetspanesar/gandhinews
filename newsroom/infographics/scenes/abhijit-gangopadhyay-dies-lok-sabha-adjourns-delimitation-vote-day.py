# News: Abhijit Gangopadhyay, Tamluk MP, dies on the delimitation vote day. India locator, West Bengal drawn large with Tamluk
# and Kolkata marked (positions are schematic, placed by latitude and longitude fractions of the state's box), a Lok Sabha bench
# with one seat left empty (schematic: one bench, not the House), and a timeline to scale from May 2018 to December 2026.
from gnig import *
import datetime as dt
STR = {
 'en': dict(kicker='Lok Sabha', headline='Tamluk MP Abhijit Gangopadhyay dies on vote day', dek='From the Calcutta High Court to the Lok Sabha; the House adjourned for an hour',
            source="Prime Minister's Office (PIB), December 1, 2026; reports",
            india='India', wb='West Bengal', tamluk='Tamluk', kolkata='Kolkata', mapcap='Tamluk, his Lok Sabha seat',
            bench='A Lok Sabha bench', empty=['Tamluk: the seat', 'falls vacant'], vote=['Vote on the 132nd Amendment', 'Bill still set for 4 pm'],
            adj='House adjourned 11 am to noon in his memory',
            ev=[('May 2, 2018', ['Additional judge,', 'Calcutta High Court']), ('November 2021', ['Orders CBI probe into', 'school jobs recruitment']),
                ('March 5, 2024', ['Resigns from the bench;', 'joins BJP two days later']), ('December 1, 2026', ['Death announced;', 'aged 64'])]),
 'hi': dict(kicker='लोकसभा', headline='तामलुक सांसद अभिजीत गंगोपाध्याय का मतदान के दिन निधन', dek='कलकत्ता हाईकोर्ट से लोकसभा तक; सदन एक घंटे के लिए स्थगित',
            source='प्रधानमंत्री कार्यालय (पीआईबी), 1 दिसंबर 2026; रिपोर्टें',
            india='भारत', wb='पश्चिम बंगाल', tamluk='तामलुक', kolkata='कोलकाता', mapcap='तामलुक, उनकी लोकसभा सीट',
            bench='लोकसभा की एक बेंच', empty=['तामलुक: सीट', 'खाली हुई'], vote=['132वें संशोधन विधेयक पर', 'मतदान अब भी शाम 4 बजे'],
            adj='उनकी याद में सदन 11 से 12 बजे तक स्थगित',
            ev=[('2 मई 2018', ['कलकत्ता हाईकोर्ट में', 'अतिरिक्त जज']), ('नवंबर 2021', ['स्कूल भर्ती मामले में', 'सीबीआई जांच का आदेश']),
                ('5 मार्च 2024', ['जज पद से इस्तीफ़ा; दो दिन', 'बाद भाजपा में शामिल']), ('1 दिसंबर 2026', ['निधन की सूचना;', '64 वर्ष'])]),
}
def seat(x, y, P, empty=False):
    """A Lok Sabha bench seat seen from the front: back, cushion and arms."""
    if empty:
        st = 'fill="none" stroke="#fff" stroke-width="2.2" stroke-dasharray="5 4"'
    else:
        st = f'fill="{P.sh}" stroke="#fff" stroke-width="2.2"'
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="52" height="58" rx="9" {st}/>'
            f'<rect x="{x-4:.1f}" y="{y+50:.1f}" width="60" height="16" rx="5" {st}/>'
            f'<path d="M{x+6:.1f} {y+66:.1f} v14 M{x+46:.1f} {y+66:.1f} v14" stroke="#fff" stroke-width="2.2"/>')
def draw(P, S, lang):
    a, n = [], []
    loc, s0 = india_locator(52, 180, 150, marked=('wb',)); n.append(loc)
    n.append(T(52, 180 + 150 + 20, S['india'], 13, 700))
    mx, my, mh = 240, 186, 400
    shape, mw, at = state_shape('wb', mx, my, mh, P); a.append(shape)
    tx, ty = at(0.52, 0.86); kx, ky = at(0.62, 0.81)
    a.append(f'<circle cx="{kx:.1f}" cy="{ky:.1f}" r="5" fill="#fff"/>')
    n.append(f'<path d="M{kx+7:.1f} {ky-2:.1f} L{mx+mw+14:.1f} {ky-12:.1f}" {A} stroke-width="1.4" stroke-dasharray="3 4"/>' + T(mx + mw + 20, ky - 8, S['kolkata'], 14))
    a.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="7" fill="#fff"/><circle cx="{tx:.1f}" cy="{ty:.1f}" r="14" {A} stroke-width="2"/>')
    n.append(f'<path d="M{tx+10:.1f} {ty+10:.1f} L{mx+mw+14:.1f} {ty+62:.1f}" {A} stroke-width="1.6" stroke-dasharray="3 4"/>' + T(mx + mw + 20, ty + 68, S['mapcap'], 16, 700))
    a.append(T(mx + mw + 14, my + 50, S['wb'], 15, 700))
    # a bench of the House with one seat empty
    bx, by = 640, 300
    for i in range(8):
        a.append(seat(bx + i * 72, by, P, empty=(i == 5)))
    a.append(f'<path d="M{bx-14} {by+86} H{bx+7*72+66}" stroke="#fff" stroke-width="3"/>')
    a.append(f'<path d="M{bx-14} {by+86} v30 M{bx+7*72+66} {by+86} v30" stroke="#fff" stroke-width="2.2"/>')
    n.append(T(bx - 14, by - 22, S['bench'], 15, 700))
    ex = bx + 5 * 72 + 26
    n.append(TL(ex, by + 146, S['empty'], 15, 700, 'middle', 1.25))
    n.append(f'<path d="M{ex:.1f} {by+92} v28" stroke="#fff" stroke-width="1.6" stroke-dasharray="3 4"/>')
    n.append(TL(bx - 14, by + 146, S['vote'], 15, 400, 'start', 1.25))
    n.append(T(bx - 14, by + 216, S['adj'], 15, 700))
    # timeline to scale, May 2018 to December 2026
    ly = 650; t0, t1 = dt.date(2018, 5, 2), dt.date(2026, 12, 1); TX = lambda d: 48 + (d - t0).days / (t1 - t0).days * 1184
    dates = [t0, dt.date(2021, 11, 15), dt.date(2024, 3, 5), t1]; anc = ['start', 'start', 'start', 'end']
    n.append(timeline(48, 1232, ly, [(TX(d), S['ev'][i][0], S['ev'][i][1], anc[i]) for i, d in enumerate(dates)], lang))
    n += [f'<path d="M{TX(dt.date(yr, 1, 1)):.1f} {ly-5} v10" stroke="#fff" stroke-width="1.4"/>' for yr in range(2019, 2027)]
    return ''.join(a), ''.join(n), (222, 175, 1010, 445)
