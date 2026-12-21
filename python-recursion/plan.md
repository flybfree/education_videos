# Recursion: A Function That Calls Itself

## Creative direction
A clear, classroom-friendly 16:9 explainer with a dark navy canvas, mint/cyan/yellow accents, large code, and animated call-stack cards. Motion should make the process visible: calls descend, results unwind upward. Keep the vocabulary beginner-safe and define *base case* and *recursive case* on first use.

## Narrative arc and scenes
1. **The idea** — Recursion is solving a problem by having a function call itself on a smaller version of the same problem. Show a simple self-call loop, then label the two essential parts.
2. **Countdown** — Walk through `countdown(3)` to `countdown(0)`. Highlight each smaller call and show the base case stopping the chain.
3. **Factorial** — Introduce factorial with `factorial(4)`, then animate the call stack descending to `factorial(1)` and returning `1 → 2 → 6 → 24`.
4. **Python code** — Present the complete implementation, highlight the base case and recursive case, and connect each line to the call-stack animation.
5. **Safety and summary** — Contrast a terminating call with a missing-base-case runaway; end with a short checklist: smaller input, reachable base case, and combine returned results.

## Palette and visual language
- Background: deep navy `#101827`
- Primary: cyan `#55D6FF`
- Secondary: mint `#70E1B5`
- Accent: warm yellow `#FFD166`
- Caution: coral `#FF6B6B`
- Code font: DejaVu Sans Mono
- Main motif: nested call cards descending; return values travel upward.

## Voiceover
Use one Kokoro `b_jarvis` WAV segment per scene, with on-screen captions and code aligned to that scene. Narration explains the mechanism in plain English and uses the concrete `countdown` and `factorial` examples. Keep text concise enough to read at 720p.

## Delivery and review
Render scenes with a pinned Manim Community container, concatenate in order, retain the Python source and scene narration, and produce an SRT. Verify dimensions, audio/video streams, duration, complete decode, and inspect a contact sheet for clipping, readability, and narration alignment.
