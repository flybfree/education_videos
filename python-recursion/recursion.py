from __future__ import annotations

import json
import struct
from pathlib import Path

from manim import *

BG = "#101827"
CYAN = "#55D6FF"
MINT = "#70E1B5"
YELLOW = "#FFD166"
CORAL = "#FF6B6B"
WHITE = "#F4F7FB"
MUTED = "#A8B4C6"
CODE_FONT = "DejaVu Sans Mono"
AUDIO_DIR = Path("audio")


def wav_duration(path: Path) -> float:
    """Read WAV duration from actual data-chunk bytes, even with placeholder RIFF sizes."""
    data = path.read_bytes()
    offset = 12
    sample_rate = channels = bits = payload = None
    while offset + 8 <= len(data):
        chunk_id = data[offset:offset + 4]
        size = struct.unpack_from("<I", data, offset + 4)[0]
        start = offset + 8
        if chunk_id == b"fmt " and start + 16 <= len(data):
            channels = struct.unpack_from("<H", data, start + 2)[0]
            sample_rate = struct.unpack_from("<I", data, start + 4)[0]
            bits = struct.unpack_from("<H", data, start + 14)[0]
        elif chunk_id == b"data":
            payload = min(size, len(data) - start)
            break
        offset = start + size + (size % 2)
    if not all((sample_rate, channels, bits, payload)):
        raise ValueError(f"Could not determine WAV duration for {path}")
    return payload / (sample_rate * channels * (bits // 8))


class NarratedScene(Scene):
    scene_index = 0

    def setup(self):
        self.camera.background_color = BG
        self.voice_duration = wav_duration(AUDIO_DIR / f"scene{self.scene_index}.wav")
        self.add_sound(str(AUDIO_DIR / f"scene{self.scene_index}.wav"))

    def header(self, title: str):
        label = Text(title, font_size=30, color=WHITE, weight=SEMIBOLD)
        label.to_edge(UP, buff=0.38).to_edge(LEFT, buff=0.55)
        rule = Line(LEFT * 6.7, RIGHT * 6.7, color="#29364A", stroke_width=2)
        rule.next_to(label, DOWN, buff=0.22)
        self.add(label, rule)
        return label, rule

    def finish_audio(self):
        remaining = self.voice_duration - self.time - 0.25
        if remaining > 0:
            self.wait(remaining)
        else:
            self.wait(0.25)

    def call_card(self, text: str, color=CYAN, width=3.6):
        box = RoundedRectangle(width=width, height=0.62, corner_radius=0.12,
                               stroke_color=color, stroke_width=2,
                               fill_color="#18263A", fill_opacity=1)
        label = Text(text, font=CODE_FONT, font_size=24, color=WHITE)
        label.move_to(box)
        return VGroup(box, label)


class Scene1Idea(NarratedScene):
    scene_index = 1

    def construct(self):
        self.header("Recursion: a function that calls itself")
        fn = RoundedRectangle(width=3.1, height=1.1, corner_radius=0.18,
                              stroke_color=CYAN, stroke_width=3,
                              fill_color="#18263A", fill_opacity=1)
        fn_text = Text("solve(problem)", font=CODE_FONT, font_size=27, color=WHITE).move_to(fn)
        fn_group = VGroup(fn, fn_text).move_to(LEFT * 3.7 + UP * 0.3)
        arrow = CurvedArrow(LEFT * 1.4 + UP * 0.4, RIGHT * 1.35 + UP * 0.4,
                            angle=-TAU / 1.5, color=CYAN, stroke_width=4)
        arrow.move_to(RIGHT * 0.1 + UP * 0.28)
        smaller = self.call_card("smaller problem", MINT, 3.8).move_to(RIGHT * 3.7 + UP * 0.3)
        definition = Text("same function   •   smaller task", font_size=24, color=MUTED)
        definition.to_edge(DOWN, buff=1.35)
        base = Text("BASE CASE", font_size=21, color=YELLOW, weight=BOLD)
        base.move_to(LEFT * 3.3 + DOWN * 0.85)
        recursive = Text("RECURSIVE CASE", font_size=21, color=MINT, weight=BOLD)
        recursive.move_to(RIGHT * 3.3 + DOWN * 0.85)
        self.play(FadeIn(fn_group, shift=UP * 0.2), run_time=0.8)
        self.play(Create(arrow), FadeIn(smaller, shift=RIGHT * 0.15), run_time=0.8)
        self.play(Write(definition), run_time=0.55)
        self.wait(6)
        self.play(FadeIn(base), FadeIn(recursive), run_time=0.6)
        self.finish_audio()


class Scene2Countdown(NarratedScene):
    scene_index = 2

    def construct(self):
        self.header("Example 1 · countdown")
        code_lines = [
            "def countdown(n):",
            "    if n == 0:",
            "        print('Liftoff!')",
            "    else:",
            "        print(n)",
            "        countdown(n - 1)",
        ]
        rows = VGroup(*[
            Text(line, font=CODE_FONT, font_size=21,
                 color=YELLOW if i == 1 else MINT if i == 5 else WHITE)
            for i, line in enumerate(code_lines)
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        rows.to_edge(LEFT, buff=0.55).shift(DOWN * 0.25)
        self.play(LaggedStart(*[FadeIn(row, shift=RIGHT * 0.1) for row in rows], lag_ratio=0.1), run_time=1.2)
        self.wait(9)
        stack_title = Text("CALLS", font_size=18, color=MUTED, weight=BOLD).move_to(RIGHT * 3.5 + UP * 2.0)
        self.play(FadeIn(stack_title), run_time=0.3)
        cards = []
        for n in range(3, -1, -1):
            card = self.call_card(f"countdown({n})", YELLOW if n == 0 else CYAN)
            card.move_to(RIGHT * 3.5 + UP * (1.15 - (3 - n) * 0.86))
            self.play(FadeIn(card, shift=DOWN * 0.12), run_time=0.42)
            cards.append(card)
        self.wait(5)
        liftoff = Text("Liftoff!", font_size=30, color=YELLOW, weight=BOLD)
        liftoff.move_to(RIGHT * 3.5 + DOWN * 2.1)
        self.play(Write(liftoff), run_time=0.45)
        for card in reversed(cards):
            self.play(card.animate.set_opacity(0.35), run_time=0.22)
        self.finish_audio()


class Scene3Factorial(NarratedScene):
    scene_index = 3

    def construct(self):
        self.header("Example 2 · factorial")
        equation = Text("4! = 4 × 3 × 2 × 1", font_size=34, color=YELLOW, weight=BOLD)
        equation.to_edge(UP, buff=1.15)
        self.play(Write(equation), run_time=0.8)
        self.wait(8)
        cards = []
        for n in range(4, 0, -1):
            label = f"factorial({n})" if n > 1 else "factorial(1) → 1"
            card = self.call_card(label, YELLOW if n == 1 else CYAN, 4.3)
            card.move_to(LEFT * 3.2 + UP * (0.35 - (4 - n) * 0.78))
            self.play(FadeIn(card, shift=DOWN * 0.1), run_time=0.42)
            cards.append(card)
        self.wait(6)
        result = Text("1  →  2  →  6  →  24", font=CODE_FONT, font_size=28, color=MINT)
        result.move_to(RIGHT * 2.5 + DOWN * 0.2)
        result_label = Text("RETURNS", font_size=18, color=MUTED, weight=BOLD)
        result_label.next_to(result, UP, buff=0.45)
        self.play(FadeIn(result_label), Write(result), run_time=1.0)
        for card in reversed(cards):
            self.play(FadeOut(card, shift=UP * 0.12), run_time=0.35)
        self.finish_audio()


class Scene4Code(NarratedScene):
    scene_index = 4

    def construct(self):
        self.header("The Python pattern")
        lines = [
            "def factorial(n):",
            "    if n <= 1:",
            "        return 1",
            "    return n * factorial(n - 1)",
        ]
        colors = [WHITE, YELLOW, YELLOW, MINT]
        code = VGroup(*[
            Text(line, font=CODE_FONT, font_size=25, color=color)
            for line, color in zip(lines, colors)
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        code.move_to(ORIGIN + UP * 0.45)
        self.play(LaggedStart(*[Write(line) for line in code], lag_ratio=0.18), run_time=1.5)
        self.wait(5)
        base_box = SurroundingRectangle(VGroup(code[1], code[2]), color=YELLOW,
                                        buff=0.16, corner_radius=0.08, stroke_width=2.5)
        recursive_box = SurroundingRectangle(code[3], color=MINT,
                                             buff=0.16, corner_radius=0.08, stroke_width=2.5)
        base_label = Text("base case · stop", font_size=20, color=YELLOW)
        base_label.move_to(LEFT * 2.45 + DOWN * 1.85)
        rec_label = Text("recursive case · smaller call", font_size=20, color=MINT)
        rec_label.move_to(RIGHT * 2.55 + DOWN * 1.85)
        self.play(Create(base_box), FadeIn(base_label), run_time=0.5)
        self.wait(5)
        self.play(Create(recursive_box), FadeIn(rec_label), run_time=0.55)
        self.finish_audio()


class Scene5Checklist(NarratedScene):
    scene_index = 5

    def construct(self):
        self.header("Recursion safety check")
        items = [
            ("1", "A base case that stops", YELLOW),
            ("2", "A smaller input each call", CYAN),
            ("3", "A result that finishes the work", MINT),
        ]
        rows = VGroup()
        for number, text, color in items:
            badge = Circle(radius=0.25, color=color, stroke_width=2.5)
            num = Text(number, font_size=19, color=color, weight=BOLD).move_to(badge)
            label = Text(text, font_size=27, color=WHITE)
            label.next_to(badge, RIGHT, buff=0.32)
            rows.add(VGroup(badge, num, label))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.48).move_to(UP * 0.2)
        for row in rows:
            self.play(FadeIn(row, shift=RIGHT * 0.18), run_time=0.48)
            self.wait(3.5)
        self.wait(4)
        warning = Text("No stopping point?  →  RecursionError", font_size=23, color=CORAL)
        warning.to_edge(DOWN, buff=0.65)
        self.play(FadeIn(warning), run_time=0.5)
        self.finish_audio()


if __name__ == "__main__":
    print("Render with: manim -qm --renderer=cairo recursion.py Scene1Idea Scene2Countdown Scene3Factorial Scene4Code Scene5Checklist")
