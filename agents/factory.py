"""Factory to create agent instances, encapsulating wiring and DI for tests & deployment."""
import os
from .compliant_agent import CompliantAgent
from .llm_client import OpenAIClient

def create_default_agent():
    key = os.getenv('OPENAI_API_KEY')
    if key:
        client = OpenAIClient(api_key=key)
    else:
        client = None
    return CompliantAgent(llm_client=client)
