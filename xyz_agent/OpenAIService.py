import asyncio
import os
from openai import AsyncOpenAI

class OpenAIService:
    def __init__(self):
        self.client = AsyncOpenAI(api_key="")

    async def ai_question(self, messages, model="gpt-4.1-nano", stream=False, json_mode=False):
        try:
            chat_completion = await self.client.chat.completions.create(
                messages=messages,
                model=model,
                stream=stream,
                response_format={"type": "json_object"} if json_mode else {"type": "text"}
            )

            if stream:
                return chat_completion
            else:
                return chat_completion
        except Exception as e:
            print("Error in OpenAI completion:", e)
            raise