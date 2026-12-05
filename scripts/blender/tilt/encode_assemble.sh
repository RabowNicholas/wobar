#!/bin/zsh
# encode + assemble only (${SIG} fix). usage: encode_assemble.sh <tag> <height>
tag=$1; H=$2
B=/Volumes/music/blender/tilt_motion_01; F=/Volumes/music/blender/tilt_maze_renders/full/$tag; mkdir -p $F
FF=/opt/homebrew/bin/ffmpeg; k=$(( H / 540 )); SIG=1.5; [ $k -ge 2 ] && SIG=3
CRT="format=gbrp,split=3[a][b][c];[b]gblur=sigma=${SIG}[g];[c]lutrgb=r='clip((val-70)*1.5,0,255)':g='clip((val-70)*1.5,0,255)':b='clip((val-70)*1.5,0,255)',gblur=sigma=$((7*k))[w];[a][g]blend=all_mode=screen:all_opacity=0.175[ag];[ag][w]blend=all_mode=screen:all_opacity=0.5,geq=r='r(X,Y)*(1-0.09*lt(mod(Y,3*$k),$k))':g='g(X,Y)*(1-0.09*lt(mod(Y,3*$k),$k))':b='b(X,Y)*(1-0.09*lt(mod(Y,3*$k),$k))',lenscorrection=k1=0.02:k2=0.005,vignette=angle=0.3"
K="clip((T-0.25)/1.8-0.45*hypot((X-W/2)/(W/2),(Y-H/2)/(H/2))+0.2,0,1)"; O="(X+14*$k*sin(Y*0.045/$k+T*31)*exp(-(T-0.25)/0.45)*gte(T,0.25))"; P="22*exp(-abs(T-0.27)/0.05)"
ON="geq=r='gte(T,0.2)*(r($O,Y)*$K*(1+0.35*exp(-(T-0.25)/0.9))+$P)':g='gte(T,0.2)*(g($O,Y)*$K*(1+0.35*exp(-(T-0.25)/0.9))+$P)':b='gte(T,0.2)*(b($O,Y)*$K*(1+0.35*exp(-(T-0.25)/0.9))+$P)'"
OFF="geq=r='if(lt(T,29.23),r(X,Y),lte(abs(Y-H/2),H/2*clip(1-(T-29.23)/0.25,0.004,1))*lte(abs(X-W/2),W/2*clip(1-(T-29.5)/0.35,0.004,1))*(r(X,Y)+200*clip((T-29.23)/0.3,0,1))*clip(1-(T-29.95)/0.5,0,1))':g='if(lt(T,29.23),g(X,Y),lte(abs(Y-H/2),H/2*clip(1-(T-29.23)/0.25,0.004,1))*lte(abs(X-W/2),W/2*clip(1-(T-29.5)/0.35,0.004,1))*(g(X,Y)+190*clip((T-29.23)/0.3,0,1))*clip(1-(T-29.95)/0.5,0,1))':b='if(lt(T,29.23),b(X,Y),lte(abs(Y-H/2),H/2*clip(1-(T-29.23)/0.25,0.004,1))*lte(abs(X-W/2),W/2*clip(1-(T-29.5)/0.35,0.004,1))*(b(X,Y)+170*clip((T-29.23)/0.3,0,1))*clip(1-(T-29.95)/0.5,0,1))'"
for v in N_boot_dev O_life1_v5 V_drop1_full Q_reset_v2 W_drop2_full S_descent U_meltdown; do
  src=$F/$v; X=""; [ $v = N_boot_dev ] && X=",$ON"; [ $v = U_meltdown ] && { src=$F/U_meltdown_post; X=",$OFF"; }
  $FF -loglevel error -y -framerate 30 -i $src/f_%04d.png -filter_complex "[0]$CRT$X,format=yuv420p" -c:v libx264 -crf 12 -preset medium $F/$v.mp4
  echo "$(date) encoded $v" >> $F/progress.txt
done
/opt/homebrew/bin/python3 $B/assemble_full.py /Volumes/music/blender/tilt_maze_renders/full/TILT_full_$tag.mp4 boot=$F/N_boot_dev.mp4@1 life1=$F/O_life1_v5.mp4@21 drop1=$F/V_drop1_full.mp4@33 reset=$F/Q_reset_v2.mp4@65 drop2=$F/W_drop2_full.mp4@81 descent=$F/S_descent.mp4@110 meltdown=$F/U_meltdown.mp4@121 >> $F/progress.txt 2>&1
echo "$(date) DONE TILT_full_$tag.mp4" >> $F/progress.txt
