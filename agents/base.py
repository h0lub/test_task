"""Agent base classes and interfaces."""
from typing import List, Tuple, Dict
from abc import ABC, abstractmethod

class Agent(ABC):
    """Abstract base for chat agents."""

    @abstractmethod
    async def handle_chat(self, user_id: str, messages: List[dict], mode: str = 'flexible') -> Tuple[str, Dict]:
        """Process chat messages and return (reply, audit_trail)."""
        raise NotImplementedError
