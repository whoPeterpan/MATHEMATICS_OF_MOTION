"""
config.py — Project-wide constants for M3 Derivatives Video.
All colours, font sizes, and render settings live here so every scene
imports from a single source of truth.
"""

# ── Render settings ──────────────────────────────────────────────────────────
FRAME_WIDTH  = 1920
FRAME_HEIGHT = 1080
FRAME_RATE   = 30
OUTPUT_DIR   = "renders"

# ── Colour palette ───────────────────────────────────────────────────────────
BG_COLOR         = "#07111F"   # Dark navy background
COLOR_MAIN       = "#00FFFF"   # Cyan   – main math objects, graph, curve
COLOR_SECANT     = "#FF8C00"   # Orange – secant lines, intermediate steps
COLOR_TANGENT    = "#00CC66"   # Green  – tangent line, final answers
COLOR_LABEL      = "#FFFFFF"   # White  – supporting text / labels
COLOR_HIGHLIGHT  = "#FFD700"   # Gold   – extra emphasis (sparingly)

# ── Typography ────────────────────────────────────────────────────────────────
FONT_MAIN   = "Sans-Serif"     # Manim default sans is close enough
TITLE_SCALE    = 0.9
HEADING_SCALE  = 0.75
BODY_SCALE     = 0.55
SMALL_SCALE    = 0.42
LABEL_SCALE    = 0.45

# ── Graph / axes defaults ─────────────────────────────────────────────────────
AXES_COLOR         = "#AAAAAA"   # Soft grey axes
AXES_LABEL_COLOR   = "#FFFFFF"
GRAPH_COLOR        = COLOR_MAIN

# Graph x-range: 0 → 4  (time t, seconds)
# Graph y-range: 0 → 16 (distance s = t², metres)
GRAPH_X_RANGE = (0, 4.5, 1)
GRAPH_Y_RANGE = (0, 18,  2)
GRAPH_X_LENGTH = 6.5
GRAPH_Y_LENGTH = 5.5

# Key mathematical values
T_POINT   = 2        # t = 2 s  (the fixed evaluation point)
S_OF_T    = 4        # s(2) = 2² = 4 m
DS_DT     = 4        # s'(2) = 2·2 = 4 m/s

# Average-velocity table: (h, t2, avg_vel)
AVG_VEL_TABLE = [
    (1.0,  3.0, 5.0),
    (0.5,  2.5, 4.5),
    (0.1,  2.1, 4.1),
]
