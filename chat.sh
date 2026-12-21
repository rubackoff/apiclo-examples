#!/bin/sh
set -eu
: "${APICLO_API_KEY:?Set APICLO_API_KEY first}"

printf 'Authorization: Bearer %s\n' "$APICLO_API_KEY" |
  curl --silent --show-error --fail --max-time 60 \
    --header @- --header 'Content-Type: application/json' \
    --data '{"model":"deepseek-v4.1-flash-1214","messages":[{"role":"user","content":"Say hello in one sentence."}]}' \
    https://apiclo.com/v1/chat/completions
