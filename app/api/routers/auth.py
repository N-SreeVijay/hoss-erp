from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.auth_utils import create_access_token, verify_password
from app.core.rbac import ALL_ROLES, FEATURE_ROLE_ACCESS, MODULE_ROLE_ACCESS, get_feature_catalog, normalize_role
from app.core.security import get_current_user_claims
from app.db.session import get_db
from app.models.audit_log import AuditLog
from app.models.auth_user import AuthUser
from app.models.user import User

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login")
def login(payload: dict, request: Request, db: Session = Depends(get_db)) -> dict:
    email = str(payload.get("email", "")).strip().lower()
    password = str(payload.get("password", ""))

    if not email or not password:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email and password are required")

    auth_user = db.scalar(select(AuthUser).where(AuthUser.email == email))
    if not auth_user or not auth_user.is_active or not verify_password(password, auth_user.password_hash):
        db.add(
            AuditLog(
                actor=email or "unknown",
                action="Failed login attempt",
                module="auth",
                risk="High",
                ip_address=request.client.host if request.client else "127.0.0.1",
            )
        )
        db.commit()
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    allowed_roles = {normalize_role(r) for r in auth_user.allowed_roles.split(",") if r.strip()}
    role = normalize_role(auth_user.primary_role)

    if role not in ALL_ROLES or role not in allowed_roles:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Role '{role}' is not allowed for this user")

    access_token = create_access_token(auth_user.id, auth_user.email, role)

    db.add(
        AuditLog(
            actor=auth_user.email,
            action=f"Login successful as {role}",
            module="auth",
            risk="Low",
            ip_address=request.client.host if request.client else "127.0.0.1",
        )
    )
    db.commit()

    staff_profile = db.scalar(select(User).where(User.email == email))
    display_name = auth_user.full_name
    if staff_profile and staff_profile.full_name:
        display_name = staff_profile.full_name

    return {
        "message": "Login successful",
        "email": auth_user.email,
        "full_name": display_name,
        "role": role,
        "token_type": "bearer",
        "access_token": access_token,
    }


@router.get("/me")
def me(claims: dict = Depends(get_current_user_claims), db: Session = Depends(get_db)) -> dict:
    email = str(claims.get("email", "")).lower()
    role = normalize_role(str(claims.get("role", "")))
    auth_user = db.scalar(select(AuthUser).where(AuthUser.email == email))

    if not auth_user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")

    return {
        "email": auth_user.email,
        "full_name": auth_user.full_name,
        "role": role,
    }


@router.get("/permissions")
def permissions() -> dict:
    return {
        "roles": sorted(ALL_ROLES),
        "module_access": {key: sorted(value) for key, value in MODULE_ROLE_ACCESS.items()},
        "feature_access": {key: sorted(value) for key, value in FEATURE_ROLE_ACCESS.items()},
        "feature_catalog": get_feature_catalog(),
    }
