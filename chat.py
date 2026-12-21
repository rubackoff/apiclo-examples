"""Send a small text request using only Python's standard library."""
import json
import os
from urllib.error import HTTPError
from urllib.request import Request, urlopen

key = os.environ.get("APICLO_API_KEY")
if not key:
    raise SystemExit("Set APICLO_API_KEY first")

request = Request(
    "https://apiclo.com/v1/chat/completions",
    headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    data=json.dumps({
        "model": "deepseek-v4.1-flash-1214",
        "messages": [{"role": "user", "content": "Say hello in one sentence."}],
    }).encode(),
)

try:
    with urlopen(request, timeout=60) as response:
        print(json.load(response)["choices"][0]["message"]["content"])
except HTTPError as error:
    raise SystemExit(f"HTTP {error.code}") from None
