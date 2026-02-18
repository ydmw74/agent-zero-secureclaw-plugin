from python.helpers.api import ApiHandler, Request, Response
import os
import json
from datetime import datetime

class StatusHandler(ApiHandler):
    """
    Gibt den aktuellen Sicherheitsstatus zurück.
    GET /api/plugins/secureclaw/status
    """

    async def process(self, input: dict, request: Request) -> dict | Response:
        # Prüfe Kill-Switch
        killswitch_active = os.path.exists("/a0/plugins/secureclaw/.killswitch")

        # Lade letzten Audit
        last_audit = None
        audit_status = "unknown"
        if os.path.exists("/a0/plugins/secureclaw/.last_audit"):
            with open("/a0/plugins/secureclaw/.last_audit", "r") as f:
                last_audit = f.read().strip()
                if last_audit:
                    audit_time = datetime.fromisoformat(last_audit)
                    # Audit gilt als gültig für 24h
                    if (datetime.now() - audit_time).total_seconds() < 24 * 3600:
                        audit_status = "secure"
                    else:
                        audit_status = "stale"

        # Prüfe Integrity
        integrity_status = "unknown"
        baseline_exists = os.path.exists("/a0/plugins/secureclaw/.baselines")

        # Gesamtstatus
        if killswitch_active:
            overall_status = "killswitch"
        elif audit_status == "secure" and baseline_exists:
            overall_status = "secure"
        elif audit_status == "stale":
            overall_status = "warning"
        else:
            overall_status = "unknown"

        return {
            "status": overall_status,
            "killswitch_active": killswitch_active,
            "audit_status": audit_status,
            "last_audit": last_audit,
            "integrity_status": "ok" if baseline_exists else "not_baselined",
            "plugin_version": "2.1.0"
        }
