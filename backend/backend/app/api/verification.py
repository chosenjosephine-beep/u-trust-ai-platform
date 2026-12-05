from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db.models import VerificationRecord, User
from app.api.identity import get_current_user


router = APIRouter(
    prefix="/verification",
    tags=["Identity Verification"]
)


class VerificationRequest(BaseModel):
    verification_type: str = Field(
        min_length=2,
        max_length=100
    )

    reference: str | None = Field(
        default=None,
        max_length=255
    )


@router.post("/request")
def create_verification_request(
    data: VerificationRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    record = VerificationRecord(
        user_id=current_user.id,
        verification_type=data.verification_type,
        reference=data.reference,
        status="pending"
    )

    db.add(record)
    db.commit()
    db.refresh(record)

    return {
        "message": "Verification request submitted successfully",
        "id": record.id,
        "verification_type": record.verification_type,
        "status": record.status,
        "reference": record.reference
    }


@router.get("/requests")
def get_verification_requests(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    records = db.query(VerificationRecord).filter(
        VerificationRecord.user_id == current_user.id
    ).order_by(
        VerificationRecord.created_at.desc()
    ).all()

    return [
        {
            "id": record.id,
            "verification_type": record.verification_type,
            "status": record.status,
            "reference": record.reference,
            "created_at": record.created_at
        }
        for record in records
    ]