from app.core.database import engine
from app.models.barber import Barber  # noqa: F401
from app.models.base import Base
from app.models.service import Service  # noqa: F401
from app.models.client import Client # noqa: F401

Base.metadata.create_all(bind=engine)
