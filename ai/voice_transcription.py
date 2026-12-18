import whisper

def transcribe_audio_file(file_path, model_size="base"):
    """
    Transcribes an audio file (wav, mp3, m4a, etc.) using OpenAI's Whisper.
    """
    model = whisper.load_model(model_size)
    result = model.transcribe(file_path)
    return result["text"].strip()

