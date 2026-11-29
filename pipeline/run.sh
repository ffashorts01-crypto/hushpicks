#!/usr/bin/env bash
# One pipeline run: generate EN + localize DE/RU -> validate -> (commit by caller) -> deploy. Used by the GitHub workflow; works locally too.
# Env: DASHSCOPE_API_KEY, CLOUDFLARE_API_TOKEN, CLOUDFLARE_ACCOUNT_ID. Extra args are passed to run.mjs (e.g. --topic reviews/nomi).
set -uo pipefail
cd "$(dirname "$0")/.."
node pipeline/run.mjs "$@" | tee /tmp/pipeline-run.log
rc=${PIPESTATUS[0]}
RESULT=$(grep '^RESULT ' /tmp/pipeline-run.log | tail -1 | cut -c8-)
echo "$RESULT" > /tmp/pipeline-result.json
[ $rc -ne 0 ] && exit $rc
STATUS=$(node -e 'console.log(JSON.parse(process.argv[1]).status)' "$RESULT")
echo "status=$STATUS" >> "${GITHUB_OUTPUT:-/dev/null}"
if [ "$STATUS" = "ready" ] && [ -z "${NO_DEPLOY:-}" ]; then
  if [ -n "${CI:-}" ]; then
    git config user.name "hushpicks-bot"; git config user.email "bot@hushpicks.com"
    git add -A src/data pipeline/state.json
    git commit -m "auto article: $(node -e 'const r=JSON.parse(process.argv[1]); console.log(r.path + (r.locales&&r.locales.length?" ("+r.locales.join("/")+")":""))' "$RESULT")" || true
    git pull --rebase origin main && git push origin HEAD:main || { echo "push failed"; exit 1; }
  fi
  node pipeline/publish.mjs "$RESULT" || exit 1
elif [ "$STATUS" = "skipped" ] && [ -n "${CI:-}" ]; then
  git config user.name "hushpicks-bot"; git config user.email "bot@hushpicks.com"
  git add pipeline/state.json; git commit -m "pipeline: skipped topic (see state.json)" || true
  git pull --rebase origin main && git push origin HEAD:main || true
fi
