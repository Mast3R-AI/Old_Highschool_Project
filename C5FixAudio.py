from moviepy.editor import AudioFileClip

class FixAudio:
    def __init__(self):
        audio_clip = AudioFileClip('content/audio.mp3')
        audio_clip.write_audiofile('content/output.mp3')