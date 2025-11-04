import pytest
from agents.compliant_agent import CompliantAgent

@pytest.mark.asyncio
async def test_predictable_mode():
    agent = CompliantAgent()
    reply, audit = await agent.handle_chat('alice-1', [{'role':'user','content':'Hello'}], mode='predictable')
    assert 'deterministic reply' in reply.lower()
    assert isinstance(audit, dict)

@pytest.mark.asyncio
async def test_flexible_mock():
    agent = CompliantAgent()
    reply, audit = await agent.handle_chat('bob-2', [{'role':'user','content':'Give me a summary'}], mode='flexible')
    assert '(mock-llm)' in reply
    assert audit['llm_used'] is False
