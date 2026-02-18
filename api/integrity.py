from python.helpers.api import ApiHandler, Request, Response
import subprocess
import os

class IntegrityHandler(ApiHandler):
    """
    Prüft die Integrität kognitiver Dateien.
    POST /api/plugins/secureclaw/integrity
    Body: {"rebaseline": false}
    """

    async def process(self, input: dict, request: Request) -> dict | Response:
        rebaseline = input.get('rebaseline', False)
        script_path = "/a0/plugins/secureclaw/scripts/check-integrity.sh"

        if not os.path.exists(script_path):
            return Response({
                "status": "error",
                "message": "Integrity check script not found"
            }, status=500)

        try:
            cmd = ["bash", script_path]
            if rebaseline:
                cmd.append("--rebaseline")

            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=30
            )

            return {
                "status": "ok" if result.returncode == 0 else "tampered",
                "tampered": result.returncode == 2,
                "output": result.stdout,
                "rebaseline": rebaseline
            }

        except Exception as e:
            return Response({
                "status": "error",
                "message": str(e)
            }, status=500)
