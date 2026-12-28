# film.js -> film.min.js with the numbers filled in. Run before home.py
cd /home/claude/redesign
sed 's/__NV/66/;s/__UT/93/;s/__CO/166/;s/__KS/73/;s/__MO/94/;s/__IL/282/;s/__IN/92/;s/__OH/246/;s/__PA/164/;s/__NY/300/;s/__CA/420/' film.js | sed "s/PAPERHERE/$(cat card.json)/" > film.tmp.js
node ../build/plain.mjs film.tmp.js film.min.js && python3 home.py && python3 loc.py && python3 hm.py; rm -f film.tmp.js
