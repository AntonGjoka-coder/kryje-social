#!/usr/bin/env bash
# Kopjon skedarët te media/ e kësaj repo-je, bën commit + push dhe shtyp URL-të raw (të përhershme).
#   upload.sh media/2026/12/2026-12-08 out/reel.mp4 out/post.png out/cover.png
# Dalja: një URL për çdo skedar, në të njëjtën radhë.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd)
REPO=AntonGjoka-coder/kryje-social
BRANCH=${KRYJE_SOCIAL_BRANCH:-$(git -C "$ROOT" rev-parse --abbrev-ref HEAD)}
prefix=$1; shift
# Video që nis me kuadër të zi del e zezë në profilin e Instagramit: ndalet para ngarkimit.
for f in "$@"; do
  case $f in *.mp4) python3 "$ROOT/kit/check_cover.py" "$f" "${KRYJE_COVER_MS:-1500}" >&2 ;; esac
done
mkdir -p "$ROOT/$(dirname "$prefix")"
paths=()
for f in "$@"; do
  dest="$prefix-$(basename "$f")"
  cp "$f" "$ROOT/$dest"; git -C "$ROOT" add "$dest"; paths+=("$dest")
done
git -C "$ROOT" commit -qm "media: $prefix" >/dev/null
for i in 1 2 3 4; do git -C "$ROOT" push -q origin "HEAD:$BRANCH" 2>/dev/null && break; sleep $((i * 4)); done
sha=$(git -C "$ROOT" rev-parse HEAD)
for p in "${paths[@]}"; do
  url="https://raw.githubusercontent.com/$REPO/$sha/$p"   # lidhje me commit: s'ndryshon kurrë
  for i in 1 2 3 4 5 6; do [ "$(curl -s -o /dev/null -w '%{http_code}' -I "$url")" = 200 ] && break; sleep 5; done
  echo "$url"
done
