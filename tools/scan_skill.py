from python.helpers.tool import Tool
import subprocess

class ScanSkillTool(Tool):
    """
    Scannt einen Skill auf verdächtige Muster und Malware.

    Usage:
    ```json
    {
        "tool_name": "scan_skill",
        "tool_args": {
            "path": "/a0/skills/myskill"
        }
    }
    ```

    Args:
    - path: Pfad zum Skill-Verzeichnis (default: /a0/skills)

    Returns:
    - status: clean|suspicious
    - target: Gescannter Pfad
    - output: Scan-Ergebnisse
    """

    async def execute(self, **kwargs):
        path = kwargs.get('path', '/a0/skills')
        script_path = "/a0/plugins/secureclaw/scripts/scan-skills.sh"

        # Sicherheitsprüfung
        if not path.startswith('/a0'):
            return {
                "status": "error",
                "message": "Target must be within /a0 directory"
            }

        result = subprocess.run(
            ["bash", script_path, path],
            capture_output=True,
            text=True
        )

        return {
            "target": path,
            "status": "clean" if result.returncode == 0 else "suspicious",
            "suspicious": result.returncode != 0,
            "output": result.stdout
        }
