#!/usr/bin/env bash
# werk narrator FX: user pick "C + B, push B harder" (2026-11-10). Usage: voice_fx.sh in.wav out.wav
set -euo pipefail
in=$1; out=$2
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
ffmpeg -y -loglevel error -i "$in" -f lavfi -t "$dur" -i "anoisesrc=color=brown:amplitude=0.014:sample_rate=24000" -filter_complex "
[0]asetrate=24000*0.866,aresample=24000,atempo=1.1547,
highpass=f=150,lowpass=f=5000,
acompressor=threshold=-24dB:ratio=8:attack=2:release=50,
volume=4.5,asoftclip=type=atan:threshold=0.4,
acrusher=bits=8:mix=0.4:mode=log,
equalizer=f=1800:t=q:w=1.2:g=4,
volume=0.55[v];
[1]highpass=f=200,lowpass=f=3000[n];
[v][n]amix=inputs=2:duration=first:weights=1 1,volume=6.5,alimiter=limit=0.89" "$out"
