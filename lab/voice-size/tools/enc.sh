set -e
rm -rf enc; mkdir -p enc
for f in wav/*.wav; do b=$(basename $f .wav)
 for br in 12 16 24 32 48; do mkdir -p enc/opus$br; ffmpeg -loglevel error -y -i $f -c:a libopus -b:a ${br}k -application voip -ar 24000 -ac 1 enc/opus$br/$b.ogg; done
 for br in 32 48 64 96; do mkdir -p enc/mp3_$br; ffmpeg -loglevel error -y -i $f -c:a libmp3lame -b:a ${br}k -ar 24000 -ac 1 enc/mp3_$br/$b.mp3; done
 mkdir -p enc/mp3_192_48k; ffmpeg -loglevel error -y -i $f -c:a libmp3lame -b:a 192k -ar 48000 -ac 1 enc/mp3_192_48k/$b.mp3
 for br in 32 48 64; do mkdir -p enc/aac$br; ffmpeg -loglevel error -y -i $f -c:a aac -b:a ${br}k -ar 24000 -ac 1 enc/aac$br/$b.m4a; done
done
