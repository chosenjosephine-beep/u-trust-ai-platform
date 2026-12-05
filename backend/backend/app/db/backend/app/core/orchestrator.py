
from datetime import datetime, timezone
from uuid import uuid4
from typing import Callable, Any


class AgentStatus:
    SUCCESS = "success"
    FAILED = "failed"
    NOT_FOUND = "not_found"


class AgentOrchestrator:

    def __init__(self):
        self.agents = {}

    def register_agent(
        self,
        name: str,
        handler: Callable[..., Any]
    ):
        if not name or not callable(handler):
            raise ValueError("Valid agent name and handler required")

        if name in self.agents:
            raise ValueError("Agent already registered")

        self.agents[name] = handler

    def list_agents(self):
        return list(self.agents.keys())

    def execute(
        self,
        agent_name: str,
        payload: dict
    ):

        execution_id = str(uuid4())
        timestamp = datetime.now(
            timezone.utc
        ).isoformat()

        if agent_name not in self.agents:
            return {
                "execution_id": execution_id,
                "status": AgentStatus.NOT_FOUND,
                "agent": agent_name,
                "result": None,
                "timestamp": timestamp
            }

        if not isinstance(payload, dict):
            raise ValueError("Payload must be a dictionary")

        try:
            handler = self.agents[agent_name]
            result = handler(**payload)

            return {
                "execution_id": execution_id,
                "status": AgentStatus.SUCCESS,
                "agent": agent_name,
                "result": result,
                "timestamp": timestamp
            }

        except Exception as error:
            return {
                "execution_id": execution_id,
                "status": AgentStatus.FAILED,
                "agent": agent_name,
                "result": None,
                "error": str(error),
                "timestamp": timestamp
            }
