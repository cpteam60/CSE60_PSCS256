from sqlalchemy import String, DateTime, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from core.db import Base


class Feedback(Base):
	__tablename__ = 'feedback'

	id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
	user_id: Mapped[int | None] = mapped_column(ForeignKey('users.id'), nullable=True, index=True)
	score: Mapped[int] = mapped_column(Integer)
	comment: Mapped[str | None] = mapped_column(String(1000), nullable=True)
	created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
