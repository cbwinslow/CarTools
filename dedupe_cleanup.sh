#!/usr/bin/env bash
# File: dedupe_cleanup.sh
# Date: 2025-09-23
# Author: Blaine & GPT-5 Thinking
# Summary: Remove/rename files with " (n)" suffixes to canonical names.

set -euo pipefail

shopt -s globstar nullglob

count=0
while IFS= read -r -d '' f; do
  base="${f%/*}"
  name="${f##*/}"
  # strip " (n)" before extension
  canon="$(echo "$name" | sed -E 's/ \([0-9]+\)(\.[^.]*)?$/\1/')"
  target="$base/$canon"

  if [[ -e "$target" ]]; then
    echo "Removing duplicate: $f (canonical exists: $target)"
    rm -f -- "$f"
  else
    echo "Renaming: $f -> $target"
    mv -- "$f" "$target"
  fi
  ((count++))
done < <(printf '%s\0' **/*' ('*')'* 2>/dev/null)

echo "Done. Processed $count duplicate file(s)."
