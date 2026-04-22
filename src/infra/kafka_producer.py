import json
from confluent_kafka import Producer
from src.core.models import NewsArticle
from src.core.config import settings

class KafkaProducer:
    def __init__(self):
        # 1º Passo é configurar a conexão com o Kafka
        self.config = {
            'bootstrap.servers': 'localhost:9092', #endereço do Docker
        }
        self.producer = Producer(self.config)

    def publish(self, topic: str, article: NewsArticle):
        """
            1º pegamos o objeto NewsArticle
            2º transformamos ele em um JSON
            3º Enviamos o JSON para o fila do Kafka
        """
        try:
            # 2º Passo é transformar o objeto NewsArticle em JSON serializável
            payload = article.model_dump_json().encode('utf-8')

            #3º Passo é enviar o JSON para a fila do Kafka
            self.producer.produce(topic, value = payload)

            # O flush garante que a mensagem sai da memória e vai para o Kafka
            self.producer.flush() 
            print(f"Mensagem com o tópico {topic}: {article.title} publicada com sucesso!")

        except Exception as e:
            print(f"Erro ao publicar mensagem para o tópico {topic}: {e}")