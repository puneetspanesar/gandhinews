# News: explosion at Chinakuri No. 3 Colliery, Kulti, near Asansol, December 13, 2026. A cross-section of an underground mine:
# the headframe over the shaft, the ventilation fan house, the 6th and 13th levels and the lower workings. The depth, the
# number of galleries and the layout are schematic (no plan of the mine is public); the level numbers, the fan restoration time,
# the toll, the flooding and the divers come from the story's December 20 update. The small helmeted figures stand for workers in general and are
# not a count. The India locator marks West Bengal.
from gnig import *
STR = {
 'en': dict(kicker='Chinakuri No. 3 Colliery: blast December 13, position as of December 20, 2026', headline='Toll reaches 42 in a flooded mine', dek='Gas, damaged ventilation and water have slowed the rescue near Asansol',
            source='Ministry of Coal, December 14, 2026; Eastern Coalfields bulletin; District Magistrate, Paschim Bardhaman; toll: Chief Minister of West Bengal as reported, December 19 and 20',
            india='West Bengal', place=['Kulti, near Asansol,', 'Paschim Bardhaman'], surface='Surface', head='Headframe over the shaft',
            fan=['Main ventilation fan:', 'damaged by the blast'], l6='Upper workings', l13='Middle workings',
            resc=['Rescue teams, joined by', 'Army divers'], gas=['Toxic gas and damaged', 'ventilation held rescuers back'],
            below='Lower workings, flooded', est='42', estl='dead by December 20: 34 brought out, 8 located', blast=['Explosion at about 7 pm,', 'second shift, December 13'],
            schem='Cross-section is schematic, not to scale'),
 'hi': dict(kicker='चिनाकुरी नंबर 3 कोलियरी: धमाका 13 दिसंबर, स्थिति 20 दिसंबर 2026 तक', headline='पानी भरी खदान में मृतकों की संख्या 42', dek='आसनसोल के पास गैस, खराब वेंटिलेशन और पानी ने बचाव धीमा किया',
            source='कोयला मंत्रालय, 14 दिसंबर 2026; ईस्टर्न कोलफील्ड्स बुलेटिन; ज़िलाधिकारी, पश्चिम बर्धमान; मृतकों की संख्या: पश्चिम बंगाल के मुख्यमंत्री, रिपोर्टों के अनुसार, 19 और 20 दिसंबर',
            india='पश्चिम बंगाल', place=['कुल्टी, आसनसोल के पास,', 'पश्चिम बर्धमान'], surface='सतह', head='शाफ़्ट के ऊपर हेडफ़्रेम',
            fan=['मुख्य वेंटिलेशन पंखा:', 'धमाके से क्षतिग्रस्त'], l6='ऊपरी हिस्से', l13='बीच के हिस्से',
            resc=['बचाव दल, साथ में', 'सेना के गोताखोर'], gas=['ज़हरीली गैस और ख़राब', 'वेंटिलेशन ने बचाव रोका'],
            below='निचले हिस्से, पानी भरा', est='42', estl='मौतें, 20 दिसंबर तक: 34 शव निकाले गए, 8 मिले', blast=['करीब शाम 7 बजे विस्फोट,', 'दूसरी पाली, 13 दिसंबर'],
            schem='क्रॉस-सेक्शन सांकेतिक है, पैमाने पर नहीं'),
}
def headframe(x, y, P, h=96):
    """A winding tower: two legs, a back stay, the sheave wheel on top and the rope down the shaft."""
    top = y - h
    s = f'<path d="M{x-34} {y} L{x-6} {top} M{x+34} {y} L{x+6} {top} M{x+6} {top} L{x+92} {y}" {A} stroke-width="3"/>'
    for k in range(1, 5):
        yy = y - k * h / 5; dx = 34 - 28 * k / 5
        s += f'<path d="M{x-dx:.1f} {yy:.1f} H{x+dx:.1f}" {A} stroke-width="2"/>'
    s += f'<rect x="{x-14}" y="{top-8}" width="28" height="10" fill="{P.sh}" stroke="#fff" stroke-width="2.2"/>'
    s += f'<circle cx="{x}" cy="{top-20}" r="18" fill="none" stroke="#fff" stroke-width="2.6"/><circle cx="{x}" cy="{top-20}" r="3" fill="#fff"/>'
    s += ''.join(f'<path d="M{x} {top-20} l{18*math.cos(a):.1f} {18*math.sin(a):.1f}" stroke="#fff" stroke-width="1.4"/>' for a in [k * math.pi / 3 for k in range(6)])
    return s
def fanhouse(x, y, P):
    s = f'<rect x="{x}" y="{y-58}" width="96" height="58" fill="{P.sh}" stroke="#fff" stroke-width="2.6"/>'
    s += f'<path d="M{x+96} {y-40} h44 v40" {A} stroke-width="2.6"/>'
    s += f'<circle cx="{x+40}" cy="{y-29}" r="20" fill="none" stroke="#fff" stroke-width="2.4"/>'
    s += ''.join(f'<path d="M{x+40} {y-29} q{12*math.cos(a):.1f} {12*math.sin(a):.1f} {18*math.cos(a+0.5):.1f} {18*math.sin(a+0.5):.1f}" {A} stroke-width="2"/>' for a in [k * math.pi / 2 for k in range(4)])
    return s
def miner(x, y):
    """A small figure in a helmet with a cap lamp: generic, no face."""
    return (f'<circle cx="{x}" cy="{y-26}" r="5" fill="none" stroke="#fff" stroke-width="1.8"/>'
            f'<path d="M{x-7} {y-28} q7 -9 14 0 Z" fill="#fff"/><circle cx="{x+7}" cy="{y-28}" r="1.8" fill="#fff"/>'
            f'<path d="M{x} {y-21} v12 M{x} {y-9} l-5 9 M{x} {y-9} l5 9 M{x} {y-17} l-6 6 M{x} {y-17} l6 6" {A} stroke-width="1.8"/>')
def draw(P, S, lang):
    a, n = [], []
    # locator
    loc, s0 = india_locator(48, 186, 150, marked=('wb',)); a.append(loc)
    n.append(T(48, 186 + 150 + 22, S['india'], 14, 700) + TL(48, 186 + 150 + 42, S['place'], 13, 400))
    # ground and surface
    gy = 300; sx0, sx1 = 250, 1240
    a.append(f'<rect x="{sx0}" y="{gy}" width="{sx1-sx0}" height="{780-gy}" fill="{P.sh}"/>')
    a.append(f'<path d="M{sx0} {gy} H{sx1}" stroke="#fff" stroke-width="2.6"/>')
    n.append(T(sx1, gy - 8, S['surface'], 13, 400, 'end'))
    shx = 420
    a.append(headframe(shx, gy, P))
    n.append(TL(shx - 48, gy - 70, [S['head']], 13, 700, 'end'))
    fx = 600; a.append(fanhouse(fx, gy, P))
    n.append(TL(fx + 160, gy - 40, S['fan'], 13, 400))
    # shaft
    a.append(f'<path d="M{shx-12} {gy} V722 M{shx+12} {gy} V722 M{shx-12} 722 H{shx+12}" stroke="#fff" stroke-width="2.4"/>')
    a.append(f'<path d="M{shx} {gy} V700" stroke="#fff" stroke-width="1.2" stroke-dasharray="4 4"/>')
    L6, L13, LOW = 410, 530, 700
    # air shaft up to the fan
    a.append(f'<path d="M{fx+130} {gy} V{L6-11} M{fx+146} {gy} V{L6-11}" stroke="#fff" stroke-width="2"/>')
    # galleries: level 6, level 13, lower workings
    def gallery(y, x1, h=22, dash=False):
        st = ' stroke-dasharray="7 5"' if dash else ''
        return f'<path d="M{shx+12} {y-h/2} H{x1} M{shx+12} {y+h/2} H{x1} M{x1} {y-h/2} V{y+h/2}" stroke="#fff" stroke-width="2.2"{st}/>' \
               f'<rect x="{shx+13}" y="{y-h/2+1.2}" width="{x1-shx-14}" height="{h-2.4}" fill="{P.bg}"/>'
    a.append(gallery(L6, 1000)); a.append(gallery(L13, 1120, 42)); a.append(gallery(LOW, 1200, 44))
    n.append(T(shx - 22, L6 + 5, S['l6'], 14, 700, 'end')); n.append(T(shx - 22, L13 + 5, S['l13'], 14, 700, 'end'))
    n.append(T(shx - 22, LOW + 5, S['below'], 14, 700, 'end'))
    # rescuers at level 13 (arrow pointing down the gallery's end)
    a.append(miner(520, L13 + 18) + miner(546, L13 + 18))
    n.append(TL(580, L13 - 44, S['resc'], 13, 700))
    a.append(f'<path d="M570 {L13+4} H700" stroke="#fff" stroke-width="2" stroke-dasharray="2 6"/><path d="M700 {L13-2} l10 6 l-10 6" {A} stroke-width="2"/>')
    # gas between level 13 and the lower workings
    a.append(hatch(P, 'gz', 10, 2.6))
    a.append(f'<path d="M{shx+40} {L13+24} C 560 {L13+90}, 760 {L13+70}, 900 {L13+100} S 1150 {L13+80}, 1200 {L13+100} V{LOW-26} H{shx+40} Z" fill="url(#gz)" opacity="0.7"/>')
    n.append(TL(880, L13 + 42, S['gas'], 13, 700))
    # water filling the lower workings
    a.append(''.join(f'<path d="M{shx+16} {LOW-8+k*10} ' + ' '.join(f'q 12 -6 24 0 t 24 0' for _ in range(15)) + '" fill="none" stroke="#fff" stroke-width="1.6" opacity="0.85"/>' for k in range(3)))
    # blast mark
    bx, by = 1120, LOW + 40
    a.append(''.join(f'<path d="M{bx+7*math.cos(t):.1f} {by-40+7*math.sin(t):.1f} L{bx+17*math.cos(t):.1f} {by-40+17*math.sin(t):.1f}" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>' for t in [k * math.pi / 4 for k in range(8)]))
    # the estimate
    n.append(T2(560, 762, S['est'], S['estl'], 26, 15))
    n.append(TL(1200, LOW + 42, S['blast'], 13, 400, 'end'))
    n.append(T(1240, 318, S['schem'], 12, 400, 'end'))
    return ''.join(a), ''.join(n), (240, 160, 1010, 620)
