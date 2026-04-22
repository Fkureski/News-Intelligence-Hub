"""Root conftest.py - loaded before any tests to set up environment."""
import os

# Mock das variáveis de ambiente para testes (antes de qualquer importação de src)
os.environ.setdefault("NEWS_API_KEY", "test_news_api_key")
os.environ.setdefault("OLLAMA_API_URL", "http://localhost:11434")
os.environ.setdefault("DATABASE_URL", "postgresql://user:pass@localhost/test_db")
