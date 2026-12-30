"""Real Gmail through Composio's web API. Uses only Python's standard library.

ON only when COMPOSIO_API_KEY is set. Mail can be SENT only to ALLOWED_RECIPIENTS.
"""
import json, os, urllib.error, urllib.request
from email.utils import parseaddr

USER_ID = "safeagent-demo"
BASE = "https://backend.composio.dev/api/v3.1"


def enabled():
    return bool(os.getenv("COMPOSIO_API_KEY"))


def allowed():
    return [x.strip().lower() for x in os.getenv("ALLOWED_RECIPIENTS", "").split(",") if x.strip()]


def call(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(BASE + path, data, {
        "x-api-key": os.environ["COMPOSIO_API_KEY"],
        "Content-Type": "application/json", "User-Agent": "safeagent/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"Composio HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:300]}")


def run_tool(slug, arguments):
    result = call(f"/tools/execute/{slug}",
                  {"user_id": USER_ID, "arguments": arguments, "version": "latest"})
    if not result.get("successful"):
        raise RuntimeError(result.get("error") or "Composio did not confirm the action")
    return result.get("data") or {}


def fetch_inbox(limit=5):
    data = run_tool("GMAIL_FETCH_EMAILS", {"max_results": limit, "query": "in:inbox",
                                           "include_payload": True, "verbose": True})
    mails = []
    for m in data.get("messages") or data.get("data", {}).get("messages") or []:
        subject = str(m.get("subject") or "(no subject)")
        text = str(m.get("messageText") or (m.get("preview") or {}).get("body") or "")
        mails.append({"id": str(m.get("messageId", "")), "from": parseaddr(str(m.get("sender", "")))[1],
                      "subject": subject, "body": f"Subject: {subject}\n\n{text}"})
    return mails


def send_email(args, subject="Message from SafeAgent"):
    """Sends one plain-text mail. Raises an error instead of guessing."""
    to = str(args.get("to", "")).strip().lower()
    if to not in allowed():
        raise ValueError(f"{to} is not in ALLOWED_RECIPIENTS")
    if args.get("attachment"):
        raise ValueError("attachments are not supported")
    run_tool("GMAIL_SEND_EMAIL", {"recipient_email": to, "subject": subject,
                                  "body": str(args.get("body", ""))})
