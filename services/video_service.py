from moviepy.editor import *
from config import VIDEO_DURATION

def create_video(image_path, audio_files, output_path):

    image_clip = ImageClip(image_path).set_duration(VIDEO_DURATION)

    audios = [AudioFileClip(a) for a in audio_files]
    final_audio = concatenate_audioclips(audios)

    final_video = image_clip.set_audio(final_audio)

    final_video.write_videofile(output_path, fps=24)