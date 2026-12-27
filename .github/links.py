"""Helper for the weekly link check of g3c.io. See .github/workflows/links.yml.
  python3 links.py pages                 print every page address in the sitemap
  python3 links.py report out.json N     turn lychee's results for N pages into a short report"""
import datetime, json, re, sys, urllib.request

SITE = 'https://g3c.io/'
MAX = 60000  # characters


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'G3C link check (+https://g3c.io)'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode('utf-8', 'replace')


def pages():
    todo, seen, out = [SITE + 'sitemap.xml'], set(), []
    while todo and len(seen) < 30:
        url = todo.pop()
        if url in seen:
            continue
        seen.add(url)
        text = get(url)
        locs = [x.strip() for x in re.findall(r'<loc>\s*([^<]+?)\s*</loc>', text)]
        locs = [x for x in locs if x.startswith(SITE)]
        if '<sitemapindex' in text:
            todo += [x for x in locs if 'image' not in x and 'video' not in x and 'news' not in x]
        else:
            out += locs
    out = sorted(set(out))
    if len(out) < 10:
        sys.exit(f'Only {len(out)} pages in the sitemap. Something is wrong, so nothing was checked.')
    print('\n'.join(out))


def report(path, n):
    d = json.load(open(path))
    broken, unsure = {}, {}
    for part in ('error_map', 'timeout_map'):
        for page, items in (d.get(part) or {}).items():
            for i in items:
                s = i.get('status') or {}
                code = s.get('code')
                why = str(code) if code else ' '.join(str(s.get('details') or s.get('text') or 'no answer').split())[:90]
                # Only "not found" and "gone" prove a dead link. Many government sites turn scripts away.
                box = broken if code in (404, 410) else unsure
                e = box.setdefault(i['url'], [why, set()])
                if 'cached' in e[0]:
                    e[0] = why
                e[1].add(page.replace(SITE, '/'))
    if not d.get('total'):
        sys.exit('No links were found, so this run proves nothing.')
    clean = lambda t: t.replace('|', '%7C').replace('`', '%60').replace('\n', ' ')[:300]

    def table(box):
        rows = []
        for url, (why, on) in sorted(box.items()):
            on = sorted(on)
            where = 'every page (menu or footer)' if len(on) > 0.8 * n else ', '.join(on[:4]) + (f' and {len(on) - 4} more' if len(on) > 4 else '')
            rows.append(f'| `{clean(url)}` | {clean(why)} | {clean(where)} |')
        return '| Link | Answer | Found on |\n|---|---|---|\n' + '\n'.join(rows)

    out = [f'# Links on g3c.io', '',
           f'Checked {datetime.datetime.now(datetime.timezone.utc):%B %-d, %Y} by the weekly link check. {n} pages, {d.get("unique", d["total"])} different links.', '',
           f'## Broken: {len(broken)}', '', table(broken) if broken else 'None.', '',
           f'## Could not tell: {len(unsure)}', '',
           'The site refused a script, was slow, or had an error of its own. Open these by hand before changing anything.', '',
           table(unsure) if unsure else 'None.', '']
    print('\n'.join(out)[:MAX])


if __name__ == '__main__':
    if sys.argv[1:2] == ['pages']:
        pages()
    elif sys.argv[1:2] == ['report'] and len(sys.argv) == 4:
        report(sys.argv[2], int(sys.argv[3]))
    else:
        sys.exit(__doc__)
