from __future__ import annotations

import subprocess
import struct
from pathlib import Path

from manim import *


ROOT = Path(__file__).parent
NARRATION = ROOT / "assets" / "narration"
BG = "#10131A"
BLUE = "#58C4DD"
GREEN = "#83C167"
YELLOW = "#FFD166"
CORAL = "#FF6B6B"
WHITE = "#F2F4F8"
MUTED = "#A8B0C0"
FONT = "Noto Mono"


class NamespaceScene(Scene):
    section_number = 1
    section_title = ""

    def setup_scene(self) -> None:
        self.camera.background_color = BG
        title = Text(
            self.section_title,
            font=FONT,
            font_size=29,
            color=WHITE,
            weight=BOLD,
        ).to_edge(UP, buff=0.42)
        marker = Text(
            f"PYTHON  /  NAMESPACES                         {self.section_number:02d} / 06",
            font=FONT,
            font_size=13,
            color=BLUE,
        ).to_edge(DOWN, buff=0.28)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color="#293140", stroke_width=1.3)
        rule.next_to(title, DOWN, buff=0.22)
        self.add(title, rule, marker)

    def narration_duration(self) -> float:
        path = NARRATION / f"{self.section_number:02d}.wav"
        data = path.read_bytes()
        if data[:4] != b"RIFF" or data[8:12] != b"WAVE":
            raise ValueError(f"Not a RIFF/WAVE narration file: {path}")
        sample_rate = channels = sample_width = None
        offset = 12
        while offset + 8 <= len(data):
            chunk = data[offset : offset + 4]
            chunk_size = struct.unpack_from("<I", data, offset + 4)[0]
            payload = offset + 8
            if chunk == b"fmt ":
                channels = struct.unpack_from("<H", data, payload + 2)[0]
                sample_rate = struct.unpack_from("<I", data, payload + 4)[0]
                sample_width = struct.unpack_from("<H", data, payload + 14)[0] // 8
            elif chunk == b"data":
                if not all((sample_rate, channels, sample_width)):
                    raise ValueError(f"WAVE format chunk missing: {path}")
                data_size = len(data) - payload if chunk_size == 0xFFFFFFFF else chunk_size
                return data_size / (sample_rate * channels * sample_width)
            offset = payload + chunk_size + (chunk_size & 1)
        raise ValueError(f"WAVE data chunk missing: {path}")

    def start_narration(self) -> tuple[float, float]:
        start = self.time
        self.add_sound(str(NARRATION / f"{self.section_number:02d}.wav"))
        return start, self.narration_duration()

    def finish_narration(self, timing: tuple[float, float]) -> None:
        start, duration = timing
        remaining = duration - (self.time - start) + 0.45
        self.wait(max(remaining, 0.35))

    @staticmethod
    def label(text: str, size: int = 20, color: str = WHITE) -> Text:
        return Text(text, font=FONT, font_size=size, color=color)


class Scene1(NamespaceScene):
    section_number = 1
    section_title = "Names live in namespaces"

    def construct(self) -> None:
        self.setup_scene()
        timing = self.start_narration()

        rooms = VGroup()
        contents = VGroup()
        specs = [
            ("function: render()", "count  →  12", "LOCAL", GREEN),
            ("module: app.py", 'count  →  "twelve"', "GLOBAL", BLUE),
            ("builtins", "len  →  <function>", "BUILT-IN", YELLOW),
        ]
        for title, binding, tag, color in specs:
            box = RoundedRectangle(
                width=3.75,
                height=2.0,
                corner_radius=0.16,
                stroke_color=color,
                stroke_width=2,
                fill_color="#181E29",
                fill_opacity=1,
            )
            head = self.label(title, 16, color).move_to(box.get_top() + DOWN * 0.38)
            value = self.label(binding, 18, WHITE).move_to(box.get_center())
            tag_text = self.label(tag, 13, MUTED).move_to(box.get_bottom() + UP * 0.28)
            rooms.add(box)
            contents.add(VGroup(head, value, tag_text))
        group = VGroup(*[VGroup(r, c) for r, c in zip(rooms, contents)])
        group.arrange(RIGHT, buff=0.28).move_to(UP * 0.35)
        self.play(LaggedStart(*[FadeIn(item, shift=UP * 0.18) for item in group], lag_ratio=0.18))

        caption = self.label(
            "same spelling  ≠  same binding", 20, YELLOW
        ).move_to(DOWN * 1.45)
        definition = self.label(
            "namespace = name → object bindings     |     scope = reachable names",
            16,
            WHITE,
        ).move_to(DOWN * 2.25)
        self.play(Write(caption), FadeIn(definition, shift=UP * 0.12))
        self.play(Indicate(contents[0][1], color=YELLOW), Indicate(contents[1][1], color=YELLOW))
        self.finish_narration(timing)


class Scene2(NamespaceScene):
    section_number = 2
    section_title = "Function lookup follows LEGB"

    def construct(self) -> None:
        self.setup_scene()
        timing = self.start_narration()

        code = RoundedRectangle(
            width=4.0,
            height=2.35,
            corner_radius=0.16,
            stroke_color=BLUE,
            fill_color="#181E29",
            fill_opacity=1,
        ).move_to(LEFT * 4.35 + DOWN * 0.1)
        code_text = self.label('def paint():\n    print(theme)', 19, WHITE).move_to(code.get_center())
        code_title = self.label("inside paint()", 15, BLUE).next_to(code, UP, buff=0.18)
        self.play(FadeIn(code), Write(code_text), FadeIn(code_title))

        rows = VGroup()
        labels = [
            ("L", "Local", "paint()", MUTED),
            ("E", "Enclosing", 'theme = "blue"', GREEN),
            ("G", "Global", "module", BLUE),
            ("B", "Built-ins", "len, print", YELLOW),
        ]
        for key, name, detail, color in labels:
            rect = RoundedRectangle(
                width=5.7,
                height=0.72,
                corner_radius=0.12,
                stroke_color="#354052",
                fill_color="#181E29",
                fill_opacity=1,
            )
            key_text = self.label(key, 20, color).move_to(rect.get_left() + RIGHT * 0.34)
            name_text = self.label(name, 18, WHITE).move_to(rect.get_left() + RIGHT * 1.42)
            detail_text = self.label(detail, 16, color).move_to(rect.get_right() + LEFT * 1.5)
            row = VGroup(rect, key_text, name_text, detail_text)
            rows.add(row)
        rows.arrange(DOWN, buff=0.16, aligned_edge=LEFT).move_to(RIGHT * 2.3 + DOWN * 0.05)
        self.play(LaggedStart(*[FadeIn(row, shift=RIGHT * 0.18) for row in rows], lag_ratio=0.14))

        search = Arrow(
            rows[0].get_left() + LEFT * 0.25,
            rows[1].get_left() + LEFT * 0.25,
            color=BLUE,
            buff=0.08,
            stroke_width=3,
            max_tip_length_to_length_ratio=0.16,
        )
        self.play(GrowArrow(search), Indicate(rows[0], color=BLUE))
        self.play(Indicate(rows[1], color=GREEN), rows[1][0].animate.set_stroke(GREEN, 3))
        hit = self.label('first match → "blue"', 18, GREEN).move_to(DOWN * 2.55 + RIGHT * 2.25)
        self.play(FadeIn(hit, shift=UP * 0.12))
        self.finish_narration(timing)


class Scene3(NamespaceScene):
    section_number = 3
    section_title = "Assignment decides where a name is local"

    def construct(self) -> None:
        self.setup_scene()
        timing = self.start_narration()

        module = RoundedRectangle(
            width=5.5,
            height=0.78,
            corner_radius=0.12,
            stroke_color=BLUE,
            fill_color="#181E29",
            fill_opacity=1,
        ).move_to(UP * 1.65 + LEFT * 2.8)
        module_text = self.label('module: status = "ready"', 18, BLUE).move_to(module.get_center())
        local = RoundedRectangle(
            width=5.5,
            height=1.3,
            corner_radius=0.12,
            stroke_color=CORAL,
            fill_color="#181E29",
            fill_opacity=1,
        ).move_to(DOWN * 0.25 + LEFT * 2.8)
        local_text = self.label('def update():\n    print(status)\n    status = "done"', 16, WHITE).move_to(local.get_center())
        error = RoundedRectangle(
            width=4.7,
            height=0.78,
            corner_radius=0.12,
            stroke_color=CORAL,
            fill_color="#291A20",
            fill_opacity=1,
        ).move_to(DOWN * 1.65 + LEFT * 2.8)
        error_text = self.label("UnboundLocalError", 18, CORAL).move_to(error.get_center())
        self.play(FadeIn(module), Write(module_text), FadeIn(local), Write(local_text))
        self.play(Indicate(local_text, color=CORAL), FadeIn(error, shift=UP * 0.1), Write(error_text))

        global_card = RoundedRectangle(
            width=4.5,
            height=0.85,
            corner_radius=0.12,
            stroke_color=BLUE,
            fill_color="#181E29",
            fill_opacity=1,
        ).move_to(UP * 0.9 + RIGHT * 3.15)
        global_text = self.label("global status", 18, BLUE).move_to(global_card.get_center())
        global_note = self.label("rebind module name", 14, MUTED).next_to(global_card, DOWN, buff=0.12)
        nonlocal_card = RoundedRectangle(
            width=4.5,
            height=0.85,
            corner_radius=0.12,
            stroke_color=GREEN,
            fill_color="#181E29",
            fill_opacity=1,
        ).move_to(DOWN * 0.85 + RIGHT * 3.15)
        nonlocal_text = self.label("nonlocal status", 18, GREEN).move_to(nonlocal_card.get_center())
        nonlocal_note = self.label("rebind enclosing function name", 13, MUTED).next_to(nonlocal_card, DOWN, buff=0.12)
        self.play(FadeIn(global_card), Write(global_text), FadeIn(global_note))
        self.play(FadeIn(nonlocal_card), Write(nonlocal_text), FadeIn(nonlocal_note))
        self.finish_narration(timing)


class Scene4(NamespaceScene):
    section_number = 4
    section_title = "Class bodies are not method scopes"

    def construct(self) -> None:
        self.setup_scene()
        timing = self.start_narration()

        code = RoundedRectangle(
            width=5.55,
            height=3.25,
            corner_radius=0.16,
            stroke_color=BLUE,
            fill_color="#181E29",
            fill_opacity=1,
        ).move_to(LEFT * 3.45 + DOWN * 0.1)
        code_text = self.label(
            "class Config:\n    limit = 10\n\n    def get(self):\n        return limit  # not Config.limit\n\n# use self.limit or Config.limit",
            14,
            WHITE,
        ).move_to(code.get_center())
        self.play(FadeIn(code), Write(code_text))

        class_box = RoundedRectangle(
            width=5.0,
            height=1.15,
            corner_radius=0.14,
            stroke_color=YELLOW,
            fill_color="#181E29",
            fill_opacity=1,
        ).move_to(UP * 1.25 + RIGHT * 3.55)
        class_label = self.label("Config class namespace", 15, YELLOW).next_to(class_box, UP, buff=0.12)
        class_value = self.label("limit = 10", 19, WHITE).move_to(class_box.get_center())
        method = RoundedRectangle(
            width=5.0,
            height=0.85,
            corner_radius=0.14,
            stroke_color=BLUE,
            fill_color="#181E29",
            fill_opacity=1,
        ).move_to(DOWN * 0.25 + RIGHT * 3.55)
        method_text = self.label("method: Local → Enclosing* → Global → Built-ins", 11, BLUE).move_to(method.get_center())
        instance = RoundedRectangle(
            width=5.0,
            height=0.85,
            corner_radius=0.14,
            stroke_color=GREEN,
            fill_color="#181E29",
            fill_opacity=1,
        ).move_to(DOWN * 1.55 + RIGHT * 3.55)
        instance_text = self.label("c.limit = 3  →  instance shadows class", 13, GREEN).move_to(instance.get_center())
        method_note = self.label(
            "* an enclosing function scope exists when the class is nested there",
            10,
            MUTED,
        ).move_to(DOWN * 2.48 + RIGHT * 3.55)
        self.play(FadeIn(class_box), Write(class_label), Write(class_value))
        self.play(FadeIn(method), Write(method_text), GrowArrow(Arrow(class_box.get_bottom(), method.get_top(), color=CORAL, buff=0.08)))
        self.play(FadeIn(instance), Write(instance_text), FadeIn(method_note))
        self.finish_narration(timing)


class Scene5(NamespaceScene):
    section_number = 5
    section_title = "Each module owns its global namespace"

    def construct(self) -> None:
        self.setup_scene()
        timing = self.start_narration()

        settings = RoundedRectangle(
            width=4.5,
            height=2.45,
            corner_radius=0.16,
            stroke_color=BLUE,
            fill_color="#181E29",
            fill_opacity=1,
        ).move_to(LEFT * 3.35 + DOWN * 0.15)
        settings_title = self.label("settings.py", 18, BLUE).move_to(settings.get_top() + DOWN * 0.35)
        settings_code = self.label("LIMIT = 10\nCOLORS = [\"blue\"]", 16, WHITE).move_to(settings.get_center() + DOWN * 0.1)
        app = RoundedRectangle(
            width=5.0,
            height=2.75,
            corner_radius=0.16,
            stroke_color=GREEN,
            fill_color="#181E29",
            fill_opacity=1,
        ).move_to(RIGHT * 3.2 + DOWN * 0.1)
        app_title = self.label("app.py namespace", 17, GREEN).move_to(app.get_top() + DOWN * 0.34)
        app_code = self.label(
            "import settings\nfrom settings import LIMIT\n\nLIMIT = 99  # app's name only",
            14,
            WHITE,
        ).move_to(app.get_center() + DOWN * 0.12)
        self.play(FadeIn(settings), Write(settings_title), Write(settings_code), FadeIn(app), Write(app_title), Write(app_code))

        module_arrow = Arrow(
            settings.get_right(),
            app.get_left() + UP * 0.65,
            color=BLUE,
            buff=0.08,
            stroke_width=3,
        )
        module_label = self.label("settings → module", 14, BLUE).next_to(module_arrow, UP, buff=0.08)
        self.play(GrowArrow(module_arrow), FadeIn(module_label))
        note = self.label(
            "app.LIMIT = 99     but     settings.LIMIT = 10",
            16,
            YELLOW,
        ).move_to(DOWN * 2.3)
        self.play(Write(note), Indicate(settings_code, color=YELLOW), Indicate(app_code, color=YELLOW))
        self.finish_narration(timing)


class Scene6(NamespaceScene):
    section_number = 6
    section_title = "Two questions explain name resolution"

    def construct(self) -> None:
        self.setup_scene()
        timing = self.start_narration()

        q1 = RoundedRectangle(
            width=11.8,
            height=0.92,
            corner_radius=0.16,
            stroke_color=GREEN,
            fill_color="#181E29",
            fill_opacity=1,
        ).move_to(UP * 1.55)
        q1_text = self.label("NAMESPACE: where is this name bound?", 22, GREEN).move_to(q1.get_center())
        q2 = RoundedRectangle(
            width=11.8,
            height=0.92,
            corner_radius=0.16,
            stroke_color=BLUE,
            fill_color="#181E29",
            fill_opacity=1,
        ).move_to(UP * 0.32)
        q2_text = self.label("SCOPE: where can this code find it?", 22, BLUE).move_to(q2.get_center())
        self.play(FadeIn(q1), Write(q1_text), FadeIn(q2), Write(q2_text))

        rules = [
            ("Functions", "LEGB lookup; assignment is local by default", GREEN),
            ("Rebinding", "global → module   |   nonlocal → enclosing function", BLUE),
            ("Classes", "methods skip class attrs; use self.x / Class.x", YELLOW),
            ("Modules", "each module has its own global namespace", CORAL),
        ]
        rows = VGroup()
        for heading, detail, color in rules:
            left = self.label(heading, 16, color)
            right = self.label(detail, 14, WHITE)
            row = VGroup(left, right).arrange(RIGHT, buff=0.35, aligned_edge=DOWN)
            rows.add(row)
        rows.arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to(DOWN * 1.25)
        self.play(LaggedStart(*[FadeIn(row, shift=RIGHT * 0.2) for row in rows], lag_ratio=0.14))
        final = self.label("Find the binding. Then follow the scope.", 18, YELLOW).move_to(DOWN * 2.75)
        self.play(Write(final))
        self.finish_narration(timing)
