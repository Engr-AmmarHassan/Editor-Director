#!/bin/sh
# inspect.sh video.mp4 -> contact sheet (sheet.jpg), loudness and frozen/black checks
ffmpeg -y -v error -i "$1" -vf "fps=2,scale=320:-1,tile=5x8" -frames:v 1 sheet.jpg
ffmpeg -i "$1" -af ebur128=peak=true -vf "blackdetect=d=0.4,freezedetect=n=0.001:d=1.5" -f null - 2>&1 | grep -E "black_start|freeze_start|I:|Peak:" | tail -8
