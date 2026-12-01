from fastapi import APIRouter

from ..models.agent import AgentRequest, AgentResponse
from ..routers.search import search_service
from ..services.agent import AgentService

router = APIRouter()
agent_service = AgentService(search_service=search_service)


@router.post("/agent", response_model=AgentResponse)
async def agent(request: AgentRequest):
    return await agent_service.analyze(request.ticker, request.limit)
