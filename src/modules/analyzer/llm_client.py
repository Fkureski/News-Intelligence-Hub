import requests
import json
import re  

from src.core.config import settings

class NewsAnalyzer:
    def __init__(self):
        pass

    def analyze_article(self, title: str, content: str) -> dict:
        prompt = (
            f"Analyze the following news article and provide a summary, sentiment, and topics:\n\n"
            f"Title: {title}\n"
            f"Content: {content}\n\n"
            "Respond ONLY with a valid JSON in this format:\n"
            "{"
            "\"summary\": \"<short summary>\","
            "\"sentiment\": \"positive | negative | neutral\","
            "\"topics\": [\"topic1\", \"topic2\"]"
            "}"
        )

        try:
            response = requests.post(
                settings.OLLAMA_API_URL,
                json={
                    "model": "llama3",
                    "prompt": prompt,
                    "stream": False
                }
            )

            data = response.json()
            raw_text = data.get("response", "").strip()

            try:
                return json.loads(raw_text)
            except:
                # o modelo às vezes coloca texto antes/depois do JSON
                # o re.search busca qualquer coisa entre { e } ignorando o resto
                match = re.search(r'\{.*\}', raw_text, re.DOTALL)
                if match:
                    try:
                        return json.loads(match.group())
                    except:
                        pass
                print("Resposta inválida:", raw_text)
                return {"error": "Invalid JSON from model"}

        except Exception as e:
            return {"error": str(e)}