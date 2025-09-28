from sqlalchemy import String, DateTime, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from core.db import Base


class Conversation(Base):
	__tablename__ = 'conversations'

	id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
	user_id: Mapped[int | None] = mapped_column(ForeignKey('users.id'), nullable=True, index=True)
	title: Mapped[str | None] = mapped_column(String(255), nullable=True)
	created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

	messages: Mapped[list['Message']] = relationship(back_populates='conversation', cascade='all, delete-orphan')


class Message(Base):
	__tablename__ = 'messages'

	id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
	conversation_id: Mapped[int] = mapped_column(ForeignKey('conversations.id'), index=True)
	role: Mapped[str] = mapped_column(String(20))
	content: Mapped[str] = mapped_column(Text)
	created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

	conversation: Mapped[Conversation] = relationship(back_populates='messages')
