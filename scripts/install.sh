#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
dest=.agents/skills
mkdir -p "$dest"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
if [[ $# -eq 1 ]]; then
  cp "$1" "$tmp/skill.zip"
else
  curl --proto '=https' --proto-redir '=https' -fsSL --retry 2 --max-time 90 \
    https://supermind.10jqka.com.cn/research/users/upload/mgcode_skills/supermind-quant-developer.zip -o "$tmp/skill.zip"
fi
echo "ceb647b0e758d2745613c71b06eafa22d48e91d479840a4308427f5dad0deba0  $tmp/skill.zip" | sha256sum -c -
python3 -m zipfile -e "$tmp/skill.zip" "$dest"
python3 "$dest/supermind-quant-developer/scripts/run.py" --help
