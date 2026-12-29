#!/bin/bash
# いろいろな遊び方で最後まで通す。 matrix.sh <index.html> <声の一覧> <声.f32>
D=$(dirname "$0"); for w in real word long wrong; do for s in 1 2 3 4 5 6; do echo "$w $s"; done; done > /tmp/mx; for w in noise quiet tap deny; do for s in 1 2 3; do echo "$w $s"; done; done >> /tmp/mx
xargs -P 4 -L 1 sh -c 'timeout 100 node '"$D"'/sim.js '"$1"' $0 $1 '"$2"' '"$3"' 2>&1 | tail -1 | cut -c1-600' < /tmp/mx | sort
