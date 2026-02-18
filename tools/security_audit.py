from python.helpers.tool import Tool
import subprocess

class SecurityAuditTool(Tool):
    """
    Führt einen umfassenden Sicherheits-Audit durch.

    Usage:
    ```json
    {
        "tool_name": "security_audit",
        "tool_args": {}
    }
    ```

    Returns:
    - status: secure|warning|critical
    - summary: Zusammenfassung der Ergebnisse
    - output: Vollständige Audit-Ausgabe
    """

    async def execute(self, **kwargs):
        script_path = "/a0/plugins/secureclaw/scripts/quick-audit.sh"

        result = subprocess.run(
            ["bash", script_path],
            capture_output=True,
            text=True
        )

        # Parse Ergebnisse
        output = result.stdout
        critical = output.count("CRIT")
        high = output.count("HIGH")
        medium = output.count("MED")
        passed = output.count("PASS")

        if critical > 0:
            status = "critical"
        elif high > 0:
            status = "warning"
        else:
            status = "secure"

        return {
            "status": status,
            "summary": {
                "critical": critical,
                "high": high,
                "medium": medium,
                "passed": passed
            },
            "output": output[:2000] + "..." if len(output) > 2000 else output,
            "full_output_truncated": len(output) > 2000
        }
