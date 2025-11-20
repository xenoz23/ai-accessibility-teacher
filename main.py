from agents.memory_agent import MemoryAgent
from agents.vision_agent import VisionAgent
from agents.simplification_agent import SimplificationAgent
from agents.audio_agent import AudioAgent
import textwrap
import os


def run_pipeline(pdf_path):
    if not os.path.exists(pdf_path):
        print("❌ ERROR: File not found:", pdf_path)
        return

    memory = MemoryAgent()
    memory.set("voice_speed", "normal")

    vision = VisionAgent()
    simplifier = SimplificationAgent()
    audio = AudioAgent(memory)

    # 1. extract
    extracted = vision.extract(pdf_path)

    # 2. simplify
    simplified_text, alt_text = simplifier.simplify(
        extracted["raw_text"],
        extracted["image_count"]
    )

    print("\n=== SIMPLIFIED TEXT PREVIEW ===")
    print(textwrap.shorten(simplified_text, 600))

    print("\nALT-TEXT:", alt_text)

    # 3. audio
    audio_file = audio.speak(simplified_text)
    print("\nAudio saved at:", audio_file)


if __name__ == "__main__":
    pdf_path = "samples/sample.pdf"  # change this if needed
    run_pipeline(pdf_path)
