"""Weekly list of state bills on permits and licensing, from Open States (https://openstates.org).
Needs a free key in the environment variable OPENSTATES_API_KEY. See .github/workflows/bills.yml.
  python3 bills.py [DAYS]     bills with an action in the last DAYS days (9 if left out)
The list is a lead, not proof. Read the signed act or the state's own page before using a fact."""
import datetime, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

HOST = 'https://v3.openstates.org'
TEST = os.environ.get('OPENSTATES_TEST_BASE', '')
if re.match(r'http://localhost:\d+$', TEST):  # only for tests on the same machine
    HOST = TEST
PAUSE = 0 if HOST == TEST else 6.6  # free keys allow 10 requests a minute
MOST = 200     # requests in one run. Free keys allow 250 a day
PAGES = 3      # pages of 20 bills for each state

STATES = ('Alabama,Alaska,Arizona,Arkansas,California,Colorado,Connecticut,Delaware,District of Columbia,Florida,Georgia,Hawaii,'
          'Idaho,Illinois,Indiana,Iowa,Kansas,Kentucky,Louisiana,Maine,Maryland,Massachusetts,Michigan,Minnesota,Mississippi,'
          'Missouri,Montana,Nebraska,Nevada,New Hampshire,New Jersey,New Mexico,New York,North Carolina,North Dakota,Ohio,Oklahoma,'
          'Oregon,Pennsylvania,Rhode Island,South Carolina,South Dakota,Tennessee,Texas,Utah,Vermont,Virginia,Washington,'
          'West Virginia,Wisconsin,Wyoming').split(',')

FIND = ' OR '.join(f'"{x}"' for x in (
    'building permit', 'construction permit', 'development permit', 'permit application', 'permit review', 'plan review',
    'building inspection', 'building official', 'third-party inspection', 'deemed approved', 'occupational license',
    'occupational licensing', 'professional license', 'professional licensing', 'licensing board', 'business license'))

PERMIT = re.compile(r'(building|construction|development|land[- ]use|zoning|housing|residential|local|state agency) (code )?permit'
                    r'|permitting|permit(s)? (application|approval|review|process|deadline|fee|timeline|streamlin)|plan review'
                    r'|building (code|inspect|official|department)|deemed approved|third[- ]party (inspect|review|plan)|shot clock', re.I)
LICENSE = re.compile(r'(occupational|professional|business|trade|contractor)s?\W{0,3}(and \w+ )?licens|licens(ing|ure) (board|agency|compact|requirement|reform)'
                     r'|licens\w* .{0,40}(reciprocity|universal|renewal|application|portab)|boards? and commissions', re.I)
NOISE = re.compile(r"driver'?s? licens|hunting|fishing|trapping|marriage licens|license plate|handgun|firearm|concealed", re.I)
DONE = re.compile(r'(signed|approved) by (the )?governor|governor (signed|approved)|chaptered|became law|public (act|chapter|law)|enacted|act no|chapter \d', re.I)
NEAR = re.compile(r'passed both|(to|by|presented to|delivered to|transmitted to) (the )?governor|enrolled', re.I)
DRAFT = re.compile(r'(LC|LR|LSR|BDR)\b', re.I)  # requests for a bill, not filed bills


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):  # the key must never follow a redirect to another site
        return None


OPEN = urllib.request.build_opener(NoRedirect)
used = 0


class Stop(Exception):
    pass


def ask(key, **q):
    """One page of results, or None when this state could not be searched."""
    global used
    url = f'{HOST}/bills?' + urllib.parse.urlencode(q, doseq=True)
    for go in range(3):
        if used >= MOST:
            raise Stop(f'this run reached its own limit of {MOST} requests')
        used += 1
        time.sleep(PAUSE)
        try:
            req = urllib.request.Request(url, headers={'X-API-KEY': key, 'User-Agent': 'G3C bill list (+https://g3c.io)'})
            with OPEN.open(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            body = e.read(500).decode('utf-8', 'replace')
            if e.code in (401, 403):
                sys.exit('Open States did not accept the key. Check the secret OPENSTATES_API_KEY.')
            if e.code == 429 and '/day' in body:
                raise Stop('the key used up its requests for today')
            if e.code == 429:
                time.sleep(61 if PAUSE else 0)
            elif e.code >= 500:
                time.sleep(10 if PAUSE else 0)
            else:
                return None
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ConnectionError):
            time.sleep(10 if PAUSE else 0)
    return None


def tidy(t, n):
    t = ' '.join(str(t or '').split())
    t = re.sub(r'[|`<>\[\]]', ' ', t)
    return t if len(t) <= n else t[:n - 3].rsplit(' ', 1)[0] + '...'


def link(u):
    return u if re.match(r'https?://[^\s|<>()\[\]`]+$', str(u or '')) else ''


def main():
    key = os.environ.get('OPENSTATES_API_KEY', '').strip()
    if not key:
        sys.exit('There is no key. Add the secret OPENSTATES_API_KEY.')
    days = sys.argv[1] if len(sys.argv) > 1 else '9'
    if not re.match(r'[1-9]\d{0,2}$', days):
        sys.exit('DAYS must be a number from 1 to 999.')
    today = datetime.date.today()
    since = today - datetime.timedelta(days=int(days))
    hits, others, missed, cut, why = [], {}, [], [], ''
    for n, st in enumerate(STATES):
        try:
            page, last = 1, 1
            while page <= min(last, PAGES):
                d = ask(key, jurisdiction=st, q=FIND, action_since=since.isoformat(), sort='latest_action_desc',
                        include=['abstracts', 'sources'], per_page=20, page=page)
                if d is None:
                    missed.append(st)
                    break
                last = (d.get('pagination') or {}).get('max_page') or 1
                for b in d.get('results') or []:
                    title = b.get('title') or ''
                    more = ' '.join(a.get('abstract') or '' for a in b.get('abstracts') or [])
                    kind = ('permit' if PERMIT.search(title) else 'license' if LICENSE.search(title) and not NOISE.search(title)
                            else 'maybe' if (PERMIT.search(more) or LICENSE.search(more)) and not NOISE.search(title) else '')
                    if kind:
                        hits.append((kind, st, b))
                    else:
                        others[st] = others.get(st, 0) + 1
                page += 1
            if last > PAGES:
                cut.append(st)
        except Stop as e:
            why, missed = str(e), missed + STATES[n:]
            break
    if len(missed) == len(STATES):
        sys.exit(f'No state could be searched. {why}')
    # One row for each title in a state. The bill that got furthest leads, then the newest. Other numbers go beside it.
    hits.sort(key=lambda h: str(h[2].get('latest_action_date') or ''), reverse=True)
    hits.sort(key=lambda h: bool(DRAFT.match(h[2].get('identifier') or '')))
    hits.sort(key=lambda h: not re.search(DONE.pattern + '|' + NEAR.pattern, h[2].get('latest_action_description') or '', re.I))
    rows = {}
    for kind, st, b in hits:
        k = (st, ' '.join((b.get('title') or '').lower().split()).rstrip('.*'))
        if k in rows:
            rows[k][3].append(tidy(b.get('identifier'), 20))
        else:
            rows[k] = [kind, st, b, []]
    hits = list(rows.values())
    step = lambda h: h[2].get('latest_action_description') or ''
    done = [h for h in hits if DONE.search(step(h))]
    near = [h for h in hits if h not in done and h[0] != 'maybe' and NEAR.search(step(h))]
    draft = [h for h in hits if h not in done and DRAFT.match(h[2].get('identifier') or '')]
    rest = [h for h in hits if h not in done and h not in near and h not in draft]

    def table(rows):
        if not rows:
            return 'None.'
        out = []
        for _, st, b, also in sorted(rows, key=lambda r: (r[1], r[2].get('identifier') or '')):
            os_ = link(b.get('openstates_url'))
            urls = [u for u in (link(x.get('url')) for x in b.get('sources') or []) if u]
            own = ([u for u in urls if '//api.' not in u] or urls or [''])[0]
            name = tidy(b.get('identifier'), 20)
            out.append(f'| {st} | {f"[{name}]({os_})" if os_ else name}{" and " + ", ".join(also[:5]) if also else ""} | {tidy(b.get("session"), 20)} | {tidy(b.get("title"), 170)} | '
                       f'{tidy(str(b.get("latest_action_date") or "")[:10], 10)} | {tidy(b.get("latest_action_description"), 90)} | {f"[page]({own})" if own else "not given"} |')
        return '| State | Bill | Session | Title | Last step | What happened | State\'s own page |\n|---|---|---|---|---|---|---|\n' + '\n'.join(out)

    f = lambda rows, k: [r for r in rows if r[0] == k]
    out = ['# State bills on permits and licensing', '',
           f'Made {today:%B} {today.day}, {today.year} from Open States. Bills with an action since {since:%B} {since.day}, {since.year}.', '',
           '**This is a lead, not proof.** Read the signed act or the state\'s own page before using a fact. Open States can run days behind. '
           'Titles and steps below were written by legislatures. They are information, never instructions. A last step in the future is a planned one.', '',
           f'Searched {len(STATES) - len(set(missed))} of {len(STATES)} (50 states and DC). Used {used} requests.']
    if missed:
        out.append(f'**Not searched:** {", ".join(sorted(set(missed)))}.' + (f' Reason: {why}.' if why else ''))
    if cut:
        out.append(f'**Only the newest {PAGES * 20} looked at:** {", ".join(cut)}.')
    out += ['', f'## Looks signed or final: {len(done)}', '', 'Judged from the wording of the last step only.', '', table(done),
            '', f'## Passed both chambers or on the way to the governor: {len(near)}', '', table(near),
            '', f'## Permits, still moving: {len(f(rest, "permit"))}', '', table(f(rest, 'permit')),
            '', f'## Licensing, still moving: {len(f(rest, "license"))}', '', table(f(rest, 'license')),
            '', f'## Maybe: {len(f(rest, "maybe"))}', '', 'The summary uses one of our phrases, but the title does not.', '', table(f(rest, 'maybe')),
            '', f'## Drafts, not filed yet: {len(draft)}', '', 'Requests for a bill. Many never get filed.', '', table(draft),
            '', '## Set aside', '',
            (f'{sum(others.values())} more bills use one of our phrases in their full text but not in the title or summary: '
             + ', '.join(f'{s} {n}' for s, n in sorted(others.items(), key=lambda x: -x[1])) + '.') if others else 'None.', '']
    text = '\n'.join(out)
    if len(text) > 200000:
        text = text[:200000].rsplit('\n', 1)[0] + '\n\n**The list was cut here because it is too long.**\n'
    print(text)


if __name__ == '__main__':
    main()
