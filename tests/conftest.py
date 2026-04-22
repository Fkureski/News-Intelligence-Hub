import sys
from pathlib import Path
import os

# Add the parent directory to the Python path so pytest can find the src module
sys.path.insert(0, str(Path(__file__).parent.parent))

# Mock das variáveis de ambiente para testes (antes de qualquer importação de src)
os.environ.setdefault("NEWS_API_KEY", "test_news_api_key")
os.environ.setdefault("OLLAMA_API_URL", "http://localhost:11434")
os.environ.setdefault("DATABASE_URL", "postgresql://user:pass@localhost/test_db")
