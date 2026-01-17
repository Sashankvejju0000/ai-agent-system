from pydantic import BaseModel
from typing import Any, Dict

class AgentRequest(BaseModel):
    goal: str

class AgentResponse(BaseModel):
    status: str
    attempts: int
    result: Dict[str, Any]
