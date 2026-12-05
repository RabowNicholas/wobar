#!/bin/zsh
# final_4k.sh: TILT final. One 3840x3840 square render (R_ realism blends, horizontal FOV locked = approved 16:9 framing),
# post on the square (meltdown feedback, acid, chunked in parallel), then crop per format and CRT AFTER the crop:
#   16:9 3840x2160 ProRes 422 HQ master + 4K H.264, and 9:16 1080x1920 H.264. Resumable: existing frames are skipped.
cd /Volumes/music/blender/tilt_motion_01
B=$PWD; F=/Volumes/music/blender/tilt_maze_renders/final; mkdir -p $F; PY=/opt/homebrew/bin/python3; FF=/opt/homebrew/bin/ffmpeg
MASTER="/Volumes/music/sessions/WIP (ACTIVE)/mrwobbles Project/112626_tilt.wav"
SIG=3; k=4; eval "$(grep -E '^(CRT=|K=|O=|ON=|OFF=|P=)' $B/encode_assemble.sh)"; CRT16=$CRT; ON16=$ON; OFF16=$OFF
SIG=3; k=2; eval "$(grep -E '^(CRT=|K=|O=|ON=|OFF=|P=)' $B/encode_assemble.sh)"; CRTV=$CRT; ONV=$ON; OFFV=$OFF
: > $F/list16.txt; : > $F/listv.txt; echo "$(date '+%F %T') START" >> $F/progress.txt
for spec in boot:1:1:21 life1:21:21:33 drop1:33:33:66 reset:65:66:81 drop2:81:81:110 descent:110:110:121 meltdown:121:121:139; do
  IFS=: read s b0 w0 w1 <<< "$spec"
  f0=$($PY -c "print(round(($w0-$b0)*240/140*30)+1)"); f1=$($PY -c "print(round(($w1-$b0)*240/140*30))")
  mkdir -p $F/$s/raw
  echo "$(date '+%F %T') render $s $f0-$f1" >> $F/progress.txt
  /Applications/Blender.app/Contents/MacOS/Blender -b $B/R_$s.blend --python-expr "import bpy; s=bpy.context.scene; r=s.render; s.camera.data.sensor_fit='HORIZONTAL'; r.resolution_x,r.resolution_y=3840,3840; r.resolution_percentage=100; s.eevee.taa_render_samples=32; r.filepath='$F/$s/raw/f_'; r.image_settings.file_format='PNG'; r.image_settings.compression=15; r.use_overwrite=False; r.use_placeholder=True; s.frame_start,s.frame_end=$f0,$f1" -a >> $F/$s/render.log 2>&1
  ( src=$F/$s/raw
    if [ $s = meltdown ]; then echo "$(date '+%F %T') feedback $s" >> $F/progress.txt; $PY $B/post_chunks.py melt $src $F/$s/fb $f0 $f1 $b0 4 60 >> $F/$s/post.log 2>&1 || echo "FAIL fb $s" >> $F/progress.txt; src=$F/$s/fb; fi
    case $s in drop1|drop2|descent|meltdown) echo "$(date '+%F %T') acid $s" >> $F/progress.txt; $PY $B/post_chunks.py acid $src $F/$s/acid $f0 $f1 $b0 4 120 >> $F/$s/post.log 2>&1 || echo "FAIL acid $s" >> $F/progress.txt; src=$F/$s/acid;; esac
    X16=""; XV=""; [ $s = boot ] && { X16=",$ON16"; XV=",$ONV"; }; [ $s = meltdown ] && { X16=",$OFF16"; XV=",$OFFV"; }
    echo "$(date '+%F %T') encode $s" >> $F/progress.txt
    $FF -loglevel error -y -framerate 30 -start_number $f0 -i $src/f_%04d.png -filter_complex "[0]crop=3840:2160:0:840,${CRT16}${X16},format=yuv422p10le" -c:v prores_ks -profile:v 3 -r 30 $F/seg16_$s.mov 2> $F/$s/enc16.log || echo "FAIL enc16 $s" >> $F/progress.txt
    $FF -loglevel error -y -framerate 30 -start_number $f0 -i $src/f_%04d.png -filter_complex "[0]crop=2160:3840:840:0,scale=1080:1920:flags=lanczos,${CRTV}${XV},format=yuv422p10le" -c:v prores_ks -profile:v 3 -r 30 $F/segv_$s.mov 2> $F/$s/encv.log || echo "FAIL encv $s" >> $F/progress.txt
    echo "$(date '+%F %T') done $s" >> $F/progress.txt ) &
  echo "file '$F/seg16_$s.mov'" >> $F/list16.txt; echo "file '$F/segv_$s.mov'" >> $F/listv.txt
done
wait
echo "$(date '+%F %T') assemble" >> $F/progress.txt
$FF -loglevel error -y -f concat -safe 0 -i $F/list16.txt -i "$MASTER" -map 0:v -map 1:a -c:v copy -c:a pcm_s24le -shortest $F/TILT_visualizer_master_prores.mov
$FF -loglevel error -y -i $F/TILT_visualizer_master_prores.mov -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a aac -b:a 320k -movflags +faststart $F/TILT_visualizer_4k_horizontal.mp4
$FF -loglevel error -y -f concat -safe 0 -i $F/listv.txt -i "$MASTER" -map 0:v -map 1:a -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a aac -b:a 320k -shortest -movflags +faststart $F/TILT_visualizer_1080_vertical.mp4
echo "$(date '+%F %T') DONE" >> $F/progress.txt
