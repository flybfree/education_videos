#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
image="manimcommunity/manim:v0.19.0"
scenes=(Scene1Idea Scene2Countdown Scene3Factorial Scene4Code Scene5Checklist)

# Render the five narrated scene clips in the pinned Manim container.
docker run --rm -v "$PWD:/workspace" -w /workspace "$image" \
  manim -qm --renderer=cairo --verbosity ERROR --progress_bar none \
  recursion.py "${scenes[@]}"

mkdir -p video-output
concat_list="$PWD/video-output/concat.txt"
final_video="$PWD/video-output/recursion-explained.mp4"
: > "$concat_list"
for scene in "${scenes[@]}"; do
  clip="$PWD/media/videos/recursion/720p30/${scene}.mp4"
  test -s "$clip"
  printf "file '%s'\n" "$clip" >> "$concat_list"
done

ffmpeg -hide_banner -v error -y -f concat -safe 0 -i "$concat_list" \
  -i recursion.srt -map 0:v:0 -map 0:a:0 -map 1:0 \
  -c:v copy -c:a copy -c:s mov_text \
  -metadata title='Recursion: A Function That Calls Itself' \
  -metadata:s:s:0 language=eng -movflags +faststart "$final_video"
rm "$concat_list"
