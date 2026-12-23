# News: Madras High Court (Madurai Bench) quashes ten Schedule I entries for Christian communities. India locator, Tamil Nadu drawn large
# (the positions of Madurai, Kanyakumari and Shencottah are placed by latitude and longitude within the state's box, so they are approximate),
# Schedule I drawn as a page with its ten challenged entries struck through (the page itself is schematic), and a timeline to scale from 1960 to 2026.
from gnig import *
import datetime as dt
STR = {
 'en': dict(kicker='Madras High Court', headline='Ten entries struck off Tamil Nadu\'s job quota list',
            dek='Backward Class reservation for several Christian communities, quashed on December 22, 2026',
            source='Madras High Court (Madurai Bench), WP(MD) No. 32363 of 2026, order of December 22, 2026',
            india='India', tn='Tamil Nadu', madurai='Madurai Bench', kk='Kanyakumari', sh='Shencottah', chennai='Chennai',
            page='Schedule I, 2016 Act', parta='Part A: Backward Classes', partc='Part C: Most Backward',
            ents=[('17', 'SC converts'), ('18', 'CSI'), ('66', 'Latin Catholics'), ('67', 'Latin Catholics'), ('78', 'Christian Nadars'), ('138', 'BC converts')],
            entc=[('20', 'Vannars'), ('31', 'Paravars'), ('32', 'Meenavars'), ('33', 'Mukkuvars')],
            big='10', bigt=['entries quashed:', '"without any', 'quantifiable data"'],
            kept=['Appointments already', 'made are not affected'],
            ev=[('1960', ['Kanyakumari Latin', 'Catholics, CSI added']), ('1975', ['SC converts, any', 'generation']), ('1983', ['Christian Nadars', 'added']),
                ('2016', ['Service Act', 'Schedule I']), ('Dec 22, 2026', ['High Court', 'quashes entries'])]),
 'hi': dict(kicker='मद्रास हाईकोर्ट', headline='तमिलनाडु की नौकरी आरक्षण सूची से दस प्रविष्टियां हटीं',
            dek='कई ईसाई समुदायों का पिछड़ा वर्ग आरक्षण 22 दिसंबर 2026 को रद्द',
            source='मद्रास हाईकोर्ट (मदुरै पीठ), रिट याचिका (एमडी) संख्या 32363/2026, 22 दिसंबर 2026 का आदेश',
            india='भारत', tn='तमिलनाडु', madurai='मदुरै पीठ', kk='कन्याकुमारी', sh='शेनकोट्टा', chennai='चेन्नई',
            page='अनुसूची I, 2016 अधिनियम', parta='भाग A: पिछड़ा वर्ग', partc='भाग C: अति पिछड़ा',
            ents=[('17', 'एससी धर्मांतरित'), ('18', 'सीएसआई'), ('66', 'लैटिन कैथोलिक'), ('67', 'लैटिन कैथोलिक'), ('78', 'ईसाई नाडार'), ('138', 'बीसी धर्मांतरित')],
            entc=[('20', 'वन्नार'), ('31', 'परवर'), ('32', 'मीनवर'), ('33', 'मुक्कुवर')],
            big='10', bigt=['प्रविष्टियां रद्द:', '"बिना किसी', 'मात्रात्मक आंकड़े के"'],
            kept=['पहले से की गई नियुक्तियों', 'पर असर नहीं'],
            ev=[('1960', ['कन्याकुमारी के लैटिन', 'कैथोलिक, सीएसआई जुड़े']), ('1975', ['एससी धर्मांतरित,', 'कोई भी पीढ़ी']), ('1983', ['ईसाई नाडार', 'जुड़े']),
                ('2016', ['सेवा अधिनियम', 'अनुसूची I']), ('22 दिसंबर 2026', ['हाईकोर्ट ने', 'प्रविष्टियां रद्द कीं'])]),
}
def draw(P, S, lang):
    a, n = [], []
    loc, s0 = india_locator(52, 180, 150, marked=('tn',)); a.append(loc)
    a.append(T(52, 180 + 150 + 20, S['india'], 13, 700))
    x0, y0, x1, y1 = path_bbox(india_paths()['tn'])
    mx, my, mh = 236, 184, 420
    shape, mw, at = state_shape('tn', mx, my, mh, P); a.append(shape)
    lx, ly = 52 + (x0 + x1) / 2 * s0, 180 + (y0 + y1) / 2 * s0
    a.append(f'<path d="M{lx+5:.1f} {ly:.1f} L{mx+mw*0.12:.1f} {my+mh*0.36:.1f}" {A} stroke-width="1.6" stroke-dasharray="3 4"/><circle cx="{lx:.1f}" cy="{ly:.1f}" r="7" {A} stroke-width="1.6"/>')
    # places, approximate (lat/long within the state's box)
    def pt(lon, lat): return at((lon - 76.23) / 4.12, (13.56 - lat) / 5.48)
    mdx, mdy = pt(78.12, 9.93); kx, ky = pt(77.54, 8.2); sx, sy = pt(77.25, 8.97); cx_, cy_ = pt(80.2, 13.05)
    a.append(f'<circle cx="{mdx:.1f}" cy="{mdy:.1f}" r="6" fill="#fff"/><circle cx="{mdx:.1f}" cy="{mdy:.1f}" r="12" {A} stroke-width="1.8"/>')
    a.append(f'<circle cx="{kx:.1f}" cy="{ky:.1f}" r="4.5" fill="#fff"/><circle cx="{sx:.1f}" cy="{sy:.1f}" r="4.5" fill="#fff"/><circle cx="{cx_:.1f}" cy="{cy_:.1f}" r="4.5" fill="#fff"/>')
    n.append(T(mdx + 18, mdy + 5, S['madurai'], 15, 700))
    n.append(T(kx + 10, ky + 18, S['kk'], 13))
    n.append(T(sx - 10, sy - 8, S['sh'], 13, 400, 'end'))
    n.append(T(cx_ - 10, cy_ + 4, S['chennai'], 13, 400, 'end'))
    n.append(T(mx + mw * 0.50, my + mh * 0.44, S['tn'], 17, 700, 'middle'))
    # Schedule I as a page, the ten entries struck through
    px, py, pw, ph = 640, 188, 300, 420
    a.append(f'<path d="M{px} {py} H{px+pw-30} L{px+pw} {py+30} V{py+ph} H{px} Z" fill="{P.sh}" stroke="#fff" stroke-width="2.5"/><path d="M{px+pw-30} {py} V{py+30} H{px+pw}" {A} stroke-width="2"/>')
    a.append(T(px + 20, py + 36, S['page'], 17, 700))
    y = py + 74; a.append(T(px + 20, y, S['parta'], 14, 700)); y += 26
    def row(num, lab, y):
        s = T(px + 24, y, num, 14, 700) + T(px + 70, y, lab, 14)
        s += f'<path d="M{px+18} {y-5} H{px+60}" stroke="#fff" stroke-width="2.4"/>'
        cx0 = px + pw - 40
        s += f'<path d="M{cx0-7} {y-12} l14 14 M{cx0+7} {y-12} l-14 14" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>'
        return s
    for num, lab in S['ents']:
        a.append(row(num, lab, y)); y += 28
    y += 10; a.append(T(px + 20, y, S['partc'], 14, 700)); y += 26
    for num, lab in S['entc']:
        a.append(row(num, lab, y)); y += 28
    # the figure
    a.append(T(992, 300, S['big'], 96, 700))
    n.append(TL(992, 340, S['bigt'], 17, 700, 'start', 1.3))
    n.append(TL(992, 470, S['kept'], 15, 400, 'start', 1.3))
    a.append(f'<path d="M992 440 H1220" stroke="#fff" stroke-width="1.6" stroke-dasharray="3 4"/>')
    # timeline to scale, 1960 to 2026
    ty = 680; t0, t1 = dt.date(1960, 1, 1), dt.date(2026, 12, 31); TX = lambda d: 60 + (d - t0).days / (t1 - t0).days * 1160
    dates = [dt.date(1960, 6, 28), dt.date(1975, 9, 16), dt.date(1983, 8, 5), dt.date(2016, 1, 1), dt.date(2026, 12, 22)]
    anc = ['start', 'start', 'start', 'end', 'end']
    n.append(timeline(60, 1220, ty, [(TX(d), S['ev'][i][0], S['ev'][i][1], anc[i]) for i, d in enumerate(dates)], lang))
    n += [f'<path d="M{TX(dt.date(yr, 1, 1)):.1f} {ty-5} v10" stroke="#fff" stroke-width="1.4"/>' for yr in range(1970, 2030, 10)]
    return ''.join(a), ''.join(n), (210, 150, 1020, 574)
