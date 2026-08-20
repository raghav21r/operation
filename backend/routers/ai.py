from fastapi import APIRouter
from backend.ai_service import ai_service
from backend.schemas import CopilotQueryRequest, CopilotQueryResponse

router = APIRouter(prefix="/api/ai", tags=["AI Copilot & Simulation"])

@router.post("/copilot", response_model=CopilotQueryResponse)
def query_ai_copilot(req: CopilotQueryRequest):
    result = ai_service.query_copilot(req.prompt, req.context)
    return CopilotQueryResponse(
        response=result["response"],
        confidence=result.get("confidence", 0.99),
        suggested_actions=result.get("suggested_actions", [])
    )
