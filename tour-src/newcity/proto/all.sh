# 試作ページを作る: all.sh 町 町 ...  (NCW=作業の置き場。中に s_<町>=写し ができていること)
set -e
W=${NCW:-/home/user/nc}; H=$(cd "$(dirname "$0")" && pwd); mkdir -p $W/proto/out
for c in "$@"; do I=$(python3 -B -c "import sys;sys.path.insert(0,'$H/..');import nckit;print(nckit.City('$c').c['iata'])"); node $H/snap.js $W/s_$c $I $W/proto/rec_$c.json; rm -f $W/proto/rec_$c.json.run.js; done
python3 -B $H/pack.py "$@"; python3 -B $H/make.py "$@"
