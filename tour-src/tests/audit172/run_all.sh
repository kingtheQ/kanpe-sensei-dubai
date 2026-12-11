#!/bin/sh
# タスク172: 14ページを6つに分けて並列に測る。使い方: sh tour-src/tests/audit172/run_all.sh 出力の接頭辞(例 /tmp/m172/after)
P="$1"; D=$(dirname "$0")
for g in "nbo" "doha rovaniemi" "athens rome zurich" "frankfurt london lisbon" "newyork honolulu sydney" "singapore bangkok"; do
  n=$(echo $g | tr ' ' _); python3 "$D/measure172.py" "${P}_$n.json" $g > "${P}_$n.log" 2>&1 &
done
wait
tail -qn1 "${P}"_*.log
