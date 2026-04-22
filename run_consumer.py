from src.modules.processor.kafka_consumer import KafkaConsumer

news_topic = "Technology"
if __name__ == "__main__":
    consumer = KafkaConsumer()
    consumer.start_consuming(news_topic)