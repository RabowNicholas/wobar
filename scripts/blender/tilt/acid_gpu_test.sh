#!/bin/zsh
# acid_gpu_test.sh <section> <b0> <first_frame> <n>: run CPU (acid_post_fast.py) and GPU (acid_post_gpu.py) on the same
# n final raw frames, time both, then compare. Output in tilt_maze_renders/final/acid_gpu_test/<section>_<first>/
s=$1; b0=$2; f0=$3; n=$4
B=/Volumes/music/blender/tilt_motion_01; F=/Volumes/music/blender/tilt_maze_renders/final
T=$F/acid_gpu_test/${s}_$f0; rm -rf $T; mkdir -p $T/in
for ((fr=f0; fr<f0+n; fr++)); do ln -s $F/$s/raw/$(printf 'f_%04d.png' $fr) $T/in/; done
bar=$(( b0 + (f0 - 1) / 30.0 / (240.0 / 140) ))
GPY=~/tools/tilt_gpu_venv/bin/python; CPY=/Library/Frameworks/Python.framework/Versions/3.10/bin/python3
echo "== $s frames $f0-$((f0+n-1)) bar $bar"
echo "-- GPU"; /usr/bin/time -l $GPY $B/acid_post_gpu.py $T/in $T/gpu $bar BTHA 2>&1 | grep -E "acid post done|maximum resident"
echo "-- CPU"; /usr/bin/time -l $CPY $B/acid_post_fast.py $T/in $T/cpu $bar BTHA 2>&1 | grep -E "acid post done|real|maximum resident"
$GPY - $T <<'EOF'
import sys, os, numpy as np
from PIL import Image
T = sys.argv[1]; fs = sorted(os.listdir(f"{T}/cpu")); rows = []
for f in fs:
    a = np.asarray(Image.open(f"{T}/cpu/{f}"), np.int16); b = np.asarray(Image.open(f"{T}/gpu/{f}"), np.int16)
    d = np.abs(a - b); mse = (d.astype(np.float64) ** 2).mean()
    rows.append((f, d.mean(), np.percentile(d, 99.9), d.max(), 10 * np.log10(255**2 / max(mse, 1e-9))))
for f, m, p, mx, ps in rows[::max(1, len(rows) // 6)] + [rows[-1]]:
    print(f"{f}  mean|d| {m:.3f}  p99.9 {p:.0f}  max {mx}  PSNR {ps:.1f} dB")
f = fs[-1]; a = Image.open(f"{T}/cpu/{f}"); b = Image.open(f"{T}/gpu/{f}")
sbs = Image.new("RGB", (a.width * 2, a.height)); sbs.paste(a, (0, 0)); sbs.paste(b, (a.width, 0))
sbs.resize((1920, 960)).save(f"{T}/compare_cpu_left_gpu_right.png")
d = np.abs(np.asarray(a, np.int16) - np.asarray(b, np.int16)).max(-1)
Image.fromarray(np.clip(d * 16, 0, 255).astype(np.uint8)).resize((960, 960)).save(f"{T}/diff_x16.png")
EOF
