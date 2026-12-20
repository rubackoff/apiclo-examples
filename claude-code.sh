#!/usr/bin/env sh
set -eu

: "${ANTHROPIC_AUTH_TOKEN:?Set ANTHROPIC_AUTH_TOKEN to your ApiClo API key first}"
export ANTHROPIC_BASE_URL="https://apiclo.com"
export ANTHROPIC_MODEL="claude-sonnet-5-5"
exec claude "$@"

