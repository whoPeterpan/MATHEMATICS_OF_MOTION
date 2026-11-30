"""
main.py — Entry point for the M3 Derivatives Video.

Renders all six parts in sequence and stitches them into a single
five-minute MP4 using ffmpeg.

Usage (render everything):
    cd M3_Derivatives_Video
    python main.py

Or render a single scene from the CLI:
    manim -pql scenes/part1_hook.py HookScene
    manim -pqh scenes/part1_hook.py HookScene   # high quality 1080p
"""

import os
import subprocess
import sys

# ── Scene → file mappings ─────────────────────────────────────────────────────
SCENES = [
    ("scenes/part1_hook.py",                  "HookScene"),
    ("scenes/part2_rate_of_change.py",         "RateOfChangeScene"),
    ("scenes/part3_average_velocity.py",       "AverageVelocityScene"),
    ("scenes/part4_instantaneous_velocity.py", "InstantaneousVelocityScene"),
    ("scenes/part5_worked_example.py",         "WorkedExampleScene"),
    ("scenes/part6_conclusion.py",             "ConclusionScene"),
]

QUALITY_FLAG = "-qh"          # High quality (1080p 60fps equivalent; we cap at 30 in scene)
RENDER_DIR   = "renders"


def render_scene(scene_file: str, scene_class: str) -> str:
    """Render one scene and return the path to the output MP4."""
    cmd = [
        "manim", QUALITY_FLAG,
        "--fps", "30",
        "--resolution", "1920,1080",
        "--output_file", scene_class,
        scene_file, scene_class,
    ]
    print(f"\n{'='*60}")
    print(f"  Rendering  {scene_class}  ({scene_file})")
    print(f"{'='*60}")
    result = subprocess.run(cmd, capture_output=False)
    if result.returncode != 0:
        print(f"[ERROR] {scene_class} failed — check output above.")
        sys.exit(1)
    # Manim writes to media/videos/<file>/<quality>/<SceneClass>.mp4
    base = os.path.splitext(os.path.basename(scene_file))[0]
    mp4  = f"media/videos/{base}/1080p30/{scene_class}.mp4"
    return mp4


def stitch_videos(mp4_list: list[str], output: str = "renders/M3_Derivatives_Full.mp4"):
    """Concatenate rendered MP4s with ffmpeg."""
    list_file = "renders/_concat_list.txt"
    os.makedirs(RENDER_DIR, exist_ok=True)
    with open(list_file, "w") as f:
        for path in mp4_list:
            f.write(f"file '../{path}'\n")
    cmd = [
        "ffmpeg", "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", list_file,
        "-c", "copy",
        output,
    ]
    print(f"\nStitching → {output}")
    subprocess.run(cmd, check=True)
    os.remove(list_file)
    print(f"Done! Full video saved to {output}")


if __name__ == "__main__":
    mp4s = []
    for scene_file, scene_class in SCENES:
        mp4 = render_scene(scene_file, scene_class)
        mp4s.append(mp4)
    stitch_videos(mp4s)
