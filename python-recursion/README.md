# Python recursion — Manim explainer

A narrated five-scene introduction to recursion for a beginner Python class. It defines the base case and recursive case, traces `countdown(3)`, walks through `factorial(4)` as calls return, and closes with a recursion safety checklist.

## Output

`video-output/recursion-explained.mp4` — 1280×720, 30 fps, with Kokoro `b_jarvis` narration and embedded English captions.

## Project files

- `recursion.py` — Manim scenes.
- `plan.md` — narrative arc and visual direction.
- `narration.json` — scene-by-scene voiceover.
- `audio/scene1.wav` … `scene5.wav` — narration segments.
- `recursion.srt` — companion captions, also embedded in the MP4.
- `generate_audio.py` — recreates voice segments and SRT using the configured Kokoro service.
- `render.sh` — renders scenes and builds the final MP4.

## Render

Requires Docker and `ffmpeg` on the host. From this directory:

```bash
./render.sh
```

The script uses pinned Manim Community v0.19.0 and writes scene clips under `media/` and the final MP4 under `video-output/`.

To recreate narration first, run `python generate_audio.py` while the configured Kokoro service is reachable at `192.168.3.81:8880`.
