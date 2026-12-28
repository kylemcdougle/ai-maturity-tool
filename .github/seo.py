"""Reads every page of g3c.io the way a search engine gets it and lists what to fix. See .github/workflows/pages.yml.
  python3 seo.py pages.txt > report.md"""
import collections, datetime, html, re, sys, time, urllib.request

SITE = 'https://g3c.io/'
SKIP = ('/games/', '/forum/')  # short on purpose


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'G3C page check (+https://g3c.io)'})
    for n in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode('utf-8', 'replace')
        except Exception as e:
            err = e
            time.sleep(4)
    return f'<!--failed {type(err).__name__}-->'


def one(pat, t):
    m = re.search(pat, t, re.S | re.I)
    return html.unescape(re.sub(r'\s+', ' ', m.group(1))).strip() if m else ''


def text(t):
    t = re.sub(r'<(script|style|svg|noscript)\b.*?</\1>', ' ', t, flags=re.S | re.I)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip()


def path(u):
    return '/' + u.replace(SITE, '').split('#')[0].split('?')[0]


def main(file):
    urls = [x.strip() for x in open(file) if x.strip()]
    rows, into = {}, collections.defaultdict(set)
    for u in urls:
        t = get(u)
        time.sleep(0.4)
        clean = re.sub(r'<(script|style)\b.*?</\1>', ' ', t, flags=re.S | re.I)  # scripts can hold the words </main>
        raw = re.search(r'<main\b.*</main>', clean, re.S | re.I)
        raw = raw.group(0) if raw else ''
        p = path(u)
        r = rows[p] = dict(
            title=one(r'<title[^>]*>(.*?)</title>', t),
            desc=one(r'<meta[^>]+name=["\']description["\'][^>]+content="([^"]*)"', t),
            h1=[text(x) for x in re.findall(r'<h1\b[^>]*>(.*?)</h1>', clean, re.S | re.I)],
            words=len(text(raw).split()),
            canon=one(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)', t),
            robots=one(r'<meta[^>]+name=["\']robots["\'][^>]+content=["\']([^"\']+)', t),
            pic=bool(re.search(r'property=["\']og:image["\']', t)),
            alt=len([x for x in re.findall(r'<img\b[^>]*>', raw) if not re.search(r'\balt=', x)]),
            red='#e23b2e' in t.lower(), fail='<!--failed' in t[:40], ld=sorted(set(re.findall(r'"@type":\s*"([A-Za-z]+)"', t))))
        for h in re.findall(r'<a\b[^>]+href=["\']([^"\']+)', raw):
            h = html.unescape(h)
            if h.startswith('/') and not h.startswith('//'):
                h = SITE + h[1:]
            if h.startswith(SITE) and path(h) != p:
                into[path(h)].add(p)
    titles = collections.Counter(r['title'] for r in rows.values())
    descs = collections.Counter(r['desc'] for r in rows.values() if r['desc'])
    todo = []
    for p, r in sorted(rows.items()):
        f = []
        if r['fail']:
            todo.append((p, ['the page could not be read']))
            continue
        if not r['title']: f.append('no title')
        elif len(r['title']) > 65: f.append(f'title is {len(r["title"])} characters')
        if titles[r['title']] > 1: f.append('same title as another page')
        if not r['desc']: f.append('no description')
        elif len(r['desc']) > 160: f.append(f'description is {len(r["desc"])} characters')
        elif len(r['desc']) < 60: f.append(f'description is only {len(r["desc"])} characters')
        if descs[r['desc']] > 1: f.append('same description as another page')
        if len(r['h1']) != 1: f.append(f'{len(r["h1"])} main headings')
        if r['canon'] and path(r['canon']) != p: f.append('canonical points to ' + r['canon'][:80])
        if 'noindex' in r['robots']: f.append('hidden from search')
        if not r['pic']: f.append('no share picture')
        if r['alt']: f.append(f'{r["alt"]} pictures without alt text')
        if r['words'] < 150 and not p.startswith(SKIP): f.append(f'only {r["words"]} words')
        if len(into[p]) < 2 and p != '/': f.append(f'{len(into[p])} pages link to it from their text')
        if r['red']: f.append('old red #e23b2e')
        if f: todo.append((p, f))
    c = lambda s: s.replace('|', '/').replace('`', "'")
    out = ['# Pages of g3c.io as a search engine reads them', '',
           f'Read {datetime.datetime.now(datetime.timezone.utc):%B %-d, %Y}. {len(rows)} pages. Menu and footer links are not counted as links in the text.', '',
           f'## To look at: {len(todo)}', ''] + [f'- `{p}`: {c("; ".join(f))}' for p, f in todo] + ['', '## All pages', '',
           '| Page | Title | Description | Words | Links in |', '|---|---|---|---|---|'] + [
           f'| `{p}` | {c(r["title"])} | {c(r["desc"])} | {r["words"]} | {len(into[p])} |' for p, r in sorted(rows.items())]
    print('\n'.join(out)[:90000])


if __name__ == '__main__':
    main(sys.argv[1]) if len(sys.argv) == 2 else sys.exit(__doc__)
