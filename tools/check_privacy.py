from python.helpers.tool import Tool
import subprocess

class CheckPrivacyTool(Tool):
    """
    Prüft Text auf PII (Personally Identifiable Information) vor dem Posten.

    Usage:
    ```json
    {
        "tool_name": "check_privacy",
        "tool_args": {
            "text": "Text to check..."
        }
    }
    ```

    Args:
    - text: Zu prüfender Text

    Returns:
    - pii_found: true/False
    - violations: Liste gefundener Verstöße
    """

    async def execute(self, **kwargs):
        text = kwargs.get('text', '')
        script_path = "/a0/plugins/secureclaw/scripts/check-privacy.sh"

        result = subprocess.run(
            ["bash", script_path, text],
            capture_output=True,
            text=True
        )

        return {
            "pii_found": result.returncode != 0,
            "output": result.stdout,
            "safe_to_post": result.returncode == 0
        }
