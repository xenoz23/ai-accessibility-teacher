class MemoryAgent:
    def __init__(self):
        self.preferences = {
            "voice_speed": "normal",
            "voice_style": "friendly",
        }

    def set(self, key, value):
        self.preferences[key] = value

    def get(self, key):
        return self.preferences.get(key)
