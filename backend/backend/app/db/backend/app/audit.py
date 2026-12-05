
import json
import logging
from datetime import datetime, timezone
from uuid import uuid4
from typing import Optional


logger = logging.getLogger("utr ust.audit")


class AuditEngine:

    SENSITIVE_FIELDS = {
        "password",
        "token",
        "access_token",
        "secret",
        "secret_key"
    }

    def record_event(
        self,
        actor_id: Optional[str],
        action: str,
        resource_type: str,
        resource_id: Optional[str] = None,
        outcome: str = "success",
        request_id: Optional[str] = None
    ) -> dict:

        if not action or not resource_type:
            raise ValueError(
                "Action and resource type are required"
            )

        if outcome not in {"success", "failure", "denied"}:
            raise ValueError("Invalid audit outcome")

        event = {
            "event_id": str(uuid4()),
            "actor_id": actor_id,
            "action": action,
            "resource_type": resource_type,
            "resource_id": resource_id,
            "outcome": outcome,
            "request_id": request_id,
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat()
        }

        logger.info(json.dumps(event))

        return event
