from src.modules.processor.data_processor import DataProcessor
from src.core.models import NewsArticle

def test_data_processor_should_filter_short_content():
    complete_article = NewsArticle(
        title="AI is transforming the world",
        content="This is a detailed article about how AI is changing various industries.",
        author="John Doe",
        source="Tech News",
    )

    short_article = NewsArticle(
        title="Short news",
        content="Too short",
        author="Jane Doe",
        source="Quick News",
    )

    processor = DataProcessor([complete_article, short_article])
    cleaned_data = processor.clean_data()

    # Asserções: verificamos se o DataFrame só tem 1 linha e se é a correta, ou seja, a do artigo completo, já que o outro tem conteúdo muito curto.
    assert len(cleaned_data) == 1
    assert cleaned_data.iloc[0]["title"] == "AI is transforming the world"

def test_data_processor_should_mark_relevance_correctly():
    relevant_article = NewsArticle(
        title="AI and Technology advancements",
        content="This article discusses the latest advancements in AI and Technology.",
        author="Alice Smith",
        source="Tech World",
    )

    processor = DataProcessor([relevant_article])
    cleaned_data = processor.clean_data()

    assert cleaned_data.iloc[0]["is_relevant"] == True