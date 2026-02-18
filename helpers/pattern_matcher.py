import re
from .config_loader import ConfigLoader

class PatternMatcher:
    """
    Prüft Text auf verdächtige Patterns.
    Zentrale Pattern-Matching-Logik für Injection-Erkennung.
    """

    @staticmethod
    def check_injection(text):
        """
        Prüft Text auf Prompt-Injection-Patterns.

        Returns:
            list: Liste gefundener Matches mit Kategorie und Pattern
        """
        patterns = ConfigLoader.get_injection_patterns()
        matches = []

        for category, pattern_list in patterns.get('patterns', {}).items():
            for pattern in pattern_list:
                try:
                    if re.search(pattern, text, re.IGNORECASE):
                        matches.append({
                            'category': category,
                            'pattern': pattern
                        })
                except re.error:
                    # Ungültiges Regex-Pattern überspringen
                    continue

        return matches

    @staticmethod
    def check_privacy(text):
        """
        Prüft Text auf PII (Personally Identifiable Information).

        Returns:
            list: Liste gefundener Privacy-Verstöße
        """
        rules = ConfigLoader.get_privacy_rules()
        violations = []

        for rule in rules.get('rules', []):
            try:
                if re.search(rule['regex'], text, re.IGNORECASE):
                    violations.append(rule)
            except re.error:
                continue

        return violations

    @staticmethod
    def check_dangerous_command(command):
        """
        Prüft einen Befehl auf gefährliche Patterns.

        Returns:
            dict: Gefunden gefährliches Pattern oder None
        """
        categories = ConfigLoader.get_dangerous_commands()

        for category, data in categories.get('categories', {}).items():
            for pattern in data.get('patterns', []):
                try:
                    if re.search(pattern, command, re.IGNORECASE):
                        return {
                            'category': category,
                            'severity': data.get('severity', 'medium'),
                            'action': data.get('action', 'warn'),
                            'pattern': pattern
                        }
                except re.error:
                    continue

        return None
