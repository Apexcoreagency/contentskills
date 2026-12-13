#!/bin/bash
# par.sh url outdir nframes mode workers
url=$1; out=$2; n=$3; mode=$4; w=${5:-4}; step=$(( (n + w - 1) / w ))
for ((k=0;k<w;k++)); do s=$((k*step)); e=$(( s+step < n ? s+step : n )); node "$(dirname "$0")/render2.js" "$url" "$out" $s $e $mode & done; wait
