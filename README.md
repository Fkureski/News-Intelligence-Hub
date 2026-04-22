# Pipeline News AI 📰🤖

Um pipeline modular e escalável para coleta, análise e processamento de artigos de notícias usando LLM (Llama via Ollama) e Kafka.

## 📋 Sobre o Projeto

**Pipeline News AI** é um sistema que:
- 🔍 Coleta notícias de APIs externas (NewsAPI)
- 🧠 Analisa conteúdo usando modelos de linguagem (Ollama - Llama3)
- 📊 Processa e enriquece dados com análise de sentimento e extração de tópicos
- 📤 Distribui dados via Kafka para consumidores
- 💾 Armazena resultados em banco de dados PostgreSQL

## 🏗️ Arquitetura

O projeto segue uma **arquitetura em camadas modular** com **Dependency Inversion (SOLID)**:

```
┌─────────────────────────────────────┐
│         API Layer                   │
│    (Flask/FastAPI - placeholder)    │
└─────────────┬───────────────────────┘
              │
┌─────────────▼───────────────────────┐
│      Application Layer              │
│  - NewsCollector (Abstract)         │
│  - NewsAnalyzer                     │
│  - DataProcessor                    │
└─────────────┬───────────────────────┘
              │
┌─────────────▼───────────────────────┐
│       Infrastructure Layer          │
│  - KafkaProducer/Consumer           │
│  - Database Repository              │
│  - Concrete Collectors (NewsAPI)    │
└─────────────┬───────────────────────┘
              │
┌─────────────▼───────────────────────┐
│         Core Layer                  │
│  - Modelos (Pydantic)               │
│  - Configurações                    │
└─────────────────────────────────────┘
```

## 📁 Estrutura do Projeto

```
pipeline-news-ai/
├── src/
│   ├── api/                    # Endpoints da API
│   │   └── __init__.py
│   ├── core/                   # Lógica central
│   │   ├── config.py          # Configurações e variáveis de ambiente
│   │   ├── models.py          # Modelos Pydantic (NewsArticle)
│   │   └── __init__.py
│   ├── modules/               # Módulos de negócio
│   │   ├── collector/         # Coleta de notícias
│   │   │   ├── base.py        # Interface abstrata NewsCollector
│   │   │   ├── news_api_client.py
│   │   │   └── __init__.py
│   │   ├── analyzer/          # Análise com LLM
│   │   │   ├── llm_client.py  # NewsAnalyzer (Ollama)
│   │   │   └── __init__.py
│   │   ├── processor/         # Processamento de dados
│   │   │   ├── data_processor.py
│   │   │   ├── kafka_consumer.py
│   │   │   └── __init__.py
│   │   └── __init__.py
│   ├── infra/                 # Infraestrutura
│   │   ├── kafka_producer.py
│   │   ├── repository/
│   │   │   └── db.py          # Operações de banco de dados
│   │   └── __init__.py
│   └── shared/                # Utilitários compartilhados
│       └── __init__.py
├── tests/                     # Testes automatizados
│   ├── conftest.py           # Configuração do pytest
│   ├── test_analyzer.py
│   ├── test_collector.py
│   └── test_processor.py
├── main.py                   # Ponto de entrada (pipeline principal)
├── run_consumer.py           # Consumidor Kafka
├── demo_analysis.py          # Script de demonstração
├── requirements.txt          # Dependências Python
├── pytest.ini               # Configuração do pytest
├── docker-compose.yml       # Stack do Docker
├── azure_pipeline.yaml      # Pipeline CI/CD Azure
└── README.md               # Este arquivo
```

## 🛠️ Tecnologias

| Tecnologia | Uso |
|-----------|-----|
| **Python 3.11** | Linguagem principal |
| **Pydantic** | Validação e modelagem de dados |
| **Ollama** | LLM local (Llama3) |
| **Kafka** | Fila de mensagens distribuída |
| **PostgreSQL** | Banco de dados persistente |
| **NewsAPI** | Fonte de notícias |
| **Pytest** | Testes automatizados |
| **python-dotenv** | Carregamento de configurações |
| **SQLAlchemy** | ORM para banco de dados |

## 📦 Dependências

Veja [requirements.txt](requirements.txt):
- `requests` - Requisições HTTP
- `pydantic` - Validação de dados
- `python-dotenv` - Variáveis de ambiente
- `pytest` + `pytest-mock` - Testes
- `pandas` - Análise de dados
- `confluent-kafka` - Cliente Kafka
- `sqlalchemy` + `psycopg2-binary` - Banco de dados

## 🚀 Como Começar

### Pré-requisitos
- Python 3.11+
- Docker & Docker Compose (para Kafka, PostgreSQL, Ollama)
- pip

### 1. Clonar e Configurar Ambiente

```bash
# Clonar repositório
git clone https://github.com/seu-usuario/pipeline-news-ai.git
cd pipeline-news-ai

# Criar ambiente virtual
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt
```

### 2. Configurar Variáveis de Ambiente

Criar arquivo `.env` na raiz:

```env
# API de Notícias
NEWS_API_KEY=sua_chave_newsapi_aqui

# LLM (Ollama)
OLLAMA_API_URL=http://localhost:11434/api/generate

# Banco de Dados
DATABASE_URL=postgresql+psycopg2://user:password@localhost:5432/news_db
```

**Obter chave NewsAPI:** https://newsapi.org/

### 3. Iniciar Infraestrutura

```bash
# Iniciar Kafka, PostgreSQL e Ollama
docker-compose up -d

# Verificar status
docker-compose ps
```

### 4. Executar Pipeline

```bash
# Pipeline principal (coleta e publica em Kafka)
python main.py

# Consumer (consome mensagens de Kafka)
python run_consumer.py

# Script de demonstração de análise
python demo_analysis.py
```

## 🧪 Testes

```bash
# Executar todos os testes
pytest

# Com verbose
pytest -v

# Com coverage
pytest --cov=src

# Teste específico
pytest tests/test_analyzer.py -v
```

**Nota:** O `conftest.py` injeta variáveis de ambiente para testes, então não precisa do `.env` durante execução de testes.

## 📊 Fluxo de Dados

```
┌──────────────┐
│  NewsAPI     │
└──────┬───────┘
       │ fetch_news()
       ▼
┌──────────────────────────┐
│  NewsApiClient           │
│  (NewsCollector)         │
└──────┬───────────────────┘
       │ NewsArticle[]
       ▼
┌──────────────────────────┐
│  KafkaProducer           │
│  Tópico: "Technology"    │
└──────┬───────────────────┘
       │
       ▼
┌──────────────────────────┐
│  Kafka                   │
│  (Message Queue)         │
└──────┬───────────────────┘
       │
       ▼
┌──────────────────────────┐
│  KafkaConsumer           │
│  DataProcessor           │
└──────┬───────────────────┘
       │
       ▼
┌──────────────────────────┐
│  NewsAnalyzer (Ollama)   │
│  - Summary               │
│  - Sentiment             │
│  - Topics                │
└──────┬───────────────────┘
       │
       ▼
┌──────────────────────────┐
│  Database (PostgreSQL)   │
│  Artigos Enriquecidos    │
└──────────────────────────┘
```

## 🔑 Componentes Principais

### `NewsArticle` (core/models.py)
Modelo Pydantic que representa um artigo de notícia com validação:
```python
{
  "title": str,           # Mínimo 5 caracteres
  "content": str,
  "author": Optional[str],
  "source": str,
  "collected_at": datetime
}
```

### `NewsCollector` (modules/collector/base.py)
Interface abstrata para coletar notícias (princípio DIP do SOLID):
```python
class NewsCollector(ABC):
    def fetch_news(self, query: str) -> list[NewsArticle]: ...
```

### `NewsAnalyzer` (modules/analyzer/llm_client.py)
Análise de artigos com Ollama (Llama3):
- Extrai sumário
- Classifica sentimento (positivo/negativo/neutro)
- Identifica tópicos

### `KafkaProducer/Consumer` (infra/kafka_producer.py)
Integração com Kafka para processamento em tempo real e escalabilidade.

## ⚙️ Configuração (src/core/config.py)

Carrega variáveis de ambiente com validação lazy:
```python
settings.NEWS_API_KEY      # Chave da API de notícias
settings.OLLAMA_API_URL    # URL do Ollama
settings.DATABASE_URL      # Conexão PostgreSQL
```

## 🐳 Docker Compose

O projeto inclui `docker-compose.yml` com:
- **Kafka** (port 9092)
- **Zookeeper** (dependência do Kafka)
- **PostgreSQL** (port 5432)
- **Ollama** (port 11434)

```bash
docker-compose up -d      # Iniciar
docker-compose down        # Parar
docker-compose logs -f     # Ver logs
```

## 🔄 CI/CD (Azure Pipelines)

O arquivo `azure_pipeline.yaml` configura:
1. **Instalação de dependências**
2. **Execução de testes**
3. **Placeholder para deploy**

Variáveis de ambiente requiridas no Azure:
- `NEWS_API_KEY`
- `OLLAMA_API_URL`
- `DATABASE_URL`

## 📝 Convenções de Código

- **Imports:** Padrão relativo (ex: `from ...core.models import NewsArticle`)
- **Modelos:** Pydantic `BaseModel` com `Field` descriptors
- **Configuração:** Via `.env` com `python-dotenv`
- **Erros HTTP:** `response.raise_for_status()`
- **Testes:** Pytest com `@patch` para mocks
- **Comentários:** Mix português/inglês conforme documentação

## 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/NovaFuncionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona NovaFuncionalidade'`)
4. Push para a branch (`git push origin feature/NovaFuncionalidade`)
5. Abra um Pull Request

## 📄 Licença

Este projeto é licenciado sob a MIT License - veja o arquivo LICENSE para detalhes.

## ✉️ Contato

Para dúvidas ou sugestões, abra uma issue no repositório ou entre em contato.

---

**Última atualização:** Abril 2026
