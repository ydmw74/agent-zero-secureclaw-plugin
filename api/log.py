from python.helpers.api import ApiHandler, Request, Response
import json
import os
from datetime import datetime

class LogHandler(ApiHandler):
    """
    Loggt Sicherheitsereignisse.
    POST /api/plugins/secureclaw/log
    Body: {"event": "...", "category": "...", ...}
    """

    async def process(self, input: dict, request: Request) -> dict | Response:
        event = input.get('event', 'unknown')
        category = input.get('category', '')

        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "event": event,
            "category": category,
            "details": input
        }

        log_file = "/a0/plugins/secureclaw/.events.log"
        os.makedirs(os.path.dirname(log_file), exist_ok=True)

        with open(log_file, "a") as f:
            f.write(json.dumps(log_entry) + "\n")

        return {"status": "logged"}
