# The software map: how to add or fix a place

Live page: https://g3c.io/permit-software-map/ (WordPress page 277). 384 places on January 1, 2027.

**Rules**
- Each fact needs a page that was opened in that run. First choice: the office's own page, portal or public record. A news story is fine. Say where it came from in the link text.
- If nothing public was found, leave the field empty. The page then says "We did not find this."
- No complaints about a vendor, no ranking, no "best". Facts only.
- Some offices are left out on purpose. The project notes say which. Read them before adding a place.
- Plain words. Write "Live since March 2026", not "Go-live Q1".

**Files**
- `old124.csv`: the first list, checked December 25, 2026.
- `rec.py`, `rec2.py`, `rec3.py`, `rec4.py`, `rec5.py`: later batches. Later ones win. `FIX`, `FIX2`, `FIX4` and `FIX5` correct single fields.
- `ri.py`: the Rhode Island towns on the state's shared permit site, with start dates.
- `census.json`: 2020 Census count for each place, as `"Name|ST": number`. For a new place, add the count here. (`census.py` built it from saved Census API results, which are not kept.)
- `geo/manual.json`: latitude and longitude for towns that the city list does not have.
- `final.json`: the merged list. Do not edit it by hand.

**To add a place**
1. Add it to the newest batch with `a5(name, state, kind, software, before, started, price, [(link text, address)], status, note)`. Status is `live`, `planned` or `survey`.
2. Add its Census count to `census.json`.
3. Once per machine: `pip install geonamescache` and, in `geo/`, `npm i us-atlas d3-geo topojson-client`.
4. `python3 build_data.py`. It stops or prints a name when a place has no spot on the map.
5. `python3 /home/claude/pages/content29.py data`. It writes the page, plus `data/permit-software-map.json` and `data/permit-software-by-government.csv` in the repository.
6. Push `data/` to `main` first, because the page reads its list from there. Then publish page 277.
7. `python3 /home/claude/pages/content21.py data` updates the row count on /permit-data/ (page 450).

`geo/states.js` made `data/map/XX.json`, one small file for each state with its outline and county lines. They only change if the map's size changes.

**The list of offices that switched** is its own page, /permit-software-switches/. `python3 /home/claude/pages/content30.py` builds it from the same `final.json`, so publish it again after you add a place with an earlier system. It also builds /permit-software-grants/.
