#!/bin/bash
# encode.sh <frames dir> <music.m4a> <out prefix>   -> prefix.mp4, prefix-loop.gif, prefix-cover.jpg, prefix-end-card.jpg
set -e; F=$1; M=$2; P=$3
ffmpeg -v error -y -framerate 30 -i $F/f%04d.png -i $M -vf "hqdn3d=1.5:1.5:4:4" -c:v libx264 -preset slow -crf 21 -pix_fmt yuv420p -profile:v high -movflags +faststart -c:a aac -b:a 192k -shortest $P.mp4
ffmpeg -v error -y -framerate 30 -i $F/f%04d.png -vf "fps=12,scale=432:-1:flags=lanczos,hqdn3d=4:4:8:8,split[a][b];[a]palettegen=max_colors=96:stats_mode=diff[p];[b][p]paletteuse=dither=none:diff_mode=rectangle" -loop 0 $P-loop.gif
N=$(ls $F | wc -l); ffmpeg -v error -y -i $F/f0135.png -q:v 2 $P-cover.jpg; ffmpeg -v error -y -i $F/f$(printf %04d $((N-15))).png -q:v 2 $P-end-card.jpg
