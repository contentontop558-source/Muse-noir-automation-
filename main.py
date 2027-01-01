
import asyncio
from pathlib import Path
import edge_tts

BASE_DIR = Path(__file__).parent

SCRIPT_FILE = BASE_DIR / "scripts" / "story.txt"
AUDIO_DIR = BASE_DIR / "audio"

VOICE = "en-US-GuyNeural"

async def generate_voice():
    AUDIO_DIR.mkdir(exist_ok=True)

    if not SCRIPT_FILE.exists():
        print("Story file not found!")
        print("Add your story at scripts/story.txt")
        return

    text = SCRIPT_FILE.read_text(encoding="utf-8").strip()

    if not text:
        print("Story file is empty!")
        return

    output = AUDIO_DIR / "narration.mp3"

    print("Generating Muse Noir narration...")

    communicate = edge_tts.Communicate(
        text,
        VOICE
    )

    await communicate.save(str(output))

    print(f"Voice generated: {output}")

if __name__ == "__main__":
    asyncio.run(generate_voice())
    
