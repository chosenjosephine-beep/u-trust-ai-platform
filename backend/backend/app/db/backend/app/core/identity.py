
from datetime import datetime, timezone
from uuid import uuid4
from enum import Enum


class IdentityStatus(str, Enum):
    PENDING = "pending"
    ACTIVE = "active"
    SUSPENDED = "suspended"
    REVOKED = "revoked"


class IdentityRecord:

    def __init__(
        self,
        identity_type: str,
        display_name: str,
        owner_id: str = None
    ):
        self.id = str(uuid4())
        self.identity_type = identity_type
        self.display_name = display_name
        self.owner_id = owner_id
        self.status = IdentityStatus.PENDING
        self.evidence_ids = []
        self.created_at = datetime.now(
            timezone.utc
        ).isoformat()
        self.updated_at = self.created_at

    def add_evidence(self, evidence_id: str):
        if evidence_id not in self.evidence_ids:
            self.evidence_ids.append(evidence_id)
            self.updated_at = datetime.now(
                timezone.utc
            ).isoformat()

    def activate(self):
        self.status = IdentityStatus.ACTIVE
        self.updated_at = datetime.now(
            timezone.utc
        ).isoformat()

    def to_dict(self):
        return {
            "id": self.id,
            "identity_type": self.identity_type,
            "display_name": self.display_name,
            "owner_id": self.owner_id,
            "status": self.status.value,
            "evidence_ids": self.evidence_ids,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }
