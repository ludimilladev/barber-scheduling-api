from app.models.base import Base
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

class Client(Base):

    __tablename__ = "clients"

    id: Mapped[int] = mapped_column(primary_key=True)
    client_name: Mapped[str] = mapped_column(String(100), nullable=False)
    phone: Mapped[str] = mapped_column(String(16),nullable=False)

