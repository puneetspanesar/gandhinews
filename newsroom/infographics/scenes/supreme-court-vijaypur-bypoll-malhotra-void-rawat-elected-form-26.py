# News: Supreme Court upholds voiding of the Vijaypur by-poll. India locator, Madhya Pradesh drawn large with Vijaypur's
# position in Sheopur district marked (the dot is placed schematically in the state's north-west), the Form 26 answer drawn
# as a sheet, the two vote totals as bars to scale (one block = 10,000 votes), and a timeline to scale.
from gnig import *
import datetime as dt
STR = {
 'en': dict(kicker='Elections · Supreme Court', headline="Vijaypur's seat goes to the runner-up",
            dek="The court found the winner's affidavit false on two cases and gave the seat to the candidate he beat",
            source='Supreme Court of India, Mukesh Malhotra v. Ramniwas Rawat, December 9, 2026; Madhya Pradesh High Court, March 9, 2026',
            india='India', mp='Madhya Pradesh', vij=['Vijaypur,', 'Sheopur district'],
            form='Form 26, paragraph 5', case1='Pending case, 2022', case2='Pending case, 2023', q='Charge framed?', no='No',
            truth=['Charges had been framed', 'in both cases'],
            mal=['Mukesh Malhotra', '(Congress)'], raw=['Ramniwas Rawat', '(BJP)'], v1='1,00,469 votes', v2='93,105 votes',
            excl='excluded: won by corrupt practice', elect='declared elected', scale='one block = 10,000 votes',
            ev=[('Nov 23, 2024', ['Malhotra declared', 'elected']), ('Mar 9, 2026', ['High Court voids', 'the election']),
                ('Dec 9, 2026', ['Supreme Court', 'confirms Rawat'])]),
 'hi': dict(kicker='चुनाव · सुप्रीम कोर्ट', headline='विजयपुर की सीट दूसरे नंबर वाले को',
            dek='कोर्ट ने विजेता का हलफ़नामा दो मामलों में झूठा पाया और सीट उस उम्मीदवार को दी जिसे वे हराए थे',
            source='सुप्रीम कोर्ट, मुकेश मल्होत्रा बनाम रामनिवास रावत, 9 दिसंबर 2026; मध्य प्रदेश हाई कोर्ट, 9 मार्च 2026',
            india='भारत', mp='मध्य प्रदेश', vij=['विजयपुर,', 'श्योपुर ज़िला'],
            form='फ़ॉर्म 26, पैराग्राफ़ 5', case1='लंबित मामला, 2022', case2='लंबित मामला, 2023', q='आरोप तय?', no='नहीं',
            truth=['दोनों मामलों में', 'आरोप तय हो चुके थे'],
            mal=['मुकेश मल्होत्रा', '(कांग्रेस)'], raw=['रामनिवास रावत', '(भाजपा)'], v1='1,00,469 वोट', v2='93,105 वोट',
            excl='बाहर: भ्रष्ट आचरण से मिले', elect='निर्वाचित घोषित', scale='एक खाना = 10,000 वोट',
            ev=[('23 नवंबर 2024', ['मल्होत्रा निर्वाचित', 'घोषित']), ('9 मार्च 2026', ['हाई कोर्ट ने', 'चुनाव रद्द किया']),
                ('9 दिसंबर 2026', ['सुप्रीम कोर्ट ने', 'रावत को माना'])]),
}

def sheet(x, y, S, P):
    w, h = 290, 330
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{P.sh}" stroke="#fff" stroke-width="2.4"/>'
    s += f'<path d="M{x+w-34} {y} l34 34 h-34 z" fill="{P.bg}" stroke="#fff" stroke-width="2"/>'
    s += T(x + 20, y + 40, S['form'], 17, 700)
    s += ''.join(f'<path d="M{x+20} {y+62+k*10} h{170 - (k%2)*50}" stroke="#fff" stroke-width="1.4"/>' for k in range(3))
    ty = y + 112
    s += f'<rect x="{x+20}" y="{ty}" width="{w-40}" height="120" {A} stroke-width="1.8"/><path d="M{x+20} {ty+40} h{w-40} M{x+20} {ty+80} h{w-40} M{x+150} {ty} v120" {A} stroke-width="1.6"/>'
    s += T(x + 210, ty + 26, S["q"], 13, 700, "middle")
    for i, c in enumerate([S['case1'], S['case2']]):
        yy = ty + 40 + i * 40
        s += T(x + 30, yy + 25, c, 13) + T(x + 205, yy + 26, S['no'], 17, 700, 'middle')
        s += f'<path d="M{x+178} {yy+10} l54 20 M{x+178} {yy+30} l54 -20" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>'
    s += TL(x + 20, y + h - 52, S['truth'], 16, 700, lh=1.3)
    return s

def draw(P, S, lang):
    a, n = [], []
    loc, s0 = india_locator(48, 180, 150, marked=('mp',)); a.append(loc)
    n.append(T(48, 180 + 150 + 20, S['india'], 13, 700))
    my, mh = 250, 250
    shape, mw, at = state_shape('mp', 196, my, mh, P); a.append(shape)
    vx, vy = at(0.36, 0.33)
    a.append(f'<circle cx="{vx:.1f}" cy="{vy:.1f}" r="7" fill="#fff"/><circle cx="{vx:.1f}" cy="{vy:.1f}" r="14" {A} stroke-width="2"/>')
    n.append(f'<path d="M{vx-6:.1f} {vy-13:.1f} L{230:.1f} {222:.1f}" {A} stroke-width="1.6" stroke-dasharray="3 4"/>')
    n.append(TL(196, 200, S['vij'], 15, 700, lh=1.25))
    n.append(T(196 + mw / 2, my + mh + 28, S['mp'], 16, 700, 'middle'))
    sx = 196 + mw + 28
    a.append(sheet(sx, 186, S, P))
    bx = sx + 290 + 36; unit = 10000; bw = 20; gap = 3; bh = 44
    def bar(y0, votes, filled):
        k = votes / unit; full_n = int(k); out = ''
        for i in range(full_n):
            out += f'<rect x="{bx + i*(bw+gap):.1f}" y="{y0}" width="{bw}" height="{bh}" fill="{"#fff" if filled else "none"}" stroke="#fff" stroke-width="2"/>'
        frac = k - full_n
        if frac > 0.01:
            out += f'<rect x="{bx + full_n*(bw+gap):.1f}" y="{y0}" width="{bw*frac:.1f}" height="{bh}" fill="{"#fff" if filled else "none"}" stroke="#fff" stroke-width="2"/>'
        return out, bx + k * (bw + gap)
    y1 = 240; b1, e1 = bar(y1, 100469, False); a.append(b1)
    a.append(f'<path d="M{bx-8} {y1+bh/2} H{e1+8:.1f}" stroke="#fff" stroke-width="3"/>')
    n.append(TL(bx, y1 - 32, S['mal'], 15, 700, lh=1.2) + T(bx, y1 + bh + 26, S['v1'], 15, 700) + T(bx, y1 + bh + 46, S['excl'], 14))
    y2 = 410; b2, e2 = bar(y2, 93105, True); a.append(b2)
    n.append(TL(bx, y2 - 32, S['raw'], 15, 700, lh=1.2) + T(bx, y2 + bh + 26, S['v2'], 15, 700) + T(bx, y2 + bh + 46, S['elect'], 14))
    n.append(T(bx, 540, S['scale'], 13))
    ty = 640; t0, t1 = dt.date(2024, 11, 1), dt.date(2027, 1, 15); TX = lambda d: 60 + (d - t0).days / (t1 - t0).days * 1160
    ds = [dt.date(2024, 11, 23), dt.date(2026, 3, 9), dt.date(2026, 12, 9)]; anc = ['start', 'middle', 'end']
    n.append(timeline(60, 1220, ty, [(TX(d), S['ev'][i][0], S['ev'][i][1], anc[i]) for i, d in enumerate(ds)], lang))
    n += [f'<path d="M{TX(dt.date(yr, 1, 1)):.1f} {ty-6} v12" stroke="#fff" stroke-width="1.4"/>' + T(TX(dt.date(yr, 1, 1)), ty - 14, str(yr), 12, 400, 'middle') for yr in (2025, 2026)]
    return ''.join(a), ''.join(n), (40, 180, 1200, 340)
