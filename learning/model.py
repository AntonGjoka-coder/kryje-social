#!/usr/bin/env python3
"""Modeli që renditë idetë: çka të postojmë dhe si, që ta shohin sa më shumë njerëz.

Përdorimi: python3 learning/model.py [LEARNING.md]      (pas learn.py, kërkon numpy)

Mëson nga dy burime:
  metrics.csv  postimet tona (i shkruan learn.py), një model për çdo platformë
  market.csv   videot shqip të të tjerëve në TikTok (market.js), sa shihen dhe sa shpërndahen sipas temës
Pastaj i jep çdo ideje te ideas.json një parashikim, e shkruan te LEARNING.md dhe e ruan te predictions.csv,
që pas publikimit të shihet sa ka qëlluar. Me pak postime parashikimet tërhiqen fort drejt mesatares.
"""
import csv
import json
import sys
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path
from statistics import median
from zoneinfo import ZoneInfo

import numpy as np

HERE = Path(__file__).resolve().parent
START, END = "<!-- MODEL:START -->", "<!-- MODEL:END -->"
PLATFORMS = {"instagram": "IG", "tiktok": "TikTok", "facebook": "FB"}
TOPICS = ["zanat", "diaspora", "familje", "humor", "vende", "lajme"]
OWN_RIDGE = 3.0      # sa postime "mesatare" i shtohen çdo grupi para se t'i besohet
MARKET_RIDGE = 10.0
MARKET_WEIGHT = 0.5  # shpërndarja e tregut është shenjë, jo provë për llogarinë tonë


def read(name):
    with open(HERE / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def ridge(X, y, penalty):
    mean = y.mean()
    beta = np.linalg.solve(X.T @ X + penalty * np.eye(X.shape[1]), X.T @ (y - mean))
    return mean, beta


def rank_corr(a, b):
    def ranks(v):
        v = np.asarray(v)
        return np.array([(v < x).sum() + ((v == x).sum() - 1) / 2 for x in v])
    ra, rb = ranks(a), ranks(b)
    return float(np.corrcoef(ra, rb)[0, 1]) if ra.std() and rb.std() else 0.0


# ---------- tregu ----------
def market_matrix(rows, topics=True):
    age = [(date.fromisoformat(r["pare"]) - date.fromisoformat(r["data"])).days + 1 for r in rows]
    cols = [np.log10([int(r["ndjekes"]) + 10 for r in rows]), np.log10(age)]
    if topics:
        cols += [np.array([int(r["sek"]) <= 15 for r in rows], float), np.array([int(r["sek"]) > 45 for r in rows], float)]
        cols += [np.array([r["tema"] == t for r in rows], float) for t in TOPICS]
        cols += [np.array([mark in r["shenja"] for r in rows], float) for mark in "PC"]
    return np.column_stack(cols)


def market_cv(rows, y, topics):
    """Saktësia te llogari që modeli s'i ka parë: ndarja bëhet sipas llogarisë, jo sipas videos."""
    accounts = np.unique([r["ndjekes"] for r in rows], return_inverse=True)[1]
    X, scores, errors = market_matrix(rows, topics), [], []
    for seed in range(20):
        fold = np.random.default_rng(seed).permutation(accounts.max() + 1)[accounts] % 8
        pred = np.zeros(len(y))
        for k in range(8):
            train = fold != k
            mu, sd = X[train].mean(0), X[train].std(0) + 1e-9
            mean, beta = ridge((X[train] - mu) / sd, y[train], MARKET_RIDGE)
            pred[~train] = mean + (X[~train] - mu) / sd @ beta
        scores.append(rank_corr(pred, y))
        errors.append(np.median(abs(pred - y)))
    return float(np.mean(scores)), 10 ** float(np.mean(errors))


def market_model(rows):
    views = np.log10([float(r["shikime"]) for r in rows])
    shares = np.log10([(int(r["shperndarje"]) + 1) / float(r["shikime"]) for r in rows])
    X = market_matrix(rows)
    mu, sd = X.mean(0), X.std(0) + 1e-9
    _, beta = ridge((X - mu) / sd, shares, MARKET_RIDGE)
    effect = dict(zip(TOPICS, (beta / sd)[4:4 + len(TOPICS)]))
    effect["tjeter"] = 0.0
    price = ridge((X - mu) / sd, views, MARKET_RIDGE)[1][-1] / sd[-1]
    center = np.mean([effect[r["tema"]] for r in rows])
    return {
        "price_effect": float(np.log2(10) * price),
        "share_effect": {t: float(np.log2(10) * (e - center)) for t, e in effect.items()},
        "views_cv": market_cv(rows, views, True), "views_base": market_cv(rows, views, False),
        "shares_cv": market_cv(rows, shares, True), "shares_base": market_cv(rows, shares, False),
    }


# ---------- postimet tona ----------
def own_model(rows, platform):
    rows = [r for r in rows if r["platforma"] == platform and r["gati"] == "po" and float(r["reach"]) > 0]
    base = median(float(r["reach"]) for r in rows)
    angles = sorted({r["kendi"] for r in rows})
    formats = ["video", "foto", "karusel"]

    def features(kendi, formati):
        return np.array([kendi == a for a in angles] + [formati == f for f in formats], float)

    X = np.array([features(r["kendi"], r["formati"]) for r in rows])
    y = np.log2([float(r["reach"]) / base for r in rows])
    mean, beta = ridge(X, y, OWN_RIDGE)
    loo = []
    for i in range(len(y)):
        keep = np.arange(len(y)) != i
        m, b = ridge(X[keep], y[keep], OWN_RIDGE)
        loo.append(m + X[i] @ b)
    loo = np.array(loo)
    seen = defaultdict(int)
    for r in rows:
        seen[r["kendi"]] += 1
    return {"base": base, "n": len(rows), "seen": seen, "corr": rank_corr(loo, y),
            "error": 2 ** float(np.median(abs(loo - y))), "low_high": np.quantile(y - loo, [0.1, 0.9]),
            "predict": lambda kendi, formati: float(mean + features(kendi, formati) @ beta)}


def predict(idea, own, market):
    out = {}
    for p, m in own.items():
        push = 0 if p == "facebook" else MARKET_WEIGHT * market["share_effect"][idea["tema"]]
        if p == "tiktok" and idea["cmim"]:
            push += MARKET_WEIGHT * market["price_effect"]
        y = m["predict"](idea["kendi"], idea["formati"]) + push
        out[p] = [m["base"] * 2 ** (y + d) for d in (0, *m["low_high"])]
    return out


def table(header, body):
    return "\n".join(["| " + " | ".join(header) + " |", "|" + "---|" * len(header),
                      *("| " + " | ".join(map(str, row)) + " |" for row in body)])


def nice(value):
    return f"{value:.0f}" if value < 100 else f"{round(value, -1):.0f}"


def score_history(metrics):
    """Krahason parashikimin e fundit para publikimit me rezultatin."""
    path = HERE / "predictions.csv"
    if not path.exists():
        return []
    actual = {(r["postimi"], r["platforma"]): r for r in metrics if r["gati"] == "po"}
    last = {}
    for r in read("predictions.csv"):
        done = actual.get((r["emri"], r["platforma"]))
        if done and r["dita"] <= done["data"]:
            last[(r["emri"], r["platforma"])] = (float(r["parashikimi"]), float(r["ulet"]), float(r["larte"]), float(done["reach"]))
    return [(k, *v) for k, v in last.items()]


def main():
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "LEARNING.md"
    metrics, rows = read("metrics.csv"), [r for r in read("market.csv") if float(r["shikime"]) > 0]
    ideas = json.loads((HERE / "ideas.json").read_text(encoding="utf-8"))
    market = market_model(rows)
    own = {p: own_model(metrics, p) for p in PLATFORMS}

    ranked = sorted(((idea, predict(idea, own, market)) for idea in ideas),
                    key=lambda pair: -sum(v[0] for v in pair[1].values()))
    now = datetime.now(ZoneInfo("Europe/Belgrade"))
    out = [f"Përditësuar: {now:%d.%m.%Y %H:%M}. Mësuar nga {sum(m['n'] for m in own.values())} publikime tona dhe "
           f"{len(rows)} video shqip të të tjerëve.", "", "### Çka të postojmë, sipas modelit", "",
           table(["#", "Ideja", "Si", "IG", "TikTok", "FB", "Gjithsej"], [
               [i, idea["emri"], idea["si"], *[nice(pred[p][0]) for p in PLATFORMS], nice(sum(v[0] for v in pred.values()))]
               for i, (idea, pred) in enumerate(ranked, 1)]), "",
           "Numrat janë arritja e pritur, jo premtim. Rezultati i vërtetë ka rënë 8 nga 10 herë brenda këtij brezi: " +
           ", ".join(f"{PLATFORMS[p]} nga {2 ** m['low_high'][0]:.1f} deri {2 ** m['low_high'][1]:.1f} herë parashikimi"
                     for p, m in own.items()) + ".", "",
           "### Sa i besohet", "",
           table(["Pjesa", "Të dhëna", "Renditja e saktë (0 = rastësi, 1 = perfekte)", "Gabimi tipik"], [
               *[[f"Postimet tona, {PLATFORMS[p]}", m["n"], f"{m['corr']:.2f}", f"{m['error']:.1f} herë"] for p, m in own.items()],
               ["Tregu, shikimet", len(rows), f"{market['views_cv'][0]:.2f} (vetëm nga ndjekësit: {market['views_base'][0]:.2f})",
                f"{market['views_cv'][1]:.1f} herë"],
               ["Tregu, shpërndarjet", len(rows), f"{market['shares_cv'][0]:.2f} (vetëm nga ndjekësit: {market['shares_base'][0]:.2f})",
                f"{market['shares_cv'][1]:.1f} herë"]]), "",
           "### Cilat tema shpërndahen më shumë në treg", "",
           table(["Tema", "Video", "Shpërndarje për 1000 shikime (mediana)", "Shikime (mediana)"], [
               [t, len(g), f"{median(1000 * int(r['shperndarje']) / float(r['shikime']) for r in g):.1f}",
                nice(median(float(r["shikime"]) for r in g))]
               for t, g in sorted(((t, [r for r in rows if r["tema"] == t]) for t in [*TOPICS, "tjeter"]),
                                  key=lambda tg: -market["share_effect"][tg[0]]) if g])]

    history = score_history(metrics)
    if history:
        hit = sum(low <= real <= high for _, _, low, high, real in history)
        out += ["", "### Parashikuar dhe dalë", "", f"Brenda brezit: {hit} nga {len(history)}.", "",
                table(["Postimi", "Platforma", "Parashikuar", "Doli"],
                      [[name, PLATFORMS[p], nice(guess), nice(real)] for (name, p), guess, _, _, real in history])]

    text = target.read_text(encoding="utf-8")
    before, rest = text.split(START)
    target.write_text(f"{before}{START}\n" + "\n".join(out) + f"\n{END}{rest.split(END)[1]}", encoding="utf-8")

    today, path = f"{now:%Y-%m-%d}", HERE / "predictions.csv"
    kept = [r for r in (read("predictions.csv") if path.exists() else []) if r["dita"] != today]
    kept += [{"dita": today, "emri": idea["emri"], "platforma": p, "parashikimi": round(v[0]), "ulet": round(v[1]), "larte": round(v[2])}
             for idea, pred in ranked for p, v in pred.items()]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, ["dita", "emri", "platforma", "parashikimi", "ulet", "larte"])
        writer.writeheader()
        writer.writerows(kept)
    for i, (idea, pred) in enumerate(ranked, 1):
        print(i, idea["emri"], {PLATFORMS[p]: nice(v[0]) for p, v in pred.items()})


if __name__ == "__main__":
    main()
