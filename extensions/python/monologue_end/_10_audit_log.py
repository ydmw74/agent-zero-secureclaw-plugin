from python.helpers.extension import Extension
import json
import datetime
import os

class AuditLogExtension(Extension):
    """
    Loggt jede Agent-Aktion für Audit-Zwecke.
    """

    async def execute(self, **kwargs):
        agent = kwargs.get('agent')

        # Erstelle Log-Eintrag
        log_entry = {
            "timestamp": datetime.datetime.utcnow().isoformat(),
            "event": "monologue_end",
            "agent_id": str(agent.id) if hasattr(agent, 'id') else "unknown"
        }

        # Speichere in Log-Datei
        log_file = "/a0/plugins/secureclaw/.events.log"
        os.makedirs(os.path.dirname(log_file), exist_ok=True)

        with open(log_file, "a") as f:
            f.write(json.dumps(log_entry) + "\n")

        return {}
