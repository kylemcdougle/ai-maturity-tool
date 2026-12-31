# G3C site source

The files that build g3c.io pages. The live site is on WordPress.com (site 260009450). Nothing here publishes by itself.

## Set up in a new workspace

```bash
git clone -b site-files https://github.com/kylemcdougle/ai-maturity-tool /home/claude/ai-maturity-tool
cp -r /home/claude/ai-maturity-tool/site-src/{build,pages,redesign,kit,map,film,dark,podcast} /home/claude/
cd /home/claude/build && npm i
cd /home/claude/redesign && npm i @fontsource/dela-gothic-one @fontsource-variable/public-sans && npm i --save-exact axe-core@4.14.1
pip install playwright openpyxl --break-system-packages
```

Paths in the scripts start with /home/claude, so keep them there.

## Build a tool page

| Page | Page ID | Command (run in /home/claude/pages) | Tool code |
|---|---|---|---|
| permit-staffing-calculator | 347 | `python3 content18.py staffing` | build/staff.js |
| council-memo-permit-software | 337 | `python3 content18.py memo` | build/memo.js |
| permit-application-checklist-maker | 346 | `python3 content18.py checklist` | build/check.js |
| permit-email-templates | 348 | `python3 content18.py mail` | build/mail.js |
| software-reference-check-questions | 349 | `python3 content18.py calls` | build/calls.js |
| licensing-board-system-plan | 351 | `python3 content18.py board` | build/board.js |
| software-contract-checklist-government | 87 | `python3 content18.py contract` | build/contract.js |
| permit-system-outage-plan | 390 | `python3 content19.py down` | build/down.js |
| permit-software-rfp-builder | 391 | `python3 content19.py bid` | build/bid.js, pages/bidtopics.py |
| permit-system-lessons-learned | 427 | `python3 content20.py lessons` | build/lessons.js |
| permit-technician-training-plan | 449 | `python3 content21.py hire` | build/hire.js |
| permit-data | 450 | `python3 content21.py data`, which also writes the CSV files in `data/` on `main` | none |
| permit-office-hard-questions | 451 | `python3 content21.py hard` | build/hard.js |
| permit-bills-to-watch-2027 | 426 | `python3 content20.py bills` | none, text only |
| permitting-software-total-cost | 88 | `python3 content18.py cost` | build/cost.js |
| score-permitting-software-demo | 86 | `python3 content22.py demo` | build/demo.js, pages/bidtopics.py |
| permit-deadline-tracker | 558 | `python3 content23.py clock` | build/clock.js, plus the file reading in build/card.js |
| permit-report-card | 376 | `python3 content17.py` | build/card.js |
| permit-shot-clock-laws | 83 | `python3 content13.py` | in content13.py |
| outside plan checkers | 724 | `python3 content28.py`. Facts for the 13 states are in `outside_data.py`, one copy for the cards, the policy and the notice | build/outside.js |
| dark history hub and eight stories | 616, 618 to 625 | `python3 content24.py` writes p_dark-NAME.html. Pictures: `PYTHONPATH=/home/claude/dark python3 /home/claude/dark/art.py` after copying `site-src/dark` to /home/claude/dark | none, text only |
| start-here | 338 | `python3 content10.py` | in content10.py |
| free-tools | 90 | `python3 content15.py && python3 content9.py`, then publish `q_free-tools.html` | in content15.py |
| games | 113 | `python3 content9.py`, then publish `q_games.html` | in content9.py |

`content22.py`, and any script that loads `content18.py`, also rewrites `p_free-tools.html` and `p_games.html`. Copy those two back from this folder before you run `pack.sh`, unless you meant to change them.

Each command writes `pages/p_SLUG.html` and prints its size and SHA-256. Send that file as the page's content. Keep it under 65,000 bytes.

`bash pack.sh /path/to/site-files/site-src` copies the working folders from /home/claude back into this folder. Run it, look at `git status`, then commit and push to site-files.

Shared parts: `build/base.js` (number reading, saving, sample warnings, Word and print), `pages/kit2.py` (styles and form pieces), `redesign/shell.py` (menu, colors, footer), `redesign/home.py` (home page), `pages/services.py` (What I do), `pages/content25.py` (law briefs), `pages/content26.py` (the penalty study).

The menu lives in five saved header parts. Update all five with the same `header.html`: header-53de97adeb14, header, header-04c2472bbedd, header-8ade1eeba289, header-008066f1bc16. Then `footer`.

## The penalty study

`study/` holds the numbers behind /do-penalties-make-permits-faster/. `study/SOURCES.md` lists the address of every file we downloaded. Run `study.py`, `robust.py`, `count.py` and `check.py` in that order, then `pages/content26.py data` for the page and the data file. The words on the page lean on the numbers, so `content26.py` stops if a number changes. The raw files are not kept here.

## The wait-time ranking and the house plan brief

`waits/` holds the numbers behind /permit-wait-times/ and /briefs/approve-house-plans-once/. `waits/SOURCES.md` has the address and the filter for each of the 30 places, and the places we left out and why.

1. Download the records again into `waits/raw/` (they are not in this repository).
2. `python3 waits.py`, then `python3 final.py` for the ranking and `python3 plans.py` for the house plans.
3. In `pages/`, run `python3 content27.py waits plans`. It stops if a number in the text no longer matches the data. Then run `python3 content21.py data`, which remakes the CSV file, the data page and the guide on the `main` branch (`pages/repo_docs.py`).
4. Push `main`, publish pages 132, 703 and 450, and check the numbers on the homepage, the Portfolio page and the menu.

## Short videos from data

`reel/` makes the 21-second video of the house plan numbers. `reel.html` draws one frame for a given time, `render.py` films it and makes the sound, and `peek.py` saves a few frames to look at first. Serve the folder on port 8132 before you run them. The two fonts, `D.woff2` (Dela Gothic One) and `P.woff2` (Public Sans), are not in the folder. Get them from npm: @fontsource/dela-gothic-one and @fontsource-variable/public-sans.

## The home page: the permit walk

Kyle likes Permit 412 better than the building, so since December 31, 2026 the home page is the cartoon walk again. A town goes on the permit, and the permit walks through seven stops as you scroll.

- `redesign/home.py` builds the page and writes `home.html`. `redesign/scene.lines.js` is the 3D scene. It loads three.js 0.160.1 from jsdelivr and sits in a `text/plain` script, so WordPress leaves its `<` and `&` alone.
- On phones the camera measures the free space above each card, so the whole permit shows. `FO` holds that space, `CF` how much room each stop needs.
- People whose browser has no 3D graphics, or cannot reach jsdelivr, see still pictures (`g3c-walk-NAME.webp`). The class `flat` on `#tour` means the pictures are showing.
- Claude's cloud browser has no 3D graphics, so it always shows the pictures. To check the live page, fetch the served HTML, turn it into a file with `served.py`, then run `t_served.py FILE PREFIX`. That runs the live code in a browser that has 3D.
- Tests: `t_walk.py` (every stop), `t_walk2.py` (scrolling, saving, tapping the permit, less motion, no library, no JavaScript), `t_walk3.py W H FROM TO N` (frames between stops), `t_hero.py` (first screen on six sizes). They need `npm i --no-save three@0.160.1`.

## What I do and the building film

The film opened the home page on December 28, 2026. On December 31 Kyle asked for the permit walk back there, and for the film on What I do (/services/, page 28). An empty lot becomes a finished building while the page walks through the four parts of a project. The last picture is Permit 412 on the door, issued to "Your town".

- `pages/services.py` builds the page: the film on top, then the part in `services.under.html`. `pages/filmkit.py` holds the styles and helpers, so another page could use the film. Do not name Kyle or his employer on this page.
- `redesign/film.js` plays the film, `redesign/film.sh` builds the player, the page and the test copy. `data-t` on `#tour` says where each stop starts in the film, from 0 to 1. `data-name` is the name on the permit.
- The film is two files on `main`, `media/g3c-film-wide.bin` (6.9 MB, 1280 by 720) and `media/g3c-film-tall.bin` (3.4 MB, 576 by 1024, for phones). Each holds 199 AVIF pictures, rough ones first, so the page can play after about half a megabyte.
- The still pictures are in `files/film/` and in the media library as g3c-film-NAME.webp. People who ask for less motion or save data, and browsers that cannot play the film, see these instead.
- To change the film: `pip install bpy OpenEXR brotli --break-system-packages`, make `dela.ttf` and `ps.ttf` from the font packages with fontTools, then `film/still.py 0.5 640 360 12` for a test picture. `film/run.sh` renders everything: about 2.5 hours on two processors. `film.py l 100 87` and `film.py p 100 87` add the last in-between pictures. `build.py l 46` and `build.py p 44` make the two files.
- Everything in the film was modeled for G3C. No stock pictures, no AI video and no outside logos.
- Test with `t_pf.py services` (every stop, scrolling, less motion, no film, no JavaScript, print) and `t_con.py 1440 810 services` (contrast of the words over the film; keep it at 4.5 or more).
- A new film needs a new file name, because browsers keep the old one for a while.
- Way back: the page as it was with four photo scenes is `files/before-dec-31/services.html`. The home page as it was with the film is WordPress revision 655 of page 21, and commit aff7bc2 of this branch.

## The portfolio page

Edit `pages/p_portfolio.html` by hand (page 636). Facts about Kyle on it are only the ones he approved. The WordPress tool refuses to send it as a file if a block of search data (JSON-LD) is in it, because its scanner takes that for a password. The page works without the block.

## Law briefs

`pages/content25.py` builds the California 2027 brief (page 673) and the Tennessee brief (page 323). Every claim was matched to the signed laws on December 31, 2026. `redesign/share_one.py` makes a share picture from any photo or film still.

## Rules for the code

- The brand red is `#d9342a` since December 27, 2026. White text on the old `#e23b2e` was too faint (4.28, and 4.5 is the minimum). Some live pages still use the old red for button hover. Take the new red from these files when you rebuild a page. It is not a sign that the live page is newer.
- Write normal JavaScript in `build/`. `plain.mjs` turns it into code without `&` or `<`, because WordPress changes those.
- WordPress also turns `]]>` into `]]&gt;` when it shows a page, even inside a script. The saved copy looks fine, so it is easy to miss. `a[b[0]]>1` makes it by accident. On December 28, 2026 it broke the demo scorecard for about three minutes. `plain.mjs` now adds a space, and `loc.py` makes the same change WordPress does, so `sweep.py` catches it.
- When a page gets close to 65,000 bytes, build it with `app(..., mini=True)`. `mini.mjs` shortens the code first. It needs `npm i terser` in build.
- Compare the live header and footer with `header.html` and `footer.html` before you publish them. On December 28, 2026 the live footer held the Google Analytics code and a privacy link that were not in the source. Both are in the source now (`count.js` and `shell.py`).
- Add `?count=off` to an address once to keep your own visits out of Google Analytics.
- Open the live page and use the tool after every publish. A clean local test is not enough.
- Every number box uses `num()`. It reads 1,200, 250k, 1.2 million and 1.5 hrs. It asks when it cannot tell.
- Copy, print and Word buttons use `act()`. It warns about sample text and blanks first.
- Words stay in the reader's browser. Nothing is sent.

## Test before you publish

```bash
cd /home/claude/redesign && mkdir -p loc o && python3 -m http.server 8131 &
cd /home/claude/redesign && python3 loc.py && python3 sweep.py SLUG && python3 axe.py SLUG
python3 t18a.py   # staffing. t18b memo, t18c due dates, t18d checklist and messages, t18e calls, t18f board, t18g contract, t18h readiness, t18i outage, t18j RFP, t18k five-year cost, t20 cross-tool fixes, t21 project checkup, t25 demo scorecard, t26 permit clock, t17 report card
```

`sweep.py` checks phone and desktop width, small buttons, missing labels and script errors.

`axe.py` checks accessibility with axe-core, a free tool by Deque. Leave out SLUG to check every page, about 2 minutes. It prints what is wrong and where, and saves the details in `a11y/report.json`. It cannot replace a person with a screen reader, so do not say a page "meets WCAG" because it passed.

`t26.py` and `t27.py` test the permit clock. The first compares 1,050 due dates with a separate count. The second brings in a real list of open permits, says who has the next move, and does it again the next Monday. It needs a CSV file: `python3 t27.py FILE`. We used 900 open permits from Seattle (data.seattle.gov/resource/76t5-zqzr.csv, statuses Reviews In Process, Corrections Required, Awaiting Information and Additional Info Requested, applied after June 1, 2026).

When a page is close to 65,000 bytes, wrap it in `slim()` from `pages/kit2.py` before you save it. It cut about 4,000 bytes from the permit clock and the page looks the same. The live site hides the browser's own arrow on sections that open and close, so `shell.py` draws one.

## Broken links

A GitHub job checks every link on the live site on Wednesdays and writes `reports/links.md` on this branch. Read it before the Thursday check-up. "Broken" means the page is gone. "Could not tell" means the site turned a script away or was slow, so open those by hand. The job is in `.github/workflows/links.yml` on `main`.

## State bills

A GitHub job lists state bills on permits and licensing on Sundays and writes `reports/bills.md` on this branch. It needs a free Open States key, saved in GitHub as the secret `OPENSTATES_API_KEY`. Without it the job does nothing, so the file may not exist yet. Check the date at the top. The list is a lead, not proof: read the signed act or the state's own page before using a fact. The job is in `.github/workflows/bills.yml` on `main`.

## Photo openers and company pages (December 28, 2026)

Every page except the games and the "page not found" page opens with a realistic picture. The pictures are drawn in Blender from the homepage film's town, plus an office set inside the brick building.

1. `film/tex.py` draws the paper props. `film/office.py` builds the office. `film/shots.py` places the props and camera for each of the 17 pictures.
2. `cd film && python3 office.py NAMES 1440 810 36 f` draws them, about 4 minutes each on 2 cores. Use `480 270 12 q` for a quick look.
3. `python3 pgrade.py NAMES` colors them and writes `g3c-photo-NAME.webp` and `g3c-photo-NAME-depth.webp`. The shot `about` becomes `stamps` and `contact` becomes `letter`.
4. `redesign/shell.py`: `PH` says which page gets which picture, `PHX` where to look on a computer and on a phone, `TOON` which pages keep the cartoons. Run it to write `header.html`, then save that in all five header parts.
5. About, Contact, Schedule a chat and Portfolio: edit `pages/p_about.html`, `p_contact.html`, `p_calendar.html` and `p_portfolio.html` by hand. What I do comes from `pages/services.py`. The words changed on the live site on December 31, 2026. `pages/company.py` made the first version and would bring the old words back, so it stops unless you add `--old`.
6. `redesign/p3d.js` moves the pictures with the depth maps on those four pages. It turns itself off on slow computers, with reduced motion and with data saver. Convert with `node build/plain.mjs p3d.js p3d.min.js`, then paste the new code into those pages.
7. `redesign/share.py` draws the 1200x630 share pictures for those pages.

A new page gets the town picture until its page ID is added to `PH`. New briefs get the book stack by themselves.

Tests: `t_op.py` (every opener), `t_co.py` (scroll photos), `t_fit.py` (words fit), `t_con2.py` (word contrast), `t_pace.py` (smoothness), `t_fall.py` (fallbacks), then `sweep.py` and `axe.py`.



## Adding a state to the deadline laws

1. Add the row in pages/content13.py and change the counts in its assert line.
2. Change the number of states in content15.py, content20.py, content21.py, content23.py and redesign/shell.py.
3. Build: `python3 content13.py`, `content23.py clock`, `content20.py bills`, `content21.py data`, then content15.py and content9.py for the free tools page.
4. Test with redesign/t13.py. It checks every due date against a separate count.
5. Publish pages 83, 90, 426, 450 and 558 and all five header parts. Push `data/` to `main` (use a second worktree at /home/claude/mainwt).

The page is built with mini.mjs and is about 63.6 KB. The limit is 65 KB, so the next few states will need shorter text.

## Before you publish a rebuilt page

Compare it with the live copy first. Some pages were fixed by hand after they were built, and a rebuild can undo that. On December 28, 2026 this nearly undid a fix on the staffing calculator.

## Outside plan checkers and the deadline laws (December 31, 2026, evening)

- `outside/SOURCES.md` lists each law, the address we read it at and the lines that matter. `outside/lsb.py` turns saved Open States searches into a short list and marks the bills that became law. That is how we found Arkansas, Arizona and New Hampshire.
- In `outside_data.py`, "you" is the permit office. The policy turns "you" into "we". The notice for applicants also turns "they" into "you". So write whole sentences there. `<i>you</i>` marks "you" as the person something is done to, which becomes "us".
- Tests: `t28.py` prints every paper for every state, `t28b.py` checks 144 due dates against a separate count and reads every paper for stray words, `t28c.py` makes the Word file.
- `laws28.py` added ten states to page 83 by editing the finished page: Arkansas, Maine, New York, South Carolina, Iowa, Missouri, Montana, North Dakota, West Virginia and Wisconsin. Each step skips itself if it is already done. The page has 35 states now, and `content21.py` stops if the count is not 35. A star on a state button means plats or development plans only. `simple_map()` makes the map outlines lighter.
- `base.js`: a line with only `***` starts a new page in a Word file.
- The homepage has its own list of tools, made from the menu in `shell.py`. When the menu changes, run `home.py` and publish page 21 too.
