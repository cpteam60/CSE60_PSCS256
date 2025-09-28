from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Session
from .config import settings
from typing import Generator


def get_database_url() -> str:
	if settings.database_url:
		return settings.database_url
	# default to local SQLite
	return 'sqlite:///./data.db'


class Base(DeclarativeBase):
	pass


engine = create_engine(get_database_url(), echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)


def get_db() -> Generator[Session, None, None]:
	db = SessionLocal()
	try:
		yield db
	finally:
		db.close()
