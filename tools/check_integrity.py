from python.helpers.tool import Tool
import subprocess

class CheckIntegrityTool(Tool):
    """
    Prüft die Integrität kognitiver Dateien auf Manipulation.

    Usage:
    ```json
    {
        "tool_name": "check_integrity",
        "tool_args": {
            "rebaseline": false
        }
    }
    ```

    Args:
    - rebaseline: Erstellt neue Baselines (optional)

    Returns:
    - status: ok|tampered
    - tampering_detected: true/False
    - output: Prüfergebnisse
    """

    async def execute(self, **kwargs):
        rebaseline = kwargs.get('rebaseline', False)
        script_path = "/a0/plugins/secureclaw/scripts/check-integrity.sh"

        cmd = ["bash", script_path]
        if rebaseline:
            cmd.append("--rebaseline")

        result = subprocess.run(cmd, capture_output=True, text=True)

        return {
            "status": "ok" if result.returncode == 0 else "tampered",
            "tampering_detected": result.returncode == 2,
            "output": result.stdout,
            "rebaseline": rebaseline
        }
