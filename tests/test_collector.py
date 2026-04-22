from unittest.mock import patch, MagicMock
from src.modules.collector.news_api_client import NewsApiClient
from src.core.models import NewsArticle

@patch('src.modules.collector.news_api_client.requests.get')
def test_fetch_news_should_return_list_of_articles(mock_get):
    #Verify if the collector transform the API durty into NewsArticle clean object
    mock_response = MagicMock()
    mock_response.json.return_value = {
        "articles": [
            {
                "title": "Python is amazing",
                "content": "Nice content",
                "author": None,
                "source": {"name": "Portal Tech"},
                "publishedAt": "2026-04-08T10:00:00Z"
            }
        ]
    }
    mock_get.return_value = mock_response

    #Execute collector
    client = NewsApiClient()
    result = client.fetch_news("python")

    #Safety checks
    assert isinstance(result, list)
    assert len(result) == 1
    assert isinstance(result[0], NewsArticle)

    #Verify cleaning logic
    assert result[0].title == "Python is amazing"

    #Verify unknown author
    assert result[0].author == "Unknown"

    print("Tests were made, finishing test_collector.py")