import configparser
import os


class ConfigReader:
    def __init__(self):
        self.config = configparser.ConfigParser()
        config_path = os.path.join(os.path.dirname(__file__), '..', 'config', 'config.ini')
        self.config.read(config_path)
    
    def get(self, key, default=None):
        try:
            return self.config.get('DEFAULT', key)
        except:
            return default
