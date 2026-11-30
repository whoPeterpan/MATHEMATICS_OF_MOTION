"""
helpers.py — Reusable Manim components for the M3 Derivatives Video.

Import from any scene file:
    from helpers import (
        make_axes, s_func, make_curve,
        make_secant_line, make_tangent_line,
        styled_title, styled_label,
        section_header, build_avg_vel_table,
        AnimatedDot, flash_box,
    )
"""

from manim import *
from config import (
    BG_COLOR,
    COLOR_MAIN, COLOR_SECANT, COLOR_TANGENT, COLOR_LABEL,
    AXES_COLOR, AXES_LABEL_COLOR, GRAPH_COLOR,
    GRAPH_X_RANGE, GRAPH_Y_RANGE, GRAPH_X_LENGTH, GRAPH_Y_LENGTH,
    BODY_SCALE, LABEL_SCALE, SMALL_SCALE, HEADING_SCALE, TITLE_SCALE,
    T_POINT, S_OF_T,
)


# ── Mathematical function ─────────────────────────────────────────────────────

def s_func(t: float) -> float:
    """s(t) = t²  — distance (metres) as a function of time (seconds)."""
    return t ** 2


def s_prime(t: float) -> float:
    """s'(t) = 2t — derivative / instantaneous velocity."""
    return 2 * t


def avg_velocity(t1: float, t2: float) -> float:
    """Average velocity over [t1, t2]."""
    return (s_func(t2) - s_func(t1)) / (t2 - t1)


# ── Axes ──────────────────────────────────────────────────────────────────────

def make_axes(
    x_range=GRAPH_X_RANGE,
    y_range=GRAPH_Y_RANGE,
    x_length=GRAPH_X_LENGTH,
    y_length=GRAPH_Y_LENGTH,
    x_label="t\\,(\\text{s})",
    y_label="s\\,(\\text{m})",
) -> Axes:
    """Return a styled Axes object matching the project visual identity."""
    ax = Axes(
        x_range=list(x_range),
        y_range=list(y_range),
        x_length=x_length,
        y_length=y_length,
        axis_config={
            "color": AXES_COLOR,
            "include_tip": True,
            "tip_width": 0.18,
            "tip_height": 0.18,
            "stroke_width": 2,
            "include_ticks": True,
        },
        x_axis_config={"numbers_to_include": [1, 2, 3, 4]},
        y_axis_config={"numbers_to_include": [4, 8, 12, 16]},
    )
    ax.set_color(AXES_COLOR)

    x_lbl = ax.get_x_axis_label(
        MathTex(x_label, color=AXES_LABEL_COLOR).scale(LABEL_SCALE),
        edge=RIGHT, direction=DOWN * 0.5,
    )
    y_lbl = ax.get_y_axis_label(
        MathTex(y_label, color=AXES_LABEL_COLOR).scale(LABEL_SCALE),
        edge=UP, direction=LEFT * 0.5,
    )
    return VGroup(ax, x_lbl, y_lbl)


# ── Curve ─────────────────────────────────────────────────────────────────────

def make_curve(ax: Axes, color=GRAPH_COLOR, stroke_width=3) -> ParametricFunction:
    """Return the s(t)=t² curve plotted on *ax*."""
    return ax.plot(
        s_func,
        x_range=[0, 4.0],
        color=color,
        stroke_width=stroke_width,
    )


# ── Lines on the graph ────────────────────────────────────────────────────────

def make_secant_line(
    ax: Axes,
    t1: float,
    t2: float,
    color=COLOR_SECANT,
    stroke_width=2.5,
    extend: float = 0.4,
) -> Line:
    """
    Return a secant line through (t1, s(t1)) and (t2, s(t2)).
    *extend* adds a small visual overhang beyond both points.
    """
    p1 = ax.c2p(t1, s_func(t1))
    p2 = ax.c2p(t2, s_func(t2))
    direction = normalize(p2 - p1)
    start = p1 - extend * direction
    end   = p2 + extend * direction
    return Line(start, end, color=color, stroke_width=stroke_width)


def make_tangent_line(
    ax: Axes,
    t: float,
    color=COLOR_TANGENT,
    stroke_width=2.5,
    half_length: float = 2.5,
) -> Line:
    """
    Return a tangent line to s(t)=t² at the given *t*.
    slope = s'(t) = 2t.
    """
    slope  = s_prime(t)
    # unit vector along the tangent in scene coordinates
    # Δx in data → Δy = slope·Δx.  Normalise in scene space.
    dx_data = 0.5
    p_mid   = ax.c2p(t, s_func(t))
    p_right = ax.c2p(t + dx_data, s_func(t) + slope * dx_data)
    direction = normalize(p_right - p_mid)
    start = p_mid - half_length * direction
    end   = p_mid + half_length * direction
    return Line(start, end, color=color, stroke_width=stroke_width)


# ── Dot helpers ───────────────────────────────────────────────────────────────

def make_dot_on_curve(ax: Axes, t: float, color=COLOR_MAIN, radius=0.07) -> Dot:
    return Dot(ax.c2p(t, s_func(t)), color=color, radius=radius)


# ── Typography helpers ────────────────────────────────────────────────────────

def styled_title(text: str, scale=TITLE_SCALE) -> Text:
    """Large white title text."""
    return Text(text, color=COLOR_LABEL, weight=BOLD).scale(scale)


def styled_heading(text: str, scale=HEADING_SCALE) -> Text:
    return Text(text, color=COLOR_MAIN, weight=BOLD).scale(scale)


def styled_label(text: str, scale=LABEL_SCALE, color=COLOR_LABEL) -> Text:
    return Text(text, color=color).scale(scale)


def math_label(tex: str, scale=LABEL_SCALE, color=COLOR_LABEL) -> MathTex:
    return MathTex(tex, color=color).scale(scale)


def section_header(title: str, subtitle: str = "") -> VGroup:
    """
    Two-line header: bold coloured title + small white subtitle.
    Returns a VGroup positioned at the top of the frame.
    """
    head = Text(title, color=COLOR_MAIN, weight=BOLD).scale(HEADING_SCALE)
    group = VGroup(head)
    if subtitle:
        sub = Text(subtitle, color=COLOR_LABEL).scale(SMALL_SCALE)
        sub.next_to(head, DOWN, buff=0.15)
        group.add(sub)
    group.to_edge(UP, buff=0.35)
    return group


# ── Average-velocity table ────────────────────────────────────────────────────

def build_avg_vel_table(rows: list[tuple]) -> MathTable:
    """
    *rows* is a list of (h, t2, avg_vel) tuples.
    Returns a styled MathTable.
    """
    table_data = [
        [r"\text{Time interval}", r"\text{Average velocity}"],
    ]
    for h, t2, v in rows:
        t2_str  = str(int(t2)) if t2 == int(t2) else str(t2)
        v_str   = str(int(v))  if v  == int(v)  else str(v)
        interval = rf"2 \to {t2_str}\,\text{{s}}"
        vel      = rf"{v_str}\,\text{{m/s}}"
        table_data.append([interval, vel])

    tbl = MathTable(
        table_data,
        include_outer_lines=True,
        line_config={"stroke_width": 1, "color": AXES_COLOR},
        element_to_mobject_config={"color": COLOR_LABEL},
    ).scale(0.42)
    return tbl


# ── Flash / highlight box ─────────────────────────────────────────────────────

def flash_box(mobject, color=COLOR_TANGENT, buff=0.15) -> SurroundingRectangle:
    return SurroundingRectangle(mobject, color=color, buff=buff, corner_radius=0.08)


# ── Dashed vertical/horizontal drop lines ────────────────────────────────────

def make_drop_lines(ax: Axes, t: float, color=AXES_COLOR) -> VGroup:
    """Dashed lines from (t, s(t)) to both axes."""
    pt = ax.c2p(t, s_func(t))
    h_line = DashedLine(
        ax.c2p(0, s_func(t)), pt,
        dash_length=0.08, color=color, stroke_opacity=0.6,
    )
    v_line = DashedLine(
        ax.c2p(t, 0), pt,
        dash_length=0.08, color=color, stroke_opacity=0.6,
    )
    return VGroup(h_line, v_line)


# ── Clean Coordinate Plane (TeX-free) ─────────────────────────────────────────

def make_coordinate_plane(
    x_range=(-6, 6, 1),
    y_range=(-3, 3, 1),
    x_length=12.0,
    y_length=6.4,
) -> NumberPlane:
    """
    Return a clean, dark-navy-styled NumberPlane without requiring LaTeX.
    Ideal for transitions and backgrounds.
    """
    plane = NumberPlane(
        x_range=list(x_range),
        y_range=list(y_range),
        x_length=x_length,
        y_length=y_length,
        background_line_style={
            "stroke_color": "#122640",
            "stroke_width": 1.2,
            "stroke_opacity": 0.75,
        },
        faded_line_style={
            "stroke_color": "#0C1B30",
            "stroke_width": 0.8,
            "stroke_opacity": 0.45,
        },
        faded_line_ratio=2,
        axis_config={
            "color": AXES_COLOR,
            "stroke_width": 2.2,
            "include_tip": True,
            "tip_width": 0.18,
            "tip_height": 0.18,
        },
    )
    return plane


# ── Stylized Vector Car ──────────────────────────────────────────────────────

def make_car(scale: float = 1.0) -> VGroup:
    """
    Build a sleek vector car from Manim primitives.
    Returns a VGroup with `.front_wheel` and `.rear_wheel` attributes
    so callers can animate wheel rotation cleanly.
    """
    # Lower chassis
    body = RoundedRectangle(
        width=3.2, height=0.72, corner_radius=0.18,
        fill_color="#112A46", fill_opacity=1.0,
        stroke_color=COLOR_MAIN, stroke_width=2.5,
    )
    body.shift(UP * 0.45)

    # Cabin / roof
    cabin = Polygon(
        [-0.95, 0.78, 0],
        [-0.45, 1.32, 0],
        [0.55, 1.32, 0],
        [1.05, 0.78, 0],
        fill_color="#0B1E34", fill_opacity=1.0,
        stroke_color=COLOR_MAIN, stroke_width=2.2,
    )

    # Windshield / side windows
    windshield = Polygon(
        [-0.80, 0.84, 0],
        [-0.40, 1.22, 0],
        [0.48, 1.22, 0],
        [0.88, 0.84, 0],
        fill_color=COLOR_MAIN, fill_opacity=0.22,
        stroke_color=COLOR_MAIN, stroke_width=1.2,
    )

    # Accent stripe along side
    stripe = Line(
        [-1.35, 0.45, 0], [1.35, 0.45, 0],
        color=COLOR_MAIN, stroke_width=2.0, stroke_opacity=0.6,
    )

    # Headlight & subtle beam
    headlight = RoundedRectangle(
        width=0.16, height=0.20, corner_radius=0.05,
        fill_color=COLOR_LABEL, fill_opacity=0.95,
        stroke_width=0,
    ).move_to([1.54, 0.50, 0])

    beam = Polygon(
        [1.62, 0.56, 0],
        [3.60, 0.95, 0],
        [3.60, 0.05, 0],
        [1.62, 0.44, 0],
        fill_color=COLOR_MAIN, fill_opacity=0.10,
        stroke_width=0,
    )

    # Tail light
    taillight = RoundedRectangle(
        width=0.14, height=0.20, corner_radius=0.05,
        fill_color=COLOR_SECANT, fill_opacity=0.95,
        stroke_width=0,
    ).move_to([-1.54, 0.50, 0])

    def _make_wheel(x_pos: float) -> VGroup:
        tire = Circle(
            radius=0.34,
            fill_color="#08101C", fill_opacity=1.0,
            stroke_color=COLOR_LABEL, stroke_width=2.5,
        )
        rim = Circle(
            radius=0.18,
            fill_color="#112A46", fill_opacity=1.0,
            stroke_color=COLOR_MAIN, stroke_width=1.8,
        )
        spoke1 = Line([-0.16, 0, 0], [0.16, 0, 0], color=COLOR_MAIN, stroke_width=1.5)
        spoke2 = Line([0, -0.16, 0], [0, 0.16, 0], color=COLOR_MAIN, stroke_width=1.5)
        hub = Dot([0, 0, 0], radius=0.04, color=COLOR_LABEL)
        wheel = VGroup(tire, rim, spoke1, spoke2, hub)
        wheel.move_to([x_pos, 0.14, 0])
        return wheel

    rear_wheel = _make_wheel(-0.92)
    front_wheel = _make_wheel(0.92)

    car = VGroup(beam, body, cabin, windshield, stripe, headlight, taillight, rear_wheel, front_wheel)
    car.scale(scale)
    car.rear_wheel = rear_wheel
    car.front_wheel = front_wheel
    return car


# ── TeX-free Distance-Time Axes ───────────────────────────────────────────────

def make_distance_time_axes(
    x_range=(0, 4.3, 1),
    y_range=(0, 17, 4),
    x_length=5.8,
    y_length=4.8,
    x_label="Time (seconds)",
    y_label="Distance (metres)",
    x_nums=(1, 2, 3, 4),
    y_nums=(4, 8, 12, 16),
) -> tuple[Axes, VGroup]:
    """
    Create a clean TeX-free Axes for distance vs. time graphs.
    Returns (ax, labels_group) so callers can use ax.c2p() / ax.plot() directly
    while animating labels_group cleanly.
    """
    ax = Axes(
        x_range=list(x_range),
        y_range=list(y_range),
        x_length=x_length,
        y_length=y_length,
        axis_config={
            "color": AXES_COLOR,
            "include_tip": True,
            "tip_width": 0.16,
            "tip_height": 0.16,
            "stroke_width": 2.2,
            "include_ticks": True,
        },
    )

    labels = VGroup()
    for xv in x_nums:
        tick_lbl = Text(str(xv), color=AXES_COLOR).scale(0.32)
        tick_lbl.next_to(ax.c2p(xv, 0), DOWN, buff=0.16)
        labels.add(tick_lbl)

    for yv in y_nums:
        tick_lbl = Text(str(yv), color=AXES_COLOR).scale(0.32)
        tick_lbl.next_to(ax.c2p(0, yv), LEFT, buff=0.16)
        labels.add(tick_lbl)

    x_lbl = Text(x_label, color=COLOR_LABEL).scale(0.38)
    x_lbl.next_to(ax.x_axis, DOWN, buff=0.45)

    y_lbl = Text(y_label, color=COLOR_LABEL).scale(0.38)
    y_lbl.next_to(ax.y_axis.get_top(), UP, buff=0.22)
    y_lbl.shift(RIGHT * 0.35)

    labels.add(x_lbl, y_lbl)
    return ax, labels


