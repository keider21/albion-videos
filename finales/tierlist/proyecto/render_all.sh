# 3 trozos en paralelo y unión sin audio
cd "$(dirname "$0")"; export NODE_PATH="$(cygpath -w "$PWD/../../herramientas/node_modules")"
T=$(python -c "import json;print(round(json.load(open('cfg.json',encoding='utf8'))['total']*30))"); N=3; mkdir -p parts; : > parts/list.txt
for i in 0 1 2; do node render.js $((T*i/N)) $((T*(i+1)/N)) parts/p$i.mp4 > parts/log$i.txt 2>&1 & done; wait
for i in 0 1 2; do grep -q '^OK' parts/log$i.txt || { echo FALLO trozo $i; cat parts/log$i.txt; exit 1; }; echo "file p$i.mp4" >> parts/list.txt; done
ffmpeg -y -loglevel error -f concat -safe 0 -i parts/list.txt -c copy -movflags +faststart tierlist_v2.mp4 && ffprobe -v error -show_entries format=duration,size -of default=nw=1 tierlist_v2.mp4
