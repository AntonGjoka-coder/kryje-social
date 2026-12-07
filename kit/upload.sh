#!/usr/bin/env bash
# Ngarkon një skedar te repo-ja publike kryje-social dhe shtyp URL-n raw (të përhershme).
#   upload.sh LOCAL_FILE REMOTE_PATH        p.sh. upload.sh out/reel.mp4 2026/12/2026-12-08-reel.mp4
set -euo pipefail
REPO=AntonGjoka-coder/kryje-social
BRANCH=${KRYJE_SOCIAL_BRANCH:-claude/project-thread-7ke7br}
f=$1; path=$2
body=$(mktemp); { printf '{"message":"media: %s","branch":"%s","content":"' "$path" "$BRANCH"; base64 -w0 "$f"; printf '"'
  sha=$(gh api "repos/$REPO/contents/$path?ref=$BRANCH" --jq .sha 2>/dev/null || true)
  [ -n "$sha" ] && printf ',"sha":"%s"' "$sha"; printf '}'; } > "$body"
gh api -X PUT "repos/$REPO/contents/$path" --input "$body" --jq .content.path >/dev/null
rm -f "$body"
url="https://raw.githubusercontent.com/$REPO/$BRANCH/$path"
echo "$url"
