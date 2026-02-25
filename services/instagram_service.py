from instagrapi import Client
from config import IG_USERNAME, IG_PASSWORD

def upload_video(video_path, caption):
    cl = Client()
    cl.login(IG_USERNAME, IG_PASSWORD)

    cl.video_upload(video_path, caption=caption)