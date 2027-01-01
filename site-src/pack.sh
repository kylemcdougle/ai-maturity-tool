set -e
# usage: bash pack.sh /path/to/site-files/site-src . Copies the working folders back into the repo. It replaces the whole site-src folder.
S=${1:-/home/claude/ai-maturity-tool/site-src}; cp $S/README.md /tmp/README.keep 2>/dev/null || true; cp $S/pack.sh /tmp/pk.sh; rm -rf $S; mkdir -p $S/build $S/pages $S/redesign $S/kit
cd /home/claude/build; cp swmap.js grant.js outside.js base.js bid.js board.js calls.js card.js check.js contract.js cost.js down.js mail.js memo.js lessons.js hire.js hard.js demo.js clock.js staff.js plain.mjs mini.mjs package.json $S/build/
cd /home/claude/pages; for f in gb.py kit.py kit2.py bidtopics.py repo_docs.py outside_data.py laws28.py content9.py content[123][0-9].py; do cp $f $S/pages/; done; cp company.py services.py services.under.html filmkit.py p_*.html $S/pages/
cd /home/claude/redesign; cp shell.py home.py loc.py hm.py nav.py sweep.py axe.py tk.py t13.py t17.py t17b.py t17c.py t18*.py t19.py t20.py t21.py t22.py t23.py t24.py t25.py t26.py t27.py t28.py t28b.py t28c.py footer.js count.js scene.lines.js package.json $S/redesign/; cp film.js film.sh share.html t_con.py t_walk.py t_walk2.py t_walk3.py t_hero.py t_pf.py t_served.py served.py share_portfolio.py share_one.py share_study.py share_waits.py share_map.py share_grants.py shot.py shotv.py mapshot.py t30.py $S/redesign/; cp -r art tests $S/redesign/ ; cp header.html footer.html home.html p3d.js p3d.min.js t_op.py t_fit.py t_sh.py t_con2.py share.py sw.py t_pace.py t_fall.py t_co.py $S/redesign/
mkdir -p $S/film; cd /home/claude/film; cp lib.py scene.py town.py anim.py film.py still.py synth.py grade.py pack.py build.py permit.html stamp.html permit.png stamp.png card.json run.sh tex.py office.py shots.py pgrade.py psheet.py $S/film/; cp -r tex $S/film/
mkdir -p $S/map; cp /home/claude/map/states.json $S/map/
cp /home/claude/kit/build.py /home/claude/kit/test.py $S/kit/
du -sh $S; ls -la $S/redesign/art | head -5; du -sh $S/redesign/art

cp /tmp/README.keep $S/README.md
cp /tmp/pk.sh $S/pack.sh
mkdir -p $S/outside; cp /home/claude/outside/SOURCES.md /home/claude/outside/lsb.py $S/outside/
for d in dark podcast study waits reel; do if [ -d /home/claude/$d ]; then mkdir -p $S/$d; cp -r /home/claude/$d/. $S/$d/; rm -rf $S/$d/raw $S/$d/notused $S/$d/__pycache__ $S/$d/o $S/$d/*.mp4 $S/$d/*.wav $S/$d/*.jpg $S/$d/*.woff2; fi; done
mkdir -p $S/map2/geo; cd /home/claude/map2; cp *.py *.json *.md old124.csv $S/map2/; cp geo/*.js geo/*.json $S/map2/geo/; rm -f $S/map2/geo/package-lock.json $S/map2/geo/pts.json $S/map2/facts.json
mkdir -p $S/grants; cp /home/claude/grants/build.py /home/claude/grants/grants.json /home/claude/grants/NOTES.md $S/grants/
