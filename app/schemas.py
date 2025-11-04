from typing import List, Literal
from pydantic import BaseModel

class Message(BaseModel):
    role: Literal['user', 'system', 'assistant']
    content: str

class ChatRequest(BaseModel):
    user_id: str
    messages: List[Message]
    mode: Literal['predictable', 'flexible'] = 'flexible'

class ChatResponse(BaseModel):
    reply: str
    audit: dict
