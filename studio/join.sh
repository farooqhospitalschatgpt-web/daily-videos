#!/bin/sh
# sh join.sh out.mp4 : joins s0.mp4 + s1.mp4 and adds mix.wav
printf "file s0.mp4\nfile s1.mp4\n" > l.txt
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -movflags +faststart -shortest $1
ffprobe -v error -show_entries stream=codec_type,width,height,duration:format=duration,size -of compact $1
