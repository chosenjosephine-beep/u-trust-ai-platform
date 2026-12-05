from uuid import UUID

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from backend.models.schemas import Device

router = APIRouter(prefix="/devices", tags=["Devices"])

# Temporary storage for development.
# This will later be replaced by PostgreSQL.
devices: dict[UUID, Device] = {}


@router.post("/", response_model=Device)
def register_device(device: Device):
    if device.id in devices:
        raise HTTPException(
            status_code=409,
            detail="Device already registered"
        )

    devices[device.id] = device
    return device


@router.get("/", response_model=list[Device])
def list_devices():
    return list(devices.values())


@router.get("/{device_id}", response_model=Device)
def get_device(device_id: UUID):
    device = devices.get(device_id)

    if device is None:
        raise HTTPException(
            status_code=404,
            detail="Device not found"
        )

    return device
