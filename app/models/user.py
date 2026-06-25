from sqlalchemy import String 
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base

class user(Base):
    __tablename__="users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
        index=True,
    )
    hashed_password: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    full_name: Mapped[str | None]= mapped_column(
        String(255),
        nullable=True,
    )