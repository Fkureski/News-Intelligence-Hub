import os
from dotenv import load_dotenv 

load_dotenv()

class Settings:
    PROJECT_NAME: str = "Data Monitor LLM"
    _validated: bool = False
    
    def __getattr__(self, name: str):
        """Lazy load and validate on first access."""
        if not self._validated:
            self._validate()
            self._validated = True
        
        if name == "NEWS_API_KEY":
            return os.getenv("NEWS_API_KEY")
        elif name == "OLLAMA_API_URL":
            return os.getenv("OLLAMA_API_URL")
        elif name == "DATABASE_URL":
            return os.getenv("DATABASE_URL")
        
        raise AttributeError(f"Settings object has no attribute {name}")
    
    def _validate(self):
        """Validate that all required environment variables are set."""
        news_key = os.getenv("NEWS_API_KEY")
        ollama_url = os.getenv("OLLAMA_API_URL")
        db_url = os.getenv("DATABASE_URL")
        
        if not news_key or not ollama_url or not db_url:
            raise ValueError("One or more API keys were not found in environment variables.")

settings = Settings()