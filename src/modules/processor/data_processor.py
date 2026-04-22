import pandas as pd
from src.core.models import NewsArticle

class DataProcessor:
    def __init__(self, data: list[NewsArticle]):
        self.data = data #Inicia a classe com os dados brutos (raw data) que foram consumidos do Kafka, uma lista de dados do tipo NewsArticle.

    def clean_data(self) -> pd.DataFrame:
        # Transforma a lista de objetos NewsArticle em um DataFrame do pandas, 
        # onde cada linha representa um artigo e as colunas representam os atributos do artigo (title, content, etc.).
        # O método model_dump() é usado para converter cada objeto NewsArticle em um dicionário, que é necessário para criar o DataFrame.
        df = pd.DataFrame([a.model_dump() for a in self.data])
        
        if df.empty:
            print("Nenhum dado para processar.")
            return df

        # Filtra o DataFrame para manter apenas os artigos cujo conteúdo tem pelo menos 20 caracteres, garantindo que estamos 
        # trabalhando com dados mais relevantes e substanciais.
        # Usamos o .copy() para garantir que não estamos alterando dados na memória de forma acidental, o que evita bugs difíceis de rastrear.
        df = df[df["content"].str.len() >= 20].copy() 

        # Cria uma nova coluna "is_relevant" no DataFrame, que indica se o título do artigo contém as palavras "AI" ou "Technology".
        df["is_relevant"] = df["title"].str.contains("AI|Technology|Python", case=False, na=False)
        return df


