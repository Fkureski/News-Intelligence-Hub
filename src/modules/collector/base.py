from abc import ABC, abstractmethod
from ...core.models import NewsArticle

class NewsCollector(ABC):
    @abstractmethod
    def fetch_news(self, query: str) -> list[NewsArticle]:
        """
        Fetch news articles based on the given query. This is an abstract method that must be implemented by any concrete collector class. From SOLID principles, this is the D, the Dependency Inversion Principle, which states that high-level modules should not depend on low-level modules, but both should depend on abstractions. By defining this method as abstract, we ensure that any class that implements this interface will provide its own specific implementation for fetching news articles.

        Args:
            query (str): The search query to fetch news articles.

        Returns:
            list: A list of news articles matching the query.
        """
        pass
    