#!/bin/zsh
# final_post_gpu.sh: TILT final POST after the 4K render (2026-12-05). Same look/settings as final_4k.sh, but:
#   - meltdown feedback + acid on the GPU (meltdown_post_gpu.py, acid_post_gpu.py): one process per section, no chunks/seams
#   - GPU steps run one section at a time; CPU encodes (crop -> CRT -> ProRes, 16:9 + 9:16) run one at a time alongside
# Resumable: a finished GPU step (full frame count) or encode (.done marker) is skipped. boot + life1 encodes already exist.
# Then assemble: 16:9 ProRes 422 HQ master w/ 24-bit master audio, 4K H.264, 1080x1920 H.264.
B=/Volumes/music/blender/tilt_motion_01; F=/Volumes/music/blender/tilt_maze_renders/final
FF=/opt/homebrew/bin/ffmpeg; GPY=~/tools/tilt_gpu_venv/bin/python
MASTER="/Volumes/music/sessions/WIP (ACTIVE)/mrwobbles Project/112626_tilt.wav"
SIG=3; k=4; eval "$(grep -E '^(CRT=|K=|O=|ON=|OFF=|P=)' $B/encode_assemble.sh)"; CRT16=$CRT; OFF16=$OFF
SIG=3; k=2; eval "$(grep -E '^(CRT=|K=|O=|ON=|OFF=|P=)' $B/encode_assemble.sh)"; CRTV=$CRT; OFFV=$OFF
log() { echo "$(date '+%F %T') $*" | tee -a $F/progress.txt; }
count() { find $1 -name 'f_*.png' -size +0 2>/dev/null | wc -l | tr -d ' '; }

enc() {   # enc <section> <first_frame> <src_dir>
  local s=$1 f0=$2 src=$3 X16="" XV=""
  [ -f $F/seg_$s.done ] && { log "encode $s already done"; return; }
  [ $s = meltdown ] && { X16=",$OFF16"; XV=",$OFFV"; }
  log "encode $s"
  $FF -loglevel error -y -framerate 30 -start_number $f0 -i $src/f_%04d.png -filter_complex "[0]crop=3840:2160:0:840,${CRT16}${X16},format=yuv422p10le" -c:v prores_ks -profile:v 3 -r 30 $F/seg16_$s.mov 2> $F/$s/enc16.log || { log "FAIL enc16 $s"; return 1; }
  $FF -loglevel error -y -framerate 30 -start_number $f0 -i $src/f_%04d.png -filter_complex "[0]crop=2160:3840:840:0,scale=1080:1920:flags=lanczos,${CRTV}${XV},format=yuv422p10le" -c:v prores_ks -profile:v 3 -r 30 $F/segv_$s.mov 2> $F/$s/encv.log || { log "FAIL encv $s"; return 1; }
  touch $F/seg_$s.done; log "encoded $s"
}
EPID=""
queue_enc() {   # run encodes one after another in the background, overlapping the GPU work
  local prev=$EPID
  ( if [ -n "$prev" ]; then while kill -0 $prev 2>/dev/null; do sleep 5; done; fi; enc "$@" ) &
  EPID=$!
}

log "POST-GPU START on $(scutil --get ComputerName)"
touch $F/seg_boot.done $F/seg_life1.done      # encoded 2026-12-03/04 by final_4k.sh
queue_enc reset 52 $F/reset/raw

for spec in drop1:33:1697 drop2:81:1491 descent:110:566 meltdown:121:926; do
  IFS=: read s b0 n <<< "$spec"; src=$F/$s/raw
  if [ $s = meltdown ]; then
    if [ $(count $F/$s/fb) -lt $n ]; then log "feedback $s"; $GPY $B/meltdown_post_gpu.py $src $F/$s/fb 1 >> $F/$s/post.log 2>&1 || { log "FAIL fb $s"; exit 1; }; fi
    src=$F/$s/fb
  fi
  if [ $(count $F/$s/acid) -lt $n ]; then
    log "acid $s ($n frames)"; $GPY $B/acid_post_gpu.py $src $F/$s/acid $b0 BTHA >> $F/$s/post.log 2>&1 || { log "FAIL acid $s"; exit 1; }
    tail -1 $F/$s/post.log >> $F/progress.txt
  fi
  queue_enc $s 1 $F/$s/acid
done
log "GPU post done, waiting for encodes"
while kill -0 $EPID 2>/dev/null; do sleep 10; done
for s in boot life1 drop1 reset drop2 descent meltdown; do [ -f $F/seg_$s.done ] || { log "missing encode $s, not assembling"; exit 1; }; done

: > $F/list16.txt; : > $F/listv.txt
for s in boot life1 drop1 reset drop2 descent meltdown; do echo "file '$F/seg16_$s.mov'" >> $F/list16.txt; echo "file '$F/segv_$s.mov'" >> $F/listv.txt; done
log "assemble master"
$FF -loglevel error -y -f concat -safe 0 -i $F/list16.txt -i "$MASTER" -map 0:v -map 1:a -c:v copy -c:a pcm_s24le -shortest $F/TILT_visualizer_master_prores.mov || { log "FAIL master"; exit 1; }
log "encode vertical"
$FF -loglevel error -y -f concat -safe 0 -i $F/listv.txt -i "$MASTER" -map 0:v -map 1:a -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a aac -b:a 320k -shortest -movflags +faststart $F/TILT_visualizer_1080_vertical.mp4 || log "FAIL vertical"
log "encode 4k h264"
$FF -loglevel error -y -i $F/TILT_visualizer_master_prores.mov -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a aac -b:a 320k -movflags +faststart $F/TILT_visualizer_4k_horizontal.mp4 || log "FAIL 4k"
log "DONE"
