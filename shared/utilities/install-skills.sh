#!/usr/bin/env bash
set -euo pipefail

shared_root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
shopt -s nullglob
definitions=("$shared_root"/skills/*/SKILL.md)

is_installed() {
  local source=$1 destination=$2
  [[ "$source" -ef "$destination" ]] || {
    [[ ! -L "$destination" && -d "$destination" ]] &&
      diff -qr -- "$source" "$destination" >/dev/null
  }
}

# Check both destinations before installing anything.
for directory in "$@"; do
  for definition in "${definitions[@]}"; do
    skill=${definition%/SKILL.md}
    destination="$directory/${skill##*/}"
    if [[ -e "$destination" || -L "$destination" ]] &&
       ! is_installed "$skill" "$destination"; then
      printf 'Refusing to overwrite existing skill: %s\n' "$destination" >&2
      exit 1
    fi
  done
done

for directory in "$@"; do
  mkdir -p -- "$directory"
  for definition in "${definitions[@]}"; do
    skill=${definition%/SKILL.md}
    destination="$directory/${skill##*/}"
    if is_installed "$skill" "$destination"; then
      printf 'Already installed: %s\n' "$destination"
      continue
    fi
    ln -sn -- "$skill" "$destination"
    printf 'Installed: %s\n' "$destination"
  done
done
