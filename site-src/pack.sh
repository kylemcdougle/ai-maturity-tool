set -e
S=${1:-/home/claude/ai-maturity-tool/site-src}; cp $S/README.md /tmp/README.keep 2>/dev/null || true; cp $S/pack.sh /tmp/pk.sh; rm -rf $S; mkdir -p $S/build $S/pages $S/redesign $S/kit
cd /home/claude/build; cp base.js bid.js board.js calls.js card.js check.js contract.js cost.js down.js mail.js memo.js lessons.js hire.js hard.js demo.js clock.js staff.js plain.mjs mini.mjs package.json $S/build/
cd /home/claude/pages; for f in gb.py kit.py kit2.py bidtopics.py content9.py content[12][0-9].py; do cp $f $S/pages/; done; cp company.py p_*.html $S/pages/
cd /home/claude/redesign; cp shell.py home.py loc.py hm.py nav.py sweep.py axe.py tk.py t13.py t17.py t17b.py t17c.py t18*.py t19.py t20.py t21.py t22.py t23.py t24.py t25.py t26.py footer.js count.js scene.lines.js package.json $S/redesign/; cp home_walk.py film.js film.sh card.json share.html t_film.py t_film2.py t_con.py shots.sh $S/redesign/; cp -r art tests $S/redesign/ ; cp header.html footer.html home.html p3d.js p3d.min.js t_op.py t_fit.py t_sh.py t_con2.py share.py sw.py t_pace.py t_fall.py t_co.py $S/redesign/
mkdir -p $S/film; cd /home/claude/film; cp lib.py scene.py town.py anim.py film.py still.py synth.py grade.py pack.py build.py permit.html stamp.html permit.png stamp.png card.json run.sh tex.py office.py shots.py pgrade.py psheet.py $S/film/; cp -r tex $S/film/
mkdir -p $S/map; cp /home/claude/map/states.json $S/map/
cp /home/claude/kit/build.py /home/claude/kit/test.py $S/kit/
du -sh $S; ls -la $S/redesign/art | head -5; du -sh $S/redesign/art

cp /tmp/README.keep $S/README.md
cp /tmp/pk.sh $S/pack.sh
