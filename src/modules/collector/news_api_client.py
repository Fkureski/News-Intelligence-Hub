from .base import NewsCollector
import requests
from ...core.models import NewsArticle
from ...core.config import settings

class NewsApiClient (NewsCollector):
    def fetch_news(self, query: str):
        url = f'https://newsapi.org/v2/everything?q={query}&apiKey={settings.NEWS_API_KEY}'
        response = requests.get(url)
        response.raise_for_status()
        articles_list = []
        data = response.json()
        for article in data.get('articles', []):
            author = article.get('author') or "Unknown"
            news_article = NewsArticle(
                title=article.get('title', '').split(' - ')[0],
                content=article.get('description') or article.get('content', ''),
                author=author,
                source=article.get('source', {}).get('name', 'Unknown')
            )
            articles_list.append(news_article)

        return articles_list
