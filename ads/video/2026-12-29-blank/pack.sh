#!/bin/bash
# 심사 패킷: 1초 시트 + 큰 키프레임 6장(3장씩 2묶음). ./pack.sh r2
S=/tmp/claude-0/-home-claude/70bb3967-3b7e-5a65-9744-d28cc86a7304/scratchpad/blank; R=$S/$1; mkdir -p $R; cp $S/sheet.png $R/sheet.png
for t in 0 1.2 2.7 5.5 7.8 12.5; do ffmpeg -loglevel error -y -ss $t -i out/blank-9x16.mp4 -frames:v 1 -vf scale=540:-1 $R/k$t.png; done
ffmpeg -loglevel error -y -i $R/k0.png -i $R/k1.2.png -i $R/k2.7.png -filter_complex hstack=3 $R/big-a.png
ffmpeg -loglevel error -y -i $R/k5.5.png -i $R/k7.8.png -i $R/k12.5.png -filter_complex hstack=3 $R/big-b.png
rm $R/k*.png; ls $R
