"""Admin API router for creating pre-configured specialist agents."""

from fastapi import APIRouter, Depends, HTTPException, Request, status

from cobalt_station.models.agent import AgentCreate, AgentResponse
from cobalt_station.services.agent_service import AgentService


router = APIRouter(prefix="/api/admin", tags=["admin"])


def get_agent_service(request: Request) -> AgentService:
    """Dependency to get the agent service instance from app state."""
    return request.app.state.agent_service


@router.post(
    "/specialists",
    response_model=AgentResponse,
    status_code=status.HTTP_201_CREATED,
    description="Create a pre-configured specialist agent with model/skills/MCP",
)
async def create_specialist(
    agent_create: AgentCreate,
    service: AgentService = Depends(get_agent_service),
) -> AgentResponse:
    """Create a pre-configured specialist agent.

    Admins can create specialist agents with pre-configured models,
    skills, and MCP server endpoints. These agents can then be
    assigned to regular users for isolation and specialized functionality.
    """
    agent = service.create_agent(agent_create)
    return AgentResponse.from_agent(agent)
