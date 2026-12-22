#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
cli=.agents/skills/supermind-quant-developer/scripts/run.py
export JUPYTER_WORKDIR="${JUPYTER_WORKDIR:-investment/research}"
python3 "$cli" doctor
id="probe_$(date -u +%Y%m%dT%H%M%S)_$RANDOM"
mkdir -p data reports
python3 "$cli" sync-files --local-path "$PWD/scripts/market_probe.py"
python3 "$cli" execute --wait 0 --task-name "$id" --local-path "$PWD/reports/$id" \
    --code "import market_probe; market_probe.main('$id')"
python3 "$cli" download-files --remote-path "$id" --local-path "$PWD/data"
for f in 588000.SH 588710.SH 512480.SH 510300.SH; do
  test "$(wc -l < "data/$id/$f.csv")" -eq 121
done
cat "data/$id/summary.csv"
