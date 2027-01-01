# The GitHub side of the data page: README.md, data/README.md and data/index.html on the main branch.
# content21.py calls write() each time it makes the files, so the row counts always match.
import csv,html,os,re
SITE='https://g3c.io'
PLAIN=lambda s:re.sub(r'<[^>]+>','',s)
MD=lambda s:re.sub(r'<a href="([^"]+)">(.*?)</a>',r'[\2](\1)',s)
COLS={
 'permit-wait-times.csv':{'place':'City or county','state':'Two letters','middle_wait_days':'Half of the permits took this many days or less, from application to permit','fastest_quarter_days_or_less':'The fastest quarter took this many days or less','slowest_tenth_more_than_days':'The slowest tenth took more than this many days','permits_counted':'How many new-home permits we counted','note':'What to know before you compare this place','source':'The public record we counted'},
 'permit-deadline-laws.csv':{'state':'State','covers':'Who and what the law covers','deadline':'How long the office has','clock_starts':'What starts the clock','if_late':'What the law says happens on a miss','law':'The law','source':'Link to the law'},
 'permit-penalty-study.csv':{'state_with_the_penalty':'The state that added a penalty','penalty_started':'The first day of the penalty','place':'City or county','group':'New penalty, or no new penalty (the comparison)','permits_year_before':'Permits counted, year before','middle_wait_before_days':'Middle wait, year before','slowest_tenth_before_more_than_days':'The slowest tenth took more than this, year before','permits_year_after':'Permits counted, year after','middle_wait_after_days':'Middle wait, year after','slowest_tenth_after_more_than_days':'The slowest tenth took more than this, year after','change_in_middle_wait_days':'After minus before. A minus sign means faster','usual_swing_low':'How far the change could move just from one month to the next, low end. We drew whole months again at random 2,000 times and kept the middle 90%','usual_swing_high':'The same, high end. If low is below zero and high is above zero, the change may be nothing special','middle_wait_two_years_before_days':'Middle wait two years before, when we have it','source':'The public record we counted'},
 'permit-penalty-study-counts.csv':{'place':'City or county','application_month':'Month the application came in','days_to_permit':'Days from application to permit','permits':'How many permits took that many days'},
 'permit-software-by-government.csv':{'government':'City, county, town or state office','state':'State','kind':'City, county, town or state','people_2020_census':'2020 Census count, blank for state offices','software':'The product in use or bought','status':'In use, bought or planned, or from an older record','used_before':'The system before it, if we found one','started':'When it went live or was approved','price':'What a public record or news story says it cost. Terms differ, so read the source.','note':'Anything else worth knowing','source':'The main page or record','more_sources':'Other links, split by a semicolon'},
 'permit-software-grants.csv':{'place':'City, town, county or group that got the money','state':'Two letters','people_2020_census':'2020 Census count, blank for shared projects','amount_usd':'How much the state gave, in dollars','year':'Year of the grant','year_type':'Calendar year, or the state budget year (fiscal year)','program':'Name of the grant','what_it_paid_for':'What the state says the money was for','source':'Link to the state list or notice'},
 'permit-project-reviews.csv':{'place':'Who ran the project','state_or_country':'Where','record':'The official record','year':'Year of the record','what_it_says':'One or two facts from it','source':'Link to the record'}}
def head(path):
    return next(csv.reader(open(path,encoding='utf-8-sig')))
def write(S,OUT,U,D):
    root=os.path.dirname(OUT.rstrip('/'))+'/'
    for f,c in COLS.items():assert head(OUT+f)==list(c),(f,head(OUT+f))   # the column guide must match the file
    counts=sum(1 for _ in open(OUT+'permit-penalty-study-counts.csv',encoding='utf-8-sig'))-1
    rows='\n'.join(f'| [{t}]({SITE}{lu}) | [{f}](data/{f}) | {n:,} | {PLAIN(d)} |' for i,t,f,n,d,_,w,lu,lt in S)
    open(root+'README.md','w').write(f'''# G3C: free permit data and an AI check for government

[G3C]({SITE}/) makes free tools, data and short guides for the people who run, buy and pay for city, county and state permit and license systems. This repository holds the parts of the site that work better on GitHub.

## Permit data

| What | File | Rows | About it |
|---|---|---|---|
{rows}

Every row has a link to its source. [data/README.md](data/README.md) explains each column and the limits of each file. The same files, with plain notes, are at [g3c.io/permit-data]({SITE}/permit-data/).

## AI maturity assessment

`index.html` is a free check for state and local government teams that want to use AI. Answer the questions, see your score and download your answers. Use it at [g3c.io/ai-maturity-assessment-tool]({SITE}/ai-maturity-assessment-tool/).

## Also here

- `media/`: videos and film files that the site plays. See [g3c.io/videos]({SITE}/videos/).
- `podcast/`: three short episodes of [The dark history of permits]({SITE}/briefs/dark-history-of-permits/).
- The `site-files` branch: the code that builds the tools and pages on g3c.io, and weekly reports on links and state bills.

## Use it

- **It is free.** Use the data in reports, news, classes and code. You do not need to ask.
- **Name us.** Write "G3C, g3c.io/permit-data" and the date you downloaded it.
- **Check the source.** If you will act on a number, open the link in that row first.
- **It comes as is.** We fix mistakes when we find them, and the files change over time.

Found a mistake, or want your city added? Write to g3c@g3c.io.

This is general information, not legal advice. G3C writes with help from AI and checks facts against the sources in each file.
''')
    part=''
    for i,t,f,n,d,_,w,lu,lt in S:
        part+=f'\n## {t}\n\n**[{f}]({f})**, {n:,} rows. {MD(d)}\n\n'
        part+='| Column | What it means |\n|---|---|\n'+''.join(f'| `{k}` | {v} |\n' for k,v in COLS[f].items())
        if i=='penalties':part+=f'\n**[permit-penalty-study-counts.csv](permit-penalty-study-counts.csv)**, {counts:,} rows. The counts behind the study, so you can run it again.\n\n| Column | What it means |\n|---|---|\n'+''.join(f'| `{k}` | {v} |\n' for k,v in COLS['permit-penalty-study-counts.csv'].items())
        part+=f'\n**Know the limits:** {w}\n\n[{lt}]({SITE}{lu})\n'
    open(OUT+'README.md','w').write(f'''# Permit data from G3C

Files made on {D}. Free to use. Please name the source as "G3C, g3c.io/permit-data" with the date you downloaded it.

The files open in Excel, Google Sheets or any spreadsheet. Text is saved as UTF-8.
{part}
## Questions

**How did you measure the wait?** We counted calendar days from the application date to the issue date for new homes. Then we found the middle number. The days include time when the applicant was fixing plans, because most records do not split that out. The address and the filter for every place are in [SOURCES.md](https://github.com/kylemcdougle/ai-maturity-tool/blob/site-files/site-src/waits/SOURCES.md).

**Is my city missing?** Send a link to the public records to g3c@g3c.io.

This is general information, not legal advice.
''')
    e=html.escape
    li=''.join(f'<li><h2><a href="{f}">{e(t)}</a></h2><p>{e(PLAIN(d))}</p><p class="m">{n:,} rows, CSV. <a href="{SITE}{lu}">{e(lt)}</a></p></li>' for i,t,f,n,d,_,w,lu,lt in S)
    open(OUT+'index.html','w').write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Free building permit data files | G3C</title>
<meta name="description" content="Free CSV files on building permit wait times, state deadline laws, permit software, grants and project reviews. Every row has a source.">
<link rel="canonical" href="{SITE}/permit-data/">
<style>body{{margin:0;font:18px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:#1d2170;background:#eaf0ff}}main{{max-width:720px;margin:0 auto;padding:36px 20px 60px}}h1{{font-size:34px;line-height:1.15;margin:0 0 12px}}h2{{font-size:21px;line-height:1.25;margin:0 0 6px}}ul{{list-style:none;margin:28px 0;padding:0;display:grid;gap:14px}}li{{background:#fff;border:3px solid #1d2170;border-radius:8px;padding:18px 20px}}p{{margin:0 0 8px}}.m{{font-size:16px;margin:0}}a{{color:#1d2170}}a:focus-visible{{outline:3px solid #d9342a;outline-offset:3px}}.b{{display:inline-block;background:#ffe14d;border:3px solid #1d2170;border-radius:6px;padding:11px 18px;font-weight:700;text-decoration:none}}</style></head>
<body><main><h1>Free building permit data files</h1>
<p>These files belong to <a href="{SITE}/permit-data/">the G3C data page</a>. It says what each file can and cannot tell you, so start there.</p>
<ul>{li}</ul>
<p><a class="b" href="{SITE}/permit-data/">Go to the data page</a></p>
<p class="m">Free to use. Please name the source as "G3C, g3c.io/permit-data" with the date you downloaded it. Files made on {D}.</p>
</main></body></html>
''')
    print('README.md, data/README.md and data/index.html written')
