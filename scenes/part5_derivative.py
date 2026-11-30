"""
Part 5 — Calculating the Derivative (Worked Example)
=====================================================
Duration: ~65 seconds
Objective: Algebraically derive s'(t) = 2t from the limit definition,
           then evaluate at t = 2 to confirm instantaneous velocity = 4 m/s.

Render independently:
    cd /Users/peterpan/Desktop/MATHS_VID/M3_Derivatives_Video
    manim -qh --fps 30 --resolution 1920,1080 --output_file part5_derivative scenes/part5_derivative.py DerivativeScene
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
    make_distance_time_axes,
    make_curve,
    make_tangent_line,
    make_dot_on_curve,
    make_drop_lines,
)


# ── Helper: fraction rendered purely with Text + Line ─────────────────────────

def make_fraction(num_str: str, den_str: str, color=COLOR_LABEL, scale=0.42) -> VGroup:
    """Return a VGroup with [numerator, bar, denominator] arranged vertically."""
    num  = Text(num_str, color=color).scale(scale)
    bar  = Line(LEFT * max(num.width, 0.6) * 0.65, RIGHT * max(num.width, 0.6) * 0.65,
                color=color, stroke_width=1.8)
    den  = Text(den_str, color=color).scale(scale)
    grp  = VGroup(num, bar, den).arrange(DOWN, buff=0.09)
    return grp


def make_lim_expr(
    lhs_str: str,
    num_str: str,
    den_str: str,
    lhs_color=COLOR_TANGENT,
    frac_color=COLOR_LABEL,
    scale=0.42,
) -> VGroup:
    """
    Builds:   lhs = lim    num
              h→0  ────
                    den
    Returns a VGroup arranged horizontally.
    """
    lhs      = Text(lhs_str, color=lhs_color, weight=BOLD).scale(scale)
    eq       = Text("=", color=COLOR_LABEL).scale(scale)
    lim_word = Text("lim", color=COLOR_LABEL, weight=BOLD).scale(scale)
    lim_sub  = Text("h → 0", color=COLOR_TANGENT).scale(scale * 0.65)
    lim_grp  = VGroup(lim_word, lim_sub).arrange(DOWN, buff=0.07)
    frac     = make_fraction(num_str, den_str, color=frac_color, scale=scale)
    return VGroup(lhs, eq, lim_grp, frac).arrange(RIGHT, buff=0.18)


# ── Scene ─────────────────────────────────────────────────────────────────────

class DerivativeScene(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR

        # ════════════════════════════════════════════════════════════════════
        # 1. Reconstruct the ending state from Part 4 (0.0 s → 2.0 s)
        #    Graph on left, green tangent at t = 2, "slope mathematically?" on right
        # ════════════════════════════════════════════════════════════════════
        ax, ax_labels = make_distance_time_axes(
            x_range=(0, 4.3, 1),
            y_range=(0, 17, 4),
            x_length=5.6,
            y_length=4.7,
        )
        VGroup(ax, ax_labels).move_to([-3.1, -0.25, 0])

        curve    = make_curve(ax, color=COLOR_MAIN, stroke_width=3.2)
        tangent  = make_tangent_line(ax, 2.0, color=COLOR_TANGENT, stroke_width=3.4, half_length=2.2)
        p_drops  = make_drop_lines(ax, 2.0, color=COLOR_TANGENT)
        dot_p    = make_dot_on_curve(ax, 2.0, color=COLOR_TANGENT, radius=0.09)

        lbl_p = Text("P = (2, 4)", color=COLOR_TANGENT, weight=BOLD).scale(0.36)
        lbl_p.next_to(dot_p, UL, buff=0.16)

        tangent_lbl = Text("TANGENT LINE", color=COLOR_TANGENT, weight=BOLD).scale(0.36)
        tangent_lbl.next_to(tangent.get_end(), DOWN, buff=0.18).shift(RIGHT * 0.15)

        func_badge = RoundedRectangle(
            width=3.0, height=0.85, corner_radius=0.14,
            fill_color="#09172B", fill_opacity=0.92,
            stroke_color=COLOR_MAIN, stroke_width=2.0,
        ).move_to([3.4, 2.75, 0])
        func_text = Text("s(t) = t²", color=COLOR_MAIN, weight=BOLD).scale(0.62)
        func_text.move_to(func_badge)

        # Closing question from Part 4
        end_q1 = Text("Can we calculate this", color=COLOR_LABEL).scale(0.50)
        end_q2 = Text("slope mathematically?", color=COLOR_TANGENT, weight=BOLD).scale(0.54)
        end_q  = VGroup(end_q1, end_q2).arrange(DOWN, buff=0.22).move_to([3.4, -0.25, 0])

        self.add(ax, ax_labels, curve, func_badge, func_text,
                 tangent, tangent_lbl, p_drops, dot_p, lbl_p, end_q)
        self.wait(2.0)

        # ════════════════════════════════════════════════════════════════════
        # 2. Section header: "CALCULATING THE DERIVATIVE" (2.0 s → 5.0 s)
        # ════════════════════════════════════════════════════════════════════
        self.play(FadeOut(end_q), run_time=0.6)

        part5_header = Text("CALCULATING THE DERIVATIVE",
                            color=COLOR_MAIN, weight=BOLD).scale(0.58)
        part5_header.move_to([3.4, 2.1, 0])

        self.play(Write(part5_header, run_time=1.4))
        self.wait(1.0)

        # ════════════════════════════════════════════════════════════════════
        # 3. Step 0 — Write the limit definition (5.0 s → 12.0 s)
        # ════════════════════════════════════════════════════════════════════
        step0_lbl = Text("Step 1:  Start with the definition",
                         color=COLOR_LABEL).scale(0.36)
        step0_lbl.move_to([3.4, 1.55, 0])

        defn = make_lim_expr(
            lhs_str="v(t)  =",
            num_str="s(t + h)  −  s(t)",
            den_str="h",
            scale=0.40,
        )
        defn_box = RoundedRectangle(
            width=5.8, height=1.6, corner_radius=0.15,
            fill_color="#09172B", fill_opacity=0.92,
            stroke_color=COLOR_TANGENT, stroke_width=2.0,
        ).move_to([3.4, 0.55, 0])
        defn.move_to(defn_box)

        self.play(FadeOut(part5_header), run_time=0.4)
        self.play(FadeIn(step0_lbl, shift=DOWN * 0.08, run_time=0.8))
        self.play(FadeIn(defn_box), Write(defn, run_time=2.2))
        self.wait(3.0)

        # ════════════════════════════════════════════════════════════════════
        # 4. Step 1 — Substitute s(t) = t² and s(t+h) = (t+h)² (12 s → 20 s)
        # ════════════════════════════════════════════════════════════════════
        self.play(
            FadeOut(step0_lbl),
            defn_box.animate.move_to([3.4, 1.65, 0]),
            defn.animate.move_to([3.4, 1.65, 0]),
            run_time=0.9,
        )

        step1_lbl = Text("Step 2:  Substitute  s(t) = t²",
                         color=COLOR_LABEL).scale(0.36)
        step1_lbl.move_to([3.4, 0.80, 0])

        sub_box = RoundedRectangle(
            width=5.8, height=1.6, corner_radius=0.15,
            fill_color="#09172B", fill_opacity=0.92,
            stroke_color=COLOR_SECANT, stroke_width=2.0,
        ).move_to([3.4, -0.25, 0])

        sub_lim  = Text("lim", color=COLOR_LABEL, weight=BOLD).scale(0.40)
        sub_sub  = Text("h → 0", color=COLOR_TANGENT).scale(0.26)
        sub_lgrp = VGroup(sub_lim, sub_sub).arrange(DOWN, buff=0.07)
        sub_frac = make_fraction("(t + h)²  −  t²", "h", color=COLOR_SECANT, scale=0.40)
        sub_expr = VGroup(sub_lgrp, sub_frac).arrange(RIGHT, buff=0.18)
        sub_expr.move_to(sub_box)

        self.play(FadeIn(step1_lbl, run_time=0.7))
        self.play(FadeIn(sub_box), Write(sub_expr, run_time=2.2))
        self.wait(3.0)

        # ════════════════════════════════════════════════════════════════════
        # 5. Step 2 — Expand (t+h)² (20 s → 29 s)
        # ════════════════════════════════════════════════════════════════════
        self.play(
            FadeOut(step1_lbl),
            defn_box.animate.set_opacity(0.0),
            defn.animate.set_opacity(0.0),
            sub_box.animate.move_to([3.4, 1.65, 0]),
            sub_expr.animate.move_to([3.4, 1.65, 0]),
            run_time=0.9,
        )

        step2_lbl = Text("Step 3:  Expand  (t + h)² = t² + 2th + h²",
                         color=COLOR_LABEL).scale(0.33)
        step2_lbl.move_to([3.4, 0.80, 0])

        expand_box = RoundedRectangle(
            width=5.8, height=1.6, corner_radius=0.15,
            fill_color="#09172B", fill_opacity=0.92,
            stroke_color=COLOR_SECANT, stroke_width=2.0,
        ).move_to([3.4, -0.25, 0])

        exp_lim  = Text("lim", color=COLOR_LABEL, weight=BOLD).scale(0.40)
        exp_sub  = Text("h → 0", color=COLOR_TANGENT).scale(0.26)
        exp_lgrp = VGroup(exp_lim, exp_sub).arrange(DOWN, buff=0.07)
        exp_frac = make_fraction("t² + 2th + h²  −  t²", "h", color=COLOR_SECANT, scale=0.40)
        expand_expr = VGroup(exp_lgrp, exp_frac).arrange(RIGHT, buff=0.18)
        expand_expr.move_to(expand_box)

        self.play(FadeIn(step2_lbl, run_time=0.7))
        self.play(FadeIn(expand_box), Write(expand_expr, run_time=2.5))
        self.wait(4.0)

        # ════════════════════════════════════════════════════════════════════
        # 6. Step 3 — Cancel t² terms → 2th + h² (29 s → 37 s)
        # ════════════════════════════════════════════════════════════════════
        self.play(
            FadeOut(step2_lbl),
            sub_box.animate.set_opacity(0.0),
            sub_expr.animate.set_opacity(0.0),
            expand_box.animate.move_to([3.4, 1.65, 0]),
            expand_expr.animate.move_to([3.4, 1.65, 0]),
            run_time=0.9,
        )

        step3_lbl = Text("Step 4:  Simplify  t² − t² = 0",
                         color=COLOR_LABEL).scale(0.36)
        step3_lbl.move_to([3.4, 0.80, 0])

        simp_box = RoundedRectangle(
            width=5.8, height=1.6, corner_radius=0.15,
            fill_color="#09172B", fill_opacity=0.92,
            stroke_color=COLOR_SECANT, stroke_width=2.0,
        ).move_to([3.4, -0.25, 0])

        simp_lim  = Text("lim", color=COLOR_LABEL, weight=BOLD).scale(0.40)
        simp_sub  = Text("h → 0", color=COLOR_TANGENT).scale(0.26)
        simp_lgrp = VGroup(simp_lim, simp_sub).arrange(DOWN, buff=0.07)
        simp_frac = make_fraction("2th + h²", "h", color=COLOR_SECANT, scale=0.40)
        simp_expr = VGroup(simp_lgrp, simp_frac).arrange(RIGHT, buff=0.18)
        simp_expr.move_to(simp_box)

        self.play(FadeIn(step3_lbl, run_time=0.7))
        self.play(FadeIn(simp_box), Write(simp_expr, run_time=2.0))
        self.wait(3.0)

        # ════════════════════════════════════════════════════════════════════
        # 7. Step 4 — Factor h → divide (2th + h²)/h (37 s → 46 s)
        # ════════════════════════════════════════════════════════════════════
        self.play(
            FadeOut(step3_lbl),
            expand_box.animate.set_opacity(0.0),
            expand_expr.animate.set_opacity(0.0),
            simp_box.animate.move_to([3.4, 1.65, 0]),
            simp_expr.animate.move_to([3.4, 1.65, 0]),
            run_time=0.9,
        )

        step4_lbl = Text("Step 5:  Factor out h  →  divide by h",
                         color=COLOR_LABEL).scale(0.36)
        step4_lbl.move_to([3.4, 0.80, 0])

        factor_box = RoundedRectangle(
            width=5.8, height=1.6, corner_radius=0.15,
            fill_color="#09172B", fill_opacity=0.92,
            stroke_color=COLOR_SECANT, stroke_width=2.0,
        ).move_to([3.4, -0.25, 0])

        # (2th + h²)/h = h(2t + h)/h = 2t + h   (h ≠ 0)
        factor_lim  = Text("lim", color=COLOR_LABEL, weight=BOLD).scale(0.40)
        factor_sub  = Text("h → 0", color=COLOR_TANGENT).scale(0.26)
        factor_lgrp = VGroup(factor_lim, factor_sub).arrange(DOWN, buff=0.07)

        factor_frac = make_fraction("h(2t + h)", "h", color=COLOR_SECANT, scale=0.40)
        factor_eq   = Text("= 2t + h   (h ≠ 0)", color=COLOR_SECANT, weight=BOLD).scale(0.40)
        factor_expr = VGroup(factor_lgrp, factor_frac, factor_eq).arrange(RIGHT, buff=0.18)
        factor_expr.move_to(factor_box)

        self.play(FadeIn(step4_lbl, run_time=0.7))
        self.play(FadeIn(factor_box), Write(factor_expr, run_time=2.5))
        self.wait(3.0)

        # ════════════════════════════════════════════════════════════════════
        # 8. Step 5 — Take the limit: h → 0, so 2t + h → 2t (46 s → 55 s)
        # ════════════════════════════════════════════════════════════════════
        self.play(
            FadeOut(step4_lbl),
            simp_box.animate.set_opacity(0.0),
            simp_expr.animate.set_opacity(0.0),
            factor_box.animate.move_to([3.4, 1.65, 0]),
            factor_expr.animate.move_to([3.4, 1.65, 0]),
            run_time=0.9,
        )

        step5_lbl = Text("Step 6:  Take the limit  h → 0",
                         color=COLOR_LABEL).scale(0.36)
        step5_lbl.move_to([3.4, 0.80, 0])

        result_box = RoundedRectangle(
            width=5.8, height=1.6, corner_radius=0.15,
            fill_color="#081A12", fill_opacity=0.95,
            stroke_color=COLOR_TANGENT, stroke_width=2.6,
        ).move_to([3.4, -0.25, 0])

        result_line1 = Text("As h → 0 :", color=COLOR_LABEL).scale(0.38)
        result_line2 = Text("2t + h  →  2t", color=COLOR_TANGENT, weight=BOLD).scale(0.52)
        result_lines = VGroup(result_line1, result_line2).arrange(DOWN, buff=0.22)
        result_lines.move_to(result_box)

        self.play(FadeIn(step5_lbl, run_time=0.7))
        self.play(FadeIn(result_box), Write(result_lines, run_time=2.0))
        self.wait(3.0)

        # ════════════════════════════════════════════════════════════════════
        # 9. GRAND RESULT: s'(t) = 2t  (55 s → 65 s)
        #    Clear the working panel; show the final result prominently.
        # ════════════════════════════════════════════════════════════════════
        self.play(
            FadeOut(step5_lbl),
            FadeOut(factor_box),
            FadeOut(factor_expr),
            FadeOut(result_box),
            FadeOut(result_lines),
            run_time=0.8,
        )

        # Big derivative result box
        grand_box = RoundedRectangle(
            width=5.8, height=3.8, corner_radius=0.20,
            fill_color="#081A12", fill_opacity=0.96,
            stroke_color=COLOR_TANGENT, stroke_width=3.0,
        ).move_to([3.4, 0.4, 0])

        deriv_heading = Text("THE DERIVATIVE", color=COLOR_TANGENT, weight=BOLD).scale(0.52)

        # s'(t) = 2t line
        deriv_result  = Text("s'(t)  =  2t", color=COLOR_TANGENT, weight=BOLD).scale(0.72)

        # Separator
        sep = Line(LEFT * 2.5, RIGHT * 2.5, color=AXES_COLOR, stroke_width=1.4)

        # Evaluate at t = 2
        eval_lbl   = Text("At  t = 2 seconds:", color=COLOR_LABEL).scale(0.40)
        eval_calc  = Text("s'(2)  =  2 × 2  =  4 m/s", color=COLOR_TANGENT, weight=BOLD).scale(0.52)
        tangent_confirm = Text("This matches the tangent line slope!", color=COLOR_LABEL).scale(0.33)

        grand_content = VGroup(
            deriv_heading, deriv_result, sep, eval_lbl, eval_calc, tangent_confirm,
        ).arrange(DOWN, buff=0.26)
        grand_content.move_to(grand_box)

        # Animate the grand result appearing
        self.play(FadeIn(grand_box), run_time=0.8)
        self.play(Write(deriv_heading, run_time=0.9))
        self.play(
            Write(deriv_result, run_time=1.4),
            Indicate(tangent, color=COLOR_TANGENT, scale_factor=1.06),
        )
        self.play(Create(sep, run_time=0.6))
        self.play(Write(eval_lbl, run_time=0.8))
        self.play(Write(eval_calc, run_time=1.4))
        self.play(FadeIn(tangent_confirm, shift=UP * 0.08, run_time=1.0))
        self.wait(1.5)

        # Flash-highlight the tangent line on the graph to confirm visually
        self.play(Indicate(dot_p, color=COLOR_TANGENT, scale_factor=1.6), run_time=0.9)
        self.play(
            Indicate(deriv_result, color=COLOR_TANGENT, scale_factor=1.1),
            Indicate(eval_calc,    color=COLOR_TANGENT, scale_factor=1.08),
            run_time=1.2,
        )
        self.wait(2.0)

        # Generalisation note at bottom-right
        general_note = Text(
            "General rule:  d/dt (tⁿ) = n · t^(n−1)",
            color=COLOR_LABEL,
        ).scale(0.33).move_to([3.4, -2.0, 0])

        specific_note = Text(
            "Here: n = 2  →  d/dt (t²) = 2t  ✓",
            color=COLOR_TANGENT,
        ).scale(0.33).move_to([3.4, -2.5, 0])

        self.play(FadeIn(general_note, shift=UP * 0.07, run_time=1.0))
        self.play(FadeIn(specific_note, shift=UP * 0.07, run_time=0.9))
        self.wait(4.0)
