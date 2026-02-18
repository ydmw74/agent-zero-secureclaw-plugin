from python.helpers.api import ApiHandler, Request, Response
import subprocess
import json
import os
import re

class AuditHandler(ApiHandler):
    """
    Führt einen Sicherheits-Audit durch.
    POST /api/plugins/secureclaw/audit
    """

    async def process(self, input: dict, request: Request) -> dict | Response:
        script_path = "/a0/plugins/secureclaw/scripts/quick-audit.sh"

        if not os.path.exists(script_path):
            return Response({
                "status": "error",
                "message": "Audit script not found at " + script_path
            }, status=500)

        try:
            result = subprocess.run(
                ["bash", script_path],
                capture_output=True,
                text=True,
                timeout=60
            )

            output = result.stdout

            # Parse Ergebnisse
            critical = len(re.findall(r'CRIT', output))
            high = len(re.findall(r'HIGH', output))
            medium = len(re.findall(r'MED', output))
            passed = len(re.findall(r'PASS', output))

            # Bestimme Status
            if critical > 0:
                status = "critical"
            elif high > 0:
                status = "warning"
            else:
                status = "secure"

            # Speichere Audit-Zeit
            with open("/a0/plugins/secureclaw/.last_audit", "w") as f:
                f.write(__import__('datetime').datetime.now().isoformat())

            return {
                "status": status,
                "summary": {
                    "critical": critical,
                    "high": high,
                    "medium": medium,
                    "passed": passed
                },
                "output": output,
                "return_code": result.returncode
            }

        except subprocess.TimeoutExpired:
            return Response({
                "status": "error",
                "message": "Audit timed out after 60 seconds"
            }, status=500)
        except Exception as e:
            return Response({
                "status": "error",
                "message": str(e)
            }, status=500)
