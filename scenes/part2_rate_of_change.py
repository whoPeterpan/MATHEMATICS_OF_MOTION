"""
Part 2 — Understanding Rate of Change
=====================================
Duration: ~40 seconds
Objective: Introduce the concept of rate of change using the distance
travelled by a car, transitioning to s(t) = t² and an average-velocity
calculation over [1, 2].

Render independently:
    manim -qh --fps 30 --resolution 1920,1080 scenes/part2_rate_of_change.py RateOfChangeScene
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
    s_func,
    make_car,
    make_coordinate_plane,
    make_distance_time_axes,
    make_curve,
    make_dot_on_curve,
    make_drop_lines,
)


class RateOfChangeScene(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR

        # ── 0. Seamless opening from Part 1's coordinate plane ────────────────
        intro_plane = make_coordinate_plane()
        self.add(intro_plane)

        # ── 1. Simple Road, Car, Timer & Distance Counter (0.0s -> 8.0s) ──────
        road_y = -2.25
        road_line = Line([-6.2, road_y, 0], [6.2, road_y, 0], color=AXES_COLOR, stroke_width=2.5)

        def s_to_road_x(s_val: float) -> float:
            return -5.0 + s_val * 1.0

        road_ticks = VGroup()
        for m_val in [0, 1, 4, 9]:
            rx = s_to_road_x(m_val)
            tick = Line([rx, road_y - 0.12, 0], [rx, road_y + 0.12, 0], color=COLOR_LABEL, stroke_width=2)
            lbl = Text(f"{m_val} m", color=AXES_COLOR).scale(0.32).next_to(tick, DOWN, buff=0.14)
            road_ticks.add(tick, lbl)

        car = make_car(scale=0.65)
        car_y = road_y + 0.25
        car.move_to([s_to_road_x(0), car_y, 0])

        # Timer & Distance HUD panels
        timer_box = RoundedRectangle(
            width=3.4, height=1.2, corner_radius=0.15,
            fill_color="#09172B", fill_opacity=0.92,
            stroke_color=COLOR_LABEL, stroke_width=2.0,
        ).move_to([-2.4, 2.2, 0])
        timer_hdr = Text("TIME (t)", color=AXES_COLOR, weight=BOLD).scale(0.32)
        timer_hdr.next_to(timer_box.get_top(), DOWN, buff=0.14)

        dist_box = RoundedRectangle(
            width=3.6, height=1.2, corner_radius=0.15,
            fill_color="#09172B", fill_opacity=0.92,
            stroke_color=COLOR_MAIN, stroke_width=2.0,
        ).move_to([2.4, 2.2, 0])
        dist_hdr = Text("DISTANCE (s)", color=AXES_COLOR, weight=BOLD).scale(0.32)
        dist_hdr.next_to(dist_box.get_top(), DOWN, buff=0.14)

        t_tracker = ValueTracker(0.0)

        def get_timer_val():
            t = t_tracker.get_value()
            txt = Text(f"{t:.1f} s", color=COLOR_LABEL, weight=BOLD).scale(0.62)
            txt.move_to(timer_box.get_center() + DOWN * 0.16)
            return txt

        def get_dist_val():
            s = s_func(t_tracker.get_value())
            txt = Text(f"{s:.1f} m", color=COLOR_MAIN, weight=BOLD).scale(0.62)
            txt.move_to(dist_box.get_center() + DOWN * 0.16)
            return txt

        timer_val = always_redraw(get_timer_val)
        dist_val = always_redraw(get_dist_val)

        prev_t = [0.0]

        def update_car_along_road(mob):
            t = t_tracker.get_value()
            s = s_func(t)
            mob.move_to([s_to_road_x(s), car_y, 0])
            ds = s - s_func(prev_t[0])
            if abs(ds) > 1e-6:
                mob.front_wheel.rotate(-ds * 2.5)
                mob.rear_wheel.rotate(-ds * 2.5)
            prev_t[0] = t

        car.add_updater(update_car_along_road)

        self.play(
            FadeOut(intro_plane, run_time=0.8),
            FadeIn(road_line, run_time=0.8),
            FadeIn(road_ticks, run_time=0.8),
            FadeIn(car, run_time=0.8),
            FadeIn(timer_box, timer_hdr, timer_val, run_time=0.8),
            FadeIn(dist_box, dist_hdr, dist_val, run_time=0.8),
        )

        # Drive car from t = 0 to t = 3.0 s (s = 0 to 9 m)
        self.play(
            t_tracker.animate.set_value(3.0),
            run_time=6.0,
            rate_func=linear,
        )
        car.remove_updater(update_car_along_road)
        timer_val.clear_updaters()
        dist_val.clear_updaters()
        self.wait(1.2)

        # ── 2. Transition to Distance-vs-Time Graph (8.0s -> 14.5s) ───────────
        road_scene_group = VGroup(
            road_line, road_ticks, car,
            timer_box, timer_hdr, timer_val,
            dist_box, dist_hdr, dist_val,
        )

        ax, ax_labels = make_distance_time_axes(
            x_range=(0, 4.3, 1),
            y_range=(0, 17, 4),
            x_length=5.6,
            y_length=4.7,
        )
        ax_group = VGroup(ax, ax_labels).move_to([-3.1, -0.25, 0])

        curve = make_curve(ax, color=COLOR_MAIN, stroke_width=3.2)

        func_badge = RoundedRectangle(
            width=3.0, height=0.85, corner_radius=0.14,
            fill_color="#09172B", fill_opacity=0.92,
            stroke_color=COLOR_MAIN, stroke_width=2.0,
        ).move_to([3.4, 2.75, 0])
        func_text = Text("s(t) = t²", color=COLOR_MAIN, weight=BOLD).scale(0.62)
        func_text.move_to(func_badge)

        self.play(
            FadeOut(road_scene_group, shift=LEFT * 0.4, run_time=1.0),
        )
        self.play(
            Create(ax, run_time=1.3),
            FadeIn(ax_labels, run_time=1.3),
        )
        self.play(
            FadeIn(func_badge, func_text, run_time=0.8),
            Create(curve, run_time=1.6),
        )

        # Animate a point moving along the curve as time increases
        curve_t = ValueTracker(0.0)
        moving_dot = always_redraw(
            lambda: Dot(
                ax.c2p(curve_t.get_value(), s_func(curve_t.get_value())),
                color=COLOR_MAIN,
                radius=0.09,
            )
        )
        self.add(moving_dot)
        self.play(curve_t.animate.set_value(3.5), run_time=2.2, rate_func=smooth)
        moving_dot.clear_updaters()
        self.play(FadeOut(moving_dot, run_time=0.4))

        # ── 3. Rate of Change Idea & Formula (14.5s -> 21.5s) ─────────────────
        idea_line1 = Text("Rate of change tells us how quickly", color=COLOR_LABEL).scale(0.38)
        idea_line2 = Text("one quantity changes relative to another.", color=COLOR_LABEL).scale(0.38)
        idea_group = VGroup(idea_line1, idea_line2).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        idea_group.move_to([3.4, 1.55, 0])

        roc_lhs = Text("Rate of change =", color=COLOR_MAIN, weight=BOLD).scale(0.40)
        num_txt = Text("Change in distance", color=COLOR_LABEL).scale(0.38)
        den_txt = Text("Change in time", color=COLOR_LABEL).scale(0.38)
        frac_bar = Line(LEFT * 1.45, RIGHT * 1.45, color=COLOR_LABEL, stroke_width=2.0)
        roc_frac = VGroup(num_txt, frac_bar, den_txt).arrange(DOWN, buff=0.10)
        roc_formula = VGroup(roc_lhs, roc_frac).arrange(RIGHT, buff=0.20)
        roc_formula.move_to([3.4, 0.25, 0])

        self.play(Write(idea_group, run_time=1.6))
        self.wait(1.0)
        self.play(FadeIn(roc_formula, shift=UP * 0.15, run_time=1.4))
        self.wait(2.2)

        # ── 4. Simple Example: t = 1 s to t = 2 s (21.5s -> 35.0s) ────────────
        dot1 = make_dot_on_curve(ax, 1.0, color=COLOR_SECANT, radius=0.085)
        dot2 = make_dot_on_curve(ax, 2.0, color=COLOR_SECANT, radius=0.085)
        drops1 = make_drop_lines(ax, 1.0, color=COLOR_SECANT)
        drops2 = make_drop_lines(ax, 2.0, color=COLOR_SECANT)

        lbl1 = Text("(1, 1)", color=COLOR_SECANT, weight=BOLD).scale(0.36)
        lbl1.next_to(dot1, UL, buff=0.12)
        lbl2 = Text("(2, 4)", color=COLOR_SECANT, weight=BOLD).scale(0.36)
        lbl2.next_to(dot2, UL, buff=0.12)

        interval_bar = Line(
            ax.c2p(1, 0), ax.c2p(2, 0),
            color=COLOR_SECANT, stroke_width=5.5,
        )

        ex_pt1 = Text("At t = 1 s:  distance = 1 m", color=COLOR_LABEL).scale(0.38)
        ex_pt2 = Text("At t = 2 s:  distance = 4 m", color=COLOR_LABEL).scale(0.38)
        ex_pts = VGroup(ex_pt1, ex_pt2).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        ex_pts.move_to([3.4, -0.95, 0])

        avg_lhs = Text("Average velocity =", color=COLOR_SECANT, weight=BOLD).scale(0.40)
        calc_num = Text("4 − 1", color=COLOR_SECANT).scale(0.40)
        calc_den = Text("2 − 1", color=COLOR_SECANT).scale(0.40)
        calc_bar = Line(LEFT * 0.55, RIGHT * 0.55, color=COLOR_SECANT, stroke_width=2.0)
        calc_frac = VGroup(calc_num, calc_bar, calc_den).arrange(DOWN, buff=0.08)
        avg_res = Text("= 3 m/s", color=COLOR_SECANT, weight=BOLD).scale(0.44)
        avg_calc = VGroup(avg_lhs, calc_frac, avg_res).arrange(RIGHT, buff=0.16)
        avg_calc.move_to([3.4, -2.05, 0])

        note_box = RoundedRectangle(
            width=5.5, height=0.80, corner_radius=0.12,
            fill_color="#1A1208", fill_opacity=0.88,
            stroke_color=COLOR_SECANT, stroke_width=1.6,
        ).move_to([3.4, -3.10, 0])
        note_txt = Text(
            "Average over the interval — not instantaneous speed",
            color=COLOR_SECANT,
        ).scale(0.34).move_to(note_box)

        self.play(
            FadeIn(dot1, scale=1.3),
            Create(drops1),
            FadeIn(lbl1),
            FadeIn(ex_pt1),
            run_time=1.3,
        )
        self.play(
            FadeIn(dot2, scale=1.3),
            Create(drops2),
            FadeIn(lbl2),
            FadeIn(ex_pt2),
            Create(interval_bar),
            run_time=1.3,
        )
        self.wait(1.2)
        self.play(
            FadeIn(avg_calc, shift=UP * 0.15, run_time=1.4),
        )
        self.wait(1.0)
        self.play(
            FadeIn(note_box, note_txt, run_time=1.0),
        )
        self.wait(4.5)

        # ── 5. Ending: Leave graph & two points visible for Part 3 (35.0s -> 40.0s)
        right_panel_cleanup = VGroup(
            idea_group, roc_formula, ex_pts, avg_calc,
            note_box, note_txt, interval_bar,
        )
        self.play(
            FadeOut(right_panel_cleanup, run_time=1.4),
        )
        self.play(
            Indicate(dot1, color=COLOR_SECANT, scale_factor=1.3),
            Indicate(dot2, color=COLOR_SECANT, scale_factor=1.3),
            run_time=1.2,
        )
        self.wait(2.4)
