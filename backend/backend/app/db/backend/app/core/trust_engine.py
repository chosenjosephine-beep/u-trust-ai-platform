
from datetime import datetime, timezone
from uuid import uuid4


class TrustIntelligenceEngine:

    EVIDENCE_WEIGHTS = {
        "verified": 1.0,
        "cross_validated": 0.9,
        "documented": 0.7,
        "device_reported": 0.5,
        "inferred": 0.3,
        "unknown": 0.0,
        "conflicting": 0.0
    }

    def assess(self, identity: dict, evidence_records: list):

        if not identity.get("id"):
            raise ValueError("Identity ID is required")

        identity_evidence_ids = set(
            identity.get("evidence_ids", [])
        )

        evidence = [
            item for item in evidence_records
            if item.get("id") in identity_evidence_ids
        ]

        if not evidence:
            score = 0.0
            conflicts = 0
            average_quality = 0.0
        else:
            weights = [
                self.EVIDENCE_WEIGHTS.get(
                    item.get("classification", "unknown"),
                    0.0
                )
                for item in evidence
            ]

            average_quality = sum(weights) / len(weights)

            conflicts = sum(
                1 for item in evidence
                if item.get("classification") == "conflicting"
            )

            conflict_ratio = conflicts / len(evidence)

            score = round(
                average_quality * (1 - conflict_ratio) * 100,
                2
            )

        if conflicts:
            level = "CONFLICTING_EVIDENCE"
        elif score >= 80:
            level = "HIGH_EVIDENCE_QUALITY"
        elif score >= 50:
            level = "MODERATE_EVIDENCE_QUALITY"
        elif score > 0:
            level = "LOW_EVIDENCE_QUALITY"
        else:
            level = "INSUFFICIENT_EVIDENCE"

        return {
            "assessment_id": str(uuid4()),
            "identity_id": identity["id"],
            "evidence_count": len(evidence),
            "conflict_count": conflicts,
            "evidence_quality_score": score,
            "assessment_level": level,
            "is_identity_proof": False,
            "explanation": (
                "This score measures evidence quality only. "
                "It does not establish identity or guarantee trust."
            ),
            "assessed_at": datetime.now(
                timezone.utc
            ).isoformat()
        }
