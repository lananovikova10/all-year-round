#!/usr/bin/env bash
# Runs one eval case with and without the skills, in Docker, through Harbor.
#   bash evals/run.sh <case> [with|without|both] [iteration]
# Needs Docker running and one credential, exported or in evals/.env:
#   OPENROUTER_API_KEY       pay per use, wins if both are set
#   CLAUDE_CODE_OAUTH_TOKEN  Claude subscription, from `claude setup-token`
# Results go to evals-workspace/iteration-<N>/.
# DRY_RUN=1 builds the container and runs the grader without calling a model.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
case_name="${1:?usage: run.sh <case> [with|without|both] [iteration]}"
arms="${2:-both}"; iteration="${3:-1}"
HARBOR_VERSION=0.27.0
CLAUDE_CODE_VERSION=2.1.345
task="$root/evals/tasks/$case_name"
[ -f "$task/task.toml" ] || { echo "no such case: $case_name" >&2; exit 1; }
case "$arms" in both) arms="with without" ;; with|without) ;; *) echo "use with, without or both" >&2; exit 1 ;; esac

# Read, not sourced: a typo in the file must never make the shell print the key.
if [ -z "${OPENROUTER_API_KEY:-}${CLAUDE_CODE_OAUTH_TOKEN:-}" ] && [ -f "$root/evals/.env" ]; then
  n=0
  while IFS= read -r line || [ -n "$line" ]; do
    n=$((n + 1)); line="${line%$'\r'}"; value="${line#*=}"; value="${value#[\"\']}"; value="${value%[\"\']}"
    case "$line" in
      ""|"#"*) ;;
      OPENROUTER_API_KEY=*) OPENROUTER_API_KEY="$value" ;;
      CLAUDE_CODE_OAUTH_TOKEN=*) CLAUDE_CODE_OAUTH_TOKEN="$value" ;;
      *) echo "evals/.env line $n: expected OPENROUTER_API_KEY=... or CLAUDE_CODE_OAUTH_TOKEN=..." >&2; exit 1 ;;
    esac
  done < "$root/evals/.env"
fi
# Harbor gets a clean environment, so no other API key or gateway on this machine is used.
clean=(HOME="$HOME" PATH="$PATH" TERM="${TERM:-dumb}" LANG=en_US.UTF-8 HARBOR_TELEMETRY=0
       PYTHONPATH="$root/evals" PYTHONDONTWRITEBYTECODE=1)
default_model=anthropic/claude-sonnet-5-5
if [ -n "${DRY_RUN:-}" ]; then
  :
elif [ -n "${OPENROUTER_API_KEY:-}" ]; then
  default_model=openrouter/anthropic/claude-sonnet-5.5
  clean+=(OPENROUTER_API_KEY="$OPENROUTER_API_KEY")
elif [ -n "${CLAUDE_CODE_OAUTH_TOKEN:-}" ]; then
  clean+=(CLAUDE_CODE_OAUTH_TOKEN="$CLAUDE_CODE_OAUTH_TOKEN" CLAUDE_FORCE_OAUTH=1)
else
  echo "put OPENROUTER_API_KEY=... or CLAUDE_CODE_OAUTH_TOKEN=... in evals/.env" >&2; exit 1
fi
MODEL="${EVAL_MODEL:-$default_model}"
USER_MODEL="${EVAL_USER_MODEL:-$default_model}"

for arm in $arms; do
  # One at a time: installing Claude Code in several containers at once times out.
  args=(run --path "$task" --env docker --yes --n-attempts "${ATTEMPTS:-1}" --n-concurrent 1
        --jobs-dir "$root/evals-workspace/iteration-$iteration"
        --job-name "$case_name--${arm}_skill${DRY_RUN:+--dry-run}")
  if [ -n "${DRY_RUN:-}" ]; then
    args+=(--agent nop)
  else
    persona="$(sed -n 's/^persona = "\(.*\)"/\1/p' "$task/task.toml")"
    agent=claude-code; [ -z "$persona" ] || agent=claude_with_skills:ClaudeCodeWithSkills
    args+=(--agent "$agent" --model "$MODEL" --ak "version=$CLAUDE_CODE_VERSION")
    if [ "$arm" = with ]; then
      for skill in "$root"/skills/*/; do args+=(--skill "${skill%/}"); done
    fi
    if [ -n "$persona" ]; then
      args+=(--user-agent claude-code --user-model "$USER_MODEL" --bridge acp
             --bridge-prompt-path "$root/evals/bridge-prompt.md"
             --user-persona-path "$root/evals/personas/$persona.md")
    else
      args+=(--resume-trajectory)
    fi
  fi
  env -i "${clean[@]}" uvx --python 3.13 --from "harbor==$HARBOR_VERSION" harbor "${args[@]}"
done
