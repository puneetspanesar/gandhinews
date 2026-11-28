#!/usr/bin/env python3
"""Today's news agenda: what India's newsrooms are leading with, from Google News, grouped into stories and ranked by how many
outlets carry each one. Used at the start of every run to choose what to cover (owner, November 28, 2026).
Usage: python3 agenda.py gandhinews|financebharat [--content DIR] [--top 12]"""
import sys, re, html, json, glob, os, datetime, urllib.request, xml.etree.ElementTree as ET
FEEDS = {
 'gandhinews': ['https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en',
                'https://news.google.com/rss/topics/CAAqJQgKIh9DQkFTRVFvSUwyMHZNRE55YXpBU0JXVnVMVWRDS0FBUAE?hl=en-IN&gl=IN&ceid=IN:en',
                'https://news.google.com/rss/search?q=Supreme+Court+OR+Parliament+OR+%22Election+Commission%22+when:1d&hl=en-IN&gl=IN&ceid=IN:en'],
 'financebharat': ['https://news.google.com/rss/topics/CAAqJggKIiBDQkFTRWdvSUwyMHZNRGx6TVdZU0FtVnVHZ0pKVGlnQVAB?hl=en-IN&gl=IN&ceid=IN:en',
                   'https://news.google.com/rss/search?q=RBI+OR+SEBI+OR+Sensex+OR+%22finance+ministry%22+when:1d&hl=en-IN&gl=IN&ceid=IN:en',
                   'https://news.google.com/rss/search?q=India+economy+OR+GDP+OR+inflation+OR+IPO+when:1d&hl=en-IN&gl=IN&ceid=IN:en'],
}
# Never on the agenda for these sites (owner's rules): sport, entertainment, horoscopes, gadgets, viral items.
SKIP = re.compile(r'\b(cricket|ipl|t20|odi|hockey|football|match|chess|fide|gukesh|lottery|bumper|wordle|connections hints|bollywood|box office|film|movie|actor|actress|trailer|horoscope|rashifal|zodiac|iphone|smartphone|5g phone|launch price|bigg boss|wedding of|viral|photos:|in pics|live score)\b', re.I)
STOP = set('a an the of in on at to for from by with and or but is are was were be been as its it this that these those after before over under into amid says said say will would can could may might new news latest live updates update today day top india indian govt government centre centres over not no why how what who when which than more about also his her their they he she we you our up out off just still back first two three'.split())
GENERIC = set('court supreme high crore lakh killed commission minister ministry bill state states police case order orders report 2026 november december'.split())
def words(t):
    t = re.sub(r"[^a-z0-9ऀ-ॿ ]", " ", t.lower())
    return {w for w in t.split() if len(w) > 2 and w not in STOP}
def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    return urllib.request.urlopen(req, timeout=20).read()
def items(site):
    out = []
    for u in FEEDS[site]:
        try: root = ET.fromstring(fetch(u))
        except Exception as e: print(f'# feed failed: {u[:70]}... {e}', file=sys.stderr); continue
        for it in root.iter('item'):
            t = html.unescape(it.findtext('title') or ''); src = it.findtext('source') or ''
            t = re.sub(r'\s+-\s+[^-]+$', '', t).strip()
            pub = it.findtext('pubDate') or ''
            if SKIP.search(t): continue
            out.append({'t': t, 'src': src, 'pub': pub, 'w': words(t)})
            for d in re.findall(r'<a [^>]*>([^<]+)</a>', html.unescape(it.findtext('description') or '')):
                d = d.strip()
                if d and d != t and not SKIP.search(d): out.append({'t': d, 'src': '', 'pub': pub, 'w': words(d)})
    return out
def cluster(its):
    cl = []
    for it in its:
        best, bs = None, 0
        for c in cl:
            s = len((it['w'] & c['core']) - GENERIC)
            if s > bs: best, bs = c, s
        if best and bs >= 2:
            best['items'].append(it)
        else:
            cl.append({'items': [it], 'core': set(it['w'])})
    for c in cl:
        c['n'] = len({(i['src'] or i['t'][:25]) for i in c['items']})
        # the story's key words: those that appear in at least half of its headlines
        cnt = {}
        for i in c['items']:
            for w in i['w']: cnt[w] = cnt.get(w, 0) + 1
        ranked = sorted(cnt, key=lambda w: -cnt[w])
        c['key'] = [w for w in ranked if cnt[w] >= max(2, len(c['items']) / 2)][:6] or [w for w in ranked if cnt[w] >= 2][:6]
    return sorted(cl, key=lambda c: -c['n'])
def ours(content, days=3):
    """Our own pieces of the last few days: title words, to mark stories we already have."""
    rows = []
    since = (datetime.date.today() - datetime.timedelta(days=days)).isoformat()
    for f in glob.glob(os.path.join(content, '**', '*.md'), recursive=True):
        t = open(f, encoding='utf-8').read(4000)
        d = re.search(r'^(?:published|date):\s*["\']?(\d{4}-\d\d-\d\d)', t, re.M); ti = re.search(r'^title:\s*["\']?(.+?)["\']?\s*$', t, re.M)
        if d and ti and d.group(1) >= since: rows.append((ti.group(1), words(ti.group(1)) | words(os.path.basename(f).replace('-', ' '))))
    return rows
def main():
    site = sys.argv[1]; top = 12; content = None
    if '--top' in sys.argv: top = int(sys.argv[sys.argv.index('--top') + 1])
    if '--content' in sys.argv: content = sys.argv[sys.argv.index('--content') + 1]
    mine = ours(content) if content else []
    its = items(site); cl = cluster(its)
    freq = {}
    for i in its:
        for w in i['w'] - GENERIC: freq[w] = freq.get(w, 0) + 1
    big = [f'{w} ({n})' for w, n in sorted(freq.items(), key=lambda x: -x[1]) if n >= 4 and not w.isdigit()][:15]
    print('MOST REPEATED WORDS in today\'s headlines (a subject near the top of this line is the day\'s big story, even when it is split across several groups below):')
    print('   ' + ', '.join(big))
    print(f'TODAY\'S AGENDA ({site}), {datetime.datetime.now():%B %d, %Y %H:%M}: the stories most Indian outlets are carrying, biggest first.')
    k = 0
    for c in cl:
        if c['n'] < 2 and k >= 6: continue
        k += 1
        if k > top: break
        have = [t for t, w in mine if len(w & (set(c['key']) - GENERIC)) >= 2]
        print(f"\n{k}. [{c['n']} outlets] key words: {', '.join(c['key'])}")
        for i in c['items'][:3]: print(f"   - {i['t'][:140]}" + (f" ({i['src']})" if i['src'] else ''))
        print('   OURS: ' + ('; '.join(have[:2]) if have else 'nothing yet'))
main()
