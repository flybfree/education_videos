#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
image="manimcommunity/manim:stable"
scenes=(Scene1 Scene2 Scene3 Scene4 Scene5 Scene6)

docker run --rm -v "$PWD:/workspace" -w /workspace "$image" \
  manim -qm --renderer=cairo --verbosity ERROR --progress_bar none \
  --disable_caching namespace_video.py "${scenes[@]}"

mkdir -p video-output
concat_list="$PWD/video-output/concat.txt"
raw_video="$PWD/video-output/.python-namespaces-raw.mp4"
final_video="$PWD/video-output/python-namespaces-explained.mp4"
: > "$concat_list"
for scene in "${scenes[@]}"; do
  clip="$PWD/media/videos/namespace_video/720p30/${scene}.mp4"
  test -s "$clip"
  printf "file '%s'\n" "$clip" >> "$concat_list"
done

ffmpeg -hide_banner -v error -y -f concat -safe 0 -i "$concat_list" \
  -c copy -movflags +faststart "$raw_video"
ffmpeg -hide_banner -v error -y -i "$raw_video" \
  -map 0:v:0 -map 0:a:0 -c:v copy \
  -af 'loudnorm=I=-18:TP=-2:LRA=7' -ar 48000 -c:a aac -b:a 192k \
  -movflags +faststart "$final_video"
rm "$concat_list" "$raw_video"
