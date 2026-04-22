from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class NewsArticle(BaseModel):
    """
    Representa o contrato de dados de uma notícia no nosso sistema.
    Isso é o Schema ou Entity.
    """
    title: str = Field(..., min_length=5, description="Título da notícia")
    content: str = Field(..., description="Conteúdo da notícia")
    author: Optional[str] = Field(None, description="Nome do autor")
    source: str = Field(..., description="Fonte da notícia")
    collected_at: datetime = Field(default_factory=datetime.utcnow)

    def short_title(self) -> str:
        """Retorna uma versão curta do título, limitando a 50 caracteres."""
        return f"{self.title[:30]}..." if len(self.title) > 30 else self.title