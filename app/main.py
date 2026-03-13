from pathlib import Path

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.api.routers import router_configs
from app.core.config import settings
from app.core.rbac import get_module_roles
from app.core.security import require_roles
from app.db.base import Base
from app.db.seed import seed_data
from app.db.session import SessionLocal, engine


app = FastAPI(title=settings.app_name, version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

for module_name, router in router_configs:
    if module_name in {"health", "auth"}:
        app.include_router(router, prefix="/api")
        continue

    allowed_roles = get_module_roles(module_name)
    app.include_router(
        router,
        prefix="/api",
        dependencies=[Depends(require_roles(allowed_roles))],
    )


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        seed_data(db)


BASE_DIR = Path(__file__).resolve().parent.parent
WEB_DIR = BASE_DIR

app.mount("/static", StaticFiles(directory=WEB_DIR), name="static")


@app.get("/")
def root() -> FileResponse:
    return FileResponse(WEB_DIR / "index.html")


@app.get("/app")
def app_page() -> FileResponse:
    return FileResponse(WEB_DIR / "index.html")
