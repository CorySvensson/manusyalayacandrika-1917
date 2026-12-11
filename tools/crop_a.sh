#!/bin/sh
# Pass A helper: 400-dpi crop of a region given in 300-dpi page coordinates.
# Usage: tools/crop_a.sh PAGE X Y W H NAME   -> passA/crops/NAME.png
set -e
P=$1; X=$2; Y=$3; W=$4; H=$5; N=$6
pdftoppm -f $P -l $P -r 400 -gray -png -x $((X*4/3)) -y $((Y*4/3)) -W $((W*4/3)) -H $((H*4/3)) -singlefile source/scan.pdf passA/crops/$N
echo passA/crops/$N.png
