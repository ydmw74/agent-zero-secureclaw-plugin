from python.helpers.api import ApiHandler, Request, Response
import subprocess
import os

class HardenHandler(ApiHandler):
    """
    Führt Quick-Hardening durch.
    POST /api/plugins/secureclaw/harden
    """

    async def process(self, input: dict, request: Request) -> dict | Response:
        script_path = "/a0/plugins/secureclaw/scripts/quick-harden.sh"

        if not os.path.exists(script_path):
            return Response({
                "status": "error",
                "message": "Harden script not found"
            }, status=500)

        try:
            result = subprocess.run(
                ["bash", script_path],
                capture_output=True,
                text=True,
                timeout=60
            )

            return {
                "status": "success" if result.returncode == 0 else "partial",
                "output": result.stdout,
                "errors": result.stderr if result.stderr else None,
                "backup_created": ".backups" in result.stdout
            }

        except Exception as e:
            return Response({
                "status": "error",
                "message": str(e)
            }, status=500)
