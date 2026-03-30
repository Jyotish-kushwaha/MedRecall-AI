from fastapi import Depends, HTTPException

# already present
from core.security import get_current_user


def require_doctor(user = Depends(get_current_user)):
    if user.role != "doctor":
        raise HTTPException(status_code=403, detail="Only doctors allowed")
    return user


def require_patient(user = Depends(get_current_user)):
    if user.role != "patient":
        raise HTTPException(status_code=403, detail="Only patients allowed")
    return user