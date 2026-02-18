"""
Security rule injection extension - injects security rules into prompts
"""
from python.helpers.extension import Extension

class RuleInjectionExtension(Extension):
    async def execute(self, **kwargs):
        """Inject security rules into prompts after message loop"""
        agent = kwargs.get('agent')
        if not agent:
            return
        
        try:
            from plugins.secureclaw.helpers.config_loader import ConfigLoader
            
            # Load security rules
            loader = ConfigLoader()
            rules = loader.load_config('injection-patterns')
            
            # Inject rules into system prompt if available
            if hasattr(agent, 'system_prompt'):
                security_rules = "\n\n".join([
                    f"- {rule.get('description', '')}"
                    for rule in rules.get('patterns', [])
                    if rule.get('severity') in ['CRITICAL', 'HIGH']
                ])
                
                if security_rules and 'SECURITY RULES' not in agent.system_prompt:
                    agent.system_prompt += f"\n\n## SECURITY RULES\n{security_rules}"
                    
        except Exception as e:
            # Silent fail
            pass
