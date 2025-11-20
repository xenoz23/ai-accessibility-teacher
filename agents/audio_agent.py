from gtts import gTTS
import os

class AudioAgent:
    def __init__(self, memory):
        self.memory = memory

    def speak(self, text, filename="output.mp3"):
        # Force audio to save inside your repo
        base_dir = r"C:\Users\naray\OneDrive\Desktop\agentic ai\ai-accessibility-teacher"
        audio_folder = os.path.join(base_dir, "audio")

        # Create folder if missing
        os.makedirs(audio_folder, exist_ok=True)

        output_path = os.path.join(audio_folder, filename)

        # voice speed
        slow = True if self.memory.get("voice_speed") == "slow" else False

        print("[AudioAgent] Generating audio file:", output_path)

        # generate audio
        safe_text = text[:2800]
        tts = gTTS(text=safe_text, lang="en", slow=slow)
        tts.save(output_path)

        print(f"✓ Audio saved at: {output_path}")
        return output_path
