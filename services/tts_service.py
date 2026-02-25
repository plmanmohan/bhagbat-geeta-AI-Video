from gtts import gTTS

def generate_audio(text, filename, lang="hi"):
    tts = gTTS(text=text, lang=lang)
    tts.save(filename)