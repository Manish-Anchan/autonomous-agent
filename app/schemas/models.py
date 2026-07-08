from pydantic import BaseModel, Field


class AgentRequest(BaseModel):
    request: str = Field(
        ...,
        description="Natural language request for the autonomous agent."
    )


class AgentResponse(BaseModel):
    status: str
    plan: list[str]
    document_path: str  


class Plan(BaseModel):
    tasks: list[str]


class TaskResult(BaseModel):
    section: str
    content: str

class DocumentSection(BaseModel):
    heading: str
    content: str


class BusinessDocument(BaseModel):
    title: str
    sections: list[DocumentSection]