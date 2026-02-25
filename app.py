import json
from services.llm_service import get_translation
from services.image_service import create_background
from services.tts_service import generate_audio
from services.video_service import create_video
from services.instagram_service import upload_video

def run_pipeline():

    with open("data/gita.json", "r", encoding="utf-8") as f:
        verses = json.load(f)

    for verse in verses:

        sloka = verse["sanskrit"]
        chapter = verse["chapter"]
        number = verse["verse"]
        print("SLOKA:", sloka)
        # print(f"Processing Chapter {chapter} Verse {number}")

        # 1️⃣ LLM
        meaning = get_translation(sloka)

        # 2️⃣ Image
        image_path = f"output/images/{chapter}_{number}.png"
        create_background(sloka, meaning, chapter, number, image_path)

        # 3️⃣ Audio
        sloka_audio = f"output/audio/{chapter}_{number}_sloka.mp3"
        meaning_audio = f"output/audio/{chapter}_{number}_meaning.mp3"

        generate_audio(sloka, sloka_audio)
        generate_audio(meaning, meaning_audio)

        # 4️⃣ Video
        video_path = f"output/videos/{chapter}_{number}.mp4"

        create_video(
            image_path,
            [sloka_audio, meaning_audio],
            video_path
        )

        # 5️⃣ Upload
        caption = f"Bhagavad Gita Chapter {chapter} Verse {number} 🙏 #gita #bhagavadgita"

        upload_video(video_path, caption)

        break   # remove this to process all 700

if __name__ == "__main__":
    run_pipeline()