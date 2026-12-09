#!/usr/bin/env python3
"""Kryje: pamja e postimit ditor nga një JSON.

  python3 render.py spec.json out_dir

spec.json:
{
  "hook": "Gypat ngrijnë sonte?",            # karta e parë (titull i madh)
  "kicker": "DIMRI · KËSHILLË",              # etiketa e vogël sipër (mono)
  "cards": ["Mbyll ujin në oborr", "..."],   # 2–4 karta, secila ≤ 12 fjalë
  "cta": "Posto kërkesën falas",             # karta e fundit
  "cta_sub": "kryje.com · në Kosovë dhe Shqipëri",
  "photo": "foto.jpg"                        # opsionale: foto reale në sfond (relative ndaj spec.json)
}

Del: post.png (1080x1350, karusel/foto: hook + kartat në një), reel.mp4 (1080x1920, foto e palëvizur, teksti me fade, ~0.3 s/fjalë, pa zë),
cover.png (1080x1920, kopertina e reel-it).
"""
import base64, json, os, subprocess, sys, tempfile, html
from pathlib import Path
from playwright.sync_api import sync_playwright

KIT = Path(__file__).resolve().parent
INK, ACC, BTN, PAPER = "#131C33", "#EC6A2C", "#BE5421", "#F8F5EF"
LOGO = (KIT / "logo.svg").read_text()


def _font(name):
    return "data:font/ttf;base64," + base64.b64encode((KIT / name).read_bytes()).decode()


FA8, FA6, FM7 = _font("Archivo-800.ttf"), _font("Archivo-600.ttf"), _font("JetBrainsMono-700.ttf")

CSS = f"""
@font-face {{ font-family: A; src: url({FA8}); font-weight: 800; }}
@font-face {{ font-family: A; src: url({FA6}); font-weight: 600; }}
@font-face {{ font-family: M; src: url({FM7}); font-weight: 700; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:__W__; height:__H__; background:{INK}; color:{PAPER}; font-family:A; overflow:hidden; position:relative; }}
.glow {{ position:absolute; width:900px; height:900px; border-radius:50%; right:-380px; top:-380px;
        background:radial-gradient(circle, {ACC}55 0%, {ACC}00 65%); }}
.grid {{ position:absolute; inset:0; background-image:linear-gradient({PAPER}08 1px, transparent 1px),
        linear-gradient(90deg, {PAPER}08 1px, transparent 1px); background-size:72px 72px; }}
.wrap {{ position:absolute; inset:0; padding:__PAD__px 88px; display:flex; flex-direction:column; }}
.top {{ display:flex; align-items:center; gap:22px; }}
.top svg {{ width:84px; height:84px; }}
.brand {{ font-weight:800; font-size:46px; letter-spacing:-1px; }}
.kicker {{ font-family:M; font-weight:700; font-size:30px; color:{ACC}; letter-spacing:3px; margin-top:auto; }}
h1 {{ font-weight:800; font-size:__HOOK__px; line-height:1.02; letter-spacing:-3px; margin-top:28px; }}
em {{ font-style:normal; color:{ACC}; }}
.card {{ font-weight:800; font-size:__CARD__px; line-height:1.08; letter-spacing:-2px; margin-top:auto; }}
.num {{ font-family:M; font-weight:700; font-size:34px; color:{ACC}; margin-top:auto; }}
.list {{ margin-top:46px; display:flex; flex-direction:column; gap:26px; }}
.row {{ display:flex; gap:26px; align-items:flex-start; font-weight:600; font-size:44px; line-height:1.15; }}
.row b {{ font-family:M; color:{INK}; background:{ACC}; border-radius:14px; min-width:64px; height:64px;
         display:flex; align-items:center; justify-content:center; font-size:32px; }}
.btn {{ display:inline-block; background:{BTN}; color:#fff; font-weight:800; font-size:56px; padding:34px 52px;
        border-radius:22px; margin-top:auto; align-self:flex-start; }}
.sub {{ font-family:M; font-weight:700; font-size:30px; opacity:.85; margin-top:30px; }}
.foot {{ margin-top:auto; font-family:M; font-weight:700; font-size:28px; opacity:.7; padding-top:40px; }}
.bottom {{ margin-bottom:auto; }}
.photo {{ position:absolute; inset:0; background-size:cover; background-position:center; }}
.shade {{ position:absolute; inset:0; background:linear-gradient(180deg, {INK}CC 0%, {INK}33 28%, {INK}00 45%, {INK}B3 68%, {INK}F2 100%); }}
.ph .card, .ph h1 {{ text-shadow:0 4px 24px #0009; }}
.ph .kicker, .ph .num {{ background:{INK}; padding:10px 16px; border-radius:10px; align-self:flex-start; }}
"""


def esc(s):
    # *fjalë* → theksi portokalli
    out, parts = "", html.escape(s).split("*")
    for i, p in enumerate(parts):
        out += f"<em>{p}</em>" if i % 2 else p
    return out


def page(body, w, h, pad, hook=110, card=92, photo=None):
    css = CSS.replace("__W__", f"{w}px").replace("__H__", f"{h}px").replace("__PAD__", str(pad))
    css = css.replace("__HOOK__", str(hook)).replace("__CARD__", str(card))
    bg = f"<div class='photo' style=\"background-image:url('{photo}')\"></div><div class='shade'></div>" if photo \
        else "<div class='grid'></div><div class='glow'></div>"
    cls = " class='ph'" if photo else ""
    if photo and h == 1920:
        css += ".bottom { display:none; } .wrap { padding-bottom:440px !important; }"
    return f"<html><head><meta charset='utf-8'><style>{css}</style></head><body{cls}>" \
           f"{bg}<div class='wrap'>{body}</div></body></html>"


TOP = f"<div class='top'>{LOGO}<div class='brand'>kryje</div></div>"


def shoot(pw_page, markup, path, w, h):
    pw_page.set_viewport_size({"width": w, "height": h})
    pw_page.set_content(markup)
    pw_page.evaluate("document.fonts.ready")
    pw_page.wait_for_timeout(150)
    pw_page.screenshot(path=str(path))


def main(spec_path, out_dir):
    s = json.loads(Path(spec_path).read_text())
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    cards = s["cards"]
    photo = None
    if s.get("photo"):
        ph = (Path(spec_path).parent / s["photo"]).resolve()
        mime = "image/png" if ph.suffix.lower() == ".png" else "image/jpeg"
        photo = f"data:{mime};base64," + base64.b64encode(ph.read_bytes()).decode()
    sub = s.get("cta_sub", "kryje.com · në Kosovë dhe Shqipëri")
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("PW_CHROMIUM", "/opt/pw-browsers/chromium"))
        pg = b.new_page(device_scale_factor=1)
        # Foto 4:5
        rows = "".join(f"<div class='row'><b>{i+1}</b><span>{esc(c)}</span></div>" for i, c in enumerate(cards))
        body = f"{TOP}<div class='kicker'>{esc(s.get('kicker',''))}</div><h1>{esc(s['hook'])}</h1>" \
               f"<div class='list'>{rows}</div><div class='foot'>→ {esc(s['cta'])} · {esc(sub)}</div>"
        shoot(pg, page(body, 1080, 1350, 80, hook=96, photo=photo), out / "post.png", 1080, 1350)
        # Reel 9:16: hook, kartat, CTA (zona e sigurt: 220 px sipër, 420 poshtë)
        frames = []
        f0 = f"{TOP}<div class='kicker'>{esc(s.get('kicker',''))}</div><h1>{esc(s['hook'])}</h1><div class='bottom'></div>"
        frames.append(page(f0, 1080, 1920, 220, hook=124, photo=photo))
        for i, c in enumerate(cards):
            fi = f"{TOP}<div class='num'>{i+1:02d} / {len(cards):02d}</div><div class='card' style='margin-top:24px'>{esc(c)}</div><div class='bottom'></div>"
            frames.append(page(fi, 1080, 1920, 220, photo=photo))
        fc = f"{TOP}<h1 style='margin-top:auto'>{esc(s.get('cta_hook', 'Ti zgjedh vetë mjeshtrin.'))}</h1>" \
             f"<div class='btn' style='margin-top:56px'>{esc(s['cta'])}</div><div class='sub'>{esc(sub)}</div><div class='bottom'></div>"
        frames.append(page(fc, 1080, 1920, 220, photo=photo))
        tmp = Path(tempfile.mkdtemp())
        for i, m in enumerate(frames):
            shoot(pg, m, tmp / f"f{i}.png", 1080, 1920)
        b.close()
    (out / "cover.png").write_bytes((tmp / "f0.png").read_bytes())
    # ffmpeg (Anton 09.12: "dizzy"): foto e palëvizur, pa zoom; vetëm teksti ndërrohet me fade të butë
    # dhe qëndron sa ta lexosh (~0.3 s për fjalë, min. 4 s).
    def hold(txt):
        return max(4.0, round(1.5 + 0.3 * len(txt.replace("*", "").split()), 1))
    cta_txt = s.get("cta_hook", "Ti zgjedh vetë mjeshtrin.") + " " + s["cta"]
    durs = [hold(s["hook"])] + [hold(c) for c in cards] + [hold(cta_txt)]
    inputs, filt, off = [], [], 0.0
    for i, d in enumerate(durs):
        inputs += ["-loop", "1", "-framerate", "30", "-t", str(d), "-i", str(tmp / f"f{i}.png")]
        filt.append(f"[{i}:v]scale=1080:1920,setsar=1,fps=30[z{i}]")
    last = "z0"
    for i in range(1, len(durs)):
        off += durs[i - 1] - 0.6
        filt.append(f"[{last}][z{i}]xfade=transition=fade:duration=0.6:offset={off:.2f}[x{i}]")
        last = f"x{i}"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filt), "-map", f"[{last}]",
           "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out / "reel.mp4")]
    subprocess.run(cmd, check=True)
    print(json.dumps({"post": str(out / "post.png"), "reel": str(out / "reel.mp4"), "cover": str(out / "cover.png"),
                      "seconds": round(sum(durs) - 0.6 * (len(durs) - 1), 1)}))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
