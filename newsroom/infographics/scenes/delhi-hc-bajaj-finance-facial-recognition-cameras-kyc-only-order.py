# News: Delhi High Court order of November 27, 2026 (W.P.(C) 17468/2026) on facial recognition cameras in Bajaj lenders' stores.
# A schematic store: a ceiling camera with its field of view over the entrance, a visitor walking in (a generic figure, no face),
# a KYC desk (allowed); outside, the data line to group companies and other firms, crossed out (barred).
# A timeline to scale: privacy policy (November 2), representation (November 23), order (November 27), Division Bench (December 4).
# All buildings generic; no logos or brand names.
from gnig import *
import datetime as dt
STR = {
 'en': dict(kicker='Law: facial recognition', headline='Cameras for KYC, and nothing more',
            dek="What the Delhi High Court's order of November 27, 2026 allows Bajaj's three lenders to do, for the petitioner, for now",
            source='Delhi High Court order of November 27, 2026 in W.P.(C) 17468/2026',
            cam='Facial recognition camera', walk=['Everyone who walks in', 'is profiled, the petition says'],
            kyc='KYC: allowed', kyct=['Checking a customer\'s identity', 'is the only use the order permits'],
            other=['Any other use:', 'barred'], share=['Sharing with other firms:', 'barred'], grpx=['Group companies:', 'barred too'],
            grp='Group company', firm='Other firm', store='Lender\'s store',
            ev=[('November 2', ['Privacy policy']), ('November 23', ['Representation', 'to RBI too']), ('November 27', ['High Court', 'order']), ('December 4', ['Division', 'Bench'])]),
 'hi': dict(kicker='कानून: फ़ेशियल रिकग्निशन', headline='कैमरे केवाईसी के लिए, इससे ज़्यादा नहीं',
            dek='दिल्ली हाईकोर्ट के 27 नवंबर 2026 के आदेश के बाद बजाज की तीन कंपनियां क्या कर सकती हैं, अभी याचिकाकर्ता के मामले में',
            source='दिल्ली हाईकोर्ट का 27 नवंबर 2026 का आदेश, डब्ल्यू.पी.(सी) 17468/2026',
            cam='फ़ेशियल रिकग्निशन कैमरा', walk=['अंदर आने वाले हर व्यक्ति की', 'प्रोफ़ाइल, याचिका के मुताबिक़'],
            kyc='केवाईसी: इजाज़त', kyct=['ग्राहक की पहचान जांचना ही', 'आदेश में मंज़ूर इकलौता इस्तेमाल'],
            other=['कोई और इस्तेमाल:', 'रोक'], share=['दूसरी कंपनियों से साझा:', 'रोक'], grpx=['समूह की कंपनियों से:', 'रोक यहां भी'],
            grp='समूह की कंपनी', firm='दूसरी कंपनी', store='कर्जदाता का स्टोर',
            ev=[('2 नवंबर', ['निजता नीति']), ('23 नवंबर', ['आरबीआई को भी', 'प्रतिवेदन']), ('27 नवंबर', ['हाईकोर्ट', 'का आदेश']), ('4 दिसंबर', ['खंडपीठ'])]),
}
def person(x, y, P, s=1.0, stride=True):
    """A generic standing or walking figure, feet at (x, y); no face."""
    h = 150 * s
    o = f'<circle cx="{x:.1f}" cy="{y-h+14*s:.1f}" r="{14*s:.1f}" fill="#fff"/>'
    o += f'<path d="M{x-17*s:.1f} {y-h+34*s:.1f} h{34*s:.1f} l{6*s:.1f} {58*s:.1f} h{-46*s:.1f} z" fill="#fff"/>'
    if stride:
        o += f'<path d="M{x-6*s:.1f} {y-h+92*s:.1f} L{x-22*s:.1f} {y:.1f} M{x+6*s:.1f} {y-h+92*s:.1f} L{x+20*s:.1f} {y:.1f}" stroke="#fff" stroke-width="{9*s:.1f}" stroke-linecap="round"/>'
        o += f'<path d="M{x-15*s:.1f} {y-h+40*s:.1f} L{x-30*s:.1f} {y-h+86*s:.1f} M{x+15*s:.1f} {y-h+40*s:.1f} L{x+28*s:.1f} {y-h+84*s:.1f}" stroke="#fff" stroke-width="{7*s:.1f}" stroke-linecap="round"/>'
    return o
def camera(x, y, P):
    o = f'<path d="M{x} {y} v18" stroke="#fff" stroke-width="4"/>'
    o += f'<rect x="{x-34}" y="{y+18}" width="68" height="30" rx="6" fill="#fff"/>'
    o += f'<path d="M{x-24} {y+48} q24 34 48 0 z" fill="#fff"/><circle cx="{x}" cy="{y+56}" r="8" fill="{P.sh}"/><circle cx="{x}" cy="{y+56}" r="3" fill="#fff"/>'
    return o
def desk(x, y, P):
    o = f'<rect x="{x}" y="{y-70}" width="190" height="14" fill="#fff"/><rect x="{x+10}" y="{y-56}" width="10" height="56" fill="#fff"/><rect x="{x+170}" y="{y-56}" width="10" height="56" fill="#fff"/>'
    # monitor with an identity card
    o += f'<rect x="{x+70}" y="{y-160}" width="110" height="78" rx="4" fill="{P.sh}" stroke="#fff" stroke-width="2.6"/><path d="M{x+125} {y-82} v12" stroke="#fff" stroke-width="5"/>'
    o += f'<rect x="{x+86}" y="{y-146}" width="78" height="50" rx="4" fill="none" stroke="#fff" stroke-width="2"/><circle cx="{x+104}" cy="{y-126}" r="8" fill="#fff"/><path d="M{x+92} {y-104} q12 -14 24 0" fill="#fff"/>'
    o += ''.join(f'<path d="M{x+124} {y-132+k*12} h{32-k*6}" stroke="#fff" stroke-width="2.4"/>' for k in range(3))
    # tick on the screen corner
    o += f'<circle cx="{x+182}" cy="{y-160}" r="15" fill="#fff"/><path d="M{x+175} {y-160} l5 6 l10 -12" fill="none" stroke="{P.bg}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
    return o
def office(x, y, P, w=120, h=150):
    o = f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{P.sh}" stroke="#fff" stroke-width="2.6"/>'
    o += ''.join(f'<rect x="{x+14+i*36}" y="{y-h+16+j*30}" width="20" height="16" fill="#fff"/>' for i in range(3) for j in range(int((h-50)/30)))
    o += f'<rect x="{x+w/2-14:.1f}" y="{y-34}" width="28" height="34" fill="#fff"/>'
    return o
def draw(P, S, lang):
    a, n = [], []
    g = 560                                    # floor line
    # the store: wall, roof line, door
    a.append(f'<rect x="60" y="196" width="640" height="{g-196}" fill="none" stroke="#fff" stroke-width="2.6"/>')
    a.append(f'<path d="M40 {g} H1240" stroke="#fff" stroke-width="3"/>')
    a.append(f'<rect x="84" y="{g-200}" width="96" height="200" fill="{P.sh}" stroke="#fff" stroke-width="2.4"/>')
    # the camera and its field of view over the entrance
    cx, cy = 330, 196
    a.append(f'<path d="M{cx} {cy+60} L120 {g} M{cx} {cy+60} L360 {g}" {A} stroke-width="2" stroke-dasharray="8 8"/>')
    a.append(hatch(P, 'fov', 10, 2.4) + f'<path d="M{cx} {cy+60} L120 {g} H360 z" fill="url(#fov)" opacity="0.55"/>')
    a.append(camera(cx, cy, P))
    a.append(person(230, g, P, 1.0))
    # KYC desk with a seated customer
    a.append(desk(450, g, P))
    a.append(f'<rect x="402" y="{g-60}" width="40" height="10" fill="#fff"/><path d="M406 {g-50} v50 M438 {g-50} v50" stroke="#fff" stroke-width="5"/>')
    a.append(f'<circle cx="422" cy="{g-128}" r="14" fill="#fff"/><path d="M406 {g-110} h32 l4 52 h-40 z" fill="#fff"/>')
    # the data line out of the store to other buildings, crossed out
    a.append(f'<path d="M{cx+36} {cy+32} H780 Q800 {cy+32} 800 {cy+52} V290 H1110" {A} stroke-width="2.6" stroke-dasharray="10 8"/>')
    a.append(f'<path d="M800 290 V420 H960" {A} stroke-width="2.6" stroke-dasharray="10 8"/>')
    a.append(office(960, g, P, 116, 200))
    a.append(office(1110, g, P, 116, 330))
    # big cross over the data line
    for (xx, yy) in [(850, 290), (850, 420)]:
        a.append(f'<circle cx="{xx}" cy="{yy}" r="24" fill="{P.bg}" stroke="#fff" stroke-width="3"/><path d="M{xx-11} {yy-11} l22 22 M{xx+11} {yy-11} l-22 22" stroke="#fff" stroke-width="4" stroke-linecap="round"/>')
    # labels
    n.append(T(cx + 44, cy + 76, S['cam'], 16, 700))
    n.append(T(cx + 44, cy + 104, S['walk'][0], 14, 700) + T(cx + 44, cy + 122, S['walk'][1], 14))
    n.append(T(525, g - 182, S['kyc'], 18, 700, 'middle'))
    n.append(T(70, g + 34, S['store'], 15, 700))
    n.append(T(450, g + 34, S['kyct'][0], 14) + T(450, g + 52, S['kyct'][1], 14))
    n.append(T(1018, g - 214, S['grp'], 14, 700, 'middle') + T(1168, g - 344, S['firm'], 14, 700, 'middle'))
    n.append(T(880, 262, S['share'][0], 16, 700) + T(880, 280, S['share'][1], 16, 700))
    n.append(T(850, 462, S['grpx'][0], 16, 700, 'middle') + T(850, 482, S['grpx'][1], 16, 700, 'middle'))
    # timeline to scale
    ty = 640; t0, t1 = dt.date(2026, 10, 28), dt.date(2026, 12, 9); TX = lambda d: 120 + (d - t0).days / (t1 - t0).days * 1060
    d = [dt.date(2026, 11, 2), dt.date(2026, 11, 23), dt.date(2026, 11, 27), dt.date(2026, 12, 4)]
    anc = ['middle', 'end', 'start', 'middle']
    n.append(timeline(100, 1200, ty, [(TX(x), S['ev'][i][0], S['ev'][i][1], anc[i]) for i, x in enumerate(d)], lang))
    return ''.join(a), ''.join(n), (40, 186, 1210, 400)
