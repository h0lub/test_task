"""FastAPI application entrypoint.

Exposes:
- POST /chat : chat with a compliant agent
- GET  /health : basic healthcheck
"""
from fastapi import FastAPI, Request, HTTPException
import logging
from .schemas import ChatRequest, ChatResponse
from agents.factory import create_default_agent
from .middleware import request_id_middleware

logger = logging.getLogger('app')
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')

app = FastAPI(title='Compliant Chat Framework', version='0.1.0')
app.middleware('http')(request_id_middleware)

# Create default agent instance (in a real app you'd use DI)
agent = create_default_agent()

@app.get('/health')
async def health():
    return {'status': 'ok', 'version': '0.1.0'}

@app.post('/chat', response_model=ChatResponse)
async def chat(payload: ChatRequest, request: Request):
    """
    Chat endpoint.
    mode: 'predictable' | 'flexible'
    """
    if not payload.messages:
        raise HTTPException(status_code=400, detail='No messages provided')
    try:
        response, audit = await agent.handle_chat(payload.user_id, payload.messages, mode=payload.mode)
        return ChatResponse(reply=response, audit=audit)
    except Exception as exc:
        logger.exception('Error in chat handler')
        raise HTTPException(status_code=500, detail=str(exc))
