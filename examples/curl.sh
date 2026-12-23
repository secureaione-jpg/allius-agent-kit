#!/usr/bin/env bash
# Redact a prompt, then restore a reply. Needs ALLIUS_API_KEY and jq.
set -euo pipefail
API=https://allius.app/v1
AUTH="Authorization: Bearer ${ALLIUS_API_KEY:?set ALLIUS_API_KEY}"

out=$(curl -sf "$API/redact" -H "$AUTH" -H "Content-Type: application/json" \
  -d '{"text": "Email Sara Whitfield at sara@example.com about invoice 4471."}')
echo "Safe to send: $(jq -r .text <<<"$out")"

# Pretend the model answered using the stand-ins it was given.
stand_in=$(jq -r '.map | keys[0]' <<<"$out")
reply="Done. I wrote to $stand_in."

curl -sf "$API/restore" -H "$AUTH" -H "Content-Type: application/json" \
  -d "$(jq -n --arg t "$reply" --argjson m "$(jq .map <<<"$out")" '{text: $t, map: $m}')" | jq -r .text
