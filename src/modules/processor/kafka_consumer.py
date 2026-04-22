from src.infra.repository.db import SessionLocal, NewsArticleDB, init_db
from confluent_kafka import Consumer
import json
import time
from src.modules.analyzer.llm_client import NewsAnalyzer
from src.core.models import NewsArticle
from src.modules.processor.data_processor import DataProcessor

class KafkaConsumer:
    def __init__(self):
        self.config = {
            'bootstrap.servers': 'localhost:9092',
            'group.id': 'news_processor_group',
            'auto.offset.reset': 'earliest'
        }
        self.consumer = Consumer(self.config)
        self.analyzer = NewsAnalyzer()
        init_db()  # Certifique-se de que as tabelas estão criadas

    def start_consuming(self, topic: str):
        self.consumer.subscribe([topic])

        try:
            processor = DataProcessor([])
            while True:
                msg = self.consumer.poll(1.0)
                if msg is None:
                    print("Aguardando mensagens...")
                    continue
                
                if msg.error():
                    print(f"Erro ao consumir mensagem: {msg.error()}")
                    continue
                
                # --- LÓGICA DE ENGENHARIA DE DATOS (O 'E' do ETL) ---
                raw_data = msg.value().decode('utf-8')

                #transformar o raw_data de JSON para um dicionário Python
                json_data = json.loads(raw_data)
                
                #Transformar o dicionário Python em um objeto NewsArticle
                article = NewsArticle(**json_data)

                print(f"Mensagem consumida do tópico {topic}: {article.title}")

                processor.data = [article]
                cleaned_data = processor.clean_data()

                if cleaned_data is not None and not cleaned_data.empty:
                    if cleaned_data["is_relevant"].iloc[0]: # Verifica se o artigo é relevante antes de analisar
                        analysis_result = self.analyzer.analyze_article(article.title, article.content)
                        print(f"Resultado da análise: {analysis_result}")
                        
                        # Salvar no banco de dados (com ou sem análise)
                        with SessionLocal() as session:
                            db_news = NewsArticleDB(
                                title=article.title,
                                content=article.content,
                                source_name=article.source,
                                summary=analysis_result.get("summary") if "error" not in analysis_result else None,
                                sentiment=analysis_result.get("sentiment") if "error" not in analysis_result else None
                            )
                            session.add(db_news)
                            session.commit()
                            if "error" in analysis_result:
                                print(f"Artigo '{article.title}' salvo SEM análise (erro: {analysis_result['error'][:80]}...)")
                            else:
                                print(f"Artigo '{article.title}' salvo no banco de dados com ID {db_news.id}")

        except KeyboardInterrupt:
            print("Interrompendo o consumidor...")

        finally:
            self.consumer.close()


