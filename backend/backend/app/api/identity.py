from fastapi import APIRouter, Depends, HTTPException, Header
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db.models import IdentityProfile, User
from app.core.security import decode_access_token


router = APIRouter(
    prefix="/identity",
    tags=["Identity Management"]
)


# Authentication dependency
def get_current_user(
    authorization: str = Header(default=None, alias="Authorization"),
    db: Session = Depends(get_db)
):

    if not authorization:
        raise HTTPException(
            status_code=401,
            detail="Authentication required"
        )

    try:
        scheme, token = authorization.split()

        if scheme.lower() != "bearer":
            raise ValueError()

    except ValueError:
        raise HTTPException(
            status_code=401,
            detail="Invalid authorization header"
        )

    payload = decode_access_token(token)

    if not payload or not payload.get("sub"):
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    try:
        user_id = int(payload["sub"])
    except (ValueError, TypeError):
        raise HTTPException(
            status_code=401,
            detail="Invalid token subject"
        )

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user or not user.is_active:
        raise HTTPException(
            status_code=401,
            detail="User account unavailable"
        )

    return user


# Identity profile input
class IdentityProfileCreate(BaseModel):
    phone_number: str | None = Field(default=None, max_length=30)
    country: str | None = Field(default=None, max_length=100)


# Create identity profile
@router.post("/profile")
def create_identity_profile(
    profile: IdentityProfileCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    existing = db.query(IdentityProfile).filter(
        IdentityProfile.user_id == current_user.id
    ).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Identity profile already exists"
        )

    new_profile = IdentityProfile(
        user_id=current_user.id,
        phone_number=profile.phone_number,
        country=profile.country
    )

    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)

    return {
        "message": "Identity profile created successfully",
        "id": new_profile.id,
        "phone_number": new_profile.phone_number,
        "country": new_profile.country,
        "verification_status": new_profile.verification_status
    }


# Retrieve identity profile
@router.get("/profile")
def get_identity_profile(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    profile = db.query(IdentityProfile).filter(
        IdentityProfile.user_id == current_user.id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Identity profile not found"
        )

    return {
        "id": profile.id,
        "phone_number": profile.phone_number,
        "country": profile.country,
        "verification_status": profile.verification_status,
        "created_at": profile.created_at
    }