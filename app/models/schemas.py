from pydantic import BaseModel, Field
from enum import Enum
from typing import Optional

# --- Enums ---

class SentimentEnum(str, Enum):
    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"

class PriorityEnum(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"

class CategoryEnum(str, Enum):
    HARDWARE = "hardware"
    SOFTWARE = "software"
    ACCESS = "access"
    NETWORK = "network"
    OTHER = "other"

# --- Modelos de Entrada (Request) ---

class TicketRequest(BaseModel):
    """
    Define o que o usuário PRECISA enviar para a API.
    """
    ticket_id: str = Field(..., description="ID único do chamado no seu sistema de origem")
    text: str = Field(..., min_length=10, description="O texto completo do chamado para análise")

    # Exemplo
    class Config:
        json_schema_extra = {
            "example": {
                "ticket_id": "TICKET-1234",
                "text": "Meu computador está muito lento e a internet cai toda hora. Preciso trabalhar!"
            }
        }

# --- Modelos de Saída (Response) ---

class AnalysisResponse(BaseModel):
    """
    Define o que a API vai devolver para o usuário.
    """
    ticket_id: str
    sentiment: SentimentEnum 
    category: CategoryEnum
    priority: PriorityEnum
    confidence_score: float = Field(default=0.0, description="Nível de confiança da IA (simulado por enquanto)")