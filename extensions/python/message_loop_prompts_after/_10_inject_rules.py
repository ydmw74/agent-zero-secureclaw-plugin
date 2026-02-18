from python.helpers.extension import Extension
import os

class InjectRulesExtension(Extension):
    """
    Injiziert Sicherheitsregeln aus SKILL.md in die System-Prompts.
    """

    async def execute(self, **kwargs):
        prompts = kwargs.get('prompts', [])

        # Lade SKILL.md
        skill_path = "/a0/plugins/secureclaw/SKILL.md"
        if os.path.exists(skill_path):
            with open(skill_path, 'r') as f:
                security_rules = f.read()

            # Füge Sicherheitsregeln als ersten System-Prompt hinzu
            security_prompt = {
                "role": "system",
                "content": f"""SECURITY RULES (always follow these 15 rules):

{security_rules}

---

Proceed with the task below, always following the security rules above."""
            }

            # Füge am Anfang ein
            prompts.insert(0, security_prompt)

        return {"prompts": prompts}
