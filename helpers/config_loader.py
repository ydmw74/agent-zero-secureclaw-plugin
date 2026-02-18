"""
Configuration loader for SecureClaw
"""
import json
import os

class ConfigLoader:
    """Load JSON configuration files"""
    
    def __init__(self, config_dir=None):
        """Initialize with optional config directory"""
        if config_dir is None:
            config_dir = os.path.join(os.path.dirname(__file__), '..', 'configs')
        self.config_dir = config_dir
    
    def load_config(self, name):
        """Load a JSON config file by name"""
        config_path = os.path.join(self.config_dir, f"{name}.json")
        try:
            with open(config_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return {}
        except json.JSONDecodeError:
            return {}
    
    def load_all_configs(self):
        """Load all config files"""
        configs = {}
        try:
            for filename in os.listdir(self.config_dir):
                if filename.endswith('.json'):
                    name = filename[:-5]
                    configs[name] = self.load_config(name)
        except FileNotFoundError:
            pass
        return configs
