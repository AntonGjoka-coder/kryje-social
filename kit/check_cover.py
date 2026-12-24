#!/usr/bin/env python3
"""Ndal reel-et që dalin me kopertinë të zezë në Instagram (24.12.2026).

  check_cover.py reel.mp4 [thumbnailOffset_ms]   # parazgjedhje 1500

Kontrollon kuadrin e parë (Instagrami e merr atë kur s'ka kopertinë) dhe kuadrin e kopertinës.
Kodi i daljes 1 = njëri është i zi: mos e ngarko, hiq fade-in-in nga e zeza ose zgjedh offset tjetër.
"""
import subprocess
import sys

MIN_BRIGHT = 24  # mesatarja 0-255; e zeza e plotë jep 0


def brightness(video, seconds):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-ss", str(seconds), "-i", video, "-frames:v", "1",
         "-vf", "scale=64:-2,format=gray", "-f", "rawvideo", "-"],
        check=True, capture_output=True).stdout
    if not raw:
        sys.exit(f"S'ka kuadër te {seconds} s: video është më e shkurtër.")
    return sum(raw) / len(raw)


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    video, offset = sys.argv[1], int(sys.argv[2]) if len(sys.argv) == 3 else 1500
    bad = False
    for name, t in (("kuadri i parë", 0), (f"kopertina {offset} ms", offset / 1000)):
        b = brightness(video, t)
        dark = b < MIN_BRIGHT
        bad |= dark
        print(f"{'E ZEZË' if dark else 'OK'}  {name}: ndriçimi {b:.0f}/255")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
