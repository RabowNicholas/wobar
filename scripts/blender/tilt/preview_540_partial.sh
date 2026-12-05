#!/bin/zsh
# preview_540_partial.sh: full-length 960x540 TILT preview from the FINAL raw frames rendered so far
# (no acid/CRT post), filling the not-yet-rendered tail from TILT_full_v3_preview.mp4. Master audio.
# Timeline: section frame f sits at (b0-1)*240/140 + (f-1)/30 s. Safe to run while the render is going (nice'd).
F=/Volumes/music/blender/tilt_maze_renders/final; FF=/opt/homebrew/bin/ffmpeg
V3=/Volumes/music/blender/tilt_maze_renders/full/TILT_full_v3_preview.mp4
MASTER="/Volumes/music/sessions/WIP (ACTIVE)/mrwobbles Project/112626_tilt.wav"
T=$F/preview/p540; mkdir -p $T; : > $T/list.txt
ENC=(-c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -r 30 -video_track_timescale 15360)
VF="crop=3840:2160:0:840,scale=960:540:flags=bicubic,setsar=1"
# drop2: only the contiguous frames finished so far (skip the one in progress)
n2=$(ls $F/drop2/raw | grep -E '^f_[0-9]{4}\.png$' | sort | tail -1 | sed 's/f_0*//;s/.png//'); n2=$((n2-1))
for spec in boot:1:1:1029 life1:21:1:617 drop1:33:1:1697 reset:65:52:823 drop2:81:1:$n2; do
  IFS=: read s b0 f0 f1 <<< "$spec"
  echo "$(date '+%T') $s $f0-$f1"
  nice -n 10 $FF -loglevel error -y -framerate 30 -start_number $f0 -i $F/$s/raw/f_%04d.png -frames:v $((f1-f0+1)) -vf "$VF" $ENC $T/$s.mp4 || exit 1
  echo "file '$T/$s.mp4'" >> $T/list.txt
done
# tail from v3: starts where drop2's last rendered frame ends
tstart=$(( 80*240.0/140 + n2/30.0 ))
echo "$(date '+%T') v3 tail from ${tstart}s"
nice -n 10 $FF -loglevel error -y -ss $tstart -i $V3 -an -vf "scale=960:540,setsar=1" $ENC $T/tail_v3.mp4 || exit 1
echo "file '$T/tail_v3.mp4'" >> $T/list.txt
OUT=$F/preview/TILT_full_final_partial_540.mp4
$FF -loglevel error -y -f concat -safe 0 -i $T/list.txt -i "$MASTER" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart $OUT || exit 1
echo "$(date '+%T') DONE $OUT (final frames to drop2 f$n2 @ ${tstart}s, v3 after)"
open -a "QuickTime Player" $OUT
