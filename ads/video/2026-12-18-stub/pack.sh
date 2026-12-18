#!/bin/bash
# 심사 패킷: 1초 시트 + 큰 키프레임 4장
S=/tmp/claude-0/-home-claude/1c64d13a-a2c2-56a3-8d08-41e2806e9f6c/scratchpad/stub; R=$S/$1; mkdir -p $R; cp $S/sheet.png $R/sheet.png
for t in 0 1 3 5.5 8.5 12; do ffmpeg -loglevel error -y -ss $t -i out/stub-9x16.mp4 -frames:v 1 -vf scale=540:-1 $R/k$t.png; done
ffmpeg -loglevel error -y -i $R/k0.png -i $R/k1.png -i $R/k3.png -filter_complex hstack=3 $R/big-a.png
ffmpeg -loglevel error -y -i $R/k5.5.png -i $R/k8.5.png -i $R/k12.png -filter_complex hstack=3 $R/big-b.png
rm $R/k*.png; ls $R
