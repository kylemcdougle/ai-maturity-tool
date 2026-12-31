# film.js -> film.min.js, then the page that plays it (What I do), then the local test copy
cd /home/claude/redesign
node ../build/plain.mjs film.js film.min.js && python3 ../pages/services.py && python3 loc.py
