"""
Part 3 — Average Velocity and Secant Line
=========================================
Duration: ~55 seconds
Objective: Explain how average velocity is represented by the slope of
a secant line, and show that shrinking the time interval changes the
average velocity.

Render independently:
    manim -qh --fps 30 --resolution 1920,1080 scenes/part3_average_velocity.py AverageVelocityScene
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from manim import *
from config import (
    BG_COLOR,
    COLOR_MAIN,
    COLOR_SECANT,
    COLOR_LABEL,
    AXES_COLOR,
)
from helpers import (
    s_func,
    avg_velocity,
    make_distance_time_axes,
    make_curve,
    make_secant_line,
    make_dot_on_curve,
)


class AverageVelocityScene(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR

        # ── 1. Continue with Distance-Time Graph from Part 2 (0.0s -> 3.0s) ───
        ax, ax_labels = make_distance_time_axes(
            x_range=(0, 4.3, 1),
            y_range=(0, 17, 4),
            x_length=5.6,
            y_length=4.7,
        )
        VGroup(ax, ax_labels).move_to([-3.1, -0.25, 0])

        curve = make_curve(ax, color=COLOR_MAIN, stroke_width=3.2)

        func_badge = RoundedRectangle(
            width=3.0, height=0.85, corner_radius=0.14,
            fill_color="#09172B", fill_opacity=0.92,
            stroke_color=COLOR_MAIN, stroke_width=2.0,
        ).move_to([3.4, 2.75, 0])
        func_text = Text("s(t) = t²", color=COLOR_MAIN, weight=BOLD).scale(0.62)
        func_text.move_to(func_badge)

        self.add(ax, ax_labels, curve, func_badge, func_text)

        # Highlight P = (2, 4) and Q = (3, 9)
        t1 = 2.0
        t2_init = 3.0
        dot_p = make_dot_on_curve(ax, t1, color=COLOR_SECANT, radius=0.09)
        dot_q = make_dot_on_curve(ax, t2_init, color=COLOR_SECANT, radius=0.09)

        lbl_p = Text("P = (2, 4)", color=COLOR_SECANT, weight=BOLD).scale(0.36)
        lbl_p.next_to(dot_p, UL, buff=0.14)

        lbl_q = Text("Q = (3, 9)", color=COLOR_SECANT, weight=BOLD).scale(0.36)
        lbl_q.next_to(dot_q, UL, buff=0.14)

        self.play(
            FadeIn(dot_p, scale=1.3),
            FadeIn(lbl_p),
            run_time=1.0,
        )
        self.play(
            FadeIn(dot_q, scale=1.3),
            FadeIn(lbl_q),
            run_time=1.0,
        )
        self.wait(0.8)

        # ── 2. Draw Orange Secant Line & Label (3.0s -> 7.5s) ──────────────────
        secant = make_secant_line(ax, t1, t2_init, color=COLOR_SECANT, stroke_width=3.0, extend=0.55)

        secant_lbl = Text("SECANT LINE", color=COLOR_SECANT, weight=BOLD).scale(0.36)
        secant_lbl.next_to(lbl_q, UP, buff=0.28).shift(LEFT * 0.15)

        self.play(Create(secant, run_time=1.6))
        self.play(FadeIn(secant_lbl, shift=UP * 0.1, run_time=0.9))
        self.wait(1.8)

        # ── 3. Rise & Run Triangle + Numerical Calculation (7.5s -> 16.5s) ─────
        corner_pt = ax.c2p(t2_init, s_func(t1))
        p_pt = ax.c2p(t1, s_func(t1))
        q_pt = ax.c2p(t2_init, s_func(t2_init))

        run_line = DashedLine(p_pt, corner_pt, color=COLOR_LABEL, stroke_width=2.5, dash_length=0.08)
        rise_line = DashedLine(corner_pt, q_pt, color=COLOR_SECANT, stroke_width=2.5, dash_length=0.08)

        run_lbl = Text("Δt = 1 s", color=COLOR_LABEL).scale(0.34)
        run_lbl.next_to(run_line, DOWN, buff=0.14)

        rise_lbl = Text("Δs = 5 m", color=COLOR_SECANT).scale(0.34)
        rise_lbl.next_to(rise_line, RIGHT, buff=0.14)

        calc_line1 = Text("Change in distance = 9 − 4 = 5 metres", color=COLOR_LABEL).scale(0.36)
        calc_line2 = Text("Change in time = 3 − 2 = 1 second", color=COLOR_LABEL).scale(0.36)
        calc_block = VGroup(calc_line1, calc_line2).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
        calc_block.move_to([3.4, 1.45, 0])

        avg_lhs = Text("Average velocity =", color=COLOR_SECANT, weight=BOLD).scale(0.39)
        avg_num = Text("5", color=COLOR_SECANT).scale(0.39)
        avg_den = Text("1", color=COLOR_SECANT).scale(0.39)
        avg_bar = Line(LEFT * 0.25, RIGHT * 0.25, color=COLOR_SECANT, stroke_width=2.0)
        avg_frac = VGroup(avg_num, avg_bar, avg_den).arrange(DOWN, buff=0.07)
        avg_rhs = Text("= 5 m/s", color=COLOR_SECANT, weight=BOLD).scale(0.42)
        avg_row = VGroup(avg_lhs, avg_frac, avg_rhs).arrange(RIGHT, buff=0.15)
        avg_row.move_to([3.4, 0.30, 0])

        self.play(
            Create(run_line),
            FadeIn(run_lbl),
            Create(rise_line),
            FadeIn(rise_lbl),
            run_time=1.5,
        )
        self.play(Write(calc_line1, run_time=1.4))
        self.play(Write(calc_line2, run_time=1.4))
        self.play(FadeIn(avg_row, shift=UP * 0.12, run_time=1.2))
        self.wait(2.5)

        # ── 4. Display General Slope Formula (16.5s -> 26.0s) ─────────────────
        formula_box = RoundedRectangle(
            width=5.6, height=1.55, corner_radius=0.15,
            fill_color="#09172B", fill_opacity=0.92,
            stroke_color=COLOR_SECANT, stroke_width=2.0,
        ).move_to([3.4, -1.25, 0])

        m_lhs = Text("m =", color=COLOR_SECANT, weight=BOLD).scale(0.45)
        m_num = Text("s(t₂) − s(t₁)", color=COLOR_LABEL).scale(0.40)
        m_den = Text("t₂ − t₁", color=COLOR_LABEL).scale(0.40)
        m_bar = Line(LEFT * 1.15, RIGHT * 1.15, color=COLOR_LABEL, stroke_width=2.0)
        m_frac = VGroup(m_num, m_bar, m_den).arrange(DOWN, buff=0.08)
        m_eq = VGroup(m_lhs, m_frac).arrange(RIGHT, buff=0.18)
        m_eq.move_to(formula_box.get_center() + UP * 0.16)

        slope_meaning = Text(
            "Slope of secant line = Average velocity",
            color=COLOR_SECANT, weight=BOLD,
        ).scale(0.34).next_to(formula_box.get_bottom(), UP, buff=0.18)

        self.play(
            FadeIn(formula_box),
            FadeIn(m_eq, shift=UP * 0.1),
            run_time=1.5,
        )
        self.play(FadeIn(slope_meaning, run_time=1.0))
        self.wait(4.5)

        # ── 5. Shrink Time Interval: Move Q Closer to P (26.0s -> 44.0s) ──────
        static_cleanup = VGroup(
            calc_block, avg_row, run_line, rise_line,
            run_lbl, rise_lbl, lbl_q, secant_lbl,
        )
        self.play(FadeOut(static_cleanup, run_time=1.0))

        formula_group = VGroup(formula_box, m_eq, slope_meaning)
        self.play(formula_group.animate.move_to([3.4, 1.15, 0]), run_time=0.9)

        t2_tracker = ValueTracker(3.0)

        self.remove(dot_q, secant)

        dyn_secant = always_redraw(
            lambda: make_secant_line(
                ax, t1, t2_tracker.get_value(),
                color=COLOR_SECANT, stroke_width=3.0, extend=0.55,
            )
        )
        dyn_dot_q = always_redraw(
            lambda: make_dot_on_curve(
                ax, t2_tracker.get_value(),
                color=COLOR_SECANT, radius=0.09,
            )
        )
        dyn_lbl_q = always_redraw(
            lambda: Text("Q", color=COLOR_SECANT, weight=BOLD)
            .scale(0.36)
            .next_to(
                ax.c2p(t2_tracker.get_value(), s_func(t2_tracker.get_value())),
                DR, buff=0.16,
            )
        )

        def get_dyn_triangle():
            t2v = t2_tracker.get_value()
            p_c = ax.c2p(t1, s_func(t1))
            c_c = ax.c2p(t2v, s_func(t1))
            q_c = ax.c2p(t2v, s_func(t2v))
            h_l = DashedLine(p_c, c_c, color=COLOR_LABEL, stroke_width=2.2, dash_length=0.06)
            v_l = DashedLine(c_c, q_c, color=COLOR_SECANT, stroke_width=2.2, dash_length=0.06)
            return VGroup(h_l, v_l)

        dyn_tri = always_redraw(get_dyn_triangle)

        live_box = RoundedRectangle(
            width=5.6, height=1.85, corner_radius=0.15,
            fill_color="#141008", fill_opacity=0.92,
            stroke_color=COLOR_SECANT, stroke_width=2.0,
        ).move_to([3.4, -1.05, 0])

        def get_live_readout():
            t2v = t2_tracker.get_value()
            h_val = t2v - t1
            v_avg = avg_velocity(t1, t2v)
            l1 = Text(f"Interval:  2.0 s  →  {t2v:.2f} s   (h = {h_val:.2f} s)", color=COLOR_LABEL).scale(0.34)
            l2 = Text(f"Average velocity = {v_avg:.2f} m/s", color=COLOR_SECANT, weight=BOLD).scale(0.46)
            grp = VGroup(l1, l2).arrange(DOWN, buff=0.24)
            grp.move_to(live_box)
            return grp

        live_readout = always_redraw(get_live_readout)

        shrink_note = Text(
            "Shrinking the interval changes the average velocity",
            color=COLOR_LABEL,
        ).scale(0.34).move_to([3.4, -2.55, 0])

        self.add(dyn_tri, dyn_secant, dyn_dot_q, dyn_lbl_q)
        self.play(
            FadeIn(live_box),
            FadeIn(live_readout),
            FadeIn(shrink_note),
            run_time=1.0,
        )
        self.wait(1.2)

        # Step 1: t2: 3.0 -> 2.5
        self.play(t2_tracker.animate.set_value(2.5), run_time=2.5, rate_func=smooth)
        self.wait(2.0)

        # Step 2: t2: 2.5 -> 2.15
        self.play(t2_tracker.animate.set_value(2.15), run_time=2.5, rate_func=smooth)
        self.wait(2.0)

        # Step 3: t2: 2.15 -> 2.06 (extremely close, without completing tangent explanation)
        self.play(t2_tracker.animate.set_value(2.06), run_time=2.2, rate_func=smooth)
        self.wait(2.2)

        # ── 6. Ending Question (44.0s -> 55.0s) ───────────────────────────────
        live_readout.clear_updaters()
        dyn_secant.clear_updaters()
        dyn_dot_q.clear_updaters()
        dyn_lbl_q.clear_updaters()
        dyn_tri.clear_updaters()

        self.play(
            FadeOut(formula_group),
            FadeOut(live_box),
            FadeOut(live_readout),
            FadeOut(shrink_note),
            run_time=1.2,
        )

        end_q1 = Text("What happens when these", color=COLOR_LABEL).scale(0.50)
        end_q2 = Text("two points become", color=COLOR_LABEL).scale(0.50)
        end_q3 = Text("extremely close?", color=COLOR_SECANT, weight=BOLD).scale(0.54)
        end_q = VGroup(end_q1, end_q2, end_q3).arrange(DOWN, buff=0.20)
        end_q.move_to([3.4, -0.25, 0])

        self.play(Write(end_q, run_time=2.2))
        self.play(
            Indicate(dot_p, color=COLOR_SECANT, scale_factor=1.35),
            Indicate(dyn_dot_q, color=COLOR_SECANT, scale_factor=1.35),
            run_time=1.2,
        )
        self.wait(4.2)
