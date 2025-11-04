"""Simple LLM client wrapper (pluggable). For demo we support OpenAI if API key provided.
The client exposes an async method `generate(prompt)` returning text.
"""
import os, asyncio

OPENAI_KEY = os.getenv('OPENAI_API_KEY')

class OpenAIClient:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or OPENAI_KEY
        try:
            import openai
            self._openai = openai
        except Exception:
            self._openai = None

    async def generate(self, prompt: str) -> str:
        if not self._openai or not self.api_key:
            raise RuntimeError('OpenAI client not configured')
        loop = asyncio.get_event_loop()
        def _call():
            resp = self._openai.ChatCompletion.create(
                model='gpt-4o-mini',
                messages=[{'role': 'user', 'content': prompt}],
                max_tokens=300
            )
            return resp['choices'][0]['message']['content']
        return await loop.run_in_executor(None, _call)
