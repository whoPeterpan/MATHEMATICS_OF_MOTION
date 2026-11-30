"""
Part 6 — Real-Life Interpretation and Conclusion
================================================
Duration: ~35 seconds
Objective: Connect the mathematical result back to real-world car motion,
           reinforce the three core takeaways, and close with credits.

Render independently:
    manim -qh --fps 30 --resolution 1920,1080 --output_file part6_conclusion scenes/part6_conclusion.py ConclusionScene
"""

import os
import sys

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
from helpers import (
    make_car,
    make_distance_time_axes,
    make_curve,
    make_tangent_line,
    make_dot_on_curve,
    make_drop_lines,
)


class ConclusionScene(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR

        # ════════════════════════════════════════════════════════════════════
        # 1. Return to the Moving Car & Speedometer at 4 m/s (0.0s -> 8.5s)
        # ════════════════════════════════════════════════════════════════════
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

        horizon_glow = Line(
            [-8.0, -1.58, 0], [8.0, -1.58, 0],
            color=COLOR_MAIN, stroke_width=8, stroke_opacity=0.10,
        )

        car = make_car(scale=1.05)
        car_y_base = -1.52
        car.move_to([-8.5, car_y_base, 0])

        speed_tracker = ValueTracker(1.8)
        is_frozen = ValueTracker(0.0)

        def update_road(mob, dt):
            if is_frozen.get_value() > 0.5:
                return
            v = speed_tracker.get_value()
            shift_x = v * 1.45 * dt
            for dash in dashes:
                dash.shift(LEFT * shift_x)
                if dash.get_x() < -8.8:
                    dash.shift(RIGHT * (dash_count * dash_spacing))
            angle = -v * 2.2 * dt
            car.front_wheel.rotate(angle)
            car.rear_wheel.rotate(angle)

        dashes.add_updater(update_road)

        # Digital Speedometer HUD
        hud_box = RoundedRectangle(
            width=3.6, height=1.70, corner_radius=0.18,
            fill_color="#09172B", fill_opacity=0.92,
            stroke_color=COLOR_MAIN, stroke_width=2.4,
        ).to_corner(UR, buff=0.55)

        hud_title = Text("SPEEDOMETER", color=AXES_COLOR, weight=BOLD).scale(0.32)
        hud_title.next_to(hud_box.get_top(), DOWN, buff=0.18)

        unit_label = Text("m/s", color=COLOR_LABEL).scale(0.42)
        unit_label.move_to(hud_box.get_center() + RIGHT * 0.90 + DOWN * 0.04)

        bar_bg = RoundedRectangle(
            width=2.9, height=0.14, corner_radius=0.07,
            fill_color="#132945", fill_opacity=1.0, stroke_width=0,
        ).next_to(hud_box.get_bottom(), UP, buff=0.22)

        speed_readout = always_redraw(
            lambda: Text(
                f"{speed_tracker.get_value():.1f}",
                color=COLOR_TANGENT if speed_tracker.get_value() >= 3.95 else COLOR_MAIN,
                weight=BOLD,
            ).scale(0.82).move_to(hud_box.get_center() + LEFT * 0.42 + DOWN * 0.04)
        )

        bar_fill = always_redraw(
            lambda: RoundedRectangle(
                width=max(0.08, min(2.9, (speed_tracker.get_value() / 5.5) * 2.9)),
                height=0.14, corner_radius=0.07,
                fill_color=COLOR_TANGENT if speed_tracker.get_value() >= 3.95 else COLOR_MAIN,
                fill_opacity=1.0, stroke_width=0,
            ).align_to(bar_bg, LEFT).match_y(bar_bg)
        )

        road_group = VGroup(road_surface, horizon_glow, road_top_edge, road_bottom_edge, dashes)
        self.add(road_group, car)

        self.play(
            FadeIn(road_surface, run_time=0.6),
            FadeIn(horizon_glow, road_top_edge, road_bottom_edge, dashes, run_time=0.6),
            car.animate.move_to([-1.2, car_y_base, 0]),
            FadeIn(hud_box, hud_title, unit_label, bar_bg, speed_readout, bar_fill, run_time=1.0),
            run_time=1.8,
            rate_func=smooth,
        )

        # Accelerate smoothly to 4.0 m/s
        self.play(speed_tracker.animate.set_value(4.0), run_time=2.5, rate_func=smooth)

        # Freeze at t = 2s -> 4.0 m/s
        is_frozen.set_value(1.0)
        speed_readout.clear_updaters()
        bar_fill.clear_updaters()
        dashes.clear_updaters()

        instant_badge = RoundedRectangle(
            width=6.6, height=0.82, corner_radius=0.14,
            fill_color="#081A12", fill_opacity=0.94,
            stroke_color=COLOR_TANGENT, stroke_width=2.2,
        ).move_to([-2.4, 2.35, 0])
        instant_txt = Text(
            "At t = 2 s:  Instantaneous speed = 4.0 m/s",
            color=COLOR_TANGENT, weight=BOLD,
        ).scale(0.40).move_to(instant_badge)

        self.play(
            hud_box.animate.set_stroke(COLOR_TANGENT, width=2.8),
            FadeIn(instant_badge, instant_txt, shift=DOWN * 0.08),
            run_time=1.0,
        )
        self.wait(2.2)

        # ════════════════════════════════════════════════════════════════════
        # 2. Transition Back to Graph & Highlight Tangent at t = 2 (8.5s -> 15.0s)
        # ════════════════════════════════════════════════════════════════════
        self.play(
            FadeOut(road_group),
            FadeOut(car),
            FadeOut(hud_box, hud_title, unit_label, bar_bg, speed_readout, bar_fill),
            FadeOut(instant_badge, instant_txt),
            run_time=0.9,
        )

        ax, ax_labels = make_distance_time_axes(
            x_range=(0, 4.3, 1),
            y_range=(0, 17, 4),
            x_length=5.6,
            y_length=4.7,
        )
        VGroup(ax, ax_labels).move_to([-3.1, -0.25, 0])
        curve = make_curve(ax, color=COLOR_MAIN, stroke_width=3.2)

        t1 = 2.0
        tangent = make_tangent_line(ax, t1, color=COLOR_TANGENT, stroke_width=3.6, half_length=2.2)
        p_drops = make_drop_lines(ax, t1, color=COLOR_TANGENT)
        dot_p = make_dot_on_curve(ax, t1, color=COLOR_TANGENT, radius=0.095)
        lbl_p = Text("P = (2, 4)", color=COLOR_TANGENT, weight=BOLD).scale(0.35)
        lbl_p.next_to(dot_p, UL, buff=0.16)

        tangent_lbl = Text("TANGENT LINE", color=COLOR_TANGENT, weight=BOLD).scale(0.31)
        tangent_lbl.next_to(tangent.get_end(), DOWN, buff=0.16).shift(RIGHT * 0.05)

        graph_badge = RoundedRectangle(
            width=4.8, height=0.82, corner_radius=0.14,
            fill_color="#081A12", fill_opacity=0.94,
            stroke_color=COLOR_TANGENT, stroke_width=2.2,
        ).move_to([3.4, 2.75, 0])
        graph_badge_txt = Text("s(t) = t²   |   s'(2) = 4 m/s", color=COLOR_TANGENT, weight=BOLD).scale(0.42)
        graph_badge_txt.move_to(graph_badge)

        self.play(
            Create(ax),
            FadeIn(ax_labels),
            Create(curve),
            FadeIn(graph_badge, graph_badge_txt),
            run_time=1.3,
        )
        self.play(
            Create(tangent),
            Create(p_drops),
            FadeIn(dot_p, lbl_p, tangent_lbl),
            run_time=1.2,
        )
        self.play(
            Indicate(dot_p, color=COLOR_TANGENT, scale_factor=1.5),
            Indicate(tangent, color=COLOR_TANGENT, scale_factor=1.05),
            run_time=1.1,
        )
        self.wait(1.0)

        # ════════════════════════════════════════════════════════════════════
        # 3. Three Core Takeaways (15.0s -> 24.5s)
        # ════════════════════════════════════════════════════════════════════
        takeaways_title = Text("KEY TAKEAWAYS", color=COLOR_MAIN, weight=BOLD).scale(0.44)
        takeaways_title.move_to([3.4, 1.75, 0])

        t1_box = RoundedRectangle(
            width=5.8, height=0.95, corner_radius=0.12,
            fill_color="#141008", fill_opacity=0.92,
            stroke_color=COLOR_SECANT, stroke_width=1.8,
        )
        t1_txt = Text(
            "• Average rate of change is represented\n  by the slope of a secant line.",
            color=COLOR_SECANT, line_spacing=1.15,
        ).scale(0.32).move_to(t1_box)
        card1 = VGroup(t1_box, t1_txt)

        t2_box = RoundedRectangle(
            width=5.8, height=0.95, corner_radius=0.12,
            fill_color="#081A12", fill_opacity=0.92,
            stroke_color=COLOR_TANGENT, stroke_width=1.8,
        )
        t2_txt = Text(
            "• Instantaneous rate of change is represented\n  by the slope of a tangent line.",
            color=COLOR_TANGENT, line_spacing=1.15,
        ).scale(0.32).move_to(t2_box)
        card2 = VGroup(t2_box, t2_txt)

        t3_box = RoundedRectangle(
            width=5.8, height=0.90, corner_radius=0.12,
            fill_color="#09172B", fill_opacity=0.92,
            stroke_color=COLOR_MAIN, stroke_width=1.8,
        )
        t3_txt = Text(
            "• The derivative measures\n  instantaneous rate of change.",
            color=COLOR_MAIN, line_spacing=1.15,
        ).scale(0.32).move_to(t3_box)
        card3 = VGroup(t3_box, t3_txt)

        cards = VGroup(card1, card2, card3).arrange(DOWN, buff=0.26)
        cards.move_to([3.4, -0.30, 0])

        self.play(Write(takeaways_title, run_time=0.8))
        self.play(FadeIn(card1, shift=LEFT * 0.15, run_time=1.0))
        self.wait(1.4)
        self.play(FadeIn(card2, shift=LEFT * 0.15, run_time=1.0))
        self.wait(1.4)
        self.play(FadeIn(card3, shift=LEFT * 0.15, run_time=1.0))
        self.wait(2.5)

        # ════════════════════════════════════════════════════════════════════
        # 4. Memorable Closing Statement (24.5s -> 29.5s)
        # ════════════════════════════════════════════════════════════════════
        self.play(
            FadeOut(ax, ax_labels, curve, tangent, p_drops, dot_p, lbl_p, tangent_lbl),
            FadeOut(graph_badge, graph_badge_txt, takeaways_title, cards),
            run_time=0.9,
        )

        quote_box = RoundedRectangle(
            width=11.4, height=2.2, corner_radius=0.18,
            fill_color="#09172B", fill_opacity=0.94,
            stroke_color=COLOR_MAIN, stroke_width=2.4,
        ).move_to([0, 0, 0])

        quote_l1 = Text("Derivatives turn changing motion into", color=COLOR_LABEL).scale(0.56)
        quote_l2 = Text("something we can measure mathematically.", color=COLOR_TANGENT, weight=BOLD).scale(0.56)
        quote_grp = VGroup(quote_l1, quote_l2).arrange(DOWN, buff=0.26).move_to(quote_box)

        self.play(FadeIn(quote_box), Write(quote_grp, run_time=2.2))
        self.wait(2.0)

        # ════════════════════════════════════════════════════════════════════
        # 5. Closing Credits (29.5s -> 35.5s)
        # ════════════════════════════════════════════════════════════════════
        self.play(FadeOut(quote_box, quote_grp), run_time=0.8)

        credit_title = Text("M3 Animation Video Project", color=COLOR_MAIN, weight=BOLD).scale(0.64)
        credit_topic = Text("Topic: Derivatives and Rate of Change", color=COLOR_LABEL).scale(0.46)
        credit_sep = Line(LEFT * 3.8, RIGHT * 3.8, color=AXES_COLOR, stroke_width=1.4)

        credit_student = Text(
            "Prathviraj Singh Bhadouriya    |    URN: E25B070662",
            color=COLOR_LABEL,
        ).scale(0.36)
        credit_ai = Text(
            "AI Tool Disclosure: Animations & code assisted by Google Antigravity AI",
            color=AXES_COLOR,
        ).scale(0.31)
        credit_music = Text(
            "Music Credits: Original Ambient Synth (Procedural Python & FFmpeg Audio)",
            color=AXES_COLOR,
        ).scale(0.31)

        credits_grp = VGroup(
            credit_title,
            credit_topic,
            credit_sep,
            credit_student,
            credit_ai,
            credit_music,
        ).arrange(DOWN, buff=0.28).move_to([0, 0, 0])

        self.play(FadeIn(credits_grp, shift=UP * 0.15, run_time=1.4))
        self.wait(3.8)
