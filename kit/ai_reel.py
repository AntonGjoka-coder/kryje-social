#!/usr/bin/env python3
"""Kryje: reel nga një video AI (Canva create-video) + titra + kartë fundi me markën.

  python3 ai_reel.py spec.json out_dir

spec.json:
{
  "video": "ai.mp4",                                   # relative ndaj spec.json, çfarëdo madhësie vertikale
  "captions": [{"t0": 0, "t1": 3, "text": "Babai: *“E bëj vetë!”*"}],   # titrat (për ata pa zë)
  "end": {"hook": "Kur babai thotë *“e bëj vetë”*…", "cta": "Posto kërkesën falas",
          "sub": "Merr oferta me çmim dhe afat · kryje.com"},
  "end_seconds": 3
}
"end": {"image": "end.png"} përdor një kartë fundi të gatshme (1080x1920) në vend të asaj me tekst.

Del: reel.mp4 (1080x1920, me zërin e videos + kartën e fundit pa zë), cover.png (kuadri i parë me titullin e parë).
"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
import os

sys.path.insert(0, str(Path(__file__).resolve().parent))
from render import FA8, FA6, FM7, INK, ACC, BTN, PAPER, LOGO, esc  # noqa: E402

W, H = 1080, 1920
BASE = f"""
@font-face {{ font-family: A; src: url({FA8}); font-weight: 800; }}
@font-face {{ font-family: A; src: url({FA6}); font-weight: 600; }}
@font-face {{ font-family: M; src: url({FM7}); font-weight: 700; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{W}px; height:{H}px; overflow:hidden; font-family:A; }}
em {{ font-style:normal; color:{ACC}; }}
"""
CAP = BASE + f"""
body {{ background:transparent; }}
.top {{ position:absolute; top:70px; left:64px; display:flex; align-items:center; gap:16px; }}
.top svg {{ width:64px; height:64px; }} .brand {{ font-weight:800; font-size:40px; color:{PAPER}; text-shadow:0 2px 12px #000a; }}
.cap {{ position:absolute; left:60px; right:60px; bottom:430px; text-align:center; }}
.cap span {{ display:inline; background:{INK}E6; color:{PAPER}; font-weight:800; font-size:70px; line-height:1.32;
  padding:6px 22px; border-radius:18px; box-decoration-break:clone; -webkit-box-decoration-break:clone; }}
"""
END = BASE + f"""
body {{ background:{INK}; color:{PAPER}; display:flex; flex-direction:column; justify-content:center; padding:0 80px; }}
.top {{ display:flex; align-items:center; gap:20px; margin-bottom:90px; }}
.top svg {{ width:96px; height:96px; }} .brand {{ font-weight:800; font-size:64px; }}
h1 {{ font-weight:800; font-size:100px; line-height:1.05; letter-spacing:-2px; }}
.btn {{ margin-top:80px; align-self:flex-start; background:{BTN}; color:#fff; font-weight:800; font-size:56px;
  padding:30px 48px; border-radius:24px; }}
.sub {{ margin-top:36px; font-family:M; font-weight:700; font-size:32px; opacity:.85; }}
"""


def shot(pg, css, body, path, transparent=False):
    pg.set_content(f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>{body}</body></html>")
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(150)
    pg.screenshot(path=str(path), omit_background=transparent)


def main(spec_path, out_dir):
    spec_path = Path(spec_path).resolve()
    spec = json.loads(spec_path.read_text())
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    video = spec_path.parent / spec["video"]
    end_s = float(spec.get("end_seconds", 3))
    tmp = Path(tempfile.mkdtemp())
    top = f"<div class='top'>{LOGO}<div class='brand'>kryje</div></div>"
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("PW_CHROMIUM", "/opt/pw-browsers/chromium"))
        pg = b.new_page(viewport={"width": W, "height": H})
        caps = []
        for i, c in enumerate(spec["captions"]):
            f = tmp / f"cap{i}.png"
            shot(pg, CAP, f"{top}<div class='cap'><span>{esc(c['text'])}</span></div>", f, transparent=True)
            caps.append((f, c["t0"], c["t1"]))
        e = spec["end"]
        if e.get("image"):  # kartë fundi e gatshme (p.sh. me ekranin e aplikacionit), 1080x1920
            shutil.copy(spec_path.parent / e["image"], tmp / "end.png")
        else:
          shot(pg, END, f"{top}<h1>{esc(e['hook'])}</h1><div class='btn'>{esc(e['cta'])}</div>"
                        f"<div class='sub'>{esc(e['sub'])}</div>", tmp / "end.png")
        b.close()
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                         "-of", "csv=p=0", str(video)]).decode())
    # 1) video AI → 1080x1920 me titrat
    args = ["ffmpeg", "-loglevel", "error", "-y", "-i", str(video)]
    for f, _, _ in caps:
        args += ["-i", str(f)]
    fc = f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps=30[v0]"
    last = "v0"
    for i, (_, t0, t1) in enumerate(caps):
        fc += f";[{last}][{i + 1}:v]overlay=0:0:enable='between(t,{t0},{t1})'[v{i + 1}]"
        last = f"v{i + 1}"
    main_mp4 = tmp / "main.mp4"
    subprocess.run(args + ["-filter_complex", fc, "-map", f"[{last}]", "-map", "0:a?", "-c:v", "libx264",
                           "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-ar", "44100", "-ac", "2",
                           str(main_mp4)], check=True)
    # 2) karta e fundit (zoom i lehtë) + heshtje
    end_mp4 = tmp / "end.mp4"
    n = int(end_s * 30)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(tmp / "end.png"),
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", str(end_s),
                    "-vf", f"zoompan=z='1+0.04*on/{n}':d={n}:s={W}x{H}:fps=30,setsar=1",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(end_mp4)], check=True)
    # 3) bashkoji me një kalim të shkurtër
    off = dur - 0.4
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(main_mp4), "-i", str(end_mp4), "-filter_complex",
                    f"[0:v][1:v]xfade=transition=slideup:duration=0.4:offset={off}[v];"
                    f"[0:a][1:a]acrossfade=d=0.4[a]", "-map", "[v]", "-map", "[a]", "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                    str(out / "reel.mp4")], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "0.8", "-i", str(main_mp4), "-frames:v", "1",
                    str(out / "cover.png")], check=True)
    print(json.dumps({"reel": str(out / "reel.mp4"), "cover": str(out / "cover.png"), "seconds": round(dur + end_s - 0.4, 1)}))


if __name__ == "__main__":
    main(*sys.argv[1:3])
