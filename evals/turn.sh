#!/usr/bin/env bash
# One turn of an isolated Claude Code run: no user settings, skills, plugins or MCP servers.
# Usage: evals/turn.sh WORKDIR MODEL "MESSAGE" [SESSION_ID]   (prints the result as JSON)
# Extra claude flags go in CLAUDE_FLAGS (bash array syntax is not needed, words are split).
set -euo pipefail
set -f  # CLAUDE_FLAGS may contain "*"
dir=$1 model=$2 msg=$3 sid=${4:-}
mkdir -p "$dir"
cd "$dir"
env -u CLAUDECODE -u CLAUDE_EFFORT claude -p "$msg" --model "$model" \
  --setting-sources project --strict-mcp-config --output-format json \
  ${sid:+--resume "$sid"} ${CLAUDE_FLAGS:-} </dev/null
