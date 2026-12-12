#!/bin/bash
# zm.sh QNUM PAGE x y w h [tag]  (coords in 85-dpi page image pixels) -> zoomed crop at 170 dpi
q=$((10#$1)); p=$2; x=$3; y=$4; w=$5; h=$6; tag=${7:-z}
cd /home/user/quantitative
if [ $q -le 50 ]; then s=$(( (q-1)/10*10+1 )); e=$((s+9)); f="$s-$e Quest No_Siyapathsewana.pdf"; off=$((q-s));
elif [ $q -le 55 ]; then f="51-55 Quest No_Siyapathsewana.pdf"; off=$((q-51));
else s=$(( (q-56)/10*10+56 )); e=$((s+9)); f="$s-$e.pdf"; off=$((q-s)); fi
pg=$((off*9+p))
out=/tmp/claude-0/s/945788711196/scratchpad/zoom/$tag
mkdir -p $(dirname $out)
pdftoppm -r 170 -jpeg -singlefile -f $pg -l $pg -x $((x*2)) -y $((y*2)) -W $((w*2)) -H $((h*2)) "$f" $out
echo $out.jpg
