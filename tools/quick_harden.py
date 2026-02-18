from python.helpers.tool import Tool
import subprocess

class QuickHardenTool(Tool):
    """
    Führt Quick-Hardening durch (Berechtigungen, Backups, Baselines).

    Usage:
    ```json
    {
        "tool_name": "quick_harden",
        "tool_args": {}
    }
    ```

    Returns:
    - status: success|partial|error
    - backup_created: true/False
    - output: Hardening-Ausgabe
    """

    async def execute(self, **kwargs):
        script_path = "/a0/plugins/secureclaw/scripts/quick-harden.sh"

        result = subprocess.run(
            ["bash", script_path],
            capture_output=True,
            text=True
        )

        return {
            "status": "success" if result.returncode == 0 else "partial",
            "backup_created": ".backups" in result.stdout,
            "output": result.stdout
        }
