"""Ma'lumotlar bazasi bilan ulanish va sessiya boshqaruvi (SQLite + SQLAlchemy)."""

import os
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# SQLite fayli loyiha ildizida joylashadi (ishga tushirilgan papkaga bog'liq bo'lmasligi uchun).
_BASE_DIR = Path(__file__).resolve().parent.parent
_DEFAULT_DB_PATH = (_BASE_DIR / "taxi.db").as_posix()
DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{_DEFAULT_DB_PATH}")

# check_same_thread SQLite uchun FastAPI ko'p oqimli ishlashida zarur.
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """FastAPI dependency: so'rov davomida DB sessiyasini ochib, oxirida yopadi."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    """Barcha jadvallarni yaratadi."""
    # Modellar Base metadata'ga ro'yxatdan o'tishi uchun import qilinadi.
    from app import models  # noqa: F401

    Base.metadata.create_all(bind=engine)
