from fastapi import FastAPI, HTTPException
from app.models.schemas import TicketRequest, AnalysisResponse
from app.services.llm_service import analyze_ticket_with_llm

app = FastAPI(
    title="Smart Feedback API",
    description="API de análise de sentimentos e classificação automática de chamados usando GenAI.",
    version="1.0.0"
)

# Rota de Health Check
@app.get("/health")
async def health_check():
    """
    Verifica se a API está online e respondendo.
    """
    return {
        "status": "healthy",
        "service": "smart-feedback-api",
        "version": "1.0.0"
    }

@app.post("/analyze", response_model=AnalysisResponse)
async def analyze_ticket(ticket: TicketRequest):
    """
    Recebe um chamado técnico e retorna a classificação via IA.
    """
    try:
        result = await analyze_ticket_with_llm(ticket.ticket_id, ticket.text)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))