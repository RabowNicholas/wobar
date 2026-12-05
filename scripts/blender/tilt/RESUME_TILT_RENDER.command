#!/bin/zsh
# RESUME_TILT_RENDER.command: double-click (or run in Terminal) on any Mac with this drive plugged in.
# Finishes the TILT final RENDER (drop2, descent, meltdown raw frames). Same settings as final_4k.sh / final_4k_render.sh.
# Works wherever the drive mounts. Resumable: finished frames are skipped, so it's safe to stop and run again.
# Needs Blender 5.2.x (the render was started on 5.2.2). Set BLENDER=/path/to/Blender to override the search.
HERE=${0:A:h}; ROOT=${HERE:h}          # .../blender
B=$HERE; F=$ROOT/tilt_maze_renders/final
BL=${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}
if [ ! -x "$BL" ]; then app=$(mdfind "kMDItemCFBundleIdentifier == 'org.blenderfoundation.blender'" | head -1); BL="$app/Contents/MacOS/Blender"; fi
[ -x "$BL" ] || { echo "Blender not found. Install Blender 5.2 or run: BLENDER=/path/to/Blender $0"; exit 1; }
echo "Blender: $("$BL" --version | head -1)"; echo "Output:  $F"; echo "Log:     $F/progress.txt"
echo "$(date '+%F %T') RESUME on $(scutil --get ComputerName 2>/dev/null || hostname) with $("$BL" --version | head -1)" >> $F/progress.txt
for spec in drop2:1:1491 descent:1:566 meltdown:1:926; do
  IFS=: read s f0 f1 <<< "$spec"
  mkdir -p $F/$s/raw; find $F/$s/raw -name 'f_*.png' -size 0 -delete
  have=$(find $F/$s/raw -name 'f_*.png' -size +0 | wc -l | tr -d ' ')
  if [ $have -ge $((f1-f0+1)) ]; then echo "$s already done"; continue; fi
  echo "$(date '+%F %T') render $s $f0-$f1 (have $have)" | tee -a $F/progress.txt
  caffeinate -dims "$BL" -b $B/R_$s.blend --python-expr "import bpy; s=bpy.context.scene; r=s.render; s.camera.data.sensor_fit='HORIZONTAL'; r.resolution_x,r.resolution_y=3840,3840; r.resolution_percentage=100; s.eevee.taa_render_samples=32; r.filepath='$F/$s/raw/f_'; r.image_settings.file_format='PNG'; r.image_settings.compression=15; r.use_overwrite=False; r.use_placeholder=True; s.frame_start,s.frame_end=$f0,$f1" -a >> $F/$s/render.log 2>&1
  n=$(find $F/$s/raw -name 'f_*.png' -size +0 | wc -l | tr -d ' ')
  echo "$(date '+%F %T') rendered $s $n/$((f1-f0+1))" | tee -a $F/progress.txt
done
echo "$(date '+%F %T') RENDER-ONLY DONE" | tee -a $F/progress.txt
