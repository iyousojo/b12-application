import hashlib
import hmac
import json
import os
from datetime import datetime, timezone

import requests

SIGNING_SECRET = os.environ.get("SIGNING_SECRET", "hello-there-from-b12")

payload = {
    "action_run_link": os.environ["ACTION_RUN_LINK"],
    "email": "solomonjohnbull676@gmail.com",
    "name": "Solomon Johnbull Iyoubhehe",
    "repository_link": "https://github.com/iyousojo/b12-application",
    "resume_link": "https://myresume-iota-two.vercel.app/",
    "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.") + f"{datetime.now(timezone.utc).microsecond // 1000:03d}Z",
}

body = json.dumps(payload, separators=(",", ":"), sort_keys=True).encode("utf-8")

signature = hmac.new(
    SIGNING_SECRET.encode("utf-8"),
    body,
    hashlib.sha256,
).hexdigest()

headers = {
    "Content-Type": "application/json",
    "X-Signature-256": f"sha256={signature}",
}

response = requests.post(
    "https://b12.io/apply/submission",
    data=body,
    headers=headers,
)

response.raise_for_status()
result = response.json()
print("Submission receipt:", result.get("receipt"))
