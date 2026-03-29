import boto3, json
from typing import Optional
import logging
logger = logging.getLogger(__name__)
class LLMService:
    def __init__(self, region: str, model_id: str):
        self.client = boto3.client("bedrock-runtime", region_name=region)
        self.model_id = model_id
    async def generate_newscast(self, news_items: list[dict]) -> str:
        try:
            news_text = "\n".join([f"- {item.get('title', '')}: {item.get('description', '')}" 
                 for item in news_items[:3]])
            system_prompt = "You are an enthusiastic radio jockey. Deliver news in an engaging, conversational tone. Keep it approximately 1 minute (120-150 words). Use personality and light humor. Transition smoothly. Do NOT use markdown or special formatting."
            prompt = f"Create a 1-minute news segment:\n\n{news_text}\n\nDeliver as a natural radio broadcast."
            response = self.client.invoke_model(modelId=self.model_id, contentType="application/json",
                accept="application/json", body=self._format_request_body(system_prompt, prompt))
            result = response["body"].read().decode("utf-8")
            parsed = json.loads(result)
            if "generation" in parsed:
                return parsed["generation"]
            elif "content" in parsed:
                return parsed["content"][0]["text"]
            else:
                return str(parsed)
        except Exception as e:
            logger.error(f"Error generating newscast: {e}")
            raise
    async def generate_announcement(self, current_song: str, artist: str,
                                    previous_song: Optional[str] = None,
                                    previous_artist: Optional[str] = None) -> str:
        try:
            system_prompt = "You are a radio DJ. Create a brief, engaging announcement. Keep it 20-30 seconds (30-50 words). No markdown or special formatting."
            prev_mention = f"We just heard '{previous_song}' by {previous_artist}. " if previous_song else ""
            prompt = f"{prev_mention}Now we're about to play '{current_song}' by {artist}. Create an engaging DJ introduction."
            response = self.client.invoke_model(modelId=self.model_id, contentType="application/json",
                accept="application/json", body=self._format_request_body(system_prompt, prompt))
            result = response["body"].read().decode("utf-8")
            parsed = json.loads(result)
            if "generation" in parsed:
                return parsed["generation"]
            elif "content" in parsed:
                return parsed["content"][0]["text"]
            else:
                return str(parsed)
        except Exception as e:
            logger.error(f"Error generating announcement: {e}")
            raise
    def _format_request_body(self, system_prompt: str, user_prompt: str) -> str:
        formatted_prompt = f"<s>[INST] <<SYS>>\n{system_prompt}\n<</SYS>>\n\n{user_prompt} [/INST]"
        return json.dumps({"prompt": formatted_prompt, "max_gen_len": 512, "temperature": 0.7, "top_p": 0.9})
