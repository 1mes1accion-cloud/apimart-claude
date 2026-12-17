#!/usr/bin/env bash
# Monta el clip por planos: metraje real del MAIN + 4 vuelos de seedance + metraje real.
# Uso: bash montar.sh MAIN.mp4 B.mp4 C.mp4 D.mp4 E.mp4 salida.mp4 [ancho alto]
# Por defecto 854x480 (borradores). Para el final a 1080p: 1920 1080.
set -euo pipefail
MAIN=$1; shift; SHOTS=("$1" "$2" "$3" "$4"); shift 4; OUT=$1; W=${2:-854}; H=${3:-480}
T=$(mktemp -d)
V="scale=$W:$H,setsar=1,fps=25"
ffmpeg -v error -y -ss 23.5 -i "$MAIN" -t 1.5  -an -vf "$V" -c:v libx264 -crf 18 -pix_fmt yuv420p "$T/a.mp4"   # despegue real hasta el seg. 25
ffmpeg -v error -y -ss 25.0 -i "$MAIN" -t 2.38 -an -vf "$V" -c:v libx264 -crf 18 -pix_fmt yuv420p "$T/z.mp4"   # descongelado real
: > "$T/list.txt"; echo "file '$T/a.mp4'" >> "$T/list.txt"
for i in 0 1 2 3; do
  skip=$([ $i -eq 0 ] && echo 0 || echo 1)   # el primer fotograma de C, D y E repite el último del plano anterior
  ffmpeg -v error -y -i "${SHOTS[$i]}" -an -vf "trim=start_frame=$skip,setpts=(PTS-STARTPTS)/1.8,$V" -c:v libx264 -crf 18 -pix_fmt yuv420p "$T/s$i.mp4"
  echo "file '$T/s$i.mp4'" >> "$T/list.txt"
done
echo "file '$T/z.mp4'" >> "$T/list.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$T/list.txt" -c copy "$T/v.mp4"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$T/v.mp4")
ffmpeg -v error -y -i "$T/v.mp4" -ss 23.5 -i "$MAIN" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest \
  -af "afade=t=out:st=$(python3 -c "print($D-0.6)"):d=0.6" "$OUT"
rm -rf "$T"; echo "$OUT ($D s)"
