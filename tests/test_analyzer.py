from unittest.mock import patch, MagicMock
from src.modules.analyzer.llm_client import NewsAnalyzer

@patch('src.modules.analyzer.llm_client.requests.post')
def test_analyzer_should_format_prompt_correctly(mock_post):

    mock_response = MagicMock()
    mock_response.json.return_value = {
        "response": '{"summary": "Teste", "sentiment": "positive", "topics": ["ai"]}'
    }

    mock_post.return_value = mock_response

    analyzer = NewsAnalyzer()
    result = analyzer.analyze_article("AI is amazing", "This is a great article about AI.")

    assert isinstance(result, dict)
    assert result["summary"] == "Teste"
    assert result["sentiment"] == "positive"
    assert result["topics"] == ["ai"]

