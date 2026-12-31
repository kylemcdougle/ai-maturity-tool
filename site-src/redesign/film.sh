# film.js -> film.min.js, then the portfolio page that plays it, then the local test copy
cd /home/claude/redesign
node ../build/plain.mjs film.js film.min.js && python3 ../pages/portfolio.py && python3 loc.py
