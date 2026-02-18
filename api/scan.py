from python.helpers.api import ApiHandler, Request, Response
import subprocess
import os

class ScanHandler(ApiHandler):
    """
    Scannt Skills oder Dateien auf verdächtige Muster.
    POST /api/plugins/secureclaw/scan
    Body: {"target": "/path/to/skill"}
    """

    async def process(self, input: dict, request: Request) -> dict | Response:
        target = input.get('target', '/a0/skills')
        script_path = "/a0/plugins/secureclaw/scripts/scan-skills.sh"

        if not os.path.exists(script_path):
            return Response({
                "status": "error",
                "message": "Scan script not found"
            }, status=500)

        # Sicherheitsprüfung: Ziel muss unter /a0 liegen
        if not target.startswith('/a0'):
            return Response({
                "status": "error",
                "message": "Target must be within /a0 directory"
            }, status=403)

        try:
            result = subprocess.run(
                ["bash", script_path, target],
                capture_output=True,
                text=True,
                timeout=120
            )

            return {
                "status": "clean" if result.returncode == 0 else "suspicious",
                "target": target,
                "output": result.stdout,
                "errors": result.stderr if result.stderr else None
            }

        except Exception as e:
            return Response({
                "status": "error",
                "message": str(e)
            }, status=500)
