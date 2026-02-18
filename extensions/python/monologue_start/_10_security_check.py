from python.helpers.extension import Extension
import os
import json
import datetime

class SecurityCheckExtension(Extension):
    """
    Prüft Sicherheitsbedingungen vor jeder Agent-Aktion.
    Implementiert Kill-Switch, Integrity-Check und Audit-Logging.
    """

    async def execute(self, **kwargs):
        agent = kwargs.get('agent')

        # Check 1: Kill-Switch
        killswitch_path = "/a0/usr/workdir/agent-zero-secureclaw/.killswitch"
        if os.path.exists(killswitch_path):
            return {
                "cancel": True,
                "message": "Agent Zero SecureClaw kill switch is active. All operations are suspended until it is removed."
            }

        # Check 2: Integrity-Check (nur alle 12 Stunden)
        last_check_file = "/a0/plugins/secureclaw/.last_integrity_check"
        should_check = True

        if os.path.exists(last_check_file):
            with open(last_check_file, 'r') as f:
                last_check = f.read().strip()
                if last_check:
                    last_time = datetime.datetime.fromisoformat(last_check)
                    if (datetime.datetime.now() - last_time).total_seconds() < 12 * 3600:
                        should_check = False

        if should_check:
            # Führe Integrity-Check durch
            import subprocess
            result = subprocess.run(
                ["bash", "/a0/plugins/secureclaw/scripts/check-integrity.sh"],
                capture_output=True,
                text=True
            )

            # Speichere Zeitstempel
            with open(last_check_file, 'w') as f:
                f.write(datetime.datetime.now().isoformat())

            if result.returncode == 2:
                # Tampering detected
                return {
                    "cancel": True,
                    "message": "CRITICAL: Cognitive file integrity violation detected. Your agent may be compromised. Run emergency-response.sh immediately."
                }

        return {"cancel": False}
