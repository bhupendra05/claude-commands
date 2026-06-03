#!/usr/bin/env bash
# Install these commands into Claude Code (~/.claude/commands/).
#   ./install.sh                 install all 99 at top level   (/eli10)
#   ./install.sh --curated       install ~40 high-signal ones
#   ./install.sh --namespace cc  install all under a namespace (/cc:eli10)
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
dest="$HOME/.claude/commands"
curated=0
ns=""

while [ $# -gt 0 ]; do
  case "$1" in
    --curated) curated=1; shift ;;
    --namespace) ns="${2:?namespace name required}"; shift 2 ;;
    --dest) dest="${2:?dest required}"; shift 2 ;;
    *) echo "unknown option: $1" >&2; exit 1 ;;
  esac
done

target="$dest${ns:+/$ns}"
mkdir -p "$target"

if [ "$curated" -eq 1 ]; then
  count=0
  while IFS= read -r name; do
    [ -z "$name" ] && continue
    cp "$here/commands/$name.md" "$target/" && count=$((count + 1))
  done < "$here/curated.txt"
else
  cp "$here"/commands/*.md "$target"/
  count=$(ls "$here"/commands/*.md | wc -l | tr -d ' ')
fi

prefix="${ns:+$ns:}"
echo "✓ installed $count commands → $target"
echo "  open Claude Code and try:  /${prefix}eli10   /${prefix}resumebullet   /${prefix}tldr"
