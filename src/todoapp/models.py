from sqlalchemy import String
from sqlalchemy.orm import mapped_column, Mapped
from todoapp.database import Base


class Todo(Base):
    __tablename__ = "todos"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(50), nullable=False)
    description: Mapped[str | None] = mapped_column(String(150), nullable=True)
    priority: Mapped[int] = mapped_column(nullable=False)
    complete: Mapped[bool] = mapped_column(default=False)
