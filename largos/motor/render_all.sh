#!/bin/bash
# bash render_all.sh <carpeta_arma> <nombre_salida.mp4>   (4 trozos en paralelo, mezcla voz+música)
H=$(realpath $1); OUT=$2; M=$(dirname $(realpath $0))
cd $M && ls node_modules >/dev/null 2>&1 || ln -sf /home/user/node_modules node_modules 2>/dev/null
T=$(python3 -c "import json;print(json.load(open('$H/cfg.json'))['total'])")
python3 $M/musica.py $H
mkdir -p $H/parts; N=4
for i in $(seq 0 $((N-1))); do
 a=$(python3 -c "print(round($T*$i/$N,3))"); b=$(python3 -c "print(round($T*($i+1)/$N,3))")
 node $M/render.js $H $a $b $H/parts/p$i.mp4 > $H/parts/log$i.txt 2>&1 &
done; wait
for i in $(seq 0 $((N-1))); do echo "file 'parts/p$i.mp4'" ; done > $H/parts/list.txt
cd $H && ffmpeg -y -loglevel error -f concat -safe 0 -i parts/list.txt -c copy video_mudo.mp4
ffmpeg -y -loglevel error -i video_mudo.mp4 -i voz.wav -i musica.wav -filter_complex "[1:a]volume=1.0[v];[2:a]volume=0.09[m];[v][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest $OUT
echo DONE $OUT
