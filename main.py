from src.modules.collector.news_api_client import NewsApiClient
from src.infra.kafka_producer import KafkaProducer

def run_pipeline():
    #Intanciar os componentes
    collector = NewsApiClient()
    producer = KafkaProducer()
    news_topic = "Technology"

    #Coletar notícias
    news = collector.fetch_news(news_topic)
    
    #Enviar para Kafka
    for n in news:
        producer.publish(news_topic, n)

if __name__ == "__main__":    run_pipeline()