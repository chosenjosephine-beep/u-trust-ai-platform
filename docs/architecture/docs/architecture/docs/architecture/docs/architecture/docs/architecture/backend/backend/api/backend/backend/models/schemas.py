from datetime import datetime, timezone
from enum import Enum
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class EvidenceStatus(str, Enum):
    INDEPENDENTLY_VERIFIED = "independently_verified"
    CROSS_VALIDATED = "cross_validated"
    DEVICE_REPORTED = "device_reported"
    DOCUMENTED = "documented"
    INFERRED = "inferred"
    UNKNOWN = "unknown"
    CONFLICTING = "conflicting"


class Device(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    manufacturer: str
    model: str
    serial_number: Optional[str] = None
    imei: Optional[str] = None
    operating_system: Optional[str] = None
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class Component(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    device_id: UUID
    component_name: str
    condition: Optional[str] = None
    notes: Optional[str] = None


class Evidence(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    device_id: UUID
    evidence_type: str
    source: str
    status: EvidenceStatus
    description: str
    recorded_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class Assessment(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    device_id: UUID
    assessment_type: str
    findings: list[str] = Field(default_factory=list)
    evidence_ids: list[UUID] = Field(default_factory=list)
    confidence_score: Optional[float] = Field(
        default=None, ge=0, le=1
    )
    assessed_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class DeviceEvent(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    device_id: UUID
    event_type: str
    description: str
    recorded_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
