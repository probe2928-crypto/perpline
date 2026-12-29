#!/bin/bash
# 렌더 + 1초 시트(정수 초 + 0.5초 + 마지막 프레임, 정확한 시점 seek)
set -e; cd "$(dirname "$0")"
export HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_UPDATE_CHECK=1 HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell NO_PROXY=localhost,127.0.0.1 npm_config_noproxy=localhost,127.0.0.1
npx --yes hyperframes@0.8.230 render -o out/blank-9x16.mp4 --quiet 2>&1 | tail -3
S=${SHEET_DIR:-/tmp/claude-0/-home-claude/70bb3967-3b7e-5a65-9744-d28cc86a7304/scratchpad/blank}; mkdir -p $S; rm -f $S/f*.png
for t in 0 0.5 1 1.5 2 2.5 3 3.5 4 4.5 5 5.5 6 6.5 7 7.5 8 8.5 9 9.5 10 11 12 13 14 14.966; do ffmpeg -loglevel error -y -ss $t -i out/blank-9x16.mp4 -frames:v 1 -vf scale=270:-1 $S/f$(printf %06.3f $t).png; done
ffmpeg -loglevel error -y -pattern_type glob -i "$S/f*.png" -vf tile=9x3:padding=4:color=gray $S/sheet.png
ls -la out/
