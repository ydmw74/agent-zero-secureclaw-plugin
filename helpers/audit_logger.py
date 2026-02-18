"""
Audit logger for SecureClaw
"""
import json
import os
import time
from datetime import datetime

class AuditLogger:
    """Log security-relevant actions"""
    
    def __init__(self, log_file=None):
        """Initialize with optional log file path"""
        if log_file is None:
            log_dir = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'logs')
            os.makedirs(log_dir, exist_ok=True)
            log_file = os.path.join(log_dir, 'secureclaw-audit.log')
        self.log_file = log_file
    
    def log_action(self, action):
        """Log an action to the audit log"""
        entry = {
            'timestamp': datetime.now().isoformat(),
            'unix_time': time.time(),
            **action
        }
        
        try:
            with open(self.log_file, 'a') as f:
                f.write(json.dumps(entry) + '\n')
        except Exception:
            pass
    
    def get_recent_logs(self, hours=24):
        """Get logs from the last N hours"""
        logs = []
        cutoff = time.time() - (hours * 3600)
        
        try:
            with open(self.log_file, 'r') as f:
                for line in f:
                    try:
                        entry = json.loads(line.strip())
                        if entry.get('unix_time', 0) > cutoff:
                            logs.append(entry)
                    except json.JSONDecodeError:
                        continue
        except FileNotFoundError:
            pass
        
        return logs
