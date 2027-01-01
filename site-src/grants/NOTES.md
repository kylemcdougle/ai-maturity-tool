# Grants for permit systems: how to add or fix one

Live page: https://g3c.io/permit-software-grants/. 102 grants on January 1, 2027. Data file: `data/permit-software-grants.csv` on the main branch.

**Rules**
- Use the state's own list or award notice, opened in that run. Copy the amount exactly.
- Keep a grant only when the record says it pays to start, replace or share a permit or code enforcement system, or for an add-on tool.
- `cmp=0` means "do not compare by size": shared projects and add-on tools.
- Programs change. The notes for each state are in `PG` at the top of `pages/content30.py`. Check dates there first.

**Dates to watch in 2027**
- January 28: Colorado info session. Applications open March 1 and close March 31 at noon.
- January 29, 4 pm: New York applications close. Change the New York note that day.
- January or February: Massachusetts may open its next round. The state said details were coming.
- Spring: Washington lawmakers vote on the governor's $10 million proposal.
- April 30: last day for California winners to send bills. The money ends June 30.

**To add a grant**
1. Massachusetts: read the state list again, then update `/home/claude/map2/ma_permit_grants.json` (place, state, people, amount, year). Others: add an `add(...)` line in `build.py`.
2. `python3 build.py`, then `python3 /home/claude/pages/content30.py`, then `python3 /home/claude/pages/content21.py data`.
3. Push `data/` to main. Publish the grants page and page 450.
