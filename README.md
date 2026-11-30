# M3 Derivatives Video — Project README

## The Mathematics of Motion: Understanding Derivatives Through the Speed of a Moving Car

An educational Manim animation for the M3 Linear Algebra & Calculus internal assessment.

---

## Project Structure

```
M3_Derivatives_Video/
├── config.py          ← Global constants (colours, scales, graph ranges)
├── helpers.py         ← Reusable Manim components (axes, curves, lines, labels)
├── main.py            ← Renders all six scenes and stitches the final MP4
├── scenes/
│   ├── part1_hook.py                   ← Engaging opening hook
│   ├── part2_rate_of_change.py         ← Average rate of change concept
│   ├── part3_average_velocity.py       ← Secant lines & average velocity table
│   ├── part4_instantaneous_velocity.py ← Limit as h → 0, tangent line
│   ├── part5_worked_example.py         ← Full worked example s(t) = t²
│   └── part6_conclusion.py             ← Summary and derivative formula
├── media/             ← Manim output (auto-generated)
├── renders/           ← Final MP4s (per-scene and stitched full video)
├── narration/         ← Narration cue scripts (plain text)
└── README.md
```

---

## Mathematical Content

| Symbol | Meaning |
|--------|---------|
| `s(t) = t²` | Distance (metres) as a function of time (seconds) |
| `s'(t) = 2t` | Derivative — instantaneous velocity |
| `s'(2) = 4 m/s` | Instantaneous velocity at t = 2 s |

### Average Velocity Table

| Time interval | h | Average velocity |
|---|---|---:|
| 2 → 3 s | 1.0 | 5.0 m/s |
| 2 → 2.5 s | 0.5 | 4.5 m/s |
| 2 → 2.1 s | 0.1 | 4.1 m/s |
| 2 → 2 s (limit) | 0 | **4.0 m/s** |

---

## Colour Identity

| Role | Colour | Hex |
|---|---|---|
| Background | Dark navy | `#07111F` |
| Curve / main objects | Cyan | `#00FFFF` |
| Secant lines | Orange | `#FF8C00` |
| Tangent lines / answers | Green | `#00CC66` |
| Labels / text | White | `#FFFFFF` |

---

## Render Commands

### Single scene (recommended during development)

```bash
cd M3_Derivatives_Video

# Low quality preview
manim -pql scenes/part1_hook.py HookScene

# High quality 1080p 30fps
manim -qh --fps 30 --resolution 1920,1080 scenes/part1_hook.py HookScene
```

Replace `part1_hook.py` / `HookScene` with the target part.

### All scenes + stitch

```bash
python main.py
```

---

## Installation

```bash
pip install manim
# macOS extras (via Homebrew):
brew install ffmpeg cairo
```

Requires Python ≥ 3.9.

---

## Output

Each rendered MP4 is saved to:
```
media/videos/partN_<name>/1080p30/<SceneName>.mp4
```
The stitched full video is saved to:
```
renders/M3_Derivatives_Full.mp4
```
