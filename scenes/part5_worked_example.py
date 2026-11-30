"""
Part 5 — The Mathematical Derivation (Worked Example)
=====================================================
Duration: ~75 seconds
Objective: Derive the derivative of s(t) = t² using the first-principles
           definition, calculate instantaneous velocity at t = 2 seconds,
           and synchronise the converging average velocities with the secant
           line approaching the tangent line on the graph.

Render independently:
    manim -qh --fps 30 --resolution 1920,1080 --output_file part5_worked_example scenes/part5_worked_example.py WorkedExampleScene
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


# ── TeX-free equation helpers ─────────────────────────────────────────────────

def make_fraction(num_str: str, den_str: str, color=COLOR_LABEL, scale=0.46) -> VGroup:
    """Build a vertical fraction using Text + Line (no LaTeX)."""
    num = Text(num_str, color=color).scale(scale)
    den = Text(den_str, color=color).scale(scale)
    bar_half = max(num.width, den.width, 0.5) * 0.55
    bar = Line(LEFT * bar_half, RIGHT * bar_half, color=color, stroke_width=2.0)
    return VGroup(num, bar, den).arrange(DOWN, buff=0.10)


def make_limit_prefix(scale=0.46) -> VGroup:
    """Build 'lim' with 'h → 0' underneath."""
    lim_word = Text("lim", color=COLOR_LABEL, weight=BOLD).scale(scale)
    lim_sub = Text("h → 0", color=COLOR_TANGENT).scale(scale * 0.62)
    return VGroup(lim_word, lim_sub).arrange(DOWN, buff=0.06)


def make_deriv_eq(
    lhs_str: str,
    num_str: str | None = None,
    den_str: str | None = None,
    rhs_str: str | None = None,
    with_limit: bool = True,
    lhs_color=COLOR_TANGENT,
    rhs_color=COLOR_LABEL,
    scale=0.46,
) -> VGroup:
    """Build an equation of the form: s'(t) = [lim h→0] (num/den OR rhs)."""
    parts = [Text(lhs_str, color=lhs_color, weight=BOLD).scale(scale)]
    if with_limit:
        parts.append(make_limit_prefix(scale=scale))
    if num_str is not None and den_str is not None:
        parts.append(make_fraction(num_str, den_str, color=rhs_color, scale=scale))
    elif rhs_str is not None:
        parts.append(Text(rhs_str, color=rhs_color, weight=BOLD if rhs_color == COLOR_TANGENT else NORMAL).scale(scale))
    return VGroup(*parts).arrange(RIGHT, buff=0.22)


# ── Scene ─────────────────────────────────────────────────────────────────────

class WorkedExampleScene(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR

        # ════════════════════════════════════════════════════════════════════
        # 1. Title & Function Setup (0.0s -> 7.0s)
        # ════════════════════════════════════════════════════════════════════
        header = Text("FIRST-PRINCIPLES DERIVATIVE", color=COLOR_MAIN, weight=BOLD).scale(0.62)
        header.to_edge(UP, buff=0.42)

        func_card = RoundedRectangle(
            width=4.0, height=0.95, corner_radius=0.14,
            fill_color="#09172B", fill_opacity=0.94,
            stroke_color=COLOR_MAIN, stroke_width=2.2,
        ).move_to([0, 2.15, 0])
        func_lbl = Text("s(t) = t²", color=COLOR_MAIN, weight=BOLD).scale(0.62)
        func_lbl.move_to(func_card)

        h_explain = Text(
            "where  h  is a small change in time  (h ≠ 0)",
            color=COLOR_LABEL,
        ).scale(0.38).move_to([0, 1.32, 0])

        self.play(Write(header, run_time=1.5))
        self.play(FadeIn(func_card), Write(func_lbl, run_time=1.5))
        self.play(FadeIn(h_explain, shift=UP * 0.08, run_time=1.2))
        self.wait(3.2)

        # ════════════════════════════════════════════════════════════════════
        # 2. Step-by-Step Algebraic Derivation (7.0s -> 43.0s)
        #    Keep top card visible; show each step cleanly in a central box.
        # ════════════════════════════════════════════════════════════════════
        eq_panel = RoundedRectangle(
            width=10.6, height=3.2, corner_radius=0.18,
            fill_color="#09172B", fill_opacity=0.92,
            stroke_color=AXES_COLOR, stroke_width=1.8,
        ).move_to([0, -0.75, 0])

        step_caption = Text("", color=COLOR_LABEL).scale(0.40)

        self.play(FadeIn(eq_panel, run_time=0.8))

        # Step 1: Derivative definition
        cap1 = Text("Step 1:  Derivative definition", color=COLOR_LABEL).scale(0.40)
        cap1.move_to([0, 0.35, 0])
        eq1 = make_deriv_eq(
            "s'(t) =",
            num_str="s(t + h) − s(t)",
            den_str="h",
            with_limit=True,
            rhs_color=COLOR_LABEL,
            scale=0.50,
        ).move_to([0, -0.95, 0])

        self.play(FadeIn(cap1, run_time=0.8), Write(eq1, run_time=2.2))
        self.wait(3.4)

        # Step 2: Substitute s(t) = t²
        cap2 = Text("Step 2:  Substitute  s(t) = t²", color=COLOR_SECANT, weight=BOLD).scale(0.40)
        cap2.move_to([0, 0.35, 0])
        eq2 = make_deriv_eq(
            "s'(t) =",
            num_str="(t + h)² − t²",
            den_str="h",
            with_limit=True,
            rhs_color=COLOR_SECANT,
            scale=0.50,
        ).move_to([0, -0.95, 0])

        self.play(
            FadeOut(cap1, run_time=0.4),
            FadeIn(cap2, run_time=0.6),
            ReplacementTransform(eq1, eq2, run_time=1.4),
        )
        self.wait(3.4)

        # Step 3: Expand (t + h)² = t² + 2th + h²
        cap3 = Text("Step 3:  Expand  (t + h)² = t² + 2th + h²", color=COLOR_SECANT, weight=BOLD).scale(0.40)
        cap3.move_to([0, 0.35, 0])
        eq3 = make_deriv_eq(
            "s'(t) =",
            num_str="t² + 2th + h² − t²",
            den_str="h",
            with_limit=True,
            rhs_color=COLOR_SECANT,
            scale=0.50,
        ).move_to([0, -0.95, 0])

        self.play(
            FadeOut(cap2, run_time=0.4),
            FadeIn(cap3, run_time=0.6),
            ReplacementTransform(eq2, eq3, run_time=1.4),
        )
        self.wait(3.6)

        # Step 4: Simplify (cancel t² - t²)
        cap4 = Text("Step 4:  Simplify  (t² − t² = 0)", color=COLOR_SECANT, weight=BOLD).scale(0.40)
        cap4.move_to([0, 0.35, 0])
        eq4 = make_deriv_eq(
            "s'(t) =",
            num_str="2th + h²",
            den_str="h",
            with_limit=True,
            rhs_color=COLOR_SECANT,
            scale=0.50,
        ).move_to([0, -0.95, 0])

        self.play(
            FadeOut(cap3, run_time=0.4),
            FadeIn(cap4, run_time=0.6),
            ReplacementTransform(eq3, eq4, run_time=1.4),
        )
        self.wait(3.2)

        # Step 5a: Factor out h
        cap5a = Text("Step 5:  Factor out h  (since h ≠ 0, we can cancel h)", color=COLOR_SECANT, weight=BOLD).scale(0.38)
        cap5a.move_to([0, 0.35, 0])
        eq5a = make_deriv_eq(
            "s'(t) =",
            num_str="h(2t + h)",
            den_str="h",
            with_limit=True,
            rhs_color=COLOR_SECANT,
            scale=0.50,
        ).move_to([0, -0.95, 0])

        self.play(
            FadeOut(cap4, run_time=0.4),
            FadeIn(cap5a, run_time=0.6),
            ReplacementTransform(eq4, eq5a, run_time=1.3),
        )
        self.wait(2.8)

        # Step 5b: Cancel h -> lim(h->0) (2t + h)
        eq5b = make_deriv_eq(
            "s'(t) =",
            rhs_str="(2t + h)",
            with_limit=True,
            rhs_color=COLOR_SECANT,
            scale=0.52,
        ).move_to([0, -0.95, 0])

        self.play(ReplacementTransform(eq5a, eq5b, run_time=1.3))
        self.wait(3.0)

        # Step 6: Apply the limit h -> 0 -> s'(t) = 2t
        cap6 = Text("Step 6:  Apply the limit as  h → 0", color=COLOR_TANGENT, weight=BOLD).scale(0.42)
        cap6.move_to([0, 0.35, 0])
        eq6 = Text("s'(t) = 2t", color=COLOR_TANGENT, weight=BOLD).scale(0.82)
        eq6.move_to([0, -0.95, 0])

        self.play(
            FadeOut(cap5a, run_time=0.4),
            FadeIn(cap6, run_time=0.6),
            eq_panel.animate.set_stroke(COLOR_TANGENT, width=2.8).set_fill("#081A12", opacity=0.94),
            ReplacementTransform(eq5b, eq6, run_time=1.5),
        )
        self.play(Indicate(eq6, color=COLOR_TANGENT, scale_factor=1.12, run_time=1.3))
        self.wait(3.0)

        # ════════════════════════════════════════════════════════════════════
        # 3. Substitute t = 2 -> s'(2) = 4 m/s (43.0s -> 53.0s)
        # ════════════════════════════════════════════════════════════════════
        self.play(
            FadeOut(h_explain),
            FadeOut(cap6),
            eq6.animate.move_to([0, 0.10, 0]).scale(0.85),
            run_time=0.9,
        )

        sub_t2_lbl = Text("At  t = 2 seconds:", color=COLOR_LABEL).scale(0.44)
        sub_t2_eq = Text("s'(2) = 2(2) = 4 m/s", color=COLOR_TANGENT, weight=BOLD).scale(0.66)
        sub_t2_grp = VGroup(sub_t2_lbl, sub_t2_eq).arrange(DOWN, buff=0.22)
        sub_t2_grp.move_to([0, -1.25, 0])

        self.play(Write(sub_t2_lbl, run_time=1.0))
        self.play(Write(sub_t2_eq, run_time=1.8))
        self.play(Indicate(sub_t2_eq, color=COLOR_TANGENT, scale_factor=1.10, run_time=1.3))
        self.wait(3.2)

        # ════════════════════════════════════════════════════════════════════
        # 4. Synchronised Visual Demonstration on Graph (53.0s -> 68.5s)
        #    h = 1 -> 5 m/s, h = 0.5 -> 4.5 m/s, h = 0.1 -> 4.1 m/s -> 4 m/s
        # ════════════════════════════════════════════════════════════════════
        self.play(
            FadeOut(header),
            FadeOut(func_card),
            FadeOut(func_lbl),
            FadeOut(eq_panel),
            FadeOut(eq6),
            FadeOut(sub_t2_grp),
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

        g_badge = RoundedRectangle(
            width=3.0, height=0.82, corner_radius=0.14,
            fill_color="#09172B", fill_opacity=0.92,
            stroke_color=COLOR_MAIN, stroke_width=2.0,
        ).move_to([3.4, 2.75, 0])
        g_badge_txt = Text("s(t) = t²", color=COLOR_MAIN, weight=BOLD).scale(0.58).move_to(g_badge)

        t1 = 2.0
        h_tracker = ValueTracker(1.0)

        dot_p = make_dot_on_curve(ax, t1, color=COLOR_TANGENT, radius=0.09)
        lbl_p = Text("P = (2, 4)", color=COLOR_TANGENT, weight=BOLD).scale(0.35)
        lbl_p.next_to(dot_p, UL, buff=0.16)
        p_drops = make_drop_lines(ax, t1, color=COLOR_TANGENT)

        # Faint reference tangent line first, brightened at the end
        ref_tangent = make_tangent_line(ax, t1, color=COLOR_TANGENT, stroke_width=2.0, half_length=2.2)
        ref_tangent.set_stroke(opacity=0.30)

        dyn_secant = always_redraw(
            lambda: make_secant_line(
                ax, t1, t1 + h_tracker.get_value(),
                color=COLOR_SECANT, stroke_width=3.0, extend=0.55,
            )
        )
        dyn_dot_q = always_redraw(
            lambda: make_dot_on_curve(ax, t1 + h_tracker.get_value(), color=COLOR_SECANT, radius=0.085)
        )

        self.play(
            Create(ax),
            FadeIn(ax_labels),
            Create(curve),
            FadeIn(g_badge, g_badge_txt),
            FadeIn(ref_tangent, p_drops, dot_p, lbl_p),
            FadeIn(dyn_secant, dyn_dot_q),
            run_time=1.4,
        )

        # Right-panel convergence table
        conv_title = Text("Average Velocity Approaching Derivative", color=COLOR_LABEL, weight=BOLD).scale(0.36)
        conv_title.move_to([3.4, 1.85, 0])

        conv_box = RoundedRectangle(
            width=5.6, height=2.55, corner_radius=0.15,
            fill_color="#09172B", fill_opacity=0.92,
            stroke_color=COLOR_SECANT, stroke_width=1.8,
        ).move_to([3.4, 0.25, 0])

        row1 = Text("h = 1.0  →  5.0 m/s", color=COLOR_SECANT, weight=BOLD).scale(0.42)
        row2 = Text("h = 0.5  →  4.5 m/s", color=COLOR_SECANT, weight=BOLD).scale(0.42)
        row3 = Text("h = 0.1  →  4.1 m/s", color=COLOR_SECANT, weight=BOLD).scale(0.42)
        rows = VGroup(row1, row2, row3).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        rows.move_to(conv_box)

        self.play(FadeIn(conv_title, conv_box), run_time=0.7)
        self.play(FadeIn(row1, shift=RIGHT * 0.12), run_time=0.9)
        self.wait(0.8)

        self.play(
            h_tracker.animate.set_value(0.5),
            FadeIn(row2, shift=RIGHT * 0.12),
            run_time=1.8,
            rate_func=smooth,
        )
        self.wait(0.8)

        self.play(
            h_tracker.animate.set_value(0.1),
            FadeIn(row3, shift=RIGHT * 0.12),
            run_time=1.8,
            rate_func=smooth,
        )
        self.wait(0.8)

        # Approach h -> 0 and snap to green tangent line
        approach_note = Text(
            "As h → 0, average velocity → 4 m/s",
            color=COLOR_TANGENT, weight=BOLD,
        ).scale(0.37).move_to([3.4, -1.45, 0])

        dyn_secant.clear_updaters()
        dyn_dot_q.clear_updaters()
        final_tangent = make_tangent_line(ax, t1, color=COLOR_TANGENT, stroke_width=3.6, half_length=2.2)
        tangent_lbl = Text("TANGENT LINE", color=COLOR_TANGENT, weight=BOLD).scale(0.34)
        tangent_lbl.next_to(final_tangent.get_end(), RIGHT, buff=0.14).shift(DOWN * 0.28)

        self.play(
            FadeOut(dyn_dot_q),
            FadeOut(ref_tangent),
            ReplacementTransform(dyn_secant, final_tangent),
            FadeIn(tangent_lbl, shift=UP * 0.08),
            FadeIn(approach_note, shift=UP * 0.08),
            run_time=1.8,
        )
        self.wait(2.4)

        # ════════════════════════════════════════════════════════════════════
        # 5. Ending: Return to Graph & Final Highlight (68.5s -> 75.0s)
        # ════════════════════════════════════════════════════════════════════
        self.play(
            FadeOut(conv_title),
            FadeOut(conv_box),
            FadeOut(rows),
            FadeOut(approach_note),
            run_time=0.8,
        )

        final_card = RoundedRectangle(
            width=5.7, height=1.75, corner_radius=0.16,
            fill_color="#081A12", fill_opacity=0.95,
            stroke_color=COLOR_TANGENT, stroke_width=2.8,
        ).move_to([3.4, 0.15, 0])

        end_line1 = Text("At  t = 2 seconds,", color=COLOR_LABEL).scale(0.42)
        end_line2 = Text("instantaneous velocity = 4 m/s", color=COLOR_TANGENT, weight=BOLD).scale(0.43)
        end_txt = VGroup(end_line1, end_line2).arrange(DOWN, buff=0.22).move_to(final_card)

        self.play(
            FadeIn(final_card),
            Write(end_txt, run_time=1.6),
            Indicate(dot_p, color=COLOR_TANGENT, scale_factor=1.45),
            Indicate(final_tangent, color=COLOR_TANGENT, scale_factor=1.04),
        )
        self.wait(5.0)
