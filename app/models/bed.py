from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Bed(Base):
    __tablename__ = "beds"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    bed_code: Mapped[str] = mapped_column(String(20), unique=True, nullable=False, index=True)
    ward: Mapped[str] = mapped_column(String(60), nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="free")
    patient_name: Mapped[str | None] = mapped_column(String(120), nullable=True)
