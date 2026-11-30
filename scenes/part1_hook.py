"""
Part 1 — The Hook
=================
Duration: ~35 seconds
Objective: Make viewers curious about how mathematics can calculate
the exact speed of a moving car.

Render independently:
    manim -qh --fps 30 --resolution 1920,1080 scenes/part1_hook.py HookScene
"""

import os
import sys
import numpy as np

# Ensure project root is importable when invoked from any working directory
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from manim import *
from config import (
    BG_COLOR,
    COLOR_MAIN,
    COLOR_SECANT,
    COLOR_TANGENT,
    COLOR_LABEL,
    AXES_COLOR,
)
from helpers import make_car, make_coordinate_plane


class HookScene(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR

        # ── 1. Cinematic Road & Environment ───────────────────────────────────
        road_surface = Rectangle(
            width=16.0, height=2.4,
            fill_color="#0C192C", fill_opacity=1.0,
            stroke_width=0,
        ).move_to([0, -2.8, 0])

        road_top_edge = Line(
            [-8.0, -1.60, 0], [8.0, -1.60, 0],
            color=COLOR_MAIN, stroke_width=2.2, stroke_opacity=0.65,
        )
        road_bottom_edge = Line(
            [-8.0, -3.75, 0], [8.0, -3.75, 0],
            color=AXES_COLOR, stroke_width=1.5, stroke_opacity=0.35,
        )

        # Scrolling dashed lane markings
        dash_count = 10
        dash_spacing = 1.8
        dashes = VGroup(*[
            Rectangle(
                width=0.9, height=0.09,
                fill_color=COLOR_LABEL, fill_opacity=0.55,
                stroke_width=0,
            ).move_to([-8.1 + i * dash_spacing, -2.55, 0])
            for i in range(dash_count)
        ])

        # Subtle background horizon glow & distant stars
        horizon_glow = Line(
            [-8.0, -1.58, 0], [8.0, -1.58, 0],
            color=COLOR_MAIN, stroke_width=8, stroke_opacity=0.10,
        )
        stars = VGroup(*[
            Dot(
                point=[x, y, 0],
                radius=r,
                color=COLOR_LABEL,
                fill_opacity=op,
            )
            for x, y, r, op in [
                (-6.2, 3.3, 0.022, 0.45), (-4.5, 2.7, 0.018, 0.35),
                (-2.8, 3.5, 0.025, 0.50), (-0.9, 2.9, 0.018, 0.30),
                (1.4, 3.4, 0.022, 0.40),  (3.2, 2.5, 0.018, 0.35),
                (5.6, 3.2, 0.024, 0.45),  (-5.4, 1.8, 0.016, 0.25),
                (0.4, 2.1, 0.016, 0.25),  (6.3, 1.9, 0.020, 0.35),
            ]
        ])

        # Speed-streak lines (fade in as the car accelerates)
        speed_lines = VGroup(*[
            Line(
                [x, y, 0], [x + length, y, 0],
                color=COLOR_MAIN, stroke_width=1.8, stroke_opacity=0.0,
            )
            for x, y, length in [
                (-5.8, -0.75, 1.4), (-4.6, -1.10, 1.8),
                (-6.4, -0.35, 1.1), (-3.9, -1.35, 1.5),
            ]
        ])

        # Car positioned on the road
        car = make_car(scale=1.05)
        car_y_base = -1.52
        car.move_to([-8.8, car_y_base, 0])

        # Trackers for continuous motion
        speed_tracker = ValueTracker(2.0)   # m/s
        is_frozen = ValueTracker(0.0)       # 0 = moving, 1 = frozen

        def update_road_and_wheels(mob, dt):
            if is_frozen.get_value() > 0.5:
                return
            v = speed_tracker.get_value()
            shift_x = v * 1.45 * dt
            for dash in dashes:
                dash.shift(LEFT * shift_x)
                if dash.get_x() < -8.8:
                    dash.shift(RIGHT * (dash_count * dash_spacing))
            # Rotate wheels clockwise proportional to speed
            angle = -v * 2.2 * dt
            car.front_wheel.rotate(angle)
            car.rear_wheel.rotate(angle)

        dashes.add_updater(update_road_and_wheels)

        # Fade in environment and drive car into frame (0.0s -> 2.0s)
        road_group = VGroup(
            stars, road_surface, horizon_glow,
            road_top_edge, road_bottom_edge, dashes, speed_lines,
        )
        self.add(road_group, car)
        self.play(
            FadeIn(road_surface, run_time=0.8),
            FadeIn(road_top_edge, run_time=0.8),
            FadeIn(road_bottom_edge, run_time=0.8),
            FadeIn(horizon_glow, run_time=0.8),
            FadeIn(stars, run_time=1.0),
            FadeIn(dashes, run_time=0.8),
            car.animate.move_to([-1.6, car_y_base, 0]),
            run_time=2.0,
            rate_func=smooth,
        )

        # ── 2. Digital Speedometer HUD ────────────────────────────────────────
        hud_box = RoundedRectangle(
            width=3.5, height=1.65, corner_radius=0.18,
            fill_color="#09172B", fill_opacity=0.92,
            stroke_color=COLOR_MAIN, stroke_width=2.4,
        ).to_corner(UR, buff=0.55)

        hud_title = Text(
            "SPEEDOMETER", color=AXES_COLOR, weight=BOLD,
        ).scale(0.32).next_to(hud_box.get_top(), DOWN, buff=0.18)

        unit_label = Text(
            "m/s", color=COLOR_LABEL,
        ).scale(0.45).move_to(hud_box.get_center() + RIGHT * 0.85 + DOWN * 0.05)

        # Speedometer progress bar
        bar_bg = RoundedRectangle(
            width=2.8, height=0.14, corner_radius=0.07,
            fill_color="#132945", fill_opacity=1.0,
            stroke_width=0,
        ).next_to(hud_box.get_bottom(), UP, buff=0.22)

        def get_speed_text():
            v = speed_tracker.get_value()
            col = COLOR_SECANT if is_frozen.get_value() > 0.5 else COLOR_MAIN
            txt = Text(f"{v:.1f}", color=col, weight=BOLD).scale(0.85)
            txt.move_to(hud_box.get_center() + LEFT * 0.42 + DOWN * 0.04)
            return txt

        def get_speed_bar():
            v = speed_tracker.get_value()
            frac = np.clip(v / 7.5, 0.06, 1.0)
            col = COLOR_SECANT if is_frozen.get_value() > 0.5 else COLOR_MAIN
            bar = RoundedRectangle(
                width=2.8 * frac, height=0.14, corner_radius=0.07,
                fill_color=col, fill_opacity=0.95,
                stroke_width=0,
            )
            bar.align_to(bar_bg, LEFT)
            bar.match_y(bar_bg)
            return bar

        speed_readout = always_redraw(get_speed_text)
        speed_bar = always_redraw(get_speed_bar)

        self.play(
            FadeIn(hud_box, shift=DOWN * 0.2),
            FadeIn(hud_title, shift=DOWN * 0.2),
            FadeIn(unit_label, shift=DOWN * 0.2),
            FadeIn(bar_bg, shift=DOWN * 0.2),
            FadeIn(speed_readout),
            FadeIn(speed_bar),
            run_time=1.0,
        )
        # Steady cruise (3.0s -> 6.0s)
        self.wait(3.0)

        # ── 3. Car Accelerates Slightly (6.0s -> 14.0s) ───────────────────────
        self.play(
            speed_tracker.animate.set_value(3.2),
            car.animate.shift(RIGHT * 0.55),
            *[line.animate.set_stroke(opacity=0.35) for line in speed_lines],
            run_time=4.0,
            rate_func=linear,
        )
        self.play(
            speed_tracker.animate.set_value(4.0),
            car.animate.shift(RIGHT * 0.45),
            *[line.animate.set_stroke(opacity=0.55) for line in speed_lines],
            run_time=4.0,
            rate_func=linear,
        )

        # ── 4. Freeze at a Particular Instant (14.0s -> 16.0s) ────────────────
        is_frozen.set_value(1.0)
        dashes.remove_updater(update_road_and_wheels)

        freeze_ring = Circle(
            radius=0.3, color=COLOR_SECANT, stroke_width=3.5,
        ).move_to(car.get_center() + UP * 0.3)

        freeze_marker = DashedLine(
            [car.get_x(), -1.65, 0], [car.get_x(), 0.75, 0],
            color=COLOR_SECANT, stroke_width=2.5, dash_length=0.10,
        )

        pause_bar1 = Rectangle(width=0.10, height=0.32, fill_color=COLOR_SECANT, fill_opacity=1, stroke_width=0)
        pause_bar2 = pause_bar1.copy().next_to(pause_bar1, RIGHT, buff=0.10)
        pause_badge = VGroup(pause_bar1, pause_bar2).next_to(hud_box, LEFT, buff=0.25)

        self.play(
            hud_box.animate.set_stroke(COLOR_SECANT, width=3.0),
            *[line.animate.set_stroke(opacity=0.15) for line in speed_lines],
            FadeIn(freeze_marker, run_time=0.4),
            FadeIn(pause_badge, run_time=0.4),
            freeze_ring.animate.scale(7.5).set_stroke(opacity=0.0),
            run_time=1.3,
        )
        self.remove(freeze_ring)
        self.wait(0.7)

        # ── 5. Display the Core Question (16.0s -> 22.5s) ─────────────────────
        q_line1 = Text(
            "How fast is the car moving at",
            color=COLOR_LABEL,
        ).scale(0.60)

        word_this = Text("THIS", color=COLOR_SECANT, weight=BOLD).scale(0.66)
        word_rest = Text(" exact instant?", color=COLOR_LABEL).scale(0.60)
        q_line2 = VGroup(word_this, word_rest).arrange(RIGHT, buff=0.14)
        q_line2.next_to(q_line1, DOWN, buff=0.22)

        underline = Line(
            word_this.get_left() + DOWN * 0.28,
            word_this.get_right() + DOWN * 0.28,
            color=COLOR_SECANT, stroke_width=3.5,
        )

        question_group = VGroup(q_line1, q_line2, underline)
        question_group.move_to([-1.6, 2.15, 0])

        self.play(
            Write(q_line1, run_time=1.0),
        )
        self.play(
            FadeIn(word_this, scale=1.15),
            Write(word_rest),
            Create(underline),
            run_time=1.1,
        )
        self.wait(4.4)

        # ── 6. Transition to Clean Mathematical Coordinate Plane (22.5s -> 26.0s)
        plane = make_coordinate_plane()

        all_car_elements = VGroup(
            stars, road_surface, horizon_glow, road_top_edge, road_bottom_edge,
            dashes, speed_lines, car, freeze_marker,
            hud_box, hud_title, unit_label, bar_bg,
            speed_readout, speed_bar, pause_badge, question_group,
        )

        speed_readout.clear_updaters()
        speed_bar.clear_updaters()

        self.play(
            FadeOut(all_car_elements, shift=DOWN * 0.3, run_time=1.4),
        )
        self.play(
            Create(plane, run_time=2.0, lag_ratio=0.05),
        )

        # ── 7. Display Title & Subtitle (26.0s -> 32.5s) ──────────────────────
        title = Text(
            "THE MATHEMATICS OF MOTION",
            color=COLOR_LABEL,
            weight=BOLD,
        ).scale(0.82)

        subtitle = Text(
            "Understanding Derivatives Through Rate of Change",
            color=COLOR_MAIN,
        ).scale(0.50)
        subtitle.next_to(title, DOWN, buff=0.30)

        title_card = VGroup(title, subtitle).move_to(ORIGIN)
        title_backdrop = RoundedRectangle(
            width=title_card.width + 1.1,
            height=title_card.height + 0.75,
            corner_radius=0.20,
            fill_color=BG_COLOR,
            fill_opacity=0.88,
            stroke_color=COLOR_MAIN,
            stroke_width=1.8,
            stroke_opacity=0.6,
        ).move_to(title_card)

        self.play(
            FadeIn(title_backdrop, run_time=0.8),
            Write(title, run_time=1.2),
        )
        self.play(
            FadeIn(subtitle, shift=UP * 0.15, run_time=0.9),
        )
        self.wait(3.6)

        # ── 8. End cleanly on coordinate-plane background (32.5s -> 35.0s) ────
        self.play(
            FadeOut(title_backdrop),
            FadeOut(title),
            FadeOut(subtitle),
            run_time=1.2,
        )
        self.wait(1.3)
