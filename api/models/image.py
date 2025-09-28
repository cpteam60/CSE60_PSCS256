from sqlalchemy import String, DateTime, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from core.db import Base


class Image(Base):
	__tablename__ = 'images'

	id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
	user_id: Mapped[int | None] = mapped_column(ForeignKey('users.id'), nullable=True, index=True)
	filename: Mapped[str] = mapped_column(String(255))
	content_type: Mapped[str | None] = mapped_column(String(100), nullable=True)
	created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

	analyses: Mapped[list['AnalysisResult']] = relationship(back_populates='image', cascade='all, delete-orphan')


class AnalysisResult(Base):
	__tablename__ = 'analysis_results'

	id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
	image_id: Mapped[int] = mapped_column(ForeignKey('images.id'), index=True)
	model: Mapped[str] = mapped_column(String(120))
	result_json: Mapped[str] = mapped_column(Text)
	created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

	image: Mapped['Image'] = relationship(back_populates='analyses')
