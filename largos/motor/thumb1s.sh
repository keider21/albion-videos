#!/bin/bash
# bash thumb1s.sh <miniatura.png> <entrada.mp4> <salida.mp4> : antepone 1 s de miniatura (Facebook la toma como portada)
ffmpeg -y -loglevel error -loop 1 -framerate 30 -t 1 -i "$1" -f lavfi -t 1 -i anullsrc=r=96000:cl=mono -i "$2" -filter_complex "[0:v]scale=1920:1080,setsar=1,format=yuv420p[t];[2:v]setsar=1,format=yuv420p[v];[1:a][2:a]concat=n=2:v=0:a=1[a];[t][v]concat=n=2:v=1:a=0[vv]" -map "[vv]" -map "[a]" -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 192k -movflags +faststart "$3"
