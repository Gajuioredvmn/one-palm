cd /home/claude/wx; for f in "$@"; do npx esbuild js/$f.js --bundle --format=iife --outfile=web/$f.js --log-level=warning; done
