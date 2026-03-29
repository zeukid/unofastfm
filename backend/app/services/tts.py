import boto3, logging
from typing import Optional
logger = logging.getLogger(__name__)
class TTSService:
    def __init__(self, region: str, voice_id: str = "Joanna", engine: str = "standard"):
        self.client = boto3.client("polly", region_name=region)
        self.voice_id = voice_id
        self.engine = engine
    async def synthesize_speech(self, text: str) -> Optional[bytes]:
        if not text or len(text.strip()) == 0:
            logger.warning("Empty text")
            return None
        try:
            response = self.client.synthesize_speech(Text=text, OutputFormat="mp3",
                VoiceId=self.voice_id, Engine=self.engine, TextType="text")
            return response["AudioStream"].read()
        except Exception as e:
            logger.error(f"Error synthesizing speech: {e}")
            return None
    async def synthesize_speech_streaming(self, text: str):
        if not text or len(text.strip()) == 0:
            logger.warning("Empty text")
            return
        try:
            response = self.client.synthesize_speech(Text=text, OutputFormat="mp3",
                VoiceId=self.voice_id, Engine=self.engine, TextType="text")
            audio_stream = response["AudioStream"]
            while True:
                chunk = audio_stream.read(1024)
                if not chunk: break
                yield chunk
        except Exception as e:
            logger.error(f"Error synthesizing speech: {e}")
