"""
Part 4 — Instantaneous Velocity and Tangent Line
================================================
Duration: ~60 seconds
Objective: Explain the difference between average velocity and instantaneous
velocity, and introduce the tangent line and limit definition of the derivative.

Render independently:
    manim -qh --fps 30 --resolution 1920,1080 scenes/part4_instantaneous_velocity.py InstantaneousVelocityScene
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
    avg_velocity,
    make_distance_time_axes,
    make_curve,
    make_secant_line,
    make_tangent_line,
    make_dot_on_curve,
    make_drop_lines,
)


class InstantaneousVelocityScene(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR

        # ── 1. Continue with Distance-Time Graph from Part 3 (0.0s -> 3.0s) ───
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

        t1 = 2.0
        h_tracker = ValueTracker(1.0)

        dot_p = make_dot_on_curve(ax, t1, color=COLOR_SECANT, radius=0.09)
        lbl_p = Text("P = (2, 4)", color=COLOR_SECANT, weight=BOLD).scale(0.36)
        lbl_p.next_to(dot_p, UL, buff=0.16)

        dyn_secant = always_redraw(
            lambda: make_secant_line(
                ax, t1, t1 + h_tracker.get_value(),
                color=COLOR_SECANT, stroke_width=3.0, extend=0.55,
            )
        )
        dyn_dot_q = always_redraw(
            lambda: make_dot_on_curve(
                ax, t1 + h_tracker.get_value(),
                color=COLOR_SECANT, radius=0.085,
            )
        )
        dyn_lbl_q = always_redraw(
            lambda: Text("Q", color=COLOR_SECANT, weight=BOLD)
            .scale(0.36)
            .next_to(
                ax.c2p(t1 + h_tracker.get_value(), s_func(t1 + h_tracker.get_value())),
                DR, buff=0.16,
            )
        )

        self.add(ax, ax_labels, curve, func_badge, func_text, dot_p, lbl_p)
        self.add(dyn_secant, dyn_dot_q, dyn_lbl_q)

        # Live h and secant slope panel
        limit_status_box = RoundedRectangle(
            width=5.6, height=1.80, corner_radius=0.15,
            fill_color="#141008", fill_opacity=0.92,
            stroke_color=COLOR_SECANT, stroke_width=2.0,
        ).move_to([3.4, 0.95, 0])

        def get_limit_readout():
            hv = h_tracker.get_value()
            slope = avg_velocity(t1, t1 + hv)
            l1 = Text(f"Time interval:  h = {hv:.3f} s   (h ≠ 0)", color=COLOR_LABEL).scale(0.35)
            l2 = Text(f"Secant slope = {slope:.3f} m/s", color=COLOR_SECANT, weight=BOLD).scale(0.45)
            grp = VGroup(l1, l2).arrange(DOWN, buff=0.22)
            grp.move_to(limit_status_box)
            return grp

        limit_readout = always_redraw(get_limit_readout)

        limit_note = Text(
            "As h → 0, Q approaches P without merging first",
            color=COLOR_LABEL,
        ).scale(0.33).move_to([3.4, -0.35, 0])

        self.play(
            FadeIn(limit_status_box),
            FadeIn(limit_readout),
            FadeIn(limit_note),
            run_time=1.0,
        )
        self.wait(1.5)

        # ── 2. Smoothly Shrink h -> 0 (3.0s -> 16.0s) ──────────────────────────
        self.play(h_tracker.animate.set_value(0.5), run_time=3.0, rate_func=smooth)
        self.wait(1.2)
        self.play(h_tracker.animate.set_value(0.15), run_time=3.0, rate_func=smooth)
        self.wait(1.2)
        self.play(h_tracker.animate.set_value(0.015), run_time=3.2, rate_func=smooth)
        self.wait(1.4)

        # ── 3. Transition to Green Tangent Line (16.0s -> 24.0s) ──────────────
        limit_readout.clear_updaters()
        dyn_secant.clear_updaters()
        dyn_dot_q.clear_updaters()
        dyn_lbl_q.clear_updaters()

        tangent = make_tangent_line(
            ax, t1, color=COLOR_TANGENT, stroke_width=3.4, half_length=2.2,
        )
        tangent_lbl = Text("TANGENT LINE", color=COLOR_TANGENT, weight=BOLD).scale(0.36)
        tangent_lbl.next_to(tangent.get_end(), DOWN, buff=0.18).shift(RIGHT * 0.15)

        p_drops = make_drop_lines(ax, t1, color=COLOR_TANGENT)

        self.play(
            FadeOut(dyn_dot_q),
            FadeOut(dyn_lbl_q),
            ReplacementTransform(dyn_secant, tangent),
            dot_p.animate.set_color(COLOR_TANGENT),
            lbl_p.animate.set_color(COLOR_TANGENT),
            Create(p_drops),
            run_time=1.8,
        )
        self.play(FadeIn(tangent_lbl, shift=UP * 0.1, run_time=1.0))

        tan_status_txt = VGroup(
            Text("Limiting slope as h → 0", color=COLOR_LABEL).scale(0.35),
            Text("Tangent line at t = 2 s", color=COLOR_TANGENT, weight=BOLD).scale(0.45),
        ).arrange(DOWN, buff=0.22).move_to(limit_status_box)

        self.play(
            limit_status_box.animate.set_stroke(COLOR_TANGENT, width=2.2).set_fill("#081A12", opacity=0.92),
            FadeOut(limit_readout),
            FadeIn(tan_status_txt),
            FadeOut(limit_note),
            run_time=1.2,
        )
        self.wait(2.5)

        # ── 4. Explain Tangent Line vs Average Velocity (24.0s -> 34.0s) ──────
        self.play(
            FadeOut(limit_status_box),
            FadeOut(tan_status_txt),
            run_time=0.8,
        )

        explain1 = Text("A tangent line gives the slope at ONE point.", color=COLOR_LABEL).scale(0.36)
        explain2 = Text("Its slope = instantaneous velocity at that instant.", color=COLOR_TANGENT, weight=BOLD).scale(0.36)
        explain_grp = VGroup(explain1, explain2).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
        explain_grp.move_to([3.4, 1.55, 0])

        contrast_box = RoundedRectangle(
            width=5.7, height=1.25, corner_radius=0.14,
            fill_color="#09172B", fill_opacity=0.90,
            stroke_color=AXES_COLOR, stroke_width=1.5,
        ).move_to([3.4, 0.25, 0])
        c_row1 = Text("Average velocity:  interval  [t, t + h]", color=COLOR_SECANT).scale(0.34)
        c_row2 = Text("Instantaneous velocity:  exact instant t", color=COLOR_TANGENT, weight=BOLD).scale(0.34)
        c_rows = VGroup(c_row1, c_row2).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to(contrast_box)

        self.play(Write(explain1, run_time=1.5))
        self.play(Write(explain2, run_time=1.6))
        self.wait(1.0)
        self.play(FadeIn(contrast_box, c_rows, run_time=1.4))
        self.wait(3.5)

        # ── 5. Limit Expression & Derivative Definition (34.0s -> 49.0s) ──────
        self.play(
            FadeOut(contrast_box),
            FadeOut(c_rows),
            FadeOut(explain_grp),
            run_time=0.9,
        )

        word_lim_1 = Text("Instantaneous velocity = Limit of average", color=COLOR_LABEL).scale(0.35)
        word_lim_2 = Text("velocity as the time interval approaches zero.", color=COLOR_LABEL).scale(0.35)
        word_lim = VGroup(word_lim_1, word_lim_2).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        word_lim.move_to([3.4, 1.55, 0])

        eq_box = RoundedRectangle(
            width=5.8, height=1.85, corner_radius=0.16,
            fill_color="#081A12", fill_opacity=0.92,
            stroke_color=COLOR_TANGENT, stroke_width=2.2,
        ).move_to([3.4, -0.15, 0])

        vt_lhs = Text("v(t) =", color=COLOR_TANGENT, weight=BOLD).scale(0.46)
        lim_word = Text("lim", color=COLOR_LABEL, weight=BOLD).scale(0.44)
        lim_sub = Text("h → 0", color=COLOR_TANGENT).scale(0.28)
        lim_grp = VGroup(lim_word, lim_sub).arrange(DOWN, buff=0.06)

        f_num = Text("s(t + h) − s(t)", color=COLOR_LABEL).scale(0.38)
        f_den = Text("h", color=COLOR_LABEL).scale(0.38)
        f_bar = Line(LEFT * 1.25, RIGHT * 1.25, color=COLOR_LABEL, stroke_width=2.0)
        f_frac = VGroup(f_num, f_bar, f_den).arrange(DOWN, buff=0.08)

        lim_formula = VGroup(vt_lhs, lim_grp, f_frac).arrange(RIGHT, buff=0.18)
        lim_formula.move_to(eq_box)

        deriv_note = Text(
            "Instantaneous rate of change  =  The Derivative",
            color=COLOR_TANGENT, weight=BOLD,
        ).scale(0.35).move_to([3.4, -1.65, 0])

        self.play(Write(word_lim, run_time=2.0))
        self.play(
            FadeIn(eq_box),
            FadeIn(lim_formula, shift=UP * 0.12),
            run_time=1.8,
        )
        self.wait(2.2)
        self.play(FadeIn(deriv_note, shift=UP * 0.1, run_time=1.2))
        self.wait(5.5)

        # ── 6. Ending: Highlight t = 2 & Ask Next Question (49.0s -> 60.0s) ────
        self.play(
            FadeOut(word_lim),
            FadeOut(eq_box),
            FadeOut(lim_formula),
            FadeOut(deriv_note),
            run_time=1.2,
        )

        end_q1 = Text("Can we calculate this", color=COLOR_LABEL).scale(0.50)
        end_q2 = Text("slope mathematically?", color=COLOR_TANGENT, weight=BOLD).scale(0.54)
        end_q = VGroup(end_q1, end_q2).arrange(DOWN, buff=0.22)
        end_q.move_to([3.4, -0.25, 0])

        self.play(
            Indicate(dot_p, color=COLOR_TANGENT, scale_factor=1.45),
            Indicate(tangent, color=COLOR_TANGENT, scale_factor=1.04),
            run_time=1.5,
        )
        self.play(Write(end_q, run_time=2.0))
        self.wait(5.3)
