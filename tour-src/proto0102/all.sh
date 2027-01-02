# all.sh <リポジトリの根> <作業の置き場>
set -e
R=$(cd "$1" && pwd); mkdir -p "$2/out"; W=$(cd "$2" && pwd); H=$(cd "$(dirname "$0")" && pwd)
for c in NBO JFK HNL LON SIN; do (node $H/snap.js $R $c $W/rec_$c.json > /dev/null; rm -f $W/rec_$c.json.run.js) & done; wait
[ -f $W/out/index.json ] || python3 -B $H/pack.py $R $W
python3 -B $H/make.py $R $W
