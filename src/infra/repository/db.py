import os
from sqlalchemy import String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker
from sqlalchemy import create_engine
from typing import Optional
from src.core.config import settings


class Base(DeclarativeBase):
    pass

class NewsArticleDB(Base):
    __tablename__ = "news_articles"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(255))
    content: Mapped[str] = mapped_column(Text)
    source_name: Mapped[str] = mapped_column(String(100))
    summary: Mapped[Optional[str]] = mapped_column(Text)
    sentiment: Mapped[Optional[str]] = mapped_column(String(50))

# Configuração da conexão (use os dados do seu Docker)
DATABASE_URL = settings.DATABASE_URL
print(f"DEBUG: Connecting to {DATABASE_URL}")
engine = create_engine(DATABASE_URL, future=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Função para criar as tabelas no banco se elas não existirem
def init_db():
    try:
        Base.metadata.create_all(bind=engine)
    except Exception as e:
        raise RuntimeError(
            f"Falha ao inicializar o banco de dados usando DATABASE_URL={DATABASE_URL}. "
            "Verifique as variáveis de ambiente e as credenciais do seu banco de dados."
        ) from e