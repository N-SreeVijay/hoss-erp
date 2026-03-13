from collections.abc import Callable

from fastapi import Depends, HTTPException, Request, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.auth_utils import ExpiredSignatureError, InvalidTokenError, decode_access_token
from app.core.rbac import ALL_ROLES, normalize_role
from app.db.session import get_db
from app.models.audit_log import AuditLog

bearer_scheme = HTTPBearer(auto_error=False)


def _extract_module(path: str) -> str:
    parts = [p for p in path.split("/") if p]
    if len(parts) >= 2 and parts[0] == "api":
        return parts[1]
    return "unknown"


def _log_audit(db: Session, actor: str, action: str, module: str, risk: str, ip_address: str) -> None:
    try:
        db.add(AuditLog(actor=actor, action=action, module=module, risk=risk, ip_address=ip_address))
        db.commit()
    except Exception:
        db.rollback()


def get_current_user_claims(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
) -> dict:
    if not credentials or credentials.scheme.lower() != "bearer":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Bearer token required")

    token = credentials.credentials
    try:
        return decode_access_token(token)
    except ExpiredSignatureError as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token expired") from exc
    except InvalidTokenError as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token") from exc


def get_current_role(
    claims: dict = Depends(get_current_user_claims),
) -> str:
    role = normalize_role(str(claims.get("role", "")))
    if not role:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Role claim missing")

    if role not in ALL_ROLES:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Unknown role: {role}")

    return role


def require_roles(allowed_roles: set[str]) -> Callable:
    def _dependency(
        request: Request,
        db: Session = Depends(get_db),
        claims: dict = Depends(get_current_user_claims),
        current_role: str = Depends(get_current_role),
    ) -> str:
        actor = str(claims.get("email", "unknown"))
        module = _extract_module(request.url.path)
        client_ip = request.client.host if request.client else "127.0.0.1"

        if current_role == "super_admin":
            return current_role

        if current_role not in allowed_roles:
            _log_audit(
                db,
                actor=actor,
                action=f"RBAC deny on '{module}' for role '{current_role}'",
                module=module,
                risk="High",
                ip_address=client_ip,
            )
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Role '{current_role}' is not allowed for this module.",
            )

        return current_role

    return _dependency
