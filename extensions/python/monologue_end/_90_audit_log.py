"""
Audit logging extension - logs all agent actions
"""
from python.helpers.extension import Extension
import time

class AuditLogExtension(Extension):
    async def execute(self, **kwargs):
        """Log agent actions after monologue"""
        agent = kwargs.get('agent')
        if not agent:
            return
        
        # Log the action
        try:
            from plugins.secureclaw.helpers.audit_logger import AuditLogger
            logger = AuditLogger()
            
            action = {
                'timestamp': time.time(),
                'agent': agent.__class__.__name__,
                'action': 'monologue_end',
                'context': str(kwargs.get('context', {}))[:200]
            }
            
            logger.log_action(action)
        except Exception as e:
            # Silent fail - don't break agent operation
            pass
