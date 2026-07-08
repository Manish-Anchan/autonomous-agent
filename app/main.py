from fastapi import FastAPI

from .schemas.models import AgentRequest
from .services.agent_service import run_agent

app = FastAPI()


@app.post("/agent")
@app.post("/agent")
async def agent(request: AgentRequest):
    return run_agent(request.request)