
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from enum import Enum
from uuid import uuid4


class VerificationStatus(str, Enum):
    VERIFIED = "verified"
    PARTIALLY_VERIFIED = "partially_verified"
    UNVERIFIED = "unverified"
    CONFLICTING = "conflicting"


@dataclass
class VerificationResult:
    verification_id: str
    identity_id: str
    status: str
    verified_evidence: list
    missing_evidence: list
    conflicting_evidence: list
    explanation: str
    created_at: str

    def to_dict(self):
        return asdict(self)


class VerificationEngine:

    ACCEPTED_CLASSES = {
        "verified",
        "cross_validated"
    }

    def verify(
        self,
        identity: dict,
        evidence_records: list,
        required_evidence_types: list
    ) -> VerificationResult:

        identity_id = identity.get("id")

        if not identity_id:
            raise ValueError("Identity ID is required")

        evidence_ids = set(identity.get("evidence_ids", []))

        relevant_evidence = [
            item for item in evidence_records
            if item.get("id") in evidence_ids
        ]

        verified = []
        missing = []
        conflicting = []

        for evidence_type in required_evidence_types:

            matching = [
                item for item in relevant_evidence
                if item.get("evidence_type") == evidence_type
            ]

            valid = [
                item for item in matching
                if item.get("classification")
                in self.ACCEPTED_CLASSES
            ]

            conflicts = [
                item for item in matching
                if item.get("classification") == "conflicting"
            ]

            if conflicts:
                conflicting.append(evidence_type)

            elif valid:
                verified.append(evidence_type)

            else:
                missing.append(evidence_type)

        if conflicting:
            status = VerificationStatus.CONFLICTING

        elif not missing:
            status = VerificationStatus.VERIFIED

        elif verified:
            status = VerificationStatus.PARTIALLY_VERIFIED

        else:
            status = VerificationStatus.UNVERIFIED

        explanation = (
            "Verification requirements satisfied."
            if status == VerificationStatus.VERIFIED
            else "Some verification requirements remain unresolved."
        )

        return VerificationResult(
            verification_id=str(uuid4()),
            identity_id=identity_id,
            status=status.value,
            verified_evidence=verified,
            missing_evidence=missing,
            conflicting_evidence=conflicting,
            explanation=explanation,
            created_at=datetime.now(
                timezone.utc
            ).isoformat()
        )
