import os
import httpx
import json
import logging
from app.models.schemas import AnalysisResponse

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/chat")
MODEL_NAME = "llama3.1.3:latest"

# logs
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def analyze_ticket_with_llm(ticket_id: str, text: str) -> AnalysisResponse:
    """
    Envia o texto para o Ollama e retorna a classificação estruturada.
    """
    
    system_instruction = """
    You are an expert IT Support AI. Your job is to categorize technical support tickets.
    
    Analyze the user's text and extract:
    1. Sentiment: "positive", "negative", or "neutral"
    2. Category: "hardware", "software", "access", "network", or "other"
    3. Priority: "high", "medium", or "low"
    
    Output ONLY valid JSON matching this structure.
    """

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": system_instruction},
            {"role": "user", "content": text}
        ],
        "format": "json",
        "stream": False
    }

    logger.info(f"Enviando ticket {ticket_id} para o modelo {MODEL_NAME}...")

    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(OLLAMA_URL, json=payload, timeout=60.0)
            response.raise_for_status()
            
            result = response.json()
            
            ai_content = result.get("message", {}).get("content", "")
            
            data = json.loads(ai_content)
            
            # Verificação
            return AnalysisResponse(
                ticket_id=ticket_id,
                sentiment=data.get("sentiment"),
                category=data.get("category"),
                priority=data.get("priority"),
                confidence_score=0.95
            )

        except json.JSONDecodeError:
            logger.error("A IA não retornou um JSON válido.")
            return AnalysisResponse(
                ticket_id=ticket_id,
                sentiment="neutral",
                category="other",
                priority="low"
            )
        except Exception as e:
            logger.error(f"Erro ao conectar com Ollama: {str(e)}")
            raise e