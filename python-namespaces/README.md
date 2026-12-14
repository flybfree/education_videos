# Python namespaces and scope — Manim explainer

A narrated, six-scene Manim video covering Python namespaces, LEGB name lookup, function assignment rules, `global`/`nonlocal`, class attributes versus method scope, and module namespaces/import bindings.

## Output

`video-output/python-namespaces-explained.mp4` — 1280×720, 30 fps, with loudness-normalized Kokoro narration (`b_jarvis`).

## Project files

- `namespace_video.py` — Manim scenes.
- `plan.md` — narrative arc and full voiceover script.
- `assets/narration/01.wav` … `06.wav` — narration segments aligned to the six scenes.
- `render.sh` — renders all scenes and concatenates them.

## Render

Requires Docker and `ffmpeg` on the host. From this directory:

```bash
./render.sh
```

The script uses the Manim Community Docker image and writes scene clips under `media/` and the combined MP4 under `video-output/`.
