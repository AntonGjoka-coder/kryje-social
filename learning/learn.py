#!/usr/bin/env python3
"""Përditëson pjesën automatike të LEARNING.md nga metrikat e Buffer-it.

Përdorimi: python3 learning/learn.py <list_posts.json> [LEARNING.md]
<list_posts.json> = përgjigjja e plotë e Buffer list_posts (status sent, includeMetrics true, first 100),
qoftë JSON i pastër, qoftë skedari ku e ruan mjeti kur është i gjatë.
"""
import csv
import json
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
from statistics import median
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
START, END = "<!-- AUTO:START -->", "<!-- AUTO:END -->"
PLATFORMS = {"instagram": "IG", "tiktok": "TikTok", "facebook": "FB"}
MIN_AGE = timedelta(hours=48)
METRICS = ["reach", "views", "shares", "saves", "comments", "reactions", "follows", "clicks", "averageTimeWatched"]


def load_posts(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(data, list):
        text = "".join(part.get("text", "") for part in data)
        data, _ = json.JSONDecoder().raw_decode(text[text.index("{"):])
    if data.get("pageInfo", {}).get("hasNextPage"):
        print("KUJDES: ka edhe faqe të tjera te Buffer, kjo është vetëm e para.", file=sys.stderr)
    return [edge["node"] for edge in data["edges"]]


def find_tag(tags, day, text):
    return next((t for t in tags if t["data"] == day and t["teksti"] in text), None)


def collect(posts, tags):
    rows, untagged = [], []
    for post in posts:
        if post["channelService"] not in PLATFORMS or not post.get("sentAt"):
            continue
        sent = datetime.fromisoformat(post["sentAt"].replace("Z", "+00:00"))
        text = post.get("text") or ""
        metrics = {m["type"]: m["value"] for m in post.get("metrics") or []}
        # TikTok e përditëson arritjen ditë pas shikimeve ("Saldator": 937 njerëz më 25.12, 7916 një ditë më vonë).
        # Derisa arritja të afrohet me shikimet, ose të kalojë një javë, numri s'është i sigurt.
        no_reach = (post["channelService"] == "tiktok" and datetime.now(timezone.utc) - sent < timedelta(days=7)
                    and (metrics.get("reach") or 0) < 0.6 * (metrics.get("views") or 1))
        # Story-t dhe ripostimet vijnë pa tekst dhe me arritje nën 60.
        if not text and (metrics.get("reach", 0) < 60 or "shares" not in metrics):  # story pa tekst
            continue
        day = sent.astimezone(ZoneInfo("Europe/Belgrade")).strftime("%Y-%m-%d")
        tag = find_tag(tags, day, text)
        if tag is None:
            untagged.append(f'{day} {post["channelService"]}: {text[:60]!r}')
            continue
        if tag.get("hiq"):
            continue
        # "tiktok": {...} te etiketa = i njëjti postim, por me format tjetër në TikTok (p.sh. foto te IG, video te TikTok).
        tag = {**tag, **tag.get(post["channelService"], {})}
        updated = post.get("metricsUpdatedAt")
        measured = datetime.fromisoformat(updated.replace("Z", "+00:00")) if updated else sent
        rows.append({
            "id": post["id"], "platforma": post["channelService"], "tag": tag, "sent": sent,
            "gati": not no_reach and (measured - sent >= MIN_AGE or (
                measured - sent >= timedelta(hours=24) and datetime.now(timezone.utc) - sent >= MIN_AGE)),
            **{m: metrics.get(m, 0) or 0 for m in METRICS},
        })
    return rows, untagged


def table(header, body):
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    return "\n".join(lines + ["| " + " | ".join(str(c) for c in row) + " |" for row in body])


def fmt(value):
    return f"{value:.0f}"


def report(rows):
    ready = [r for r in rows if r["gati"]]
    base = {p: median(r["reach"] for r in ready if r["platforma"] == p)
            for p in PLATFORMS if any(r["platforma"] == p for r in ready)}
    out = [f"Përditësuar: {datetime.now(ZoneInfo('Europe/Belgrade')):%d.%m.%Y %H:%M}. "
           f"{len(ready)} publikime të matura. Të rejat (metrika nën 48 orë) presin.", "", "### Platformat"]
    body = []
    for p in base:
        rs = [r for r in ready if r["platforma"] == p]
        body.append([PLATFORMS[p], len(rs), fmt(base[p]), sum(r["shares"] for r in rs), sum(r["saves"] for r in rs),
                     sum(r["comments"] for r in rs), sum(r["follows"] for r in rs), sum(r["clicks"] for r in rs)])
    out += [table(["Platforma", "Postime", "Arritja (mediana)", "Shpërndarje", "Ruajtje", "Komente",
                   "Ndjekës të rinj", "Klikime"], body), "",
            "Buffer-i s'jep ruajtje, ndjekës dhe klikime për çdo platformë, ndaj 0 mund të thotë \"nuk matet\".", ""]

    ideas = defaultdict(dict)
    for r in ready:
        ideas[(r["tag"]["data"], r["tag"]["emri"])][r["platforma"]] = r
    ranked = sorted(ideas.items(), key=lambda kv: -sum(r["reach"] for r in kv[1].values()))
    body = []
    for (day, name), by in ranked:
        tag = (by.get("instagram") or next(iter(by.values())))["tag"]
        body.append([fmt(sum(r["reach"] for r in by.values())), f"{median(r['reach'] / base[p] for p, r in by.items()):.2f}", name, day[8:] + "." + day[5:7],
                     tag["kendi"], f"{tag['formati']}, {tag['pamja']}",
                     *[fmt(by[p]["reach"]) if p in by else "–" for p in PLATFORMS],
                     sum(r["shares"] for r in by.values())])
    out += ["### Renditja e postimeve", "Sipas arritjes në të tri platformat bashkë. Indeksi 1,00 = postimi mesatar i platformës (mediana mes platformave).", "",
            table(["Gjithsej", "Indeksi", "Postimi", "Data", "Këndi", "Formati", "IG", "TikTok", "FB", "Shpërndarje"], body), ""]

    out += ["### Sipas mënyrës", "Mediana e arritjes, në kllapa numri i postimeve. Nën 3 postime s'nxirret përfundim.", ""]
    for field, title in (("kendi", "Këndi"), ("formati", "Formati"), ("pamja", "Pamja"), ("publiku", "Publiku")):
        body = []
        for value in sorted({r["tag"][field] for r in ready}):
            cells = []
            for p in PLATFORMS:
                reach = [r["reach"] for r in ready if r["platforma"] == p and r["tag"][field] == value]
                cells.append(f"{fmt(median(reach))} ({len(reach)})" if reach else "–")
            body.append([value, *cells])
        out += [table([title, *PLATFORMS.values()], body), ""]

    waiting = [r for r in rows if not r["gati"]]
    if waiting:
        out.append("Presin 48 orë: " + ", ".join(sorted({r["tag"]["emri"] for r in waiting})) + ".")
    return "\n".join(out).rstrip()


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    target = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE.parent / "LEARNING.md"
    tags = json.loads((HERE / "tags.json").read_text(encoding="utf-8"))
    rows, untagged = collect(load_posts(sys.argv[1]), tags)
    if not any(r["gati"] for r in rows):
        sys.exit("Asnjë postim i matur: skedari s'u ndryshua.")
    text = target.read_text(encoding="utf-8")
    before, rest = text.split(START)
    after = rest.split(END)[1]
    target.write_text(f"{before}{START}\n{report(rows)}\n{END}{after}", encoding="utf-8")

    with open(HERE / "metrics.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["data", "platforma", "postimi", "gati", "kendi", "formati", "pamja", *METRICS, "id"])
        for r in sorted(rows, key=lambda r: (r["sent"], r["platforma"])):
            writer.writerow([r["tag"]["data"], r["platforma"], r["tag"]["emri"], "po" if r["gati"] else "jo",
                             r["tag"]["kendi"], r["tag"]["formati"], r["tag"]["pamja"],
                             *[round(r[m], 2) for m in METRICS], r["id"]])
    print(f"{len(rows)} publikime, {sum(r['gati'] for r in rows)} të matura.")
    for line in untagged:
        print("PA ETIKETË (shtoje te tags.json):", line)


if __name__ == "__main__":
    main()
